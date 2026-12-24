# Gabriel/diffu-nemotron-parse-htr

## Resumen

`Gabriel/diffu-nemotron-parse-htr` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) especializado en paginas completas de registros de archivo suecos. Es un ajuste fino de NVIDIA Nemotron 3.5 Parse (0,63 B parametros) realizado por el usuario Gabriel dentro del proyecto diffu, y no se trata de una publicacion oficial de NVIDIA.

El modelo recibe una imagen RGB de una pagina y devuelve su texto en orden de lectura, acompanado de cuadro delimitador (*bounding box*) y clase para cada bloque de contenido. Resuelve el problema de digitalizar fondos historicos manuscritos: sobre 172 paginas de texto corrido del conjunto de prueba reporta un 3,73 % de tasa de error de caracteres (CER), y un 4,55 % sobre 974 paginas de 5 volumenes no vistos en entrenamiento.

Su relevancia actual radica en que es desplegable tanto en Transformers como en vLLM, incluye un modelo borrador para decodificacion especulativa (`dflash2/`) y una exportacion ONNX en float16 de 1,4 GB, ademas de paquetes para navegador con WebGPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo multimodal tipo decoder (nemotron_parse), fine-tune de nvidia/Nemotron-3.5-Parse; requiere `trust_remote_code` y codigo personalizado |
| Parametros totales | 630.800.504 (metadatos del Hub; ~0,63 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX en float16 (1,4 GB); soporte bfloat16 en Transformers; otras cuantizaciones no disponibles |
| Idiomas soportados | sueco (sv) |
| Licencia | openmdw-1.1 (etiqueta `license: other`) |
| Formato de pesos | safetensors en el repositorio Transformer; exportacion ONNX; tamano del repo 8,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA Nemotron 3.5 Parse, un modelo decoder multimodal de unos 0,63 B parametros orientado a lectura de documentos, y anade una cabeza de prediccion de cajas delimitadoras y clases de bloque junto a la salida en Markdown. El autor lo describe como el lector de paginas del proyecto diffu y lo ha ajustado especificamente sobre registros manuscritos de archivo suecos; no se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

Como innovacion tecnica destacable, el repositorio incluye un modelo borrador (`dflash2/`) para decodificacion especulativa, una exportacion ONNX float16 y paquetes ONNX para WebGPU (onnxruntime-web). El despliegue en vLLM incorpora salvaguardas contra repeticion de texto (procesadores de logits `NoRepeatNGram` y `RepetitionStop`, y un middleware `DropRepeatedBlocks`), junto con la regla de generacion `no_repeat_ngram_size=10`.

## Capacidades

- Reconocimiento de texto manuscrito sobre paginas completas en sueco, con salida en orden de lectura.
- Deteccion de bloques con cuadro delimitador y clase por bloque (texto corrido, listas, tablas), con salida Markdown.
- Prompt fijo de tarea: `</s><s><predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`.
- Pipeline `image-text-to-text` (una imagen por pagina, en RGB).
- Compatibilidad de despliegue en Transformers y en vLLM (con soporte nativo de Nemotron 3.5 Parse en builds recientes).
- Decodificacion especulativa mediante modelo borrador incluido en `dflash2/`.
- Exportacion ONNX y ejecucion en navegador via WebGPU.
- Capacidades de tool calling, agentes o razonamiento multi-paso no disponibles: el modelo esta especializado exclusivamente en lectura de paginas.

## Casos de uso

- Digitalizacion masiva de fondos historicos suecos: se procesa una imagen de pagina por peticion y se obtiene texto con cajas y clases, lo que permite reconstruir paginas completas y alimentar indices de busqueda.
- Extraccion de datos de registros de archivo con tablas y listas: la clasificacion por bloque y el Markdown de salida facilitan separar inventarios y cuadros del texto corrido para su post-procesado.
- Archivos y bibliotecas con fondos manuscritos no catalogados: el CER de ~3,7-4,5 % sobre paginas de texto corrido lo hace util como primera pasada antes de revision humana.
- Procesamiento por lotes en servidor con vLLM: el modelo se sirve con procesadores de logits y middleware para evitar repeticiones en listas largas, adecuado para digitalizar volumenes enteros.
- Revision asistida de transcripciones: las cajas delimitadoras por bloque permiten mostrar al revisor la region de imagen asociada a cada fragmento de texto.
- Aplicaciones en navegador sin servidor: la exportacion ONNX WebGPU permite lectura de paginas localmente en el cliente con el mismo comportamiento que la ruta CPU.
- Aceleracion de la lectura con decodificacion especulativa: el modelo borrador de `dflash2/` reduce el tiempo de generacion en despliegues con Transformers o vLLM.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| CER en texto corrido (test) | 3,73 % | 172 paginas, Transformers, `repetition_penalty` 1.0, `no_repeat_ngram_size=10`, 15 dic 2026 |
| CER en paginas no vistas (dev) | 4,55 % | 974 paginas de 5 volumenes, penalty 1.1 |
| CER en paginas no vistas sin tablas | 4,40 % | 954 paginas, penalty 1.1 |
| CER con penalty 1.1 (comparativa test) | 3,99 % / 3,74 % | 169 paginas comparadas; 1.0 mejor en 118, peor en 34 |
| CER en vLLM (texto corrido) | 3,77 % frente a 4,05 % | 172 paginas, penalty 1.0 frente a 1.1, draft de 16, 15 dic |
| CER en vLLM (dev sin tablas) | 3,99 % frente a 4,35 % | 954 paginas, penalty 1.0 frente a 1.1 |
| CER paginas con listas/tablas | 5,33 % frente a 5,23 % | 195 paginas de todo tipo, Transformers; 1.0 peor en una, se pierde ~1/3 del texto en un inventario |
| ONNX float16 | 5,20 % frente a 5,23 % | 195 paginas de test con listas y tablas, misma regla de decodificacion, 7 dic 2026 |
| Velocidad vLLM | 3,49 frente a 3,32-3,36 paginas/s | una pagina a la vez, 11 dic, vLLM 0.33, draft de 16 |

No se han publicado resultados de benchmarks genericos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Con 0,63 B parametros, la inferencia en bfloat16 requiere en torno a 1,3-1,5 GB de VRAM solo para pesos, mas la memoria de activaciones y del procesador de imagen; la exportacion ONNX float16 ocupa 1,4 GB.
- Cabe en GPUs de consumo (RTX 4090 y gamas intermedias con 8-12 GB); el autor no publica requisitos minimos oficiales.
- Despliegue en Transformers (PyTorch, `trust_remote_code`, `torchvision`, `timm`) y en vLLM para servir.
- Para vLLM se necesita una build con soporte nativo de Nemotron 3.5 Parse: el autor ha usado `0.33.0rc1.dev234` y `0.35.0rc1.dev833`, NVIDIA valido `0.32.1rc1.dev505`; la release 0.26.0 no lo incluye.
- Ejecucion en navegador mediante ONNX Runtime Web (WebGPU) con paquetes de 1,44 GB incluyendo el borrador.
- Throughput medido en vLLM: 3,32-3,49 paginas por segundo procesando una pagina a la vez (11 dic 2026); latencia exacta por pagina no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gabriel/diffu-nemotron-parse-htr | 0,63 B | no disponible | CER 3,73-4,55 % en sueco manuscrito | openmdw-1.1 | Hugging Face, Transformers/vLLM/ONNX |
| nvidia/Nemotron-3.5-Parse (base) | 0,63 B | no disponible | no disponible en la informacion | no disponible | Hugging Face oficial de NVIDIA |
| Otros modelos HTR/OCR de igual tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la unica referencia directa es el modelo base `nvidia/Nemotron-3.5-Parse`, del que este es un fino ajuste con evaluaciones especificas para sueco manuscrito.

## Limitaciones y advertencias

- Solo entrenado y evaluado en sueco; no se indica multilingue.
- No es una liberacion oficial de NVIDIA: es un ajuste fino de autor individual, sin garantias de soporte.
- En paginas con listas o tablas el CER empeora: 5,33 % con penalty 1.0 frente a 5,23 % con 1.1 sobre 195 paginas; en un inventario concreto se pierde aproximadamente un tercio del texto.
- El modelo tiende a repetirse en listas largas, por lo que las salvaguardas (`no_repeat_ngram_size=10`, procesadores de logits y middleware) son parte del uso recomendado; sin ellas la calidad baja.
- Cambios de configuracion de decodificacion alteran los resultados: los autores midieron a 1.1 antes del 15 de diciembre de 2026 y las tablas de resultados no estan reevaluadas a 1.0.
- Una unica pagina por imagen: es necesario cortar las aperturas de dos paginas por el pliegue.
- Riesgo de alucinacion y reproduccion de bloques duplicados en documentos complejos: el propio repositorio incluye `DropRepeatedBlocks` para contenerlo.
- Restricciones de licencia openmdw-1.1: incluye enlaces y condiciones especificas (`license: other`, terminos de uso de modelos abiertos) que deben revisarse antes de un uso comercial.
- Requiere `trust_remote_code` en Transformers y builds de vLLM recientes; versiones estables anteriores no soportan el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Proyecto diffu: https://github.com/Borg93/diffu2
- Documentacion del borrador dflash2: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/dflash2/README.md
- Documentacion de la exportacion ONNX: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/onnx/README.md
- Licencia: https://huggingface.co/Gabriel/diffu-nemotron-parse-htr/blob/main/LICENSE
