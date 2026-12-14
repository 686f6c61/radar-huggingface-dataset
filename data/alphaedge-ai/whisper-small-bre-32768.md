# alphaedge-ai/whisper-small-bre-32768

## Resumen

`whisper-small-bre-32768` es una version recortada (*trimmed*) de `openai/whisper-small` especializada en transcripcion automatica del habla (ASR) en breton. Lo publica la organizacion `alphaedge-ai` y aplica la tecnica de *trimming* de vocabulario documentada por Hugging Face: se reduce el vocabulario del tokenizador de 51.865 a 32.768 tokens eliminando aquellos poco frecuentes en el idioma objetivo, lo que se traduce en un 36,82 % menos de tokens en el vocabulario y un 6,07 % menos de parametros totales (227.068.416 frente a 241.734.912 del original).

El modelo conserva la arquitectura encoder-decoder de Whisper (transformer con encoder de audio y decoder de texto) y el mismo pipeline `automatic-speech-recognition` de `transformers`. Su interes practico es doble: por un lado reduce la huella de memoria del modelo, y por otro ofrece una alternativa ligera para ASR en una lengua de bajos recursos como el breton, donde los modelos multilingues genericos suelen tener un rendimiento desigual. La licencia Apache 2.0 y el formato safetensors facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Breton (`br`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-small`, un transformer encoder-decoder disenado para reconocimiento de voz y traduccion del habla, descrito en el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022). El encoder procesa espectrogramas de audio de 30 segundos y el decoder genera tokens de texto de forma autoregresiva.

Sobre esa base, `alphaedge-ai/whisper-small-bre-32768` aplica la tecnica de *trimming*: se analiza la frecuencia de uso de tokens en un corpus del idioma objetivo (54.409 textos extraidos del dataset `lbourdois/fineweb-2-trimming`) y se recorta el vocabulario a los 32.768 tokens mas relevantes para el breton. Los embeddings y la capa de salida del decoder se reducen en consecuencia, de ahi la bajada de parametros. No se especifica en la informacion disponible si hubo un reentrenamiento posterior, ni datos sobre RLHF/DPO u otras innovaciones tecnicas adicionales.

## Capacidades

- Transcripcion automatica del habla (ASR) en breton.
- Generacion de texto a partir de audio mediante el decoder autoregresivo de Whisper.
- Soporte del pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints de inferencia (`endpoints_compatible` en los tags).
- Capacidad de traduccion del habla: no confirmada para este modelo recortado (Whisper original la soporta, pero el recorte de vocabulario reduce el conjunto de tokens disponibles).
- Tool calling / function calling: no disponible (no es una capacidad de un modelo ASR).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al breton; el propio autor advierte que puede no funcionar bien en otros idiomas.

## Casos de uso

- Transcripcion de audio en breton para medios de comunicacion locales: el modelo convierte grabaciones de radio, television o podcasts en texto, con un modelo de 227 M de parametros que cabe en memoria reducida.
- Subtitulado automatico de contenido audiovisual en breton: se integraria en un pipeline que segmenta el audio en ventanas de 30 s (limite de Whisper) y concatena las transcripciones.
- Digitalizacion de archivos orales historicos en breton: util para bibliotecas y archivos que quieren transcribir entrevistas o grabaciones etnograficas en una lengua minoritaria.
- Asistentes de voz para aplicaciones en breton: el modelo sirve como componente ASR en un sistema de comandos de voz o dictado, con la ventaja de un footprint menor que el Whisper-small original.
- Investigacion linguistica: generacion de corpus transcritos en breton para estudios de fonetica, lexico o analisis de discurso.
- Sistemas de accesibilidad: transcripcion en tiempo real o diferida de reuniones y clases impartidas en breton.
- Integracion en pipelines de `transformers`: al usar el mismo pipeline que Whisper, se puede sustituir el modelo base por este en aplicaciones existentes con cambios minimos de configuracion (indicando `language="breton"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 227 M de parametros en fp32 el modelo ocupa aproximadamente 0,9 GB de pesos; en fp16 alrededor de 0,45 GB, mas el overhead de activaciones y el buffer de audio.
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPUs consumer (RTX 3060, RTX 4090) y tambien con CPU.
- Cabe en GPU consumer: si, por tamano (227 M de parametros).
- Opciones de despliegue: `transformers` con el pipeline `automatic-speech-recognition` (documentado en la model card); el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idioma | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-bre-32768` | 227.068.416 | 32.768 tokens | Breton | Apache 2.0 | no disponible |
| `openai/whisper-small` | 241.734.912 | 51.865 tokens | Multilingue | Apache 2.0 | no disponible |
| `openai/whisper-base` | no disponible | no disponible | Multilingue | Apache 2.0 | no disponible |

Comparado con el `whisper-small` original, el modelo recortado reduce parametros un 6,07 % y vocabulario un 36,82 %, a cambio de perder cobertura multilingue; el autor indica que el rendimiento deberia ser similar en breton. Frente a `whisper-base`, no hay datos de rendimiento comparativo en la informacion disponible.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en breton, por lo que el modelo puede degradarse en otros idiomas; el autor lo advierte explicitamente.
- Riesgo de alucinacion: no evaluado en la informacion disponible; los modelos Whisper son conocidos por generar texto plausible en segmentos de silencio o ruido, pero no hay datos especificos para esta variante.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto: Whisper procesa ventanas de audio de 30 segundos; audios mas largos requieren segmentacion externa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft.
- Caveat de produccion: la model card no documenta evaluacion WER en breton ni comparacion cuantitativa con el modelo original; conviene validar el rendimiento en el dominio concreto antes de desplegar.
- El modelo se publica bajo el tag `trimmed` y con relacion `quantized` respecto a `openai/whisper-small`; no se especifica el esquema de cuantizacion ni el impacto en precision.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-bre-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
