# ajensenwaud/Ling-3.2-flash-TFQ6-2.61bpw

## Resumen

Ling-3.2-flash TFQ6-2.61bpw es una version cuantizada del modelo multimodal Ling-3.2-flash de inclusionAI, publicada por el usuario ajensenwaud. Se trata de un empaquetado en formato TensorFold TFQ6 que comprime los 572,6 mil millones de parametros del modelo original a una media de 2,61 bits por peso, reduciendo el peso total a unos 187 GB. El objetivo es servir el modelo en dos NVIDIA DGX Spark (GB10) mediante paralelismo de tensores, algo inviable con los pesos originales en FP8 o bf16.

El modelo conserva la arquitectura MoE (mixture-of-experts) del original, con expertos enrutados cuantizados a 2,53 bits por peso de media y capas de atencion, expertos compartidos y cabeza de salida con mayor precision. Incluye la torre de vision en bf16 para entrada de imagen y video, y una capa MTP (multi-token prediction) afinada para decodificacion especulativa. La licencia es MIT, igual que el modelo base.

Su relevancia radica en que permite ejecutar un modelo de 572,6B parametros con ventana de contexto de hasta 1M tokens en hardware de escritorio con dos DGX Spark, manteniendo un rendimiento medido de 97,0% en GSM8K y una divergencia KL de 0,161 frente a la version FP8 en Wikipedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_moe_v3_vl (MoE multimodal con torre de vision) |
| Parametros totales | 572,6B (pesos completos del modelo original); 1.266.610.736 en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (servido en configuracion 1M x 1 u 8 x 128K) |
| Tipos de cuantizacion | TFQ6 (2,61 bits por peso de media; expertos enrutados a 2,53 bits; vision en bf16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (TensorFold TFQ6) |

## Arquitectura y entrenamiento

El modelo parte de Ling-3.2-flash de inclusionAI, un transformer de tipo mixture-of-experts con capacidad multimodal (image-text-to-text). La cuantizacion TFQ6 de TensorFold coloca los bits de forma no uniforme: los expertos enrutados reciben 2,53 bits por peso de media, asignados mediante una traza de enrutamiento, mientras que la atencion, los expertos compartidos y la cabeza de salida conservan mayor precision. La torre de vision y su proyeccion se mantienen en bf16 en `vision/model.safetensors` para procesar imagen y video.

La capa MTP (multi-token prediction) del modelo, correspondiente a la capa 72, se afino sobre las propias salidas del pack para usarla como borrador en decodificacion especulativa: el primer borrador se acepta el 78% de las veces y el segundo el 62% en texto de validacion. El checkpoint incluye tokenizer, plantilla de chat y configuracion del procesador del modelo original. No se dispone de datos sobre el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento con modo thinking activable (evaluado en GSM8K con thinking on).
- Matematicas: 97,0% en GSM8K (500 preguntas) con thinking activado.
- Entrada multimodal de imagen y video mediante la torre de vision en bf16.
- Decodificacion especulativa con capa MTP afinada para acelerar la generacion.
- Recuperacion de informacion en contextos muy largos: encontro un dato plantado en una conversacion de 900K tokens.
- Capacidades multilingues: no disponible.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar conversaciones de hasta 1M tokens y recuperar informacion concreta en contextos de 900K tokens, util para revision de contratos, expedientes o bases de conocimiento completas.
- Asistencia matematica y razonamiento paso a paso: con el modo thinking activado alcanza 97,0% en GSM8K, adecuado para tutoria o resolucion de problemas con justificacion.
- Procesamiento de imagen y video: la torre de vision en bf16 permite describir, clasificar o extraer informacion de imagenes y fotogramas de video en flujos conversacionales.
- Despliegue en hardware de escritorio: al caber en dos DGX Spark (GB10) con paralelismo de tensores, sirve como asistente local de alta capacidad sin depender de la nube.
- Generacion de codigo asistida: la divergencia KL de 0,065 en codigo frente a la version FP8 indica que la cuantizacion preserva el comportamiento en tareas de programacion.
- Evaluacion de modelos cuantizados: util como referencia para investigadores que comparan la perdida de calidad de TFQ6 frente a FP8 en tareas de razonamiento y generacion.
- Prototipado de agentes con contexto largo: la ventana de 1M tokens y la decodificacion especulativa permiten mantener estado de conversacion extenso con latencia razonable.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| GSM8K | 97,0% | 500 preguntas, thinking on |
| KL vs FP8 (Wikipedia) | 0,161 | — |
| KL vs FP8 (codigo) | 0,065 | — |
| Velocidad, prompt corto | 43 tok/s con borradores; 26 tok/s sin ellos | Dos DGX Spark, ventana de 1M |
| Velocidad, 128K | 33-35 tok/s con borradores | Dos DGX Spark |
| Decodificacion a 900K tokens | 16 tok/s | Dos DGX Spark, ventana de 1M |
| Aceptacion de borradores MTP | 78% primer borrador, 62% segundo | Texto de validacion |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 187 GB de pesos totales, distribuidos entre dos NVIDIA DGX Spark (GB10) con paralelismo de tensores.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10), configuracion objetivo del pack.
- Cabe en consumer GPU: no en una sola GPU de consumo; requiere el par de DGX Spark o hardware equivalente con memoria agregada suficiente.
- Opciones de despliegue: TensorFold con los parches de Ling-3.2-flash y la receta LingSpark 3.2 (Docker, scripts `start.sh` / `stop.sh`, configuraciones 1M x 1 u 8 x 128K). No carga en transformers ni en vLLM.
- Latencia y throughput: 43 tok/s con borradores y 26 tok/s sin ellos en prompts cortos; 33-35 tok/s con borradores a 128K; 16 tok/s decodificando a 900K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash TFQ6 (este) | 572,6B | 1M | TensorFold TFQ6, 2,61 bpw | MIT | Hugging Face, requiere TensorFold |
| Ling-3.2-flash (original) | 572,6B | 1M | FP8 | MIT | Hugging Face, inclusionAI |
| Ling-3.2-flash FP8 | 572,6B | 1M | FP8 | MIT | Hugging Face, inclusionAI |

La comparativa se limita al modelo base y su version FP8 porque no se dispone de datos de otros modelos comparables en la informacion proporcionada. Frente a la version FP8, este pack reduce el peso a 187 GB con una divergencia KL de 0,161 en Wikipedia y 0,065 en codigo, a cambio de requerir TensorFold en lugar de transformers o vLLM.

## Limitaciones y advertencias

- No carga en transformers ni en vLLM: requiere TensorFold con los parches especificos de Ling-3.2-flash, lo que limita la portabilidad del despliegue.
- La cuantizacion a 2,61 bits por peso introduce divergencia frente a FP8 (KL 0,161 en Wikipedia), con posible degradacion en tareas sensibles a la precision.
- El rendimiento medido corresponde a una configuracion concreta de dos DGX Spark; no hay datos de otros entornos.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad.
- La capa MTP afinada sobre las propias salidas del pack puede no generalizar a dominios muy distintos del texto de validacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y las dependencias de TensorFold deben verificarse por separado.
- El repo ocupa 186,7 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ajensenwaud/Ling-3.2-flash-TFQ6-2.61bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Receta LingSpark 3.2: https://github.com/ajensenwaud/lingspark-3.2-flash-2dgx
- TensorFold: https://github.com/ashhart/TensorFold
