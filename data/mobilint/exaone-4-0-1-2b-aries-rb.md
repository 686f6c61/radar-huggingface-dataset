# mobilint/EXAONE-4.0-1.2B-aries-rb

## Resumen

EXAONE-4.0-1.2B-aries-rb es una compilación del modelo EXAONE-4.0-1.2B de LG AI Research para la NPU aries-rb de Mobilint, publicada por mobilint. No es un modelo nuevo: es el mismo checkpoint del modelo base (commit `3abf2810673c7c0778df64a73c2d52eab32d91c4`) cuantizado a 8 bits y compilado para ejecutarse sobre el acelerador aries-rb mediante los paquetes `transformers-mblt` (0.8.0) y `vllm-mblt` (0.11.0).

El repositorio contiene los ficheros que carga el runtime de Mobilint: el binario compilado `decoder.mxq` (1,44 GB) junto con los pesos en `model.safetensors` (419 MB), tokenizador y manifiesto de runtime. La variante de compilación es `w8-s1024-c16k-cut3-all`, con anchos de bit de 8 bits en pesos y 8 o 16 bits en activaciones según la proyección.

Su relevancia es de despliegue: permite ejecutar un modelo conversacional de 1.200 millones de parámetros en hardware NPU con una retención de precisión del 94,25 % frente al modelo en coma flotante en MMLU (0,3534 frente a 0,3749). Está pensado para entornos embebidos o de borde con el runtime de Mobilint, no para inferencia genérica en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (EXAONE 4.0, compilado para NPU aries-rb) |
| Parametros totales | 1.200 millones (metadatos del Hub: 209.715.200 parámetros en los pesos del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens de secuencia máxima; caché máxima de 16.384; longitudes de caché de prefill [4096, 8192, 12288] |
| Tipos de cuantizacion | W8A8 y W8A16 según proyección (pesos a 8 bits; activaciones a 8 o 16 bits) |
| Idiomas soportados | Inglés, coreano y español |
| Licencia | `exaone-4.0` (licencia `other` heredada del modelo base) |
| Formato de pesos | `safetensors` + binario compilado `decoder.mxq` (formato propietario de Mobilint) |

Detalle de anchos de bit por proyección:

| Proyeccion | Bits de peso | Bits de activacion |
|---|---|---|
| ffn.down | 8 | 16 |
| ffn.gate | 8 | 16 |
| ffn.up | 8 | 16 |
| head | 8 | 8 |
| key | 8 | 8 |
| output | 8 | 16 |
| query | 8 | 8 |
| router | 8 | 8 |
| value | 8 | 8 |

No hay sobrescritura de ancho de bit por capa.

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo EXAONE-4.0-1.2B de LG AI Research: un transformer decoder-only de 1.200 millones de parámetros con atención estándar y tokenizador BPE (vocabulario y `merges.txt` incluidos en el repositorio). El repositorio no documenta datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO; esa información corresponde a la model card del modelo base, no incluida aquí.

La innovación técnica de esta release es la compilación para la NPU aries-rb. Se ofrecen tres modos de núcleo compilados simultáneamente (`single`, `global4`, `global8`), seleccionables mediante el campo `core_mode` de `config.json` (por defecto `global8`), con tamaños de chunk de prefill de 128, 256 y 512 respectivamente. El esquema de inferencia es `all`, el tamaño de lote del runtime es 1 y `maxCoreDataLength` es 256. La cuantización se calibró con un dataset específico publicado por mobilint (`EXAONE-4.0-1.2B_CalibrationDataset`). Las celdas de compilación `w8-s1024-c16k-cut3-all` y `w8-b16-s1024-c4k-cut3-global8` se compilaron desde el mismo NDE y producen salidas bit-exactas, por lo que comparten la puntuación de evaluación.

## Capacidades

- Generación de texto conversacional en inglés, coreano y español.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado en MMLU).
- Plantilla de chat incluida (`chat_template.jinja`) para conversaciones multi-turno.
- Ejecución en NPU aries-rb con inferencia de lote 1 y modos de núcleo configurables.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: el modelo se ejecuta sobre la NPU aries-rb con lote 1 y una ventana de 1.024 tokens, adecuado para diálogos cortos embebidos en equipos con ese acelerador.
- Clasificación y respuesta a preguntas en inglés y coreano: con una retención del 94,25 % en MMLU respecto al modelo en coma flotante, sirve para tareas de conocimiento general donde no se requiere precisión de frontera.
- Atención al cliente en español: el modelo declara soporte de español y dispone de plantilla de chat, por lo que puede gestionar conversaciones multi-turno siempre que cada turno quepa en 1.024 tokens.
- Despliegue en pipelines con vLLM: mediante `vllm-mblt==0.11.0` se integra en un servidor de inferencia compatible con la API de vLLM, restringido a lote 1 en este runtime.
- Evaluación comparativa de cuantización: el repositorio incluye la metodología y los resultados frente al modelo en coma flotante, útil para validar la pérdida de precisión de una compilación W8 en NPU.
- Prototipado de aplicaciones con `transformers`: con `transformers-mblt==0.8.0` y `trust_remote_code=True` se carga el modelo en Python para pruebas de integración antes de pasar a producción.

