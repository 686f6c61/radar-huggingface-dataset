# kammakamma/KammaTransient

## Resumen

KammaTransient (`KAMMA-TRA-01`) es un clasificador tabular de transitorios astronómicos desarrollado por KammaKamma. A partir de la curva de luz (día, banda y magnitud en g y r) y de un conjunto de parámetros derivados del survey, asigna cada objeto a una de nueve clases: tipos de supernova, nova y eventos de disrupción por marea ("torn star" o TDE).

No es una red neuronal tipo transformer, sino un ensemble de árboles con boosting de gradiente, entrenado y evaluado sobre 2.336 transitorios con espectro procedentes del ZTF Bright Transient Survey. El modelo se publica en dos variantes: una que acepta redshift y otra que no lo necesita, y ambas se entrenaron también con copias con entradas ausentes o ruidosas para ganar robustez.

Su relevancia es práctica: permite filtrar alertas de transitorios antes de asignar tiempo de telescopio o espectro, con un AUC medio por clase de 0,944 con redshift. Es un modelo muy pequeño (el repositorio ocupa 0,0 GB) que se ejecuta en CPU con `numpy`, sin ficheros pickle, orientado a pipelines de alerta astronómica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de árboles con boosting de gradiente (gradient-boosted trees), clasificación tabular con entrada de secuencia irregular (curva de luz) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada fija: secuencia de puntos (día, banda, magnitud) más campos del survey |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | CC BY 4.0 para pesos y textos; MIT para el código |
| Formato de pesos | no disponible (carga mediante `snapshot_download` y la función `load` del paquete `kamma_models`, sin pickle) |

## Arquitectura y entrenamiento

El modelo es un promedio de varios ensembles de árboles con boosting de gradiente, entrenados de forma distinta entre sí. Además del entrenamiento estándar, se entrenaron copias con entradas ausentes y ruidosas, de modo que el ensemble final tolera curvas de luz incompletas y valores degradados. Las entradas son una lista de observaciones `(día, banda, magnitud)` con banda 1 = g y 2 = r, más variables del survey: `duration_d`, `rise_d`, `fade_d` (cada una con su indicador `..._is_limit`), `peak_mag`, `peak_band`, `b_deg` y `a_v`. Opcionalmente acepta `redshift` y `peak_abs_mag`.

El conjunto de entrenamiento y test son 2.336 transitorios con espectro del ZTF Bright Transient Survey, etiquetados en 9 clases. Los tipos ordinarios se submuestrearon para equilibrar las clases raras. No se documenta en la información disponible el número de árboles, la profundidad, la función de pérdida ni si hubo fases de calibración de probabilidades; tampoco se indica el reparto exacto entre entrenamiento y test.

## Capacidades

- Clasificación de transitorios astronómicos en 9 clases a partir de curvas de luz de ZTF.
- Clasificación con y sin redshift (dos modelos publicados: uno con redshift, otro sin él).
- Tolerancia a entradas ausentes o más ruidosas que en el entrenamiento, gracias al diseño multiversión del ensemble.
- Manejo de curvas de luz irregulares representadas como secuencias de tuplas.
- Salida de probabilidad por clase, explotable para umbralizar a una tasa de falsos positivos objetivo.
- Clasificación de TDE ("torn stars"): el modelo plano detecta entre el 65 % y el 70 % de las TDE a un 1 % de falsos positivos.
- No es un modelo de lenguaje: no hay generación de texto, razonamiento, código ni tool calling.
- Uso de datos derivados de ALeRCE y del ZTF; no soporta vision ni audio.

## Casos de uso

- Filtro de alertas en pipelines de ALeRCE o similares: cada noche se descargan decenas de miles de alertas; el modelo puntúa las curvas de luz en CPU y permite priorizar candidatos a follow-up espectroscópico con un umbral controlado (por ejemplo, 1 % de falsos positivos).
- Selección de candidatos a supernova: usando la variante con redshift, el modelo recupera el 55 % de los objetos a un 1 % de falsos positivos (AUC medio 0,944), suficiente para ordenar listas de objetivos a confirmar.
- Priorización de objetos raros (TDE): con las 40 TDE del conjunto de entrenamiento, el modelo plano detecta entre el 65 % y el 70 % a un 1 % de falsos positivos, útil para disparar observaciones multi-mensajero.
- Clasificación temprana en campo sin redshift medido: la variante sin redshift obtiene AUC 0,922 y recupera el 40 % a un 1 %, apropiada para informes preliminares antes de la espectroscopía.
- Etiquetado de catálogos históricos del ZTF Bright Transient Survey: re-procesar curvas almacenadas y asignar probabilidades por clase de forma reproducible en CPU, sin dependencias pesadas.
- Integración en servicios de bajo coste: el paquete solo necesita `numpy` y `huggingface_hub`, no hay ficheros pickle, por lo que puede desplegarse en contenedores pequeños para la API de alertas.
- Sanidad de datos de entrada: el ensemble robusto (AUC 0,920 frente a 0,881 del modelo plano en condiciones degradadas) es adecuado para validar la calidad de curvas con puntos faltantes o fotometría ruidosa.

