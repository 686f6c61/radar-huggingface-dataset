# jssaluja/sravaani-sggs-ncer-train-253717-epochs-25-test-2246-heads-base-first-aug-v5-sravaani15

## Resumen

SraVaani-1.5 (checkpoint afinado por el usuario jssaluja a partir de ARTPARK-IISc/SraVaani-1.5) es un modelo de reconocimiento automático del habla (ASR) en formato NeMo, orientado a la transcripción de voz. Se distribuye como un repositorio de 8,7 GB con pesos en formato NeMo y está pensado para ser ejecutado con la librería NVIDIA NeMo.

El modelo deriva de ARTPARK-IISc/SraVaani-1.5 y ha sido reentrenado (fine-tuning) durante 25 épocas sobre un conjunto de datos denominado en el propio identificador como «sggs-ncer-train-253717», con evaluación sobre «test-2246» y cabezas («heads») ajustadas. El sufijo «aug-v5» sugiere el uso de aumentado de datos en la quinta versión del pipeline de entrenamiento.

Es relevante porque los modelos ASR de la familia SraVaani están orientados a lenguas índicas (el tag «pan» aparece en los metadatos, y el nombre SraVaani-1.5 se asocia a variedades del hindi), lo que los convierte en alternativas open source a los sistemas ASR comerciales para idiomas con menor cobertura. El acceso está restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo NeMo de tipo ASR, derivado de ARTPARK-IISc/SraVaani-1.5) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el tag «pan» aparece en los metadatos; el modelo base se asocia a lengua hindi) |
| Licencia | No disponible |
| Formato de pesos | NeMo (NVIDIA NeMo); tamano del repositorio 8,7 GB |
| Tarea | Reconocimiento automatico del habla (automatic-speech-recognition) |
| Libreria | NeMo |
| Modelo base | ARTPARK-IISc/SraVaani-1.5 |
| Acceso | Restringido (gated), requiere aceptar condiciones |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base ni del checkpoint afinado. El identificador del repositorio y los metadatos indican que se ha realizado un fine-tuning de 25 épocas sobre un conjunto de entrenamiento identificado como «sggs-ncer-train-253717», con un conjunto de prueba de «test-2246» y ajuste de cabezas («heads»). El sufijo «aug-v5» apunta a un pipeline de aumentado de datos en su quinta versión. No se documenta el numero de tokens de audio, la composicion del dataset, ni si hubo tecnicas como RLHF o DPO (no aplicables directamente en ASR, pero no se aporta informacion al respecto).

## Capacidades

- Transcripcion de voz a texto en tareas de ASR.
- Ejecutable dentro del ecosistema NVIDIA NeMo (formato NeMo, compatible con `nemo.collections.asr`).
- Ajuste especializado mediante fine-tuning sobre el corpus «sggs-ncer» con augmentacion de datos y gestion de cabezas de salida.
- Soporte de evaluation sobre un conjunto de prueba propio («test-2246»).
- No se dispone de informacion sobre deteccion de idioma, diarizacion, marcas de tiempo, puntuacion o tool calling.

## Casos de uso

- Transcripcion de grabaciones de aula o seminarios: el modelo, afinado sobre un corpus específico (sggs-ncer), es adecuado para transcribir audio de una misma fuente o dominio tras reentrenamiento con NeMo.
- Servicio de subtitulado en idiomas índicos: la familia SraVaani se orienta a variedades del hindi; el checkpoint puede integrarse en pipelines de subtitulado automático con reconocimiento de voz.
- Procesado de audio en entornos NVIDIA: el formato NeMo facilita la integracion con Triton Inference Server y la exportacion a TensorRT para despliegues de bajo coste computacional.
- Evaluacion comparativa frente al modelo base: al haberse ajustado sobre un corpus concreto, permite medir la mejora frente a ARTPARK-IISc/SraVaani-1.5 en el mismo conjunto de prueba («test-2246»).
- Investigacion de aumentado de datos en ASR: el sufijo «aug-v5» indica un historial de versiones de augmentacion; el checkpoint sirve como referencia reproducible para comparar politicas de aumentado.
- Prototipado en notebooks: puede cargarse con `nemo` y `pytorch` para pruebas de transcripcion en un entorno de desarrollo o de investigación.
- Base para fine-tuning adicional: al estar gated, requiere aceptar condiciones, pero sirve como punto de partida para dominios específicos que necesiten transcripcion en contextos ruidosos o con acento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card aparece con la lista `results` vacia, por lo que no hay métricas declaradas por el autor.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio (8,7 GB) da una cota superior del peso en disco en precision nativa, pero no se especifica la arquitectura ni el numero de parametros.
- GPU recomendadas: no disponibles. Al tratarse de un modelo NeMo, se recomiendan GPU NVIDIA compatibles con CUDA; para construccion de E/S y decoding de audio, una RTX 4090 o A100/H100 será suficiente en la mayoria de configuraciones.
- Consumer GPU: no se proporcionan datos sobre si cabe en una GPU de consumo; el tamano de pesos (8,7 GB) sugiere que es viable en una GPU con al menos 12-16 GB de VRAM en precision de inferencia, pero no hay estimaciones oficiales.
- Despliegue: NeMo, Triton Inference Server, TensorRT; no se documentan despliegues con vLLM, llama.cpp u Ollama (no aplicables en un pipeline ASR NeMo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SraVaani-1.5 (base) | ASR | No disponible | No disponible | No disponible | Gated |
| SraVaani-1.5 (checkpoint jssaluja) | ASR afinado | No disponible | No disponible | No disponible | Gated |
| Whisper (OpenAI) | ASR multilingue | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | No disponible |

No se dispone de información suficiente para una comparativa rigurosa con modelos de la misma categoría (same ASR task and same language family). Cualquier comparación numérica no estaría respaldada por la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica si permite uso comercial; debe consultarse en la model card oficial o en el repositorio del modelo base.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo.
- Sesgo de dominio: al haberse afinado sobre un corpus específico («sggs-ncer-train-253717»), su rendimiento puede degradarse fuera de ese dominio (otro ruido, otros acentos u otros canales).
- Riesgo de alucinacion en transcripcion: los modelos ASR pueden producir texto cuando no hay habla o inventar palabras en segmentos de ruido; no se documenta un mecanismo de mitigacion.
- No se documentan las condiciones de entrenamiento ni evaluaciones de robustez (ruido, reverberacion, acentos).
- El repositorio tiene 8,7 GB; el almacenamiento y la descarga en entornos con cuotas reducidas deben tenerse en cuenta.
- La informacion sobre idiomas soportados no está disponible más allá de indicios indirectos en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jssaluja/sravaani-sggs-ncer-train-253717-epochs-25-test-2246-heads-base-first-aug-v5-sravaani15
- Modelo base: https://huggingface.co/ARTPARK-IISc/SraVaani-1.5
- Libreria NeMo: https://github.com/NVIDIA/NeMo
