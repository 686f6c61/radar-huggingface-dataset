# alphaedge-ai/whisper-large-v3-turbo-vie-32768

## Resumen

`alphaedge-ai/whisper-large-v3-turbo-vie-32768` es una version podada (trimmed) de `openai/whisper-large-v3-turbo` especializada en vietnamita. El autor, alphaedge-ai, ha reducido el vocabulario del modelo original de 51.865 a 32.768 tokens mediante la tecnica de trimming descrita por Loick Bourdois, eliminando los tokens poco relevantes para el vietnamita y conservando el resto de la arquitectura intacta.

El resultado es un modelo de reconocimiento automatico del habla (ASR) con 784.432.640 parametros frente a los 808.878.080 del original (una reduccion del 3,02%), lo que se traduce en una huella de memoria menor y un repo de 1,6 GB en formato safetensors. La poda se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming`.

Es relevante porque permite desplegar Whisper large-v3-turbo en entornos con restricciones de VRAM o almacenamiento para transcripcion en vietnamita, manteniendo un rendimiento esperado similar al original en ese idioma, a costa de degradar el soporte de otros idiomas cuyos tokens fueron eliminados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, base `openai/whisper-large-v3-turbo`) |
| Parametros totales | 784.432.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estandar) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo, un transformer disenado para transcripcion y traduccion de voz con ventanas de audio de 30 segundos a 16 kHz. No se ha reentrenado: la unica modificacion respecto al modelo base es la reduccion del vocabulario de 51.865 a 32.768 tokens (36,82% menos), lo que elimina 24.445.440 parametros de las capas de embedding y proyeccion de salida.

La seleccion de tokens se hizo mediante mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, orientada al vietnamita. No se dispone de informacion sobre fases de RLHF, DPO ni ajuste fino adicional; el modelo es esencialmente una version comprimida del checkpoint original de OpenAI.

## Capacidades

- Transcripcion automatica del habla (ASR) en vietnamita con la pipeline `automatic-speech-recognition` de transformers.
- Generacion de texto a partir de audio a 16 kHz, con soporte de las tareas estandar de Whisper (transcribe).
- Compatible con endpoints de inferencia (`endpoints_compatible`) y con la libreria `transformers`.
- Capacidad multilingue limitada: solo vietnamita; el resto de idiomas puede degradarse por la eliminacion de tokens.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de reuniones y llamadas en vietnamita: el modelo procesa audio a 16 kHz por ventanas de 30 s y devuelve texto, adecuado para actas automaticas en empresas con operaciones en Vietnam.
- Subtitulado de video en vietnamita: integrable en pipelines de postproduccion para generar subtitulos a partir de pistas de audio, con menor huella de memoria que el Whisper original.
- Atencion al cliente por voz: transcripcion de grabaciones de call center en vietnamita para analitica y busqueda de texto completo, aprovechando el menor tamano del modelo.
- Investigacion linguistica y ASR: punto de partida para estudios comparativos sobre el efecto del trimming en la precision de transcripcion en vietnamita.
- Despliegue en entornos con VRAM limitada: al reducir el vocabulario y los parametros, cabe en GPUs consumer con cuantizacion, algo mas complicado con el modelo original.
- Prototipado rapido de aplicaciones de voz: carga sencilla via `transformers` y pipeline estandar, util para validar productos de dictado o asistentes de voz en vietnamita.
- Integracion en servidores de inferencia ligeros: compatible con endpoints, permite servir transcripcion en infraestructura con menos memoria que el checkpoint completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" en vietnamita, sin cifras de WER ni comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6-2 GB en fp16 para los 784 M de parametros; en cuantizacion de 8 bits rondaria 1 GB y en 4 bits unos 0,6 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 3-4 GB de VRAM; A100, H100 y RTX 4090 son sobradas.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y potencialmente en GPUs integradas con cuantizacion.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), endpoints de Hugging Face; no se documenta compatibilidad explicita con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-vie-32768 | 784 M | 32.768 | vietnamita | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 809 M | 51.865 | multilingue | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | no disponible | multilingue | Apache 2.0 | Hugging Face |

El modelo podado reduce un 3,02% los parametros y un 36,82% el vocabulario respecto a `whisper-large-v3-turbo`, a cambio de restringir el soporte a vietnamita. Frente a `whisper-large-v3` (modelo mas grande y no turbo), el podado es sustancialmente mas ligero, aunque no hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Soporte multilingue muy limitado: al eliminar tokens no usados en vietnamita, el rendimiento en otros idiomas puede degradarse significativamente.
- Riesgo de alucinacion y errores de transcripcion propio de Whisper, especialmente en audio ruidoso o con acentos no representados en los datos de mineria.
- No hay benchmarks publicados que validen la precision real en vietnamita frente al modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las obligaciones de atribucion del modelo base de OpenAI.
- El proceso de trimming depende de los 200.000 textos minados; sesgos en ese corpus pueden afectar al vocabulario conservado.
- No se documentan restricciones de contexto mas alla de la ventana estandar de 30 s de Whisper.
- Modelo con muy poca traccion (38 descargas, 0 likes) y sin validacion de la comunidad; usar con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-vie-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
