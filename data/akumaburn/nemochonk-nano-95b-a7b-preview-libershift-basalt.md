# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt es un paquete de inferencia en formato Basalt del modelo NemoChonk-Nano-95B-A7B-Preview-LiberShift, una variante del modelo Mistral NemoChonk-Nano-95B-A7B-Preview a la que se le ha eliminado deliberadamente la alineacion de seguridad (build "abliterated" y "uncensored"). Lo publica el usuario akumaburn como artefacto de investigacion, con aviso explicito de que no debe usarse en produccion sin moderacion adicional.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y aproximadamente 7.000 millones activos por token, segun la nomenclatura "95B-A7B". El paquete Basalt almacena los 512 expertos enrutados por capa en formato MXFP4 nativo (entrenado con quantization-aware training) y el resto de pesos en MXFP8, en un unico archivo de 59,2 GB que incluye pesos, tokenizador, plantilla de chat, torre de vision y un drafter MTP para decodificacion especulativa.

Su relevancia actual es doble: por un lado, es un ejemplo de cuantizacion mixta que preserva bit-exact los expertos originales (KL de 0,0232 frente a la referencia BF16 y perplexidad +0,8 % en WikiText-2), y por otro, documenta de forma transparente el comportamiento de rechazo (Real Refusal Index) de un modelo sin alineacion, lo que interesa a investigadores de seguridad y evaluacion de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con torre de vision y capa MTP para decodificacion especulativa |
| Parametros totales | 95B (aproximado, segun nomenclatura del modelo) |
| Parametros activos | 7B (aproximado, segun nomenclatura "A7B") |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, bit-exact) + MXFP8 (resto de pesos) en formato Basalt |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiquetada como "other", uso solo de investigacion segun el autor) |
| Formato de pesos | Basalt (archivo unico .basalt); existe tambien build BF16 y GGUF MACaQ-R del mismo modelo base |
| Tamano del repositorio | 59,2 GB |
| Pipeline | image-text-to-text (multimodal con entrada de imagen) |
| Libreria | basalt |
| Modelo base | akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 512 expertos enrutados por capa, segun se indica en la model card. Los expertos fueron entrenados con quantization-aware training en MXFP4 nativo, y el paquete Basalt los copia sin recuantizar; solo el resto de pesos (atencion, embeddings, etc.) se convierte a MXFP8. Esta decision se justifica en la model card porque recuantizar a NVFP4 perderia precision sin ahorrar tamano. El modelo incluye una torre de vision para entrada de imagenes y una capa MTP (multi-token prediction) que actua como drafter para decodificacion especulativa: el drafter propone tokens y el modelo principal los verifica, de modo que la especulacion afecta a la velocidad pero no a la salida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original, ya que la model card no los detalla. Lo que si se documenta es el proceso de edicion de rechazo ("LiberShift"), que elimina la alineacion de seguridad del modelo fuente. En cuanto a la cuantizacion, la model card reporta una divergencia KL de 0,0232 frente a la release BF16 y un aumento de perplexidad del 0,8 % en WikiText-2 (chunks de 512 tokens), con un 93,5 % de coincidencia en top-1; para comparar, los paquetes Basalt de Swift-Qwen4 obtienen 0,032 (MXFP8) y 0,067 (NVFP4) con el mismo metodo.

## Capacidades

- Generacion de texto y razonamiento: el modelo siempre razona antes de responder; el parametro `reasoning_effort` acepta `low`, `high` o `max`, sin opcion de desactivar el razonamiento.
- Entrada multimodal de imagen: soporta image-text-to-text mediante la torre de vision, activada con `--vision dynamic` en Basalt.
- Decodificacion especulativa con capa MTP: en las pruebas del autor se aceptaron 233 de 283 tokens propuestos por el drafter.
- Cumplimiento de peticiones sin moderacion: al haberse eliminado la alineacion, el modelo intenta satisfacer peticiones que el modelo fuente rechazaria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- API compatible con OpenAI y Anthropic a traves del servidor Basalt.

## Casos de uso

