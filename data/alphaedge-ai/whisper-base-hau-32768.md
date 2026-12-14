# alphaedge-ai/whisper-base-hau-32768

## Resumen

`alphaedge-ai/whisper-base-hau-32768` es una version podada (trimming) de `openai/whisper-base` especializada en hausa (codigo de idioma `ha`, tambien referenciado como `hau` en la model card). El modelo reduce el vocabulario original de Whisper de 51.865 a 32.768 tokens, lo que elimina un 36,82 % de las entradas del vocabulario y reduce el numero de parametros de 72.593.920 a 62.816.256 (un 13,47 % menos). El resultado es un checkpoint de reconocimiento automatico del habla (ASR) con menor huella de memoria, pensado para despliegues en entornos con recursos limitados y para el idioma hausa.

La poda se realizo mediante la tecnica de trimming documentada por Hugging Face, que consiste en seleccionar los tokens del vocabulario mas relevantes para un idioma o conjunto de idiomas a partir de un corpus de mineria (en este caso, 200.000 textos del dataset `lbourdois/fineweb-2-trimming`) y descartar el resto. El modelo mantiene la arquitectura encoder-decoder de Whisper-base y la licencia Apache 2.0 del original.

Es relevante porque muestra una via practica de adaptacion de modelos ASR multilingues a idiomas de bajos recursos como el hausa sin reentrenar desde cero: se conserva el conocimiento acustico del modelo base y solo se recorta la cabeza de vocabulario, reduciendo el tamano del repositorio a unos 0,1 GB. El modelo esta etiquetado como `region:eu` y `endpoints_compatible`, lo que facilita su despliegue en infraestructura europea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es cuantizable a 8 y 4 bits) |
| Idiomas soportados | hausa (`ha`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un transformer encoder-decoder con 6 capas en el encoder y 6 en el decoder, entrenado originalmente por OpenAI con supervision debil a gran escala sobre 680.000 horas de audio (paper arXiv:2212.04356). El checkpoint no se ha reentrenado desde cero; la adaptacion consiste en una reduccion del vocabulario de 51.865 a 32.768 tokens mediante trimming, aplicada tras minar 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens mas frecuentes en hausa.

La reduccion del vocabulario afecta a la matriz de embeddings del decoder y a la cabeza de salida, lo que explica la disminucion de 9,78 millones de parametros (13,47 %). No se documenta en la informacion disponible si hubo fine-tuning adicional, RLHF, DPO ni ajuste de la capa de embeddings tras el recorte. Tampoco se detalla la composicion exacta del corpus de mineria ni el proceso de seleccion de tokens.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en hausa, con audio de entrada a 16 kHz.
- Traduccion de audio a texto (tarea `translate` de Whisper) hacia ingles, aunque el modelo esta optimizado para transcripcion en hausa.
- Deteccion de actividad de voz y segmentacion implicita mediante las marcas de tiempo de Whisper.
- Procesamiento de audio de hasta 30 segundos por ventana, con encadenamiento de ventanas para audios mas largos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingue limitada: al haber eliminado tokens no usados en hausa, el rendimiento en otros idiomas puede degradarse.

## Casos de uso

- Transcripcion de audio en hausa para servicios publicos: el modelo convierte grabaciones de atencion ciudadana en texto con una huella de memoria reducida (62,8 M de parametros), adecuado para desplegar en servidores modestos.
- Subtitulado de contenido audiovisual en hausa: la salida con marcas de tiempo de Whisper permite generar subtitulos sincronizados para videos, con la ventaja de un vocabulario compacto que acelera la decodificacion.
- Procesamiento por lotes de archivos de audio en pipelines de datos: al ocupar unos 0,1 GB en disco, se pueden ejecutar varias instancias en paralelo en una sola GPU para transcribir grandes volumenes de grabaciones.
- Integracion en aplicaciones moviles o de borde: el tamano reducido (13,47 % menos de parametros que whisper-base) facilita la cuantizacion y el despliegue en dispositivos con poca RAM.
- Generacion de corpus textual en hausa para entrenar otros modelos: la transcripcion de radio, podcasts o entrevistas permite construir datasets de texto en un idioma con pocos recursos.
- Accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real de conversaciones o clases en hausa para mostrar texto en pantalla.
- Investigacion en ASR de bajos recursos: sirve como linea base para comparar tecnicas de trimming frente a fine-tuning completo en hausa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y afirma que el modelo "deberia rendir de forma similar al original" en hausa, sin cifras de WER, MMLU ni otros benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 250 MB para los pesos (62,8 M de parametros x 4 bytes), mas overhead de activaciones y del pipeline de transformers; en la practica, menos de 1 GB.
- VRAM estimada en fp16/bf16: aproximadamente 125 MB de pesos; menos de 1 GB en total.
- VRAM estimada en cuantizacion int8: aproximadamente 63 MB de pesos.
- GPU recomendadas: cualquier GPU consumer es suficiente (RTX 3060, RTX 4090, GTX 1660); tambien funciona en CPU.
- Cabe en GPU consumer y en dispositivos de borde; el modelo base de 72,6 M de parametros ya era ligero y esta version lo es aun mas.
- Opciones de despliegue: pipeline de `transformers` (como muestra la model card), `optimum` para exportacion a ONNX, y servidores compatibles con endpoints de Hugging Face (etiqueta `endpoints_compatible`). No se documenta soporte de llama.cpp ni Ollama, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 62,8 M de parametros, se espera una inferencia muy rapida en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto de audio | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-hau-32768 | 62.816.256 | 32.768 | 30 s | hausa | apache-2.0 |
| openai/whisper-base | 72.593.920 | 51.865 | 30 s | multilingue (99 idiomas) | apache-2.0 |
| openai/whisper-small | 244 M | 51.865 | 30 s | multilingue | apache-2.0 |
| openai/whisper-tiny | 39 M | 51.865 | 30 s | multilingue | apache-2.0 |

Frente a `openai/whisper-base`, este modelo reduce un 13,47 % los parametros y un 36,82 % el vocabulario, a cambio de perder cobertura multilingue. Frente a `whisper-tiny` (39 M de parametros), es mas grande pero conserva la capacidad del modelo base. No se dispone de datos de rendimiento (WER) para comparar la calidad de transcripcion en hausa con estas alternativas.

## Limitaciones y advertencias

- El modelo esta especializado en hausa; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens del vocabulario que no son frecuentes en hausa.
- Riesgo de alucinacion propio de Whisper en segmentos de silencio o audio ruidoso; conviene aplicar deteccion de actividad de voz antes de transcribir.
- No se han publicado evaluaciones de WER en hausa, por lo que la calidad real de transcripcion no esta verificada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de OpenAI incluye sus propios terminos; se recomienda revisar la licencia de `openai/whisper-base`.
- La model card advierte explicitamente de que el modelo "puede no rendir bien en otros idiomas" al haber recortado el vocabulario.
- No hay informacion sobre sesgos concretos en hausa; al heredar el entrenamiento de Whisper, puede presentar sesgos del corpus original.
- El codigo de idioma aparece como `ha` en los metadatos y como `hau` en el ejemplo de uso; conviene verificar cual acepta el tokenizer en la practica.
- No se documenta soporte para cuantizacion GGUF ni para motores de inferencia distintos de `transformers`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hau-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356
