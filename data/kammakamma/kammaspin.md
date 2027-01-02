# kammakamma/KammaSpin

## Resumen

KammaSpin (`KAMMA-ROT-01`) es un modelo de regresión tabular especializado en astronomía de asteroides, desarrollado por kammakamma. Su tarea concreta es seleccionar el periodo de rotación correcto de una curva de luz de Gaia entre los picos más fuertes de un periodograma de Lomb-Scargle, un problema clásico de alias y ambigüedad en la determinación de periodos rotacionales. El modelo opera en dos etapas: la primera puntúa los 6 picos más intensos del periodograma con árboles potenciados (boosted trees), y la segunda, introducida en la versión 1.1, compara las sugerencias de Gaia DR3 y DR4 y elige una.

La propuesta es relevante porque automatiza una parte del pipeline de caracterización de asteroides que habitualmente requiere revisión humana o ajustes de modelos de forma de asteroide. El modelo se distribuye como un paquete ligero que se ejecuta en CPU con numpy y `huggingface_hub`, sin ficheros pickle, y está orientado a usuarios con curvas de luz fotométricas de Gaia ya reducidas.

La versión actual es la 1.1, con pesos y textos bajo CC BY 4.0 y código bajo MIT. No se trata de un modelo de lenguaje: no tiene parámetros en el sentido de un transformer ni una ventana de contexto tokenizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle (el autor indica arboles potenciados en la primera etapa y una segunda etapa comparadora DR3/DR4; no se especifica el tipo de modelo de la segunda etapa) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; requiere al menos 15 puntos por curva de luz) |
| Tipos de cuantizacion | No disponible (modelo ligero ejecutable en CPU; no se publican variantes cuantizadas) |
| Idiomas soportados | Ingles (documentacion y etiquetas) |
| Licencia | Pesos y textos: CC BY 4.0; codigo: MIT |
| Formato de pesos | No disponible (el repo ocupa 0.0 GB; se distribuye como carpeta descargable con `snapshot_download`, sin ficheros pickle) |

## Arquitectura y entrenamiento

KammaSpin resuelve una tarea de seleccion de periodo en dos fases. La primera etapa (`predict`), sin cambios desde la version 1.0, recibe los picos de un periodograma de Lomb-Scargle entre 0,3 y 30 ciclos por dia (ordenados de mayor a menor potencia, con potencia normalizada como reduccion de chi-cuadrado dividida por dos veces la varianza), las magnitudes reducidas a 1 au y con la curva de fase eliminada, y la amplitud temporal en dias. Con esos datos, un conjunto de arboles potenciados puntua los 6 picos mas fuertes y devuelve un periodo y una confianza. La segunda etapa (`predict_curves`) admite curvas de Gaia DR3 y DR4 (tiempos en dias, magnitudes reducidas a 1 au y angulos de fase en grados, minimo 15 puntos por release) y compara las sugerencias de ambas releases para elegir una.

El entrenamiento de la primera etapa usa fotometria de Gaia DR3 con periodos de Ďurech et al. (2023) sobre 8.596 asteroides, con un 20 % reservado para evaluacion. La version 1.1 entrena ambas etapas con 3.073 asteroides con periodos de Ďurech et al. (2026) que ninguna etapa habia visto. La model card no detalla hiperparametros, numero de arboles, profundidad, funcion de perdida ni si se aplicaron tecnicas de regularizacion o calibracion de confianza. El autor declara que el modelo se desarrollo con ayuda de IA (Claude).

## Capacidades

- Seleccion de periodo de rotacion de asteroides a partir de periodogramas de Lomb-Scargle, devolviendo periodo en horas y una puntuacion de confianza.
- Fusion de sugerencias procedentes de dos releases de Gaia (DR3 y DR4) mediante la segunda etapa (`predict_curves`).
- Funcionamiento con una sola release si solo hay una disponible, aunque el autor indica que con ambas el resultado es mejor.
- Entrada tabular flexible: serie temporal y magnitudes reducidas a 1 au, con angulo de fase, sin necesidad de preprocesado pesado aparte de la reduccion fotometrica.
- Ejecucion en CPU con dependencias minimas (`numpy` y `huggingface_hub`), sin ficheros pickle.
- No dispone de generacion de texto, codigo, matematicas simbolicas, vision, audio, tool calling, capacidades de agente ni modo de razonamiento extendido.

## Casos de uso