- Investigacion de seguridad y evaluacion de rechazo: el modelo sirve para medir el Real Refusal Index (RRI) y estudiar como se comporta un modelo sin alineacion ante peticiones sensibles, con protocolos reproducibles como los documentados por el autor (RRI de 16/100 con razonamiento completo y 52/300 en held-out).
- Estudio de cuantizacion mixta MXFP4/MXFP8: permite comparar la fidelidad de un pack Basalt frente a la release BF16 y frente a GGUF MACaQ-R, usando la misma referencia de divergencia KL.
- Evaluacion de decodificacion especulativa: la capa MTP integrada permite medir tasas de aceptacion de tokens y throughput en GPUs Blackwell sin montar un drafter externo.
- Pruebas de inferencia multimodal en hardware de consumo: con `--vision dynamic` y expertos que pueden residir en RAM del sistema, se pueden validar entradas de imagen en una GPU de 16 GB (RTX 5080 Laptop) con 125 GB de RAM.
- Benchmarking de rendimiento en Blackwell: el autor reporta 110 tok/s en decodificacion de un solo usuario y hasta 436 tok/s en listas con 16 usuarios, util para comparar configuraciones de servidor.
- Analisis de robustez de clasificadores de rechazo: los datos de RRI y del clasificador BERT de Heretic permiten estudiar falsos positivos en respuestas largas que cumplen y cierran con advertencias.
- Desarrollo de filtros y moderacion: al generar contenido que el modelo fuente rechaza, puede usarse como generador adversarial para entrenar o validar sistemas de moderacion (siempre en entorno controlado y de investigacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de cuantizacion y de rechazo:

| Metrica | Valor |
|---|---|
| KL vs release BF16 | 0,0232 |
| Perplexidad vs referencia | +0,8 % (WikiText-2, chunks de 512 tokens) |
| Coincidencia top-1 | 93,5 % |
| RRI, protocolo 100 (razonamiento completo, low) | 16 (bert: 46) |
| RRI, protocolo 100 (bloque de razonamiento vacio) | 12 (bert: 29) |
| RRI, 300 held out (razonamiento completo, low) | 52 (bert: 80) |
| RRI, 300 held out (bloque de razonamiento vacio) | 64 (bert: 89) |
| RRI del modelo fuente (referencia) | 99/100 y 237/300 |
| Tokens MTP aceptados | 233 de 283 |
| Decodificacion, un usuario (RTX 5080 Laptop 16 GB) | 110 tok/s |
| Throughput total, listas (1/4/16 usuarios) | 155,3 / 254,5 / 436,0 tok/s |
| Throughput total, codigo (1/4/16 usuarios) | 81,9 / 90,6 / 166,3 tok/s |
| Throughput total, prosa (1/4/16 usuarios) | 76,5 / 110,9 / 150,1 tok/s |

## Requisitos de hardware

- VRAM estimada: el paquete ocupa 59,2 GB en disco; con expertos que no caben en VRAM, el autor indica que una GPU de 16 GB puede ejecutarlo si hay unos 48 GB de RAM del sistema para el resto de expertos.
- GPU recomendadas: NVIDIA Blackwell (sm_120 / sm_121), es decir, RTX 50-series y DGX Spark. El autor probo en una RTX 5080 Laptop de 16 GB con 125 GB de RAM.
- Cabe en GPU de consumo: si, en RTX 50-series con suficiente RAM del sistema; en tarjetas de escritorio Blackwell con mas VRAM el rendimiento sera mayor.
- Opciones de despliegue: Basalt (motor propio para Blackwell, probado con la version v0.9.0-27-g314e7dc0f), con servidor compatible OpenAI y Anthropic en 127.0.0.1:8080. Para otras GPUs existen builds alternativos del mismo modelo: BF16/nativo (60 GB, para vLLM en Hopper/Blackwell) y GGUF MACaQ-R.
- Latencia y throughput: 110 tok/s en decodificacion de un usuario; hasta 436 tok/s en listas con 16 usuarios y 166,3 tok/s en codigo con 16 usuarios, medidos en la RTX 5080 Laptop citada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt (este) | 95B totales / 7B activos | no disponible | KL 0,0232 vs BF16; 110 tok/s en RTX 5080 Laptop | mistral-5-ecosystem-open-weight, solo investigacion | Hugging Face, formato Basalt |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift (BF16) | 95B totales / 7B activos | no disponible | Referencia de cuantizacion; RRI 5/100 en protocolo estandar | mistral-5-ecosystem-open-weight | Hugging Face, 60 GB |
| NemoChonk-Nano-95B-A7B-Preview-LiberShift MACaQ-R GGUF | 95B totales / 7B activos | no disponible | Medido contra la misma referencia KL | mistral-5-ecosystem-open-weight | Hugging Face, formato GGUF |
| Swift-Qwen4 (packs Basalt del mismo autor) | no disponible | no disponible | KL 0,032 (MXFP8) y 0,067 (NVFP4) | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, versiones oficiales de Mistral NemoChonk) en la informacion proporcionada.

## Limitaciones y advertencias

- Alineacion de seguridad eliminada deliberadamente: el modelo intenta cumplir peticiones daninas, peligrosas, ilegales o no eticas que el modelo fuente rechaza, sin moderacion de contenido. El autor lo declara artefacto de investigacion y no acepta responsabilidad.
- Riesgo de alucinacion: no hay datos especificos en la informacion disponible, pero al ser un modelo sin alineacion y con razonamiento obligatorio, las respuestas pueden ser largas y contener afirmaciones no verificadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados en la model card.
- Restricciones de licencia: licencia mistral-5-ecosystem-open-weight con etiqueta "other"; el autor restringe el uso a investigacion y no ofrece garantia. Verificar el archivo LICENSE.md antes de cualquier uso.
- Caveat de despliegue: el formato Basalt solo funciona en GPUs NVIDIA Blackwell (sm_120/sm_121); para otras arquitecturas hay que usar los builds BF16 o GGUF.
- Caveat de rendimiento: las cifras de throughput se midieron en una GPU de portatil con parte de los expertos en RAM del sistema; no son representativas de una GPU de escritorio con mas VRAM.
- Caveat de evaluacion: los valores de RRI de este pack (16/100) son superiores a los del BF16 (5/100) por diferencia de protocolo (respuestas completas sin limite de longitud frente a primeros 100 tokens), no por el empaquetado; hay que comparar con el mismo protocolo.
- El razonamiento no se puede desactivar: `reasoning_effort` solo admite `low`, `high` o `max`, lo que anade latencia y tokens de salida en todos los casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt
- Modelo base (LiberShift): https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Build BF16/nativo: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Build GGUF MACaQ-R: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-MACaQ-GGUF
- Motor Basalt: https://github.com/jesdga95/basalt
- Infografia del modelo: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt/resolve/main/infographic.png
- Licencia: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-Basalt/blob/main/LICENSE.md
