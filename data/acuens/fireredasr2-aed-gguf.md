# acuens/FireRedASR2-AED-GGUF

## Resumen

FireRedASR2-AED-GGUF es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) FireRedASR2-AED, desarrollado originalmente por FireRedTeam. Esta versión, publicada por el usuario acuens, empaqueta los pesos en precisión F16 junto con la cabeza CTC para la generación de marcas de tiempo a nivel de palabra, y está pensada para ejecutarse con el motor acuens/infer, una implementación en C99 puro sin dependencias externas que soporta CPU con AVX2/NEON y aceleración por Vulkan 1.1.

El modelo resuelve la transcripción de audio a texto en mandarín, inglés, cantonés y dialectos del chino (incluido el sichuanés), con soporte de detección de actividad de voz (VAD) y salida en JSON con marcas de tiempo. Su relevancia radica en que ofrece una alternativa de despliegue ligera y portable, sin necesidad de frameworks pesados como PyTorch, lo que facilita su integración en entornos con recursos limitados o en aplicaciones de borde.

El archivo principal ocupa 2248,47 MiB y se distribuye bajo licencia Apache 2.0, preservando la licencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con cabeza CTC para timestamps) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF) |
| Idiomas soportados | mandarin, ingles, cantonés, dialectos del chino (sichuanés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base FireRedASR2-AED (tipo de transformer, número de capas, dimensiones, etc.). Se sabe que el modelo incorpora una cabeza CTC (Connectionist Temporal Classification) que permite generar marcas de tiempo a nivel de palabra, una capacidad que el modelo base ofrece y que se ha preservado en esta conversión GGUF.

No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineamiento como RLHF o DPO. La conversión a GGUF se realizó sin modificar los pesos, únicamente con empaquetado y alineación de metadatos. El motor acuens/infer que ejecuta el modelo está escrito en C99 puro (menos de 240 KB), sin dependencias de terceros, con cero asignaciones de memoria en el hot-path, y soporta ejecución en CPU (AVX2/NEON) y GPU mediante Vulkan 1.1 compute.

## Capacidades

- Reconocimiento automático del habla (ASR) en mandarín, inglés, cantonés y dialectos del chino, incluido el sichuanés.
- Generación de marcas de tiempo a nivel de palabra mediante la cabeza CTC.
- Detección de actividad de voz (VAD) integrada mediante el modelo auxiliar firered-vad-f32.gguf.
- Salida en formato JSON con transcripción y timestamps.
- Ejecución en CPU (AVX2/NEON) y aceleración por GPU con Vulkan 1.1.
- Verificado en audio callejero real con mandarín, inglés, cantonés y dialecto sichuanés.
- No se mencionan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.

## Casos de uso

- Transcripción de reuniones y conferencias: el modelo puede procesar audio largo con VAD para segmentar y generar transcripciones con marcas de tiempo por palabra, útil para actas y búsqueda dentro de grabaciones.
- Subtitulado automático de vídeo: la salida con timestamps a nivel de palabra permite alinear subtítulos con precisión en contenido en mandarín, inglés o cantonés.
- Atención al cliente en centros de llamadas: la transcripción en tiempo real o diferida de conversaciones telefónicas en chino e inglés facilita el análisis de calidad y la generación de registros.
- Aplicaciones de borde y dispositivos con recursos limitados: al ejecutarse con un motor en C99 puro sin dependencias y con soporte Vulkan, puede desplegarse en sistemas embebidos o equipos sin GPU dedicada.
- Archivado y búsqueda de audio: la combinación de transcripción y timestamps permite indexar grabaciones y localizar fragmentos concretos por palabra clave.
- Investigación lingüística en dialectos chinos: el soporte verificado de sichuanés y cantonés lo hace adecuado para estudios de variación dialectal y corpus orales.
- Integración en pipelines de procesamiento por lotes: la salida JSON y la CLI de acuens/infer facilitan la automatización de transcripciones masivas.

## Benchmarks y rendimiento

Los datos de rendimiento proporcionados por el autor son los siguientes:

| Metrica | Valor |
|---|---|
| RTFx en audio multilingüe con VAD (Vulkan) | 20,2x |
| RTFx en audio en chino de 30 s (CPU 6 núcleos AVX2) | 5,8x |
| Paridad de texto y timestamps CTC | exacta entre Scalar, CPU AVX2 y Vulkan 1.1 |
| Asignaciones de memoria en hot-path | 0 |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo F16 ocupa 2248,47 MiB, por lo que se requiere al menos ~2,3 GB de memoria (RAM o VRAM) para cargar los pesos.
- GPU recomendadas: no se especifican modelos concretos; el motor soporta Vulkan 1.1 compute, por lo que cualquier GPU compatible con Vulkan 1.1 puede acelerar la inferencia.
- CPU: funciona en CPU con AVX2 (x86) o NEON (ARM); el rendimiento medido en 6 núcleos AVX2 es de RTFx 5,8x en audio chino de 30 s.
- Cabe en GPU consumer: sí, siempre que la GPU soporte Vulkan 1.1 y disponga de al menos ~2,5 GB de VRAM.
- Opciones de despliegue: acuens/infer (CLI y motor C99), con soporte de VAD mediante firered-vad-f32.gguf. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTFx 20,2x con Vulkan en audio multilingüe con VAD; RTFx 5,8x en CPU de 6 núcleos AVX2 para audio chino de 30 s.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base FireRedTeam/FireRedASR2-AED es el único punto de referencia directo, del cual esta versión es una conversión GGUF sin modificación de pesos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FireRedASR2-AED-GGUF (este) | no disponible | no disponible | RTFx 20,2x (Vulkan), 5,8x (CPU) | apache-2.0 | GGUF |
| FireRedTeam/FireRedASR2-AED | no disponible | no disponible | no disponible | apache-2.0 | formato original |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo en la documentación proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo ASR, puede producir transcripciones incorrectas en audio ruidoso o con acentos no representados.
- Idiomas: el soporte se limita a mandarín, inglés, cantonés y dialectos del chino; no se garantiza el rendimiento en otras lenguas.
- Licencia: Apache 2.0, permite uso comercial con atribución y preservación de la licencia.
- Dependencia del motor: esta conversión GGUF está pensada específicamente para acuens/infer; no se indica compatibilidad con otros runners GGUF como llama.cpp.
- El modelo base no ha sido modificado, pero la conversión GGUF es una contribución de un tercero (acuens), no del equipo original de FireRedTeam.
- No se especifican requisitos de contexto máximo ni longitud máxima de audio procesable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/acuens/FireRedASR2-AED-GGUF
- Modelo base: https://huggingface.co/FireRedTeam/FireRedASR2-AED
- Motor de inferencia: https://github.com/acuens/infer
- Sitio web del autor: https://acuens.dev/
