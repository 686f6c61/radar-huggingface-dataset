# DALabCommunity/Haidass-2.0-146M-Translate-INT4

## Resumen

Haidass-2.0-146M-Translate-INT4 es un checkpoint cuantizado del modelo de traduccion automatica Haidass-2.0-146M-Translate, desarrollado por DALabCommunity. El modelo original es un transformer de 31 capas y aproximadamente 146 millones de parametros (92,5 millones en el checkpoint cuantizado segun los pesos safetensors) especializado en traduccion bidireccional entre ingles y chino simplificado. Esta version aplica cuantizacion de solo pesos en precision mixta para reducir el tamano del checkpoint de 560,38 MiB (FP32) a 94,35 MiB, un factor de compresion de 5,94x.

La particularidad tecnica de esta release es que la cuantizacion esta implementada en PyTorch puro, sin dependencias de librerias externas como bitsandbytes o GPTQ, y el modelo se carga directamente con `transformers` mediante `trust_remote_code=True`. Esto permite inferencia en CPU, CUDA, Apple Silicon MPS y Ascend NPU sin runtimes C++ adicionales.

El modelo es relevante para escenarios de despliegue con recursos muy limitados, donde el tamano en disco y la huella de memoria son criticos, y para investigacion sobre cuantizacion de modelos pequenos de traduccion con arquitecturas no estandar (convolucion causal Canon, lookup de n-gramas, value residual y puertas sigmoideas por cabeza). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 31 capas con convolucion causal Canon, lookup exacto de n-gramas (bigrama/trigrama), value residual en primera capa, puertas sigmoideas por cabeza y RoPE parcial |
| Parametros totales | 92.568.658 (checkpoint cuantizado); el modelo base se denomina 146M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso limita la generacion a 2048 tokens menos la longitud de entrada) |
| Tipos de cuantizacion | INT4 simetrico group-wise (group_size=64) en proyecciones lineales; INT8 por fila en embeddings/lm_head y tabla n-gram; FP32/INT64 en normas, convoluciones Canon, puertas y claves de lookup |
| Idiomas soportados | Ingles y chino simplificado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (94,35 MiB), PyTorch, `custom_code` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer de 31 capas que se aparta del diseno estandar en varios puntos: incorpora una convolucion causal denominada Canon, una tabla de lookup exacto de bigramas y trigramas, un mecanismo de value residual aplicado en la primera capa, puertas sigmoideas por cabeza de atencion y RoPE parcial. Las proyecciones lineales son `qkv_proj`, `o_proj`, `gate_up_proj` y `down_proj`. Esta combinacion de componentes implica que el modelo no sea compatible de forma nativa con `llama.cpp` ni con el ecosistema GGUF estandar, lo que motivo la publicacion de esta version cuantizada en PyTorch puro.

El checkpoint INT4 aplica cuantizacion de solo pesos en precision mixta: INT4 simetrico con `group_size=64` empaquetado en `uint8` (dos valores de 4 bits por byte) con escalas en `float16` sobre todas las proyecciones lineales de las 31 capas; INT8 por fila en los embeddings compartidos (`embed_tokens`/`lm_head`) y en la tabla de n-gramas; y mantiene en FP32 o INT64 las normas, convoluciones Canon, puertas por cabeza, pesos de value residual y claves de lookup. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni sobre si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Traduccion automatica bidireccional ingles-chino simplificado (EN→ZH y ZH→EN) mediante plantillas de prompt especificas por direccion.
- Generacion de texto condicionada por chat template (`apply_chat_template`) con rol de usuario.
- Inferencia determinista con decodificacion greedy (`do_sample=False`, `num_beams=1`) como configuracion de referencia.
- Ejecucion en CPU, CUDA, Apple Silicon MPS y Ascend NPU sin librerias externas de cuantizacion.
- Carga directa con `transformers` 4.57+ y 5.2+ mediante `trust_remote_code=True`.
- Capacidad multilingue limitada a los dos idiomas declarados (en, zh); no se documentan otras lenguas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion EN→ZH en dispositivos de borde: con un checkpoint de 94,35 MiB y arquitectura de 31 capas, el modelo puede ejecutarse en dispositivos con poca memoria (moviles, Raspberry Pi, NPU Ascend) para traducir textos cortos en local sin conexion.
- Traduccion ZH→EN en pipelines de documentacion: integrado como paso de preprocesado o postprocesado en sistemas que convierten documentacion tecnica entre ambos idiomas, usando la plantilla `请将以下简体中文翻译成英文。` para mantener consistencia de formato.
- Servicio de traduccion de bajo coste en CPU: al no requerir GPU ni librerias de cuantizacion, puede desplegarse en contenedores CPU-only con `transformers`, reduciendo el coste de infraestructura frente a modelos de mayor tamano.
- Prototipado e investigacion en cuantizacion: sirve como referencia reproducible para estudiar el impacto de INT4 group-wise frente a INT8 y FP32 en tareas de traduccion, con metricas BLEU y chrF++ publicadas sobre FLORES+ devtest.
- Traduccion integrada en aplicaciones de mensajeria: para traducir mensajes cortos de chat entre usuarios angloparlantes y sinohablantes, con latencia baja al tratarse de un modelo de 92,5 millones de parametros.
- Evaluacion comparativa de checkpoints cuantizados: util para validar la degradacion de calidad (exactitud frente a FP32 del 9,0% en EN→ZH y 12,0% en ZH→EN) antes de decidir entre esta version y la INT8 recomendada por el autor.
- Despliegue en Apple Silicon para herramientas de escritorio: la compatibilidad con MPS permite incorporar traduccion local en aplicaciones macOS sin depender de servicios en la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre FLORES+ devtest (200 filas: 100 EN→ZH y 100 ZH→EN), decodificacion greedy, SacreBLEU 2.6.0, tasa de salida vacia del 0,0% en todas las variantes:

