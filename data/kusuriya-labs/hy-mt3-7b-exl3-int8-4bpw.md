# kusuriya-labs/Hy-MT3-7B-EXL3-INT8-4bpw

## Resumen

Hy-MT3-7B-EXL3-INT8-4bpw es una cuantizacion del modelo de traduccion tencent/Hy-MT3-7B, publicada por kusuriya-labs. El modelo base es un transformer denso de la familia Hunyuan (arquitectura `hunyuan_v1_dense`) orientado a traduccion automatica, y esta derivada aplica cuantizacion EXL3-INT8 con 4.0 bits por peso en el decoder y 6 bits en la cabeza de salida, reduciendo el peso de los safetensors a aproximadamente 4,94 GB.

La particularidad de esta ficha es que el formato EXL3-INT8 con multiplicador mul24 (`0x00DCD12D`) no es compatible con Transformers, vLLM ni ExLlamaV3 de forma directa: requiere el motor de inferencia Shelf, desarrollado por el mismo autor y orientado a GPUs AMD RDNA4 sobre ROCm. Ademas, el tensor `embed_tokens` viene pre-cuantizado en formato `int8_w32_fp16_g32` (grupo de 32, escalas FP16), lo que reduce el repositorio en unos 469 MiB.

Es relevante para quienes despliegan traduccion automatica en hardware AMD consumer o profesional con ROCm y necesitan un modelo compacto de ~2,49 mil millones de parametros reales en safetensors. La licencia Apache-2.0 heredada del modelo base facilita el uso comercial, aunque la dependencia de un runtime especifico limita la portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia Hunyuan (`hunyuan_v1_dense`) |
| Parametros totales | 2.486.237.312 (segun safetensors) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-INT8, 4.0 bpw en decoder, 6 bits en head, `embed_tokens` en `int8_w32_fp16_g32` (grupo 32, escalas FP16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3-INT8, mul24 `0x00DCD12D`); tamano total 4.939.777.987 bytes |

## Arquitectura y entrenamiento

El modelo base tencent/Hy-MT3-7B emplea la arquitectura `hunyuan_v1_dense`, un transformer denso de la familia Hunyuan de Tencent orientado a traduccion. Esta derivada no reentrena el modelo: aplica cuantizacion post-entrenamiento con el formato EXL3-INT8, calibrada con 250 filas y 2048 columnas, y fija el decoder en 4.0 bits por peso con `head_bits` de 6 y `out_scales` siempre activos.

La innovacion tecnica de esta publicacion es el uso del multiplicador mul24 `0x00DCD12D` propio del formato EXL3-INT8 de Shelf, junto con la pre-cuantizacion del tensor de embeddings en `int8_w32_fp16_g32`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Traduccion automatica: es la tarea declarada del pipeline (`translation`) y la funcion principal del modelo base.
- Generacion de texto multilingue: el modelo base esta orientado a traduccion entre idiomas, aunque la lista concreta de idiomas no esta disponible.
- Inferencia cuantizada en hardware AMD: el formato EXL3-INT8 esta pensado para GPUs RDNA4 sobre ROCm mediante Shelf.
- Reduccion de huella de memoria: los 4.0 bpw del decoder y los embeddings en int8 permiten ejecutar el modelo con menos VRAM que la version en precision completa.
- No se ha documentado soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Traduccion de documentacion tecnica: el modelo puede traducir manuales y articulos largos por fragmentos, aprovechando su naturaleza de traduccion dedicada y su licencia Apache-2.0 para uso interno o comercial.
- Localizacion de interfaces de producto: integrado en un pipeline que envia cadenas de texto a traducir y recibe la salida, con la ventaja de un modelo compacto que cabe en GPUs AMD de gama media.
- Traduccion por lotes en servidores ROCm: al requerir Shelf sobre RDNA4, encaja en infraestructura AMD existente donde no se quiere depender de CUDA.
- Prototipado de sistemas de traduccion en estaciones de trabajo: el tamano de repo de 9,4 GB y los ~4,94 GB de pesos permiten desplegarlo en un equipo local con GPU AMD compatible.
- Generacion de subtitulos multilingues: traduccion de transcripciones segmento a segmento en un flujo de post-procesado.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la perdida de calidad de EXL3-INT8 4bpw frente al modelo base en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los safetensors ocupan 4.939.777.987 bytes (~4,6 GiB), por lo que la inferencia requiere al menos unos 5-6 GiB de VRAM para pesos, mas memoria para cache KV y activaciones (cantidad no disponible).
- GPU recomendadas: GPUs AMD RDNA4 con soporte ROCm, ya que el formato EXL3-INT8 con mul24 solo lo carga el motor Shelf.
- GPU consumer: no se dispone de lista oficial de GPUs verificadas; la familia RDNA4 incluye modelos de consumo, pero no hay confirmacion de compatibilidad concreta en la informacion disponible.
- Opciones de despliegue: Shelf (kusuriya-labs/shelf) en version `main` (`255e8dfc`) o posterior. Transformers, vLLM y ExLlamaV3 no pueden cargar este formato directamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| Hy-MT3-7B-EXL3-INT8-4bpw | 2.486.237.312 (safetensors) | No disponible | EXL3-INT8 4bpw | Apache-2.0 | Shelf (ROCm/RDNA4) |
| tencent/Hy-MT3-7B (base) | No disponible en la informacion | No disponible | safetensors originales | Apache-2.0 | Transformers, vLLM, etc. |
| Otras cuantizaciones del mismo base | No disponible | No disponible | No disponible | Apache-2.0 | No disponible |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Portabilidad muy limitada: el formato EXL3-INT8 con mul24 no se carga en Transformers, vLLM ni ExLlamaV3; solo Shelf lo soporta.
- Dependencia de hardware AMD RDNA4 y ROCm: no es ejecutable en GPUs NVIDIA ni en CPU con los runtimes habituales.
- La cuantizacion a 4.0 bpw puede degradar la calidad de traduccion respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esa perdida.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas cubiertos; conviene validar la calidad por par de idiomas antes de usarlo en produccion.
- El repositorio incluye `LICENSE.txt` y `SOURCE_MODEL_CARD.md` del modelo original; es responsabilidad del usuario revisar las condiciones de la licencia Apache-2.0 y cualquier restriccion adicional del modelo base.
- El numero de descargas (43) y de likes (0) es bajo, por lo que la validacion comunitaria es escasa.
- La model card esta parcialmente en japones e ingles; la documentacion en castellano no esta disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kusuriya-labs/Hy-MT3-7B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Motor de inferencia Shelf: https://github.com/kusuriya-labs/shelf
