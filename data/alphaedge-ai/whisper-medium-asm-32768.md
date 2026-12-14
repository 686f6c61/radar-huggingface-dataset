# alphaedge-ai/whisper-medium-asm-32768

## Resumen

`alphaedge-ai/whisper-medium-asm-32768` es una version "trimmed" (poda de vocabulario) de `openai/whisper-medium`, especializada en transcripcion automatica del habla (ASR) en assames (codigo de idioma `as`). El modelo reduce el vocabulario original de Whisper de 51.865 a 32.768 tokens, lo que elimina un 36,82% de entradas del vocabulario y reduce el numero de parametros en un 2,56%, pasando de 763.857.920 a 744.302.592 parametros. El autor del ajuste es `alphaedge-ai`, que publica el modelo bajo licencia Apache 2.0.

La motivacion de esta poda es reducir la huella de memoria y el tamano del repositorio (1,5 GB) manteniendo un rendimiento cercano al del modelo original para el idioma objetivo. Al eliminar los tokens menos relevantes para el assames, el modelo pierde cobertura en otros idiomas, por lo que su uso queda restringido practicamente a la transcripcion de audio en assames. Es relevante para desarrolladores que necesitan desplegar ASR en entornos con recursos limitados para un idioma de bajos recursos como el assames.

El modelo se distribuye en formato `safetensors` compatible con la libreria `transformers` y con el pipeline `automatic-speech-recognition`, y esta marcado como `endpoints_compatible` y con region `eu`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 744.302.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | assames (`as`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de `openai/whisper-medium`, un transformer encoder-decoder disenado para reconocimiento automatico del habla a gran escala mediante supervision debil (paper arXiv:2212.04356). El proceso de adaptacion no es un reentrenamiento completo, sino una poda de vocabulario ("trimming"): se seleccionan los 32.768 tokens mas relevantes para el assames y se eliminan el resto del vocabulario original de 51.865 tokens, con un 36,82% de reduccion.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica en la informacion disponible si hubo fine-tuning adicional, RLHF/DPO ni datos de audio de entrenamiento propios; el modelo base es `openai/whisper-medium` con relacion `quantized`/trimmed. El resultado es un modelo de 744,3 millones de parametros (2,56% menos que el original) con un repositorio de 1,5 GB.

## Capacidades

- Transcripcion automatica del habla (ASR) en assames, con la tarea `transcribe` configurable en el pipeline.
- Generacion de texto a partir de audio de 16 kHz (frecuencia de muestreo requerida por Whisper).
- Soporte de la tarea de traduccion de Whisper mediante `generate_kwargs` (aunque la model card solo ejemplifica `transcribe`).
- Integracion con `transformers` (`AutoModelForSpeechSeq2Seq`, `AutoProcessor`, `pipeline`) y compatibilidad con Hugging Face Endpoints.
- Capacidad multilingue limitada: al haber eliminado tokens no usados en assames, el rendimiento en otros idiomas puede degradarse.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripcion de audio en assames para medios de comunicacion locales: el modelo convierte grabaciones de radio o television en texto con un pipeline de `transformers`, aprovechando que el vocabulario podado esta optimizado para ese idioma.
- Subtitulado automatico de videos en assames: se alimenta el audio a 16 kHz al pipeline y se generan transcripciones que pueden post-procesarse en formato SRT.
- Atencion al cliente por voz en assames: integrado en un sistema de call center, transcribe las llamadas para su analisis o para alimentar un buscador de conversaciones.
- Archivado y busqueda de contenido oral: transcripcion masiva de grabaciones historicas o entrevistas en assames para hacerlas indexables y consultables.
- Sistemas de accesibilidad: generacion de subtitulos en tiempo real o diferido para personas con discapacidad auditiva en entornos donde se habla assames.
- Investigacion linguistica y de bajos recursos: corpus de texto derivado de audio para estudios del assames, con un modelo de menor huella de memoria que el original.
- Despliegue en entornos con recursos limitados: al reducir el tamano del vocabulario y de parametros, es adecuado para servidores modestos o inferencia en el borde (edge) cuando solo se necesita assames.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia comportarse de forma similar al original" para el idioma objetivo, sin cifras de WER, MMLU ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 744 millones de parametros, en precision FP16 el modelo ocupa aproximadamente 1,5 GB de pesos, por lo que se estima un consumo de VRAM en torno a 2-3 GB segun el lote y el backend.
- GPU recomendadas: no disponible; por tamano, cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutarlo (por ejemplo, RTX 3060, RTX 4090, A100, H100), aunque no hay datos oficiales.
- Cabe en GPU de consumo: si, previsiblemente en GPUs consumer con 4 GB o mas de VRAM (no confirmado en la informacion).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), Hugging Face Endpoints (marcado `endpoints_compatible`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-medium-asm-32768` | 744.302.592 | no disponible | no disponible (sin benchmarks) | Apache 2.0 | Hugging Face |
| `openai/whisper-medium` | 763.857.920 | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | no disponible en la informacion | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base (`openai/whisper-medium`), del que este modelo es una version podada con un 2,56% menos de parametros y un vocabulario un 36,82% menor. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en assames; al eliminar tokens del vocabulario, el rendimiento en otros idiomas puede degradarse notablemente.
- No hay benchmarks publicados que confirmen la equivalencia de rendimiento con el modelo original; la afirmacion de la model card es cualitativa.
- Riesgo de alucinacion y errores de transcripcion propio de los modelos Whisper, especialmente con audio ruidoso o acentos no vistos.
- Requiere audio remuestreado a 16 kHz; no hacerlo puede degradar la calidad de la transcripcion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion.
- No se documentan sesgos conocidos ni datos de entrenamiento de audio especificos para assames.
- El numero de descargas (23) y likes (0) es muy bajo, por lo que no hay evidencia comunitaria de robustez en produccion.
- La fecha de creacion (2026-06-01) y actualizacion (2026-12-14) indican un modelo reciente y poco validado.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-asm-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356
- Imagen de estadisticas: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/whisper-medium-32768.png
