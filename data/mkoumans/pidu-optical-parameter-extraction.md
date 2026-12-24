# MKoumans/pidu-optical-parameter-extraction

## Resumen

PIDU (Physics-Infused Deep Unfolding) es un conjunto de checkpoints de PyTorch para la extraccion de parametros opticos a partir de espectros, desarrollado por MKoumans, Stevens, van Sloun y Van Mechelen en la Universidad Tecnica de Eindhoven (TU/e). El modelo resuelve un problema inverso de espectroscopia: recuperar los parametros del modelo de Drude-Lorentz (permitividad de fondo y, por oscilador, `w0`, `wp` y `g`) de forma directa, sin necesidad de inicializacion por muestra.

La propuesta tecnica se basa en el deep unfolding: cada etapa del proceso iterativo incorpora un modelo directo diferenciable de matriz de transferencia (transfer-matrix method), de modo que la fisica del sistema optico esta embebida en el grafo de computo. Se publican checkpoints para dos casos de uso (espectros simulados y SrTiO3 real) y tres variantes de arquitectura: CNN, DU sin fisica y PIDU. El repositorio ocupa aproximadamente 0,1 GB.

Es relevante para investigadores en espectroscopia infrarroja y metrologia optica porque sustituye el ajuste no lineal clasico, sensible a la inicializacion, por una inferencia neuronal informada por fisica y evaluable en un unico paso hacia adelante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deep unfolding con modelo directo diferenciable de matriz de transferencia (redes neuronales unrolled) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de regresion sobre espectros; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio numerico/espectral, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) |

## Arquitectura y entrenamiento

PIDU emplea deep unfolding: un proceso iterativo de ajuste espectral se despliega en un numero fijo de etapas y cada etapa se parametriza con un bloque neuronal. La innovacion clave es que cada etapa incorpora un modelo forward de matriz de transferencia plenamente diferenciable, lo que permite propagar gradientes a traves de la fisica del sistema optico durante el entrenamiento y sustituir la inicializacion manual de parametros de Drude-Lorentz por una prediccion directa.

Se liberan checkpoints para dos casos de uso: el caso 1 sobre espectros simulados y el caso 2 sobre mediciones reales de SrTiO3. Para cada caso hay tres variantes comparables: CNN (linea base puramente neuronal), DU sin terminos de fisica y PIDU completa. Los datos de entrenamiento, las curvas de perdida y las ejecuciones de ablacion se publican en el dataset `MKoumans/pidu-data`, con 8 semillas y checkpoints tanto finales como de mejor validacion. No se detalla en la informacion disponible el numero de espectros de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Extraccion de parametros Drude-Lorentz (permitividad de fondo y `w0`, `wp`, `g` por oscilador) a partir de espectros opticos.
- Inferencia sin inicializacion por muestra: una sola pasada hacia delante sustituye el ajuste iterativo con semilla manual.
- Modelo directo de matriz de transferencia diferenciable integrado en cada etapa de unfolding.
- Capacidad de extrapolacion entre datos simulados (caso 1) y mediciones experimentales de SrTiO3 (caso 2).
- Variantes comparables para ablacion (CNN y DU sin fisica) que permiten cuantificar el aporte de la componente fisica.
- No incluye generacion de texto, tool calling, capacidades de agentes, vision ni audio.

## Casos de uso

