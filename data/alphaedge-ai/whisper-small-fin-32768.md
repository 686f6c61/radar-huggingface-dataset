# alphaedge-ai/whisper-small-fin-32768

## Resumen

`whisper-small-fin-32768` es una variante podada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai y optimizada para reconocimiento automatico del habla en finlandes. El modelo reduce el vocabulario del tokenizador original de 51.865 a 32.768 tokens, lo que se traduce en una reduccion del 36,82% en el tamano del vocabulario y del 6,07% en el numero total de parametros (de 241.734.912 a 227.068.416). La poda se realizo mediante la tecnica de trimming descrita por Hugging Face, que elimina los tokens menos relevantes para el idioma objetivo.

El modelo conserva la arquitectura encoder-decoder original de Whisper (transformer con encoder de audio y decoder de texto) y se distribuye en formato safetensors bajo licencia Apache 2.0. Su relevancia radica en que ofrece una huella de memoria menor que el modelo base manteniendo un rendimiento esperado similar en finlandes, lo que facilita su despliegue en entornos con recursos limitados. Con 24 descargas y 0 likes en el Hub, se trata de un modelo de nicho orientado a aplicaciones de transcripcion en finlandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 227.068.416 (original: 241.734.912) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | finlandes (fi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 51.865) |
| Tamano del repositorio | 0,5 GB |
| Modelo base | openai/whisper-small |
| Relacion con el modelo base | quantized (podado por trimming) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder disenado para tareas de reconocimiento automatico del habla, con un encoder que procesa espectrogramas de audio y un decoder autorregresivo que genera tokens de texto. La innovacion de esta variante no reside en un reentrenamiento desde cero, sino en la reduccion del vocabulario mediante trimming: se analizaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas relevantes en finlandes y eliminar los que no se usan habitualmente en ese idioma.

El proceso de trimming reduce el vocabulario en un 36,82% y los parametros totales en un 6,07%, manteniendo la estructura del modelo y los pesos de las capas no afectadas. No se dispone de informacion sobre un reentrenamiento adicional, ajuste fino o tecnicas de RLHF/DPO especificas para esta variante; el autor indica que el modelo podado deberia comportarse de forma similar al original en finlandes, pero puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma objetivo.

## Capacidades

- Reconocimiento automatico del habla (ASR) en finlandes, con transcripcion de audio a texto.
- Procesamiento de audio a 16 kHz, tal como requiere la arquitectura Whisper.
- Generacion de transcripciones con el pipeline `automatic-speech-recognition` de transformers.
- Soporte de tareas de transcripcion y traduccion segun la configuracion de `generate_kwargs` (el ejemplo de la model card usa `task: transcribe`).
- Capacidad multilingue limitada: el modelo esta optimizado para finlandes y puede degradarse en otros idiomas.
- Integracion con el ecosistema Hugging Face (transformers, pipelines, endpoints compatibles).
- No se dispone de informacion sobre soporte de tool calling, agentes o modos de razonamiento, ya que se trata de un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y llamadas en finlandes: el modelo puede convertir grabaciones de audio en texto con un pipeline de transformers, y su menor huella de memoria (0,5 GB en el repositorio) facilita el despliegue en servidores modestos.
- Subtitulado automatico de contenido audiovisual en finlandes: se puede integrar en un pipeline que cargue audio a 16 kHz con librosa y genere transcripciones para generar subtitulos.
- Atencion al cliente por voz en finlandes: el modelo puede transcribir llamadas o mensajes de voz para alimentar sistemas de analisis o respuesta automatizada, aprovechando que solo procesa audio en finlandes.
- Investigacion linguistica sobre finlandes: permite transcribir corpus de audio para estudios foneticos o de analisis del discurso con un modelo mas ligero que el original.
- Sistemas de accesibilidad: transcripcion de audio a texto para personas con discapacidad auditiva en entornos finlandeses, con un consumo de memoria reducido.
- Procesamiento por lotes de archivos de audio: al ser un modelo pequeno (227M parametros), puede ejecutarse en CPU o GPU de gama media para transcribir grandes volumenes de audio en finlandes.
- Integracion en aplicaciones de notas de voz: un backend en Python con transformers puede recibir audio del usuario y devolver la transcripcion en finlandes con latencia baja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" en finlandes, sin aportar metricas cuantitativas (WER, MMLU, etc.) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 227M parametros en precision completa (fp32) se estiman aproximadamente 0,9 GB de pesos, y en fp16 alrededor de 0,45 GB, mas el overhead de activaciones y el procesador de audio.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, cabe en GPU consumer como RTX 3060, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, por el tamano reducido (227M parametros) es adecuado para GPU consumer de gama media y baja.
- Opciones de despliegue: transformers (pipeline `automatic-speech-recognition`), endpoints compatibles de Hugging Face; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-fin-32768 | 227.068.416 | 32.768 tokens | no disponible (audio 30 s) | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 tokens | no disponible (audio 30 s) | Apache 2.0 | Hugging Face |
| whisper-small (variantes trimmed para otros idiomas) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a la familia de variantes trimmed, ya que no se dispone de datos de otros modelos ASR comparables en la informacion proporcionada. La principal diferencia frente a `openai/whisper-small` es la reduccion del vocabulario y de parametros, con una licencia identica y un rendimiento esperado similar en finlandes.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para finlandes; puede degradarse en otros idiomas porque se eliminaron tokens poco frecuentes en el idioma objetivo.
- No se han publicado metricas de rendimiento (WER u otras) que confirmen el comportamiento real frente al modelo original.
- Riesgo de alucinacion en transcripciones de audio con ruido o con vocabulario fuera del dominio de entrenamiento, comun en modelos ASR.
- La ventana de audio de Whisper es de 30 segundos; audios mas largos requieren segmentacion previa, aunque este dato no se detalla en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- El modelo tiene 24 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se dispone de informacion sobre sesgos especificos, cuantizacion o requisitos de hardware detallados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-fin-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
