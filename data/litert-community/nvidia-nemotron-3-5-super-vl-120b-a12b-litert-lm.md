# litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM

## Resumen

NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM es una conversión de terceros del modelo multimodal NVIDIA Nemotron 3.5 Super VL 120B-A12B, realizada por la comunidad litert-community para ejecutarse con el runtime LiteRT-LM de Google AI Edge. El modelo original, desarrollado por NVIDIA, tiene 120.000 millones de parámetros totales y 12.000 millones activos (arquitectura MoE), y es capaz de procesar texto e imágenes (pipeline image-text-to-text). Esta conversión empaqueta los pesos cuantizados en formato `.litertlm` para su despliegue en GPU de Apple Silicon y en CPU de Linux.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño en hardware de consumo: según la model card, un Apple M4 Max con 128 GB de memoria genera aproximadamente 35 tokens por segundo con el archivo `int4_gpu_v0210.litertlm` (71,0 GB). Se trata de una conversión no oficial, no publicada por NVIDIA, distribuida bajo licencia openmdw-1.1. El repositorio ocupa 285,4 GB e incluye varios archivos de pesos cuantizados en int4/q4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal text+image, según el modelo base NVIDIA Nemotron 3.5 Super VL 120B-A12B |
| Parametros totales | 120.000 millones (120B) |
| Parametros activos | 12.000 millones (12B) |
| Longitud de contexto | 4.096 tokens compartidos entre prompt, pensamiento y respuesta (según la model card de la conversión); una imagen consume ~265 tokens |
| Tipos de cuantizacion | int4 (GPU, archivo `int4_gpu_v0210.litertlm`, 71,0 GB) y q4 (CPU, archivo `q4_thinking_fix.litertlm`, 71,45 GB) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.litertlm` (formato LiteRT-LM); modelo base en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con arquitectura de mezcla de expertos (MoE): 120.000 millones de parámetros totales con 12.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso equivalente. Incluye un codificador de visión que procesa las imágenes; en la conversión LiteRT-LM, el codificador de visión se ejecuta en CPU mientras el modelo de lenguaje lo hace en GPU.

Esta ficha corresponde a una conversión cuantizada a int4/q4 realizada por litert-community, no al modelo original. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, composición de datos ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de la propia arquitectura MoE y la capacidad multimodal. La conversión sí documenta una corrección en el archivo `q4_thinking_fix.litertlm` respecto a la marca de fin de pensamiento del archivo original `q4.litertlm`, que estaba mal y provocaba que la respuesta quedara dentro del bloque de pensamiento.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa texto e imágenes en la misma conversación (pipeline image-text-to-text).
- Modo de pensamiento (thinking): el modelo imprime primero su razonamiento y después la respuesta; se puede desactivar con `--thinking=false`.
- Comprensión de imágenes: lectura de texto en imágenes (según la model card, leyó correctamente las tres líneas de texto de un cartel dibujado).
- Razonamiento matemático básico: la model card reporta 12 de 12 respuestas correctas en 12 preguntas cortas con una única respuesta correcta.
- Conversación multi-turno en terminal mediante el comando sin `--prompt`.
- Capacidades de tool calling y function calling: no verificadas según la model card ("not checked").
- Capacidades de vídeo: no verificadas.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac de gama alta: ejecutar un modelo de 120B con entrada de imagen en un Apple M4 Max de 128 GB mediante un único comando con `uvx`, sin compilar nada, para consultas que combinan texto e imágenes (por ejemplo, preguntar por el contenido de una foto o un diagrama).
- Descripción y lectura de imágenes en local: el modelo puede leer texto en imágenes y responder preguntas sobre ellas; útil para digitalizar carteles, capturas o documentos fotografiados en entornos sin conexión a servicios en la nube.
- Razonamiento matemático asistido: con el modo de pensamiento activado, el modelo resuelve problemas aritméticos y escolares paso a paso; la model card reporta un 12/12 en preguntas cortas de respuesta única.
- Prototipado e investigación de modelos MoE multimodales: permite a investigadores experimentar con un MoE de 120B/12B activos en hardware de consumo (Apple Silicon) sin infraestructura de centro de datos, útil para estudiar comportamiento de razonamiento y cuantización int4.
- Evaluación de cuantización y runtimes: comparar el rendimiento de LiteRT-LM en GPU (34,82 tokens/s en M4 Max) frente a CPU (0,52-0,85 tokens/s en Linux) para decidir estrategias de despliegue.
- Procesamiento por lotes en CPU Linux: con el archivo q4 para CPU, ejecutar inferencias offline en servidores sin GPU, aceptando el bajo throughput (menos de 1 token/s) a cambio de no requerir acelerador.
- Análisis de imágenes grandes por teselado: el script de DETAILS.md divide una imagen grande en tiles (probado solo en Linux) para mitigar la pérdida de texto pequeño al reescalar las imágenes a 512x512.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta mediciones de rendimiento de la conversión:

| Medicion | Valor |
|---|---|
| Apple M4 Max (40 núcleos GPU, 128 GB), archivo int4 GPU, prompt 1.024 tokens, respuesta 256, contexto 2.048 | 34,82 tokens/s |
| Apple M4 Max, archivo q4 CPU | 21,51 tokens/s |
| Linux, 2x Intel Xeon E5-2620 v3, archivo q4, LiteRT-LM 0.19.2, prompt 796 tokens, respuesta 128 | 0,52 a 0,85 tokens/s |
| Preguntas cortas con respuesta única (12 preguntas) | 12 de 12 correctas con pensamiento activado |
| Memoria pico en Linux con imagen dividida en 11 tiles | 73,6 GB |
| Tiempo de primera ejecución (archivo en SSD externo) | 101 s; segunda ejecución: 10 s |

## Requisitos de hardware

- VRAM/memoria: aproximadamente 80 GB de memoria en el Mac (modelo de 120B cuantizado a int4, archivo de 71,0 GB); en Linux, memoria pico de 73,6 GB con imagen teselada.
- GPU recomendadas: Apple M4 Max con 40 núcleos GPU y 128 GB de memoria unificada (único hardware verificado). No se ha comprobado en GPUs NVIDIA/AMD ni en Windows, teléfonos u otros dispositivos.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta con 128 GB (M4 Max); no verificado en GPUs de consumo tipo RTX 4090 (24 GB), donde no cabría.
- Disco: 141 GB necesarios (archivo de 71,0 GB más 69,8 GB de caché generados en el primer arranque).
- Opciones de despliegue: LiteRT-LM 0.21.0 (comando `uvx --from litert-lm==0.21.0 litert-lm run ...` o `pip install litert-lm==0.21.0` con Python 3.11+), backend GPU para Mac y backend CPU para Linux. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.litertlm`.
- Latencia y throughput: 34,82 tokens/s en M4 Max (GPU, int4); 21,51 tokens/s en M4 Max (CPU, q4); 0,52-0,85 tokens/s en 2x Xeon E5-2620 v3. Primera ejecución 101 s, segunda 10 s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La única referencia directa es el modelo base del que deriva esta conversión:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16 (base) | 120B totales / 12B activos | no disponible | BF16 (safetensors presumible) | no disponible | Hugging Face (nvidia) |
| Esta conversión LiteRT-LM | 120B totales / 12B activos (cuantizado int4/q4) | 4.096 tokens | `.litertlm` | openmdw-1.1 | Hugging Face (litert-community), 4.623 descargas |