- Determinacion automatizada de periodos rotacionales en catalogos de asteroides: el modelo selecciona el pico correcto entre los 6 mas fuertes del periodograma, reduciendo la revision manual en catalogos con miles de objetos (8.596 asteroides en el entrenamiento de la primera etapa).
- Fusion de resultados entre releases de Gaia: al comparar DR3 y DR4 en `predict_curves`, se aprovecha la mejora de la segunda etapa (37,1 % dentro del 2 % del periodo publicado frente al 34,1 % de la primera etapa con DR4 y el 19,8 % con DR3).
- Filtrado por confianza en pipelines de caracterizacion: con umbrales de 0,9 (17 % de los casos, 97 % de acierto) o 0,7 (26 % de los casos, 90 % de acierto) se puede separar una cola de alta fiabilidad para publicacion automatica y derivar el resto a revision.
- Estudios de poblacion de asteroides: generar un conjunto de periodos rotacionales consistente para analizar distribuciones de periodo por familia dinamica o tamano, asumiendo la limitacion de dos maximos de brillo por rotacion.
- Integracion en pipelines de reduccion fotometrica existentes: al aceptar directamente picos de Lomb-Scargle con potencias normalizadas, se puede insertar tras un periodograma ya calculado sin cambiar el resto del flujo.
- Validacion cruzada de candidatos en trabajos de forma de asteroide: el modelo sirve como comprobacion previa antes de invertir tiempo en modelos de forma o en observaciones adicionales, con un limite superior del 52 % de casos en los que el periodo correcto esta entre las sugerencias en la version 1.1.
- Prototipado en entornos sin GPU: al ejecutarse en CPU y ocupar un repositorio de 0,0 GB, es adecuado para pruebas rapidas en portatiles o nodos sin acelerador.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Version 1.1, ambas etapas, 3.073 asteroides no vistos: dentro del 2 % del periodo publicado | 37,1 % |
| Version 1.1, primera etapa con DR4 | 34,1 % |
| Version 1.1, primera etapa con DR3 | 19,8 % |
| Ganancia de la segunda etapa sobre DR4 (rango al 95 %) | 2,0 a 4,1 puntos |
| Version 1.1, confianza > 0,9 (17 % de los casos) | 97 % correcto |
| Version 1.1, confianza > 0,7 (26 % de los casos) | 90 % correcto |
| Version 1.1, periodos entregados al 90 % de acierto | 824 (frente a 563 de la primera etapa) |
| Version 1.1, limite superior (periodo correcto entre las sugerencias) | 52 % |
| Primera etapa, 1.718 asteroides reservados: dentro del 2 % | 56,1 % |
| Primera etapa, pico mas fuerte como linea base | 49,4 % |
| Primera etapa, confianza > 0,7 (45 % de los casos) | 87 % correcto |
| Primera etapa, limite superior (periodo correcto entre los 6 picos) | 71 % |
| Degradacion con ruido artificial, primer nivel | 30 % |
| Degradacion con ruido artificial, segundo nivel | 12 % |

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar de modelos de lenguaje (MMLU, HumanEval, GSM8K u otras).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no se requiere GPU; el autor indica explicitamente que funciona en CPU.
- Compatibilidad con GPU de consumo: irrelevante, al no necesitar acelerador.
- Opciones de despliegue: descarga con `huggingface_hub.snapshot_download` y carga mediante `kamma_models.load("KAMMA-ROT-01", folder=...)`; dependencias `numpy` y `huggingface_hub`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| KammaSpin (KAMMA-ROT-01) v1.1 | Regresion tabular en dos etapas (arboles potenciados + comparador DR3/DR4) | No disponible | No aplica (min. 15 puntos por curva) | 37,1 % dentro del 2 % del periodo publicado en 3.073 asteroides no vistos | CC BY 4.0 (pesos y textos), MIT (codigo) | Hugging Face y GitHub |
| Metodo del pico mas fuerte de Lomb-Scargle | Linea base estadistica | No aplica | No aplica | 49,4 % en 1.718 asteroides reservados (linea base citada por el autor) | No aplica | Implementaciones estandar |
| Modelos de forma de asteroide a partir de curvas de luz (p. ej. Ďurech y Hanus) | Inversion fisica | No disponible | No aplica | No disponible en la informacion proporcionada | No disponible | Publicaciones cientificas |
| Otros modelos tabulares de regresion astronomica de la familia KAMMA | Regresion tabular | No disponible | No aplica | No disponible en la informacion proporcionada | CC BY 4.0 / MIT segun el autor | GitHub del autor |

No se dispone de datos comparativos detallados con alternativas equivalentes en la informacion proporcionada; la comparacion con metodos clasicos de determinacion de periodos queda limitada a la linea base del pico mas fuerte recogida en la propia model card.

## Limitaciones y advertencias

- Los periodos de comparacion utilizados en la evaluacion provienen de las mismas mediciones de Gaia, lo que puede sobreestimar la ventaja de la segunda etapa en escenarios con datos independientes.
- El rendimiento cae rapidamente con mediciones mas ruidosas o menos numerosas: 30 % de acierto en el primer nivel de ruido artificial y 12 % en el segundo.
- El modelo asume dos maximos de brillo por rotacion; asteroides con formas o curvas de luz que incumplan esa hipotesis pueden dar periodos erroneos (tipicamente dobles o mitades del real).
- El limite superior de la primera etapa es del 71 % en 1.718 asteroides y del 52 % en la version 1.1 con ambas etapas; incluso con identificacion perfecta de los picos, una parte sustancial de los casos no tiene el periodo correcto entre los candidatos.
- Puede alucinar en el sentido de devolver un periodo y una confianza aunque el candidato correcto no este entre las sugerencias; la confianza debe tratarse como calibrada empiricamente y no como probabilidad exacta, y los umbrales deben validarse en el dominio de uso concreto.
- La entrada requiere magnitudes reducidas a 1 au, angulos de fase y al menos 15 puntos por release; los datos sin esa reduccion deben preprocesarse antes.
- La documentacion y los textos estan en ingles; no hay soporte multilingue declarado.
- Licencia CC BY 4.0 para pesos y textos: permite uso comercial con atribucion, pero el autor pide una cita concreta (linea de credito con el nombre y la URL del repositorio GitHub) que debe mantenerse en publicaciones derivadas.
- Modelo desarrollado con ayuda de IA (Claude) segun declara el autor; conviene auditar el codigo de `kamma_models` antes de integrarlo en produccion, especialmente por la carga dinámica de modulos desde la carpeta descargada.
- No hay descargas ni likes registrados en el momento de la consulta, ni versiones alternativas, lo que reduce la evidencia externa disponible sobre robustez en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kammakamma/KammaSpin
- Repositorio GitHub del autor (modelos, tests y lista de exclusiones): https://github.com/KammaKamma/kamma-models
- Minor Planet Center: https://www.minorplanetcenter.net/
- Referencias cientificas citadas en la model card: Ďurech y Hanus (2023), Ďurech et al. (2026); datos ESA Gaia DR3 y DR4 (Gaia Collaboration, DPAC). No se incluyen URL directas en la informacion proporcionada.
