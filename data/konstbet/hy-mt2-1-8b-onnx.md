# konstbet/Hy-MT2-1.8B-ONNX

## Resumen

Hy-MT2-1.8B-ONNX es una conversión a formato ONNX del modelo de traducción automática tencent/Hy-MT2-1.8B, publicada por el usuario konstbet. El modelo original lo desarrolla Tencent y está especializado en traducción multilingüe, cubriendo 36 idiomas entre los que se incluyen chino, inglés, español, francés, alemán, japonés, árabe, coreano, hindi y lenguas de menor recursos como tibetano, mongol o uigur. La conversión está pensada para ejecutarse en el navegador mediante Transformers.js sobre WebGPU, lo que la convierte en una opción poco habitual para traducción local en cliente.

El paquete incluye pesos cuantizados en 4 bits (q4f16) y operadores fusionados de ONNX Runtime GenAI, con un tamaño de repositorio de 1,1 GB. Esto permite desplegar traducción neuronal de calidad razonable sin backend, directamente en el navegador del usuario, lo que resulta relevante para aplicaciones web que necesitan privacidad o funcionamiento offline. La arquitectura subyacente es un transformer denso (HunYuanDenseV1ForCausalLM) de aproximadamente 1.800 millones de parámetros.

La licencia Apache-2.0, heredada del modelo base, facilita el uso comercial. No obstante, la información pública disponible sobre el modelo original y esta conversión es limitada: no se detallan volúmenes de entrenamiento, composición del dataset ni resultados de benchmarks, por lo que varias especificaciones deben marcarse como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (HunYuanDenseV1ForCausalLM) |
| Parámetros totales | ~1.800 millones (1.8B) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int4 (q4f16) para WebGPU; el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | 36: zh, en, fr, pt, es, ja, tr, ru, ar, ko, th, it, de, vi, ms, id, tl, hi, pl, cs, nl, km, my, fa, gu, ur, te, mr, he, bn, ta, uk, bo, kk, mn, ug |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con datos externos en un único chunk); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso decoder-only de la familia HunYuan, identificado en ONNX Runtime GenAI como `HunYuanDenseV1ForCausalLM`. La conversión utiliza operadores fusionados: `GroupQueryAttention`, `RotaryEmbedding`, `SimplifiedLayerNormalization` / `SkipSimplifiedLayerNormalization`, `MatMulNBits` en 4 bits con `block_size=32` y `accuracy_level=4`, y `GatherBlockQuantized` para el embedding de tokens, con escalas en float16. La dimensión simbólica `kv_cache_dim` se fijó a la dimensión estática de cabeza (128) para permitir que Transformers.js construya la caché KV vacía en la primera pasada de decodificación, y `config.json` incluye `transformers.js_config` con `use_external_data_format` y `kv_cache_dtype` en float16.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas específicas más allá de la propia conversión a ONNX para WebGPU.

## Capacidades

- Traducción automática multilingüe entre 36 idiomas, incluyendo pares con lenguas de bajos recursos (tibetano, mongol, uigur, jemer, birmano).
- Generación de texto condicionada por instrucciones (el ejemplo de la model card usa un prompt de traducción con instrucción explícita).
- Ejecución en navegador mediante Transformers.js y WebGPU, sin backend.
- Decodificación determinista disponible (`do_sample: false`) y generación con límite de tokens (`max_new_tokens`).
- Soporte de conversaciones con estructura de mensajes (rol usuario).
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción en el navegador con privacidad: el modelo se ejecuta íntegramente en el cliente vía WebGPU, de modo que el texto del usuario no sale del dispositivo; adecuado para herramientas de traducción de documentos sensibles.
- Traducción integrada en aplicaciones web sin backend: al cargarse con Transformers.js, se puede incorporar en una SPA o extensión de navegador que traduzca contenido bajo demanda sin infraestructura de servidores.
- Traducción offline en dispositivos: una vez descargado el paquete ONNX (1,1 GB), la traducción funciona sin conexión, útil en entornos con conectividad limitada.
- Localización de contenido multilingüe: con 36 idiomas soportados, sirve para traducir interfaces, correos o documentación a mercados con lenguas poco cubiertas por otros modelos.
- Traducción de conversaciones multi-turno: el formato de mensajes permite traducir hilos de chat manteniendo el contexto de la conversación dentro de la ventana disponible.
- Prototipado rápido de pipelines de traducción: el ejemplo de la model card permite validar un flujo de traducción en pocas líneas de JavaScript antes de invertir en infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El paquete ONNX ocupa 1,1 GB en disco (cuantización int4 con escalas float16 y datos externos en un chunk).
- Requiere un navegador con soporte de WebGPU (Chrome, Edge y versiones recientes de otros navegadores basados en Chromium).
- VRAM estimada: no disponible de forma explícita; por el tamaño del paquete int4, se espera que quepa en GPUs integradas y dedicadas de gama media, pero no se confirma.
- GPU recomendadas: no disponible.
- Despliegue: Transformers.js con `device: "webgpu"` y `dtype: "q4f16"`; el modelo base podría desplegarse con otras herramientas, pero no se documenta en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Hy-MT2-1.8B-ONNX (esta ficha) | ~1.8B | no disponible | 36 | Apache-2.0 | ONNX (q4f16) |
| tencent/Hy-MT2-1.8B (base) | ~1.8B | no disponible | 36 | Apache-2.0 | safetensors |
| Alternativas de traducción de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con alternativas concretas de la misma categoría (traducción multilingüe de ~1-2B parámetros) en términos de rendimiento o benchmarks.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones de calidad de traducción en la información disponible, por lo que el rendimiento real es incierto.
- Riesgo de alucinación y de traducciones incorrectas, especialmente en pares de idiomas de bajos recursos.
- La longitud de contexto no está documentada; textos largos pueden truncarse o degradar la calidad.
- La cuantización int4 puede introducir pérdida de calidad frente al modelo base en safetensors.
- Requiere WebGPU; navegadores o dispositivos sin soporte no podrán ejecutarlo.
- Aunque la licencia Apache-2.0 permite uso comercial, conviene verificar las condiciones del modelo base original.
- El repositorio tiene pocas descargas y likes (140 y 1 en el momento de la consulta), lo que sugiere poca validación comunitaria.
- No se documentan sesgos específicos, pero al ser un modelo multilingüe entrenado con datos no especificados, pueden aparecer sesgos culturales y lingüísticos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/konstbet/Hy-MT2-1.8B-ONNX
- Modelo base: https://huggingface.co/tencent/Hy-MT2-1.8B
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- ONNX Runtime GenAI: https://github.com/microsoft/onnxruntime-genai
