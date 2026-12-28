# ArthurYeghinyan/whisper-small-armenian

## Resumen

Whisper Small Armenian es un ajuste fino del modelo de reconocimiento automático del habla `openai/whisper-small` sobre datos en armenio, publicado por ArthurYeghinyan. El modelo está diseñado para transcribir audio en armenio y requiere que se le indique explícitamente el idioma y la tarea mediante los parámetros de generación (`language="armenian"`, `task="transcribe"`).

El modelo base, `openai/whisper-small`, tiene 241.734.912 parámetros y combina un codificador de audio y un decodificador de texto de arquitectura Transformer. El ajuste fino se ha realizado sobre un corpus del propio autor que incluye aproximadamente 695 horas de voz transcrita en armenio, además de 7.500 horas de audio no etiquetado utilizadas en la preparación del corpus.

El autor lo etiqueta explícitamente como modelo experimental con un WER aproximado del 40 % y recomienda usar su variante `whisper-medium-armenian` para mayor precisión. Es relevante porque el armenio es un idioma con poca cobertura en herramientas ASR comerciales, y este modelo ofrece una opción abierta bajo Apache-2.0 con pesos en safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | armenio (hy) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper: un codificador de espectrograma mel y un decodificador autorregresivo de texto, ambos basados en Transformer. El checkpoint base es `openai/whisper-small` (241.734.912 parámetros), que se ha rehecho como ajuste fino para el idioma armenio.

No se especifican en la model card los detalles del entrenamiento: ni el número de pasos, ni la tasa de aprendizaje, ni si se aplicaron técnicas como RLHF, DPO o decodificación especulativa. Los datos disponibles indican que el autor dispone de un corpus propio de aproximadamente 695 horas de voz transcrita con particiones de entrenamiento, validación y prueba, y alrededor de 7.500 horas de audio no etiquetado segmentado con VAD a 16 kHz. También hay subconjuntos específicos de noticias, televisión y comedia. El tamaño total del repositorio es de 2,9 GB.

## Capacidades

- Transcripción de voz a texto en armenio en formato de audio estándar (16 kHz).
- Detección y uso del idioma cuando se pasa explícitamente `language="armenian"`.
- Integración directa con el `pipeline` de `transformers` para tareas de `automatic-speech-recognition`.
- Compatibilidad con `endpoints_compatible` en el Hub.
- No dispone de capacidades de traducción, visión ni de tool calling.

## Casos de uso

- Transcripción de reuniones y llamadas en armenio: permite convertir grabaciones de equipos con hablantes armenios en texto editable, aunque el WER del 40 % exige revisión por un humano antes de usar la transcripción como documento definitivo.
- Generación de subtítulos y archivos de transcripción para vídeo y televisión: el corpus de entrenamiento incluye subconjuntos de noticias y TV, por lo que el modelo es adecuado para transcodificar material informativo en armenio, revisando manualmente los errores.
- Archivado digital de contenido audiovisual en instituciones o medios en armenio: el modelo puede servir como primer paso para indexar grabaciones históricas (por ejemplo, archivos judiciales o legislativos) antes de pasar a un buscador de texto.
- Investigación lingüística en armenio: sirve para extraer corpus escritos honestos a partir de grabaciones, teniendo en cuenta la aviso del autor sobre la precisión limitada.
- Prototipado de asistentes y aplicaciones de voz: permite validar pipelines ASR en armenio sin depender de APIs propietarias, integrándolo en backend Python con `transformers` o en un endpoint compatibles.
- Generación automática de notas de prensa y resúmenes: combinado con un modelo de texto en armenio, puede transformar entrevistas y ruedas de prensa en borradores de artículos.
- Base para destilación o ajuste fino adicional: el tamaño de 241 millones de parámetros hace viable continuar el ajuste fino con datos propios en una única GPU.

## Benchmarks y rendimiento

| Metrica | Resultado | Notas |
|---|---|---|
| WER | ~40 % | Dato proporcionado por el autor en la model card; se indica "aproximadamente" y no se especifica el conjunto de prueba |