- Caracterizacion rapida de materiales en espectroscopia infrarroja: dado un espectro medido, PIDU devuelve los parametros de Drude-Lorentz del material en una unica pasada, eliminando las horas de ajuste no lineal y la eleccion de valores iniciales.
- Control de calidad en linea en fabricacion de peliculas delgadas: la inferencia directa permite integrar la extraccion de parametros en un bucle de monitorizacion de deposicion, donde la latencia por muestra es critica y no cabe un ajuste iterativo.
- Analisis de conjuntos grandes de espectros simulados: el caso 1 permite procesar lotes de miles de espectros sinteticos generados por matriz de transferencia para construir tablas de parametros de referencia a escala.
- Validacion cruzada entre simulacion y experimento: la disponibilidad de checkpoints para datos simulados y para SrTiO3 real permite evaluar el sesgo de simulacion-a-realidad en una misma arquitectura.
- Investigacion reproducible en modelos informados por fisica: las variantes CNN, DU y PIDU, con 8 semillas y ablation runs publicadas, sirven como linea base para estudiar el efecto de inyectar fisica en el unfolding.
- Prototipado de metrologia optima: al ser diferenciable el modelo forward, los parametros extraidos pueden usarse para seleccionar disenos experimentales (capas, espesores, rango espectral) que maximicen la identificabilidad de los parametros.
- Docencia y formacion en espectroscopia inversa: el repositorio incluye un `examples/quickstart.py` que permite reproducir el flujo completo de descarga, inferencia y comparacion entre variantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia curvas de perdida, exportaciones de test y ejecuciones de ablacion en `MKoumans/pidu-data`, pero no incluye cifras de error de reconstruccion ni comparativas numericas con metodos clasicos de ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa aproximadamente 0,1 GB, por lo que los checkpoints son ligeros y previsiblemente caben en GPU de consumo (el detalle por checkpoint no se especifica).
- GPU recomendadas: no disponible. Al ser modelos PyTorch pequenos y de regresion, no se requiere un acelerador de gran formato como A100 o H100.
- Cabe en GPU de consumo: previsiblemente si, por el tamano del repositorio; no se indica el modelo minimo.
- Opciones de despliegue: PyTorch nativo mediante la libreria `pidu` del repositorio (descarga con `python -m pidu.hub download` o `hf download --revision paper-v1`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PIDU (MKoumans) | Deep unfolding informado por fisica | no disponible | no aplica | MIT | Hugging Face y GitHub |
| DU sin fisica (misma release) | Deep unfolding sin termino fisico | no disponible | no aplica | MIT | Incluido en la misma release |
| CNN (misma release) | Red convolucional de regresion | no disponible | no aplica | MIT | Incluido en la misma release |
| Ajuste clasico de Drude-Lorentz | Optimizacion no lineal iterativa | no aplica | no aplica | no disponible | Metodo estandar en la literatura |

No se dispone de modelos comparables publicados por terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio acotado: el modelo extrae parametros de Drude-Lorentz para espectros opticos; no es un modelo de lenguaje ni de proposito general.
- Los checkpoints publicados principalemente corresponden a una semilla (seed 0, epoca final); el resto de semillas esta en el dataset, no en el repositorio del modelo.
- Riesgo de sesgo de dominio: el caso 2 se limita a SrTiO3, por lo que el comportamiento sobre otros materiales no esta documentado.
- No se publican metricas de error ni de incertidumbre de los parametros extraidos; en produccion conviene validar contra un ajuste de referencia.
- Riesgo de extrapolacion fuera del rango espectral o de dispersion usado en entrenamiento, no cuantificado en la informacion disponible.
- La licencia MIT permite uso comercial, pero no se ofrecen garantias sobre exactitud metrologica; el usuario asume la validacion.
- El codigo, los datos y los checkpoints deben versionarse juntos (`revision paper-v1`) para reproducir los resultados del articulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MKoumans/pidu-optical-parameter-extraction
- Repositorio de codigo: https://github.com/MKoumans/PIDU
- Pagina del proyecto: https://mkoumans.github.io/PIDU/
- Dataset y ejecuciones completas: https://huggingface.co/datasets/MKoumans/pidu-data
- Citacion (CITATION.cff): https://github.com/MKoumans/PIDU/blob/main/CITATION.cff
- Version asociada al articulo (revision `paper-v1`): https://huggingface.co/MKoumans/pidu-optical-parameter-extraction/tree/paper-v1