| Variante | Tamano (MiB) | Ratio | EN→ZH BLEU | EN→ZH chrF++ | EN→ZH chrF | ZH→EN BLEU | ZH→EN chrF++ | ZH→EN chrF | Exacto vs FP32 (EN→ZH / ZH→EN) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| FP32 (original) | 560,38 | 1,00x | 35,43 | 25,00 | 33,34 | 20,63 | 51,07 | 53,95 | 100,0% / 100,0% |
| BF16 | 282,64 | 1,98x | 35,62 | 25,10 | 33,47 | 20,72 | 51,14 | 54,01 | 93,0% / 87,0% |
| INT8 (W8) | 144,65 | 3,87x | 35,75 | 25,17 | 33,56 | 21,30 | 51,45 | 54,26 | 74,0% / 78,0% |
| INT4 mixto (W4 g=64 + W8 emb/n-gram) | 94,35 | 5,94x | 34,78 | 25,11 | 32,43 | 19,24 | 50,31 | 53,28 | 9,0% / 12,0% |
| INT4 mixto (W4 g=128 + W8 emb/n-gram) | 92,69 | 6,05x | 34,96 | 25,68 | 32,95 | 18,54 | 49,72 | 52,54 | 10,0% / 11,0% |
| INT4 total (W4 g=64) | 78,69 | 7,12x | 34,74 | 24,81 | 32,03 | 18,10 | 49,98 | 52,90 | 8,0% / 12,0% |

La variante INT4 mixta con `group_size=64` (la publicada) pierde 0,65 puntos de BLEU en EN→ZH y 1,39 puntos en ZH→EN respecto a FP32, con una tasa de coincidencia exacta de salida frente al modelo original de solo el 9,0% y el 12,0% respectivamente. No se han publicado resultados de benchmarks en la informacion disponible para tareas distintas de la traduccion.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el checkpoint INT4 (94,35 MiB de pesos mas activaciones y cache de claves/valores); el modelo base FP32 requiere aproximadamente 560 MiB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; no se requiere hardware de datacenter. Funciona en A100, H100, RTX 4090 y GPUs de gama baja.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1050 o superior, RTX 20/30/40, Apple Silicon MPS) e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (unico soportado oficialmente); no es compatible con `llama.cpp`, Ollama ni TGI de forma nativa debido a la arquitectura personalizada (convolucion Canon, lookup de n-gramas, RoPE parcial). vLLM no esta verificado en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo de uso limita la generacion a `min(640, 2048 - longitud_entrada)` tokens nuevos con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Haidass-2.0-146M-Translate-INT4 | 92,5 M (cuantizado) | No disponible | Apache 2.0 | safetensors (custom code) | 94,35 MiB, 5,94x, BLEU EN→ZH 34,78 / ZH→EN 19,24 |
| Haidass-2.0-146M-Translate-INT8 | 146 M (aprox., cuantizado) | No disponible | Apache 2.0 | safetensors (custom code) | 144,65 MiB, 3,87x, BLEU EN→ZH 35,75 / ZH→EN 21,30; recomendado por el autor como sin perdida |
| Haidass-2.0-146M-Translate (FP32) | 146 M | No disponible | Apache 2.0 | safetensors (custom code) | 560,38 MiB, referencia de calidad |
| Modelos de traduccion genericos de la misma escala (p. ej. Helsinki-NLP/opus-mt-en-zh) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada; la comparativa se limita a las variantes del propio modelo publicadas por el autor.

## Limitaciones y advertencias

- La cuantizacion INT4 mixta reduce la coincidencia exacta de salida frente a FP32 al 9,0% (EN→ZH) y al 12,0% (ZH→EN), lo que indica una divergencia sustancial en la generacion aunque las metricas BLEU se mantengan cercanas.
- El autor recomienda la variante INT8 como checkpoint sin perdida; la INT4 debe considerarse una opcion de maxima compresion con degradacion medible (especialmente en ZH→EN, con caida de 1,39 puntos de BLEU).
- El modelo solo soporta ingles y chino simplificado; no se documenta cobertura de otras lenguas ni de chino tradicional.
- No es compatible con `llama.cpp`, Ollama ni GGUF estandar, lo que limita las opciones de despliegue a `transformers` con `trust_remote_code=True`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- No se documentan sesgos conocidos, tasas de alucinacion ni comportamiento fuera de la tarea de traduccion; al ser un modelo de 146 M de parametros, su capacidad de generar texto libre fuera de la traduccion es limitada.
- No se dispone de informacion sobre la longitud de contexto soportada, los datos de entrenamiento ni el proceso de alineacion del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se debe mantener el aviso de licencia y atribucion correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate-INT4
- Modelo base FP32: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate
- Checkpoint INT8 recomendado: https://huggingface.co/DALabCommunity/Haidass-2.0-146M-Translate-INT8
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