## Benchmarks y rendimiento

Los únicos resultados publicados son los de la model card. No hay comparación con otros modelos en la información disponible.

| Métrica | Con redshift | Sin redshift |
|---|---|---|
| AUC promedio por clase | 0,944 | 0,922 |
| Objetos recuperados a 1 % de falsos positivos | 55 % | 40 % |
| Exactitud promedio por clase (versión plana) | 65 % | 49 % |
| AUC con entradas ausentes o ruidosas | 0,920 (plana: 0,881) | no disponible |
| TDE recuperadas a 1 % de falsos positivos (versión plana) | 65-70 % | no disponible |

## Requisitos de hardware

- Inferencia en CPU: el modelo se ejecuta en CPU con `numpy`; no requiere GPU.
- VRAM estimada: 0 GB; el repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna; cualquier CPU sirve. No se recomienda GPU para este modelo.
- Compatibilidad con GPU de consumo: no aplica (ya cabe y funciona en CPU).
- Despliegue: carga vía `huggingface_hub.snapshot_download` y la función `load("KAMMA-TRA-01", folder=folder)` del paquete `kamma_models` incluido en el repositorio. No se indican servers como vLLM, llama.cpp, Ollama ni TGI, porque el modelo no es un LLM.
- Latencia y throughput: no disponibles en la información proporcionada; el coste esperado es el de evaluar árboles de boosting sobre una lista corta de observaciones por objeto.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros clasificadores de transitorios para comparar parámetros, contexto, rendimiento y disponibilidad.

| Aspecto | KammaTransient (`KAMMA-TRA-01`) | Alternativas comparables |
|---|---|---|
| Tipo de modelo | Ensemble de árboles con boosting | no disponible |
| Entrada | Curva de luz (día, banda, magnitud) + campos del survey | no disponible |
| Número de clases | 9 | no disponible |
| Contexto | no aplica | no disponible |
| Licencia | CC BY 4.0 (pesos) / MIT (código) | no disponible |
| Disponibilidad | Hugging Face, carga en CPU | no disponible |
| Rendimiento comparado | AUC 0,944 con redshift | no disponible |

## Limitaciones y advertencias

- Escasez de clases raras en el entrenamiento: solo 40 TDE, 15 novae y 10 objetos "other" en el conjunto de 2.336 transitorios; las métricas de esas clases son poco estables.
- Desequilibrio artificial: los tipos ordinarios se submuestrearon, por lo que las probabilidades de salida no representan la frecuencia real de cada clase en el cielo. No deben interpretarse como prevalencias.
- Límite de brillo del survey: cubre objetos más brillantes que aproximadamente magnitud 19; el comportamiento con transitorios más débiles no está caracterizado.
- Clases no cubiertas: cualquier objeto fuera de las 9 clases etiquetadas se forzará en una de ellas; no se documenta un mecanismo de rechazo.
- Riesgo de falsos positivos dependiente del umbral: a un 1 % de falsos positivos solo se recupera el 55 % con redshift y el 40 % sin rédshift; no hay recomendación de umbral para producción.
- Idiomas: el campo de idioma figura como "en", pero el modelo no procesa texto; la mención se refiere a la documentación y a los campos textuales como `peak_band`.
- Restricciones de licencia: CC BY 4.0 exige atribución, con el texto de crédito indicado por el autor; el código del paquete es MIT.
- Se declara que el modelo se creó con ayuda de IA (Claude); no se publica información sobre calibración de probabilidades, tamaño exacto de train/test ni reparto de objetos por clase.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaTransient
- Repositorio de código, tests y lista de exclusiones: https://github.com/KammaKamma/kamma-models
- ZTF Bright Transient Survey (Fremling et al. 2020, Perley et al. 2020): no disponible URL directa en la información proporcionada
- ALeRCE: https://alerce.science/
- Zwicky Transient Facility: https://www.ztf.caltech.edu/
- Forster et al. 2021 (curvas de luz ALeRCE): no disponible URL directa en la información proporcionada
