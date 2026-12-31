# braindecode/hear-pretrained

## Resumen

HEAR (Heterogeneous Electrode Adaptive Representation) es un modelo fundacional preentrenado para senales EEG, desarrollado por Chen, Qin, You y colaboradores y publicado en arXiv (2510.12515) en 2025. Aborda el problema de la heterogeneidad de electrodos en EEG: distintos montajes, canales y configuraciones de registro dificultan el entrenamiento de modelos transferibles entre estudios y dispositivos. HEAR propone una representacion adaptativa que permite operar sobre configuraciones variables de electrodos.

Este repositorio de Hugging Face es un espejo del checkpoint base original (MIT) para su uso con `braindecode.models.HEAR` y la libreria `neuraltrain`. El checkpoint ocupa 42,12 MB, lo que sitúa al modelo en el orden de decenas de millones de parametros, aunque el numero exacto no esta disponible en la informacion proporcionada. Es relevante para la comunidad de neurotecnologia porque facilita el acceso al modelo dentro del ecosistema Braindecode sin depender del repositorio upstream.

La ficha se basa exclusivamente en la model card y en los metadatos del repositorio; no se dispone de datos de benchmarks, contexto, idiomas ni cuantizaciones publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion por bloques (claves `blocks.N.attn`, segun los tensores del checkpoint); arquitectura exacta no disponible |
| Parametros totales | no disponible (checkpoint de 42,12 MB) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada configurable por `n_times` y `sfreq`, por ejemplo 1000 muestras a 250 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senales EEG, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`); archivo `base_checkpoint.pth` |

## Arquitectura y entrenamiento

El checkpoint contiene claves del tipo `blocks.0.attn.q_bias`, `blocks.0.attn.v_bias` hasta el bloque `blocks.4`, lo que indica una pila de al menos cinco bloques transformer con atencion y sesgos separados para query y value. El convertidor de `neuraltrain` empareja 130 de 148 claves del modelo (139 claves del checkpoint); las claves ausentes corresponden a sesgos de atencion no preentrenados y a la cabeza de tarea, lo que confirma que se trata de un backbone preentrenado sin cabeza especifica de clasificacion.

El nombre del modelo (Heterogeneous Electrode Adaptive Representation) hace referencia a su objetivo de manejar configuraciones heterogeneas de electrodos. No se dispone de informacion sobre el numero de tokens o registros de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se detallan innovaciones tecnicas adicionales en la informacion disponible.

## Capacidades

- Extraccion de representaciones a partir de senales EEG multicanal.
- Soporte para configuraciones variables de canales y de frecuencia de muestreo (`n_chans`, `n_times`, `sfreq` en la API de Braindecode).
- Uso como backbone preentrenado para tareas posteriores de clasificacion EEG, anadiendo una cabeza de tarea (`n_outputs`).
- Adaptacion a montajes heterogeneos de electrodos, segun la denominacion y el paper del modelo.
- No es un modelo de generacion de texto ni soporta tool calling, agentes o capacidades multilingues.
- Capacidades especiales adicionales (modo de razonamiento, vision, audio) no disponibles.

## Casos de uso

- Clasificacion de tareas cognitivas o motoras en BCI: cargar el backbone con `load_pretrained_with_converter` y entrenar una cabeza para imagenes motoras o potenciales evocados, aprovechando el preentrenamiento para reducir datos etiquetados.
- Deteccion de anomalias epilepticas: ajustar el modelo sobre registros con y sin crisis para construir un clasificador binario, con la ventaja de operar sobre configuraciones de canales distintas entre pacientes.
- Transferencia entre estudios y dispositivos: usar la representacion adaptativa a electrodos para reutilizar el backbone en montajes diferentes al del preentrenamiento.
- Segmentacion de sueno a partir de EEG: entrenar una cabeza sobre epocas de registro para clasificar fases de sueno, con entrada configurable en `n_times` y `sfreq`.
- Investigacion en modelos fundacionales EEG: comparar representaciones congeladas frente a fine-tuning en tareas de benchmark de Braindecode.
- Preprocesado y extraccion de caracteristicas en pipelines de neurotecnologia: usar el modelo como extractor fijo dentro de un pipeline de analisis para reducir coste de entrenamiento.
- Docencia y prototipado: ejemplo reproducible de carga de un checkpoint EEG preentrenado en Braindecode/neuraltrain con la API mostrada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en detalle. Con un checkpoint de 42,12 MB en precision de entrenamiento (FP32, 4 bytes por parametro) el modelo rondaria decenas de millones de parametros; la inferencia de un backbone de este tamano cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponibles. Por tamano, cabria en cualquier GPU NVIDIA consumer reciente (por ejemplo RTX 3060, RTX 4090) y en GPU de datacenter (A100, H100) sin restricciones.
- Cabe en GPU consumer: si, segun el tamano del checkpoint; no hay confirmacion oficial.
- Opciones de despliegue: PyTorch mediante Braindecode (`braindecode.models.HEAR`) y `neuraltrain`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo EEG.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEAR (este checkpoint) | no disponible (42,12 MB) | configurable por `n_times` y `sfreq` | no disponible | MIT | Hugging Face + GitHub upstream |
| Alternativas de modelos fundacionales EEG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un backbone preentrenado sin cabeza de tarea: requiere fine-tuning o una cabeza especifica para cada aplicacion.
- La model card indica que faltan 18 claves del modelo (sesgos `q_bias` y `v_bias` de atencion y otros), por lo que la carga no es completa y los tensores ausentes quedan sin inicializar desde el checkpoint.
- No hay informacion sobre sesgos, dominios de entrenamiento ni poblaciones representadas.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de generalizacion deficiente fuera de la distribucion de los datos de preentrenamiento.
- No se especifican limitaciones de contexto, segmento temporal ni idioma; el comportamiento fuera de la configuracion de ejemplo (22 canales, 1000 muestras, 250 Hz) no esta documentado.
- Licencia MIT: permite uso comercial, pero no se ofrecen garantias ni soporte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; se trata de un espejo reciente y poco validado por la comunidad.
- No se han publicado benchmarks que respalden el rendimiento del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/braindecode/hear-pretrained
- Paper: https://arxiv.org/abs/2510.12515
- Repositorio upstream: https://github.com/OrangeP0P/hear
- Checkpoint upstream: https://github.com/OrangeP0P/hear/raw/main/weights/base/checkpoint.pth
- PR de Braindecode: https://github.com/braindecode/braindecode/pull/2159
