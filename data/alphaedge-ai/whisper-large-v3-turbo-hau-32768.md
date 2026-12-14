# alphaedge-ai/whisper-large-v3-turbo-hau-32768

## Resumen

`whisper-large-v3-turbo-hau-32768` es una version podada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-large-v3-turbo`, publicada por `alphaedge-ai` y optimizada para el idioma hausa (codigo ISO 639-1 `ha`). La poda se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 51.865 a 32.768 tokens, lo que reduce el numero de parametros del modelo de 808.878.080 a 784.432.640 (un 3,02 % menos) y disminuye su huella de memoria.

El modelo conserva la arquitectura encoder-decoder transformer de Whisper (paper arXiv:2212.04356, "Robust Speech Recognition via Large-Scale Weak Supervision") y se distribuye en formato `safetensors` bajo licencia Apache 2.0. Su relevancia practica radica en que permite desplegar transcripcion de audio en hausa con un modelo mas ligero que el original, manteniendo presumiblemente un rendimiento similar para ese idioma, a costa de degradar el reconocimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario.

Se trata de un modelo derivado y cuantizado (relacion `quantized` respecto a su modelo base) pensado para despliegues en produccion con requisitos de memoria reducidos, orientado a un unico idioma y con un pipeline estandar de `automatic-speech-recognition` en la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder transformer (automatic speech recognition) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | no disponible; el modelo se distribuye en safetensors tras poda de vocabulario |
| Idiomas soportados | hausa (`ha`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,6 GB |
| Vocabulario | 32.768 tokens (frente a 51.865 del original) |
| Modelo base | openai/whisper-large-v3-turbo |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Whisper large-v3-turbo: un encoder y un decoder transformer disenados para transcripcion y traduccion de voz, con procesamiento de audio en ventanas de 30 segundos y muestreo a 16 kHz. No se ha reentrenado desde cero; la adaptacion consiste en la eliminacion de tokens del vocabulario (metodo de trimming) para quedarse con los 32.768 tokens mas relevantes para el hausa, reduciendo el tamano del modelo en un 3,02 %.

La seleccion de tokens se realizo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifican en la informacion disponible datos sobre fases de ajuste fino adicional, RLHF, DPO ni sobre el numero de horas de audio empleadas. La innovacion tecnica principal es precisamente la poda del vocabulario, que reduce el consumo de memoria y el tamano de los embeddings sin alterar el resto de la arquitectura.

## Capacidades

- Transcripcion automatica del habla en hausa (`ha`), con el pipeline `automatic-speech-recognition`.
- Procesamiento de audio a 16 kHz, con ventanas de 30 segundos propias de Whisper.
- Soporte de tareas de transcripcion mediante `generate_kwargs` con `language="hau"` y `task="transcribe"`.
- Compatibilidad con la libreria `transformers` (clases `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y `pipeline`).
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`).
- No se documentan capacidades de traduccion, tool calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Transcripcion de audio en hausa para servicios publicos**: el modelo puede convertir grabaciones de atencion ciudadana en hausa a texto, usando el pipeline estandar de `transformers` y audio remuestreado a 16 kHz, con un modelo de menor huella de memoria que el original.
- **Subtitulado de contenido audiovisual en hausa**: integrado en un pipeline que segmenta el audio en ventanas de 30 segundos, puede generar transcripciones para videos, podcasts o programas de radio en hausa.
- **Procesamiento por lotes de archivos de voz**: al ser un modelo de 784 millones de parametros y safetensors, es adecuado para trabajos batch en servidores con GPU moderada, transcribiendo archivos ya almacenados.
- **Sistemas de accesibilidad para hablantes de hausa**: permite convertir dictado de voz en texto para aplicaciones de accesibilidad, con un modelo especializado en ese idioma.
- **Analisis de llamadas o entrevistas en hausa**: puede emplearse para transcribir grabaciones de entrevistas o llamadas y alimentar pipelines de analisis de texto posteriores.
- **Prototipado y evaluacion de ASR en hausa**: al estar en `transformers` y ser compatible con endpoints, sirve para validar flujos de transcripcion en hausa antes de desplegar modelos mas grandes o ajustados.
- **Despliegue en entornos con restricciones de memoria**: la reduccion del vocabulario a 32.768 tokens y del 3,02 % en parametros lo hace adecuado para entornos donde el modelo original no cabe o tiene un coste de memoria excesivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no se proporciona una cifra concreta; con 784.432.640 parametros en safetensors (1,6 GB de repositorio), la inferencia en precision completa requiere varios GB de VRAM, y en cuantizacion de 8 o 4 bits puede reducirse a un rango de 1 a 2 GB, aunque no hay datos oficiales.
- **GPU recomendadas**: no disponible; por tamano, cabria esperar ejecucion en GPU de consumo como RTX 3090 o RTX 4090, y en GPU de datacenter como A100 o H100, pero no se confirma en la informacion.
- **Cabe en consumer GPU**: previsiblemente si en GPU de consumo con suficiente VRAM, aunque no se especifican modelos concretos.
- **Opciones de despliegue**: `transformers` (pipeline `automatic-speech-recognition`), endpoints de inferencia (etiqueta `endpoints_compatible`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-hau-32768 | 784.432.640 | 32.768 tokens | hausa (`ha`) | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 tokens | multilingue | Apache 2.0 | Hugging Face |
| whisper-large-v3 (original) | no disponible en la informacion | no disponible en la informacion | multilingue | Apache 2.0 | Hugging Face |

La diferencia principal frente al modelo base es la reduccion de vocabulario (36,82 %) y de parametros (3,02 %), a cambio de perder cobertura multilingue fuera del hausa. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta optimizado unicamente para hausa; puede rendir mal en otros idiomas porque se eliminaron tokens no frecuentes en el idioma seleccionado.
- No se han publicado benchmarks que confirmen que el rendimiento en hausa sea equivalente al del modelo original.
- Existe riesgo de alucinacion en transcripciones, comun en modelos Whisper, especialmente con audio ruidoso o de baja calidad.
- El modelo procesa audio en ventanas de 30 segundos; audios mas largos deben segmentarse.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets empleados.
- El modelo tiene pocas descargas (31) y ningun like en el momento de la consulta, lo que sugiere una validacion limitada por parte de la comunidad.
- No se documentan procesos de ajuste fino ni evaluaciones formales; su uso en produccion deberia acompanarse de pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-hau-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