No se han publicado resultados de benchmarks completos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que esta categoría de modelo (ASR) no aplica esas métricas. Tampoco se incluyen comparativas cuantitativas frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 alrededor de 0,97 GB de pesos (241.734.912 parámetros × 4 bytes), más el pico de memoria del encoder de audio y de la caché del decodificador. En fp16 o cuantización de 8 bits, entre 0,5 y 0,7 GB de pesos, con overhead adicional bajo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente, incluyendo RTX 3060, RTX 4090, A100 o H100 para lotes grandes. En CPU también funciona, más lento.
- Cabe en GPU de consumo (RTX 3060, RTX 4060, RTX 4090, Apple Silicon con MPS) sin necesidad de cuantización.
- Opciones de despliegue: `transformers` (pipeline oficial), `vLLM` no aplica en la práctica actual, `llama.cpp` no es un formato nativo para Whisper salvo `whisper.cpp` (no se publican GGUF), Hugging Face Inference Endpoints (tag `endpoints_compatible`) y `torch` en local.
- Latencia y throughput: no disponibles; no se han publicado datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| ArthurYeghinyan/whisper-small-armenian | 241.734.912 | no disponible | apache-2.0 | Hugging Face | WER ~40 % según el autor, experimental |
| ArthurYeghinyan/whisper-medium-armenian | no disponible | no disponible | no disponible (se infiere Apache-2.0 del base de OpenAI) | Hugging Face | Recomendado por el autor para mayor precisión |
| ArthurYeghinyan/fastconformer-armenian | no disponible | no disponible | no disponible | Hugging Face | Modelo de reconocimiento alternativo del mismo autor |
| ArthurYeghinyan/w2v-bert-2.0-armenian | no disponible | no disponible | no disponible | Hugging Face | Alternativa de representaciones de voz en armenio |
| openai/whisper-small (base) | 241.734.912 | no disponible | apache-2.0 (o MIT en algunas versiones del proyecto Whisper) | Hugging Face | Modelo base multilingüe; el armenio no es un idioma de alta cobertura |

Los parámetros y metricas de los modelos comparables no vienen especificados en la información proporcionada, por lo que no se puede hacer una comparación numérica rigurosa.

## Limitaciones y advertencias

- Precisión limitada: el propio autor declara un WER aproximado del 40 %, lo que implica un porcentaje alto de errores en la transcripción y exige revisión humana en producción.
- Modelo experimental: la model card lo etiqueta como modelo temprano y recomienda usar la variante `whisper-medium-armenian` para tareas de mayor exigencia.
- Sesgos desconocidos: no se describen sesgos demográficos, acentos ni variantes dialectales del armenio en los datos.
- Idiomas cubiertos: solo armenio (hy); no está pensado para traducir ni transcribir otros idiomas.
- Riesgo de alucinación: los modelos Whisper pueden generar texto inventado en silencios, música o audio de baja calidad; el ajuste fino no elimina este riesgo.
- Limitaciones de licencia: Apache-2.0 permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base `openai/whisper-small` y el acuerdo del autor para servicios comerciales, que se menciona únicamente por correo (evanroubert@gmail.com) o en la Community tab de Hugging Face.
- No se publican versiones GGUF ni cuantizaciones de menor precisión, lo que puede limitar el despliegue en entornos con restricciones de memoria.
- No se han publicado datos de latencia ni throughput para estimar rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurYeghinyan/whisper-small-armenian
- Modelo base: https://huggingface.co/openai/whisper-small
- Variante de mayor tamaño: https://huggingface.co/ArthurYeghinyan/whisper-medium-armenian
- Modelo FastConformer en armenio: https://huggingface.co/ArthurYeghinyan/fastconformer-armenian
- Modelo w2v-BERT 2.0 en armenio: https://huggingface.co/ArthurYeghinyan/w2v-bert-2.0-armenian
- Dataset de voz sin etiquetar (≈7.500 h): https://huggingface.co/datasets/ArthurYeghinyan/armenian-speech-unlabeled
- Dataset de voz transcrita (≈695 h): https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-transcribed
- Subconjunto de noticias: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-news
- Subconjunto de televisión: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-tv
- Subconjunto de comedia: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-comedy
- Corpus legal en armenio: https://huggingface.co/datasets/ArthurYeghinyan/armenian-legal-corpus
