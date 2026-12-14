# alphaedge-ai/whisper-small-deu-16384

## Resumen

`whisper-small-deu-16384` es una version recortada (trimmed) del modelo de reconocimiento automatico del habla `openai/whisper-small`, publicada por el usuario `alphaedge-ai`. El recorte se ha realizado mediante reduccion del vocabulario del tokenizador, pasando de 51.865 a 16.384 tokens, lo que reduce el numero total de parametros un 11,27% (de 241.734.912 a 214.485.504) y disminuye la huella de memoria del modelo.

El modelo esta especializado en aleman (`de`) y deriva de la arquitectura encoder-decoder transformer de Whisper, disenada para transcripcion y traduccion de voz. La reduccion del vocabulario se apoya en un proceso de mineria sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, eliminando los tokens poco frecuentes en aleman. El resultado es un checkpoint mas ligero que el original, con un rendimiento esperado similar en aleman pero degradado en otros idiomas.

Es relevante para desarrolladores que necesitan desplegar transcripcion en aleman en entornos con restricciones de memoria (edge, contenedores pequenos, CPU) manteniendo la licencia permisiva Apache 2.0 del modelo original. El repo ocupa 0,4 GB y los pesos estan en formato safetensors compatibles con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | aleman (`de`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un encoder-decoder transformer con atencion completa, entrenado originalmente por OpenAI sobre supervision debil a gran escala (paper arXiv:2212.04356). No se ha reentrenado desde cero; el checkpoint es una version "quantized" en el sentido de que su vocabulario ha sido reducido mediante la tecnica de trimming documentada en el blog de Hugging Face "Introduction to Trimming".

El proceso de trimming selecciona los 16.384 tokens mas relevantes para aleman a partir de la mineria de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, y recorta las matrices de embedding y de proyeccion de salida en consecuencia. Esto elimina el 68,41% del vocabulario y el 11,27% de los parametros. No se documentan fases adicionales de fine-tuning, RLHF ni DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en aleman, con audio de entrada a 16 kHz.
- Transcripcion de audio a texto en un solo idioma (`de`).
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de `generate_kwargs` con `language="german"` y `task="transcribe"`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta soporte multimodal mas alla del audio de entrada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas en aleman: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, con una huella de 0,4 GB adecuada para despliegues en contenedores pequenos.
- Subtitulado de contenido audiovisual en aleman: integrable en pipelines de post-procesado que generan transcripciones y subtitulos a partir de pistas de audio.
- Atencion al cliente con voz en aleman: transcripcion de llamadas grabadas para analitica y busqueda, aprovechando que el modelo esta optimizado para aleman y reduce memoria respecto al original.
- Procesamiento en el edge o en CPU: al ser un 11,27% mas pequeno que `whisper-small`, encaja en dispositivos con memoria limitada donde el modelo completo no cabe con holgura.
- Generacion de actas y resumenes a partir de audio: la transcripcion sirve como entrada a un LLM posterior para resumir o extraer acciones.
- Investigacion en eficiencia de modelos ASR: util como checkpoint de referencia para comparar tecnicas de trimming de vocabulario frente al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo "deberia rendir de forma similar al original" en aleman, sin cifras de WER ni comparativas numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 214,5 M de parametros y pesos en safetensors el repo ocupa 0,4 GB, por lo que la inferencia en precision completa requiere del orden de 1 GB de memoria incluyendo activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente.
- Cabe en GPU consumer: si, por el tamano reducido del checkpoint.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers` (documentado en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-deu-16384` | 214.485.504 | 16.384 | de | apache-2.0 | 30 s (Whisper) |
| `openai/whisper-small` | 241.734.912 | 51.865 | multilingue | apache-2.0 | 30 s (Whisper) |
| `openai/whisper-base` | no disponible | no disponible | multilingue | apache-2.0 | 30 s (Whisper) |

La comparativa se limita al modelo base y a la variante `base` de la familia Whisper; no se dispone de datos de benchmarks para establecer diferencias de rendimiento entre ellos.

## Limitaciones y advertencias

- El modelo esta especializado en aleman: los tokens no frecuentes en ese idioma se eliminaron del vocabulario, por lo que el rendimiento en otros idiomas puede degradarse notablemente.
- Riesgo de alucinacion en transcripciones de audio con ruido, silencios largos o habla no alemana, comportamiento heredado de Whisper.
- La model card advierte explicitamente de que el rendimiento puede no ser bueno para otros idiomas.
- No se documentan sesgos especificos, pero al derivar de Whisper-small hereda los sesgos del modelo original.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- No se documentan limitaciones de contexto mas alla de la ventana de audio de 30 s propia de Whisper.
- El modelo tiene 25 descargas y 0 likes en el Hub, por lo que su validacion en produccion es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-deu-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
