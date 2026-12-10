# balllvin/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX

## Resumen

NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX es una conversion al formato MLX del modelo de reconocimiento automatico del habla (ASR) Nemotron 3.5 Transcribe de NVIDIA, realizada por el usuario balllvin. El modelo original es un sistema de transcripcion de audio a texto basado en la familia NeMo SpeechLM, con una arquitectura Mixture of Experts (MoE) de 33.697.148.727 parametros totales y aproximadamente 4.000 millones de parametros activos por token (la designacion A4B del nombre asi lo indica). La variante aqui descrita esta cuantizada en 4 bits con el esquema NVFP4 de NVIDIA y reempaquetada para ejecutarse sobre el framework MLX de Apple Silicon.

La relevancia de esta ficha radica en que permite ejecutar un modelo ASR de gran tamano en hardware Apple (chips M-series) gracias a la cuantizacion NVFP4 y al backend MLX, algo impracticable con los pesos originales en BF16. El repositorio ocupa 24,3 GB y esta sujeto a acceso restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

Conviene subrayar que se trata de una conversion de la comunidad y no de un artefacto oficial de NVIDIA: el autor es balllvin, el modelo base es nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4 y la licencia declarada es openmdw-1.1. La informacion publica disponible sobre el modelo es limitada y muchos datos tecnicos no estan confirmados en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre familia NeMo SpeechLM; transcripcion ASR |
| Parametros totales | 33.697.148.727 |
| Parametros activos | aproximadamente 4.000 millones (designacion A4B); cifra exacta no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits NVFP4 (unica variante publicada en este repo) |
| Idiomas soportados | ingles (tag `en`); resto no disponible |
| Licencia | openmdw-1.1 (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors en formato MLX |
| Tamano del repositorio | 24,3 GB |
| Libreria de inferencia | MLX |
| Tarea (pipeline) | automatic-speech-recognition |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4 |
| Acceso | gated (requiere aceptar condiciones) |
| Descargas / likes | 16 / 0 |
| Fecha de creacion / actualizacion | 2026-11-15 / 2026-11-27 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture of Experts con 33.697.148.727 parametros totales y alrededor de 4.000 millones activos por token, integrada en la familia NeMo SpeechLM de NVIDIA orientada a reconocimiento automatico del habla. La designacion "Transcribe" y el pipeline automatic-speech-recognition confirman que la entrada es audio y la salida es texto transcrito. La variante NVFP4 aplica cuantizacion de 4 bits con el formato de punto flotante de NVIDIA, y esta conversion concreta reempaqueta esos pesos al formato MLX para su ejecucion en Apple Silicon.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de audio, el uso de RLHF/DPO ni innovaciones especificas de decodificacion. Tampoco se confirma si el modelo incorpora modulos de vision o audio adicionales mas alla del encoder acustico implicito en un sistema ASR. Cualquier afirmacion sobre estos puntos seria especulativa y se marca como no disponible.

## Capacidades

- Transcripcion de audio a texto (ASR) en ingles, segun el tag de idioma `en`.
- Procesamiento de audio de entrada mediante pipeline automatic-speech-recognition.
- Arquitectura MoE que activa aproximadamente 4.000 millones de parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano total.
- Ejecucion en Apple Silicon mediante el backend MLX.
- Capacidades de tool calling, agentes, vision, audio adicional o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues mas alla del ingles: no disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo convierte grabaciones de audio en texto para generar resumenes y actas; su naturaleza ASR y su tamano MoE permiten procesar audio de forma local en equipos Apple sin depender de servicios en la nube.
- Subtitulado de video: integrado en un pipeline de postproduccion, transcribe pistas de audio en ingles para generar subtitulos, aprovechando el formato MLX para ejecucion en estaciones de trabajo Mac.
- Dictado y accesibilidad: aplicaciones de escritorio en macOS pueden usar el modelo para convertir voz en texto en tiempo real o por lotes, ofreciendo una alternativa local y privada a APIs externas.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones para extraer metricas y temas, con la ventaja de que los datos de audio no salen del entorno local.
- Investigacion en ASR: sirve como referencia para experimentar con cuantizacion NVFP4 y MLX, comparando calidad de transcripcion frente a pesos en BF16.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de bibliotecas de audio para indexacion y busqueda textual, ejecutable en hardware consumer Apple dado el tamano de 24,3 GB del repo.
- Prototipado de asistentes de voz: combinado con un LLM, permite construir asistentes que transcriben la entrada del usuario y responden, todo en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 24,3 GB en pesos NVFP4 de 4 bits; se recomienda al menos 32 GB de memoria unificada para cargar el modelo con margen para el encoder de audio y el estado de inferencia.
- Hardware objetivo: chips Apple Silicon (M-series) con memoria unificada suficiente; el backend MLX no esta pensado para GPU NVIDIA en esta conversion.
- Cabe en consumer hardware Apple: si, en configuraciones con 32 GB o mas de memoria unificada (por ejemplo, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 32 GB o superior).
- Opciones de despliegue: MLX (libreria declarada); otras opciones como vLLM, llama.cpp, Ollama o TGI no estan confirmadas para este artefacto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balllvin/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX | 33.697.148.727 totales, ~4.000 M activos | no disponible | MLX safetensors 4-bit | openmdw-1.1 (gated) | Hugging Face, acceso restringido |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4 (base) | 33.697.148.727 totales, ~4.000 M activos | no disponible | NVFP4 | openmdw-1.1 | Hugging Face |
| Otros modelos ASR de la familia NeMo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.
- Conversion de la comunidad: no es un artefacto oficial de NVIDIA; la calidad de la cuantizacion NVFP4 y del reempaquetado MLX no esta validada por el fabricante.
- Idiomas: el unico idioma declarado es el ingles; el rendimiento en otros idiomas no esta disponible.
- Licencia openmdw-1.1: conviene revisar sus terminos antes de uso comercial, ya que las condiciones de la licencia no se detallan en la informacion proporcionada.
- Riesgo de alucinacion y errores de transcripcion: inherente a los sistemas ASR, especialmente en audio con ruido, acentos o vocabulario tecnico; no hay datos publicados sobre tasas de error.
- Contexto: la longitud de contexto no esta disponible, lo que impide estimar la duracion maxima de audio procesable por llamada.
- Hardware: esta conversion esta orientada a Apple Silicon con MLX; no es directamente utilizable en GPU NVIDIA sin reconvertir los pesos.
- Madurez: apenas 16 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Framework MLX: https://github.com/ml-explore/mlx
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