## Benchmarks y rendimiento

| Benchmark | Protocolo | Conjunto | Muestras | Metrica | NPU | Float | Retencion |
|---|---|---|---|---|---|---|---|
| mmlu_validation | mmlu-validation-5shot-accuracy@1 | validation/all-1531 | 1531 | Acc | 0,3534 | 0,3749 | 94,25 % |

La precisión se midió en la celda `w8-b16-s1024-c4k-cut3-global8`, bit-exacta con la celda de despliegue `w8-s1024-c16k-cut3-all`. No se han publicado resultados de otros benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint aries-rb. No hay datos de ejecución en GPU.
- Tamaño en disco: el repositorio ocupa 14,0 GB; el binario compilado `decoder.mxq` pesa 1.443.862.401 bytes y `model.safetensors` 419.430.536 bytes.
- VRAM estimada: no disponible (el destino es NPU, no GPU).
- GPU recomendadas: no aplica; el runtime `transformers-mblt` y `vllm-mblt` está orientado al acelerador aries-rb.
- Opciones de despliegue: `transformers-mblt==0.8.0` con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` o `vllm-mblt==0.11.0` con `LLM(model=..., trust_remote_code=True)`.
- Latencia y throughput: no disponibles. El runtime fija lote 1, `maxSequenceLength` 1.024 y `maxCacheLength` 16.384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mobilint/EXAONE-4.0-1.2B-aries-rb | 1,2 B | 1.024 tokens (secuencia) | exaone-4.0 | Hugging Face, runtime Mobilint |
| LGAI-EXAONE/EXAONE-4.0-1.2B | 1,2 B | no disponible en esta ficha | exaone-4.0 | Hugging Face, transformers genérico |
| Otros modelos de ~1 B | no disponible | no disponible | no disponible | no disponible |

La comparación directa relevante es con el modelo base: misma arquitectura y licencia, pero el base se ejecuta en frameworks estándar y esta release está compilada y cuantizada para aries-rb, con una retención del 94,25 % en MMLU.

## Limitaciones y advertencias

- Ventana de secuencia limitada a 1.024 tokens: las entradas más largas no se admiten aunque la caché máxima sea de 16.384.
- Pérdida de precisión por cuantización: 0,3534 frente a 0,3749 en MMLU (retención del 94,25 %); no hay datos de otras tareas.
- Dependencia de hardware y software propietarios: requiere NPU aries-rb y los paquetes `transformers-mblt` y `vllm-mblt`, con `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Lote 1 en el runtime: no está pensado para servir cargas concurrentes.
- Licencia `exaone-4.0` (etiqueta `other`): las condiciones de uso comercial deben consultarse en el enlace de licencia del modelo base; este repositorio no concede derechos adicionales.
- Idiomas declarados: inglés, coreano y español; no hay evaluación publicada de calidad por idioma.
- Riesgo de alucinación y sesgos: no hay información específica en la documentación proporcionada.
- El repositorio tiene 852 descargas y 0 likes; es una release reciente (creada el 9 de diciembre de 2025) con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mobilint/EXAONE-4.0-1.2B-aries-rb
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Licencia: https://huggingface.co/LGAI-EXAONE/EXAONE-4.0-1.2B
- Dataset de calibración: https://huggingface.co/datasets/mobilint/EXAONE-4.0-1.2B_CalibrationDataset/tree/33fbee691ee9eecbac320fd8ca7db6079eca45ca
- Checkpoint del modelo base: `LGAI-EXAONE/EXAONE-4.0-1.2B@3abf2810673c7c0778df64a73c2d52eab32d91c4`