No se identifican en la información proporcionada alternativas de la misma categoría (MoE multimodal de ~120B) para comparar parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Conversión de terceros: no es una publicación oficial de NVIDIA; el soporte y la validez de los resultados dependen de litert-community.
- Contexto muy limitado: prompt, pensamiento y respuesta comparten 4.096 tokens; una imagen consume ~265 tokens. Al agotarse, la respuesta se corta a mitad sin error.
- El modo de pensamiento puede consumir casi todo el contexto: en 1 de 40 preguntas de matemáticas escolares el pensamiento no había terminado tras 3.000 tokens; se recomienda `--thinking=false` en esos casos.
- Pérdida de texto pequeño en imágenes: el archivo reescala toda imagen a 512x512 píxeles, por lo que el texto pequeño puede perderse; el teselado solo se probó en Linux.
- Archivo retirado con error conocido: `NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-q4.litertlm` (2026-12-22) tiene mal la marca de fin de pensamiento, de modo que la respuesta queda dentro del pensamiento o vacía en Python; solo está en el historial de la página.
- Sin verificar: Mac con menos memoria, Windows, teléfonos, otras GPU, tool calls, vídeo, varias imágenes en un mismo comando, el paso de descarga del comando, otras versiones de LiteRT-LM y el modelo de texto en CPU en Mac.
- Riesgo de alucinación: no se documenta en la información disponible, pero es inherente a los modelos de lenguaje; no hay evaluación de sesgos publicada.
- Licencia openmdw-1.1: es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial; la etiqueta de Hugging Face figura como "other".
- Consumo de recursos elevado: 141 GB de disco y ~80 GB de memoria; una descarga interrumpida se reinicia desde cero y los restos quedan en `~/.litert-lm/downloading/`.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Utilidad uv: https://github.com/astral-sh/uv
- Historial de la página (archivo q4 retirado): https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM/tree/03ec19a5b0febc3e8f7b9163597c6f9f08b9b875
- Detalles de ejecución (DETAILS.md): https://huggingface.co/litert-community/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-LiteRT-LM/blob/main/DETAILS.md
