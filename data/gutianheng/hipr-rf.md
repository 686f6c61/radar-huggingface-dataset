# gutianheng/HiPR-RF

## Resumen

HiPR-RF (Hierarchical Predictive Reciprocal Learning for UAV RF Open-Set Recognition) es un modelo de reconocimiento de radiofrecuencia (RF) orientado a la identificacion de drones en regimen de conjunto abierto (open-set), es decir, capaz de clasificar emisiones de UAV conocidas y detectar emisiones de clases no vistas durante el entrenamiento. Lo desarrolla el usuario gutianheng y se publica en Hugging Face como un conjunto de checkpoints por etapas (stage-wise) bajo licencia MIT.

El modelo no es un modelo de lenguaje: se trata de una red neuronal en PyTorch que opera sobre senales de RF en formato I/Q bruto y combina una columna vertebral Open-RFNet-Native con ramas jerarquicas de semantica gruesa y fina, un modulo JEPA con profesor EMA y una proyeccion de compatibilidad gaussiana con geometria ARPL. El repositorio ocupa 3,4 GB e incluye cuatro archivos `.pt` correspondientes a las etapas 1A, 1B, 2-3 y 4 del pipeline de entrenamiento.

Su relevancia radica en el problema de la deteccion de drones mediante espectro radioelectrico: en entornos reales aparecen modelos de UAV no presentes en el conjunto de entrenamiento, por lo que un clasificador cerrado falla sistematicamente. HiPR-RF aborda ese escenario con reconocimiento open-set y un protocolo de reproduccion documentado (semilla 0, manifiesto SHA-256 y dataset DroneRFa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal PyTorch con backbone Open-RFNet-Native, ramas jerarquicas coarse/fine, modulo JEPA con EMA Teacher, proyeccion de compatibilidad gaussiana y geometria ARPL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de clasificacion de senal RF, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.pt`) con `state_dict`, metadatos de etapa y SHA-256 de origen |
| Tamano del repositorio | 3,4 GB |
| Entrada | senales RF I/Q brutas |
| Dataset de entrenamiento | DroneRFa (bajo los terminos del proveedor del dataset) |
| Semilla | 0 |
| Manifiesto SHA-256 | `2aa63309193fc639db11a5343ddc1e3adcb201418d7ef8eecae1ee6929175bb6` |
| Libreria | pytorch |

## Arquitectura y entrenamiento

HiPR-RF se estructura en cuatro etapas de entrenamiento, cada una con su checkpoint:

- **Stage 1A (`stage1a_openrfnet_native.pt`)**: backbone Open-RFNet-Native, la columna vertebral que extrae representaciones de las senales RF.
- **Stage 1B (`stage1b_hierarchical.pt`)**: ramas semanticas jerarquicas coarse/fine montadas sobre el backbone Native congelado.
- **Stage 2-3 (`stage2_3_jepa.pt`)**: aprendizaje auto-supervisado tipo JEPA sobre I/Q bruto con un profesor EMA (Exponential Moving Average), que aporta la componente predictiva del nombre del modelo.
- **Stage 4 (`stage4_gaussian_arpl.pt`)**: proyeccion de compatibilidad gaussiana y geometria ARPL (Adaptive Radius and Prototype Learning), orientadas al reconocimiento open-set.

El pipeline combina por tanto representacion supervisada jerarquica, aprendizaje predictivo auto-supervisado y una cabeza de decision calibrada para rechazar clases desconocidas. No se dispone de informacion sobre el numero de tokens, epocas, composicion exacta del dataset ni tecnicas de ajuste adicionales (RLHF/DPO no aplican a este tipo de modelo).

## Capacidades

- Clasificacion de emisiones RF de UAV en regimen open-set: identifica clases conocidas y detecta clases no vistas.
- Extraccion de representaciones de senales I/Q brutas mediante el backbone Open-RFNet-Native.
- Clasificacion jerarquica con ramas semanticas gruesa y fina (categorias padre/hijo).
- Aprendizaje auto-supervisado con JEPA y profesor EMA para representaciones predictivas.
- Puntuacion de compatibilidad gaussiana y geometria ARPL para decision de rechazo de clases abiertas.
- Capacidades de generacion de texto, razonamiento linguistico, codigo, matematicas, vision, audio, tool calling y agentes: no disponibles (no es un modelo de lenguaje).

## Casos de uso

- **Deteccion de drones en espectro radioelectrico**: el modelo procesa capturas I/Q y clasifica la emision como UAV conocido o desconocido, lo que permite alertar sobre modelos de dron no presentes en el conjunto de entrenamiento.
- **Vigilancia de espacios protegidos o infraestructuras criticas**: integrado en un pipeline de captura SDR, HiPR-RF puede etiquetar emisiones en tiempo casi real y activar protocolos de respuesta ante drones no autorizados.
- **Gestion de trafico aereo no tripulado (UTM)**: la rama jerarquica coarse/fine permite clasificar primero la familia de emision y despues el modelo concreto, util para registro y monitorizacion de flotas.
- **Analisis forense de espectro**: a partir de grabaciones I/Q almacenadas, el modelo ayuda a identificar modelos de UAV implicados en incidentes y a separar senales de clases no vistas.
- **Investigacion en reconocimiento open-set de RF**: los checkpoints por etapa y el manifiesto SHA-256 permiten reproducir exactamente el protocolo experimental y comparar variantes de backbone, JEPA o ARPL.
- **Evaluacion de robustez de sistemas anti-dron**: el modelo sirve como referencia para medir la tasa de rechazo de clases desconocidas y la confusion entre modelos de UAV.
- **Despliegue en estaciones SDR**: al ser PyTorch puro y con checkpoints separados, se puede cargar solo la etapa necesaria (por ejemplo, Stage 4 para inferencia final) en una estacion de captura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, AUC open-set, F1 ni comparaciones numericas; remite al repositorio del proyecto y a la pagina del proyecto para el protocolo de reproduccion.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El repositorio ocupa 3,4 GB, pero incluye cuatro checkpoints y metadatos; el tamano de un unico checkpoint de inferencia no se especifica.
- **GPU recomendadas**: no disponible. Al tratarse de una red PyTorch sobre senales I/Q, es previsible que pueda ejecutarse en GPU consumer, pero no hay datos confirmados.
- **Compatibilidad con GPU consumer**: no disponible.
- **Opciones de despliegue**: carga directa con `torch.load(..., map_location="cpu", weights_only=False)` y paso de `checkpoint["state_dict"]` al modulo correspondiente del proyecto. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia conceptual del ambito, existirian aproximaciones de clasificacion de RF con redes convolucionales o transformers de espectrograma y metodos open-set genericos (ARPL, OpenMax), pero no hay datos numericos de HiPR-RF ni de alternativas concretas para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HiPR-RF | no disponible | no aplica (clasificacion RF) | no disponible | MIT | Hugging Face + GitHub |
| Alternativas open-set RF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Dependencia del dataset**: el entrenamiento se realizo sobre DroneRFa bajo los terminos de su proveedor; el rendimiento fuera de esa distribucion (otras bandas, modulaciones o entornos) no esta documentado.
- **Riesgo de falsos positivos y falsos negativos**: en reconocimiento open-set, la calibracion de la frontera entre clases conocidas y desconocidas es critica; no se publican tasas de error.
- **Sesgos conocidos**: no disponibles.
- **Alucinacion**: no aplica en el sentido linguistico, pero si existe riesgo de clasificaciones erroneas con alta confianza en senales degradadas o interferidas.
- **Idiomas y contexto**: no aplica; el modelo no procesa texto.
- **Licencia**: MIT, permisiva para uso comercial, pero el dataset DroneRFa tiene sus propios terminos que deben respetarse.
- **Reproducibilidad**: la model card fija semilla 0 y un manifiesto SHA-256, pero no se documentan versiones de dependencias ni entorno de ejecucion.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- **Carga de checkpoints**: la model card indica `weights_only=False`, lo que implica ejecutar codigo arbitrario potencialmente incluido en el checkpoint; debe cargarse solo desde fuentes de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/gutianheng/HiPR-RF
- Repositorio del proyecto: https://github.com/gutianheng/HiPR-RF
- Pagina del proyecto: https://peaceful-yeot-0a3d2f.netlify.app/
- Dataset DroneRFa: no se proporciona URL directa en la informacion disponible.
