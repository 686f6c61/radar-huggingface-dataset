# AxonPod/voxalign-xlsr-53-chinese

## Resumen
voxalign-xlsr-53-chinese es un modelo de alineamiento forzado (forced alignment) para chino mandarín, publicado por AxonPod. No transcribe audio: recibe una grabación junto con el texto que se pronuncia en ella y devuelve las marcas temporales de inicio y fin de cada carácter. Es, por tanto, una herramienta de sincronización, no un sistema ASR.

El modelo deriva de jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn, un wav2vec2-large preentrenado con XLSR-53 y ajustado para reconocimiento de voz en chino. AxonPod lo ha convertido a pesos Burn de 16 bits sin reentrenamiento adicional, con el objetivo de ejecutarlo dentro de voxalign, un programa y biblioteca Rust de alineamiento forzado que corre en GPU (Metal, Vulkan, CUDA) o CPU sin dependencia de Python ni de servicios en la nube.

Su relevancia es práctica: elimina la necesidad de infraestructura Python/PyTorch para tareas de temporización de subtítulos, resaltado de texto sincronizado o segmentación de corpus de voz, y lo hace con una licencia Apache-2.0 heredada del modelo original. El repositorio ocupa 0,6 GB y está orientado exclusivamente al idioma chino (zh).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer convolucional + self-attention sobre representaciones acústicas), base XLSR-53 |
| Parametros totales | no disponible (wav2vec2-large, del orden de 300 M; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos de 16 bits (Burn); no se documentan otras cuantizaciones |
| Idiomas soportados | chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Burn (16 bits); no se indica safetensors ni GGUF |
| Modelo base | jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn (relacion: quantized) |
| Libreria | voxalign |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura wav2vec2-large de Facebook AI, un extractor convolucional de características acústicas seguido de un codificador transformer con atención sobre la secuencia de audio. El checkpoint original de Jonatas Grosman parte de XLSR-53 (preentrenamiento multilingüe sobre 53 idiomas) y se ajusta para reconocimiento de voz en chino. AxonPod no ha reentrenado el modelo: lo ha convertido a pesos Burn de 16 bits y lo ha configurado para la tarea de alineamiento forzado dentro de voxalign.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; estos detalles corresponden al modelo base y no se documentan en la ficha proporcionada. La innovación técnica relevante no está en el modelo en sí, sino en el runtime: voxalign implementa el alineamiento forzado en Rust con aceleración por GPU (Metal, Vulkan, CUDA) y ejecución en CPU, sin Python.

## Capacidades
- Alineamiento forzado a nivel de carácter: dado un audio y su transcripción, devuelve el tiempo de inicio y fin de cada carácter chino.
- No realiza transcripción: requiere el texto de entrada ya disponible.
- Ejecución local en GPU (Metal, Vulkan, CUDA) o CPU mediante el binario o la biblioteca Rust voxalign.
- Integración por línea de comandos: `voxalign --model AxonPod/voxalign-xlsr-53-chinese --audio speech.wav --text speech.txt`.
- Uso como biblioteca Rust dentro de pipelines propios.
- Especializado exclusivamente en chino; no cubre otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del alineamiento.

## Casos de uso
- Sincronización de subtítulos: con el guion o diálogo en texto y la pista de audio de una película, el modelo genera las marcas temporales por carácter para generar archivos SRT o ASS alineados.
- Resaltado de texto tipo karaoke: en audiolibros o canciones, permite iluminar cada carácter a medida que se pronuncia, usando las marcas de inicio y fin devueltas por voxalign.
- Segmentación de corpus de voz: cortar grabaciones largas en frases o caracteres para construir datasets de ASR con etiquetas temporales precisas.
- Verificación de pronunciación: comparar la temporización esperada con la real para detectar omisiones, repeticiones o desviaciones en lecturas grabadas.
- Doblaje y localización: ajustar la duración de cada línea de diálogo a la pista de audio original para sincronizar doblajes.
- Análisis lingüístico y fonético: extraer duraciones por carácter en estudios de ritmo, pausas o velocidad de habla en chino.
- Herramientas de accesibilidad: generar transcripciones sincronizadas para lectores de pantalla o sistemas de subtitulado en directo a partir de texto previo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio de 0,6 GB sugiere que el modelo cabe holgadamente en GPUs de consumo, pero no se confirma en la ficha.
- GPU recomendadas: no disponible; voxalign soporta Metal (Apple), Vulkan y CUDA, por lo que se puede ejecutar en GPUs Apple Silicon, AMD/NVIDIA con Vulkan y NVIDIA con CUDA.
- GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se documenta una lista concreta.
- Despliegue: binario o biblioteca Rust voxalign; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| voxalign-xlsr-53-chinese | zh | Alineamiento forzado | no disponible | no disponible | Apache-2.0 | Burn 16 bits |
| jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn | zh | ASR | wav2vec2-large | no disponible | Apache-2.0 | safetensors/PyTorch |
| voxalign-xlsr-53-english | en | Alineamiento forzado | no disponible | no disponible | Apache-2.0 | Burn 16 bits |
| voxalign-mms-300m | multilingue | Alineamiento forzado | 300 M | no disponible | CC-BY-NC-4.0 | Burn 16 bits |

## Limitaciones y advertencias
- Solo chino: no admite otros idiomas; para multilingüe existe voxalign-mms-300m, con licencia CC-BY-NC-4.0 (no comercial).
- Requiere la transcripción exacta: si el texto no coincide con el audio, el alineamiento puede degradarse o fallar.
- No transcribe: no sustituye a un sistema ASR.
- No se documentan sesgos específicos, pero al heredar el modelo base puede arrastrar los sesgos acústicos y dialectales de su dataset de entrenamiento.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí puede producir marcas temporales erróneas en audio ruidoso o con solapamientos.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de validación por la comunidad.
- No se documentan límites de longitud de audio ni de contexto.

## Enlaces
- Hugging Face: https://huggingface.co/AxonPod/voxalign-xlsr-53-chinese
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-chinese-zh-cn
- Repositorio voxalign: https://github.com/AxonPod/voxalign
- Burn: https://burn.dev
- Modelo multilingüe: https://huggingface.co/AxonPod/voxalign-mms-300m
- Modelo ingles: https://huggingface.co/AxonPod/voxalign-xlsr-53-english
- Modelo espanol: https://huggingface.co/AxonPod/voxalign-xlsr-53-spanish
