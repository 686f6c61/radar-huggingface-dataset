# client-onnx-hub/opus-mt-en-ur

## Resumen

`client-onnx-hub/opus-mt-en-ur` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-ur`, orientada a su uso con Transformers.js (`@huggingface/transformers`) en entornos cliente (navegador y Node.js). Se trata de un modelo Marian de traducción inglés → urdu, empaquetado con el layout `onnx/` y los ficheros de tokenizador necesarios para ejecución en el propio dispositivo.

El modelo base pertenece a la familia OPUS-MT de Helsinki-NLP, ampliamente utilizada como referencia open source para traducción neuronal de bajo coste computacional. Esta réplica no aporta pesos nuevos: replica los artefactos de runtime ONNX y el tokenizador, e incluye dos variantes de precisión (`q8` en INT8 para CPU/WASM y `fp16` para WebGPU).

Su relevancia radica en que permite integrar traducción inglés–urdu en aplicaciones web sin servidor, con un tamaño de repositorio de 0,4 GB y licencia Apache 2.0. La model card no documenta idiomas soportados ni métricas de calidad; toda la información sobre rendimiento debe remitirse al modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8, para WASM/CPU) y `fp16` (para WebGPU) |
| Idiomas soportados | no disponible en la model card; por el identificador del modelo, inglés → urdu |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, heredado de `Helsinki-NLP/opus-mt-en-ur`. No se dispone de datos sobre el número de parámetros, el volumen de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO; esa información no está recogida en la model card de esta réplica.

Las modificaciones introducidas respecto al modelo upstream consisten en la exportación a ONNX, la fusión y deduplicación de grafos del decodificador cuando procede, y la cuantización para inferencia en cliente. La variante `q8` está pensada para ejecución en WASM/CPU y la `fp16` para aceleración por WebGPU. Los pesos originales en PyTorch permanecen en el repositorio upstream.

## Capacidades

- Traducción automática de texto de inglés a urdu.
- Inferencia en el cliente mediante Transformers.js, sin necesidad de backend.
- Ejecución en navegador (WASM/CPU con `q8`) y con aceleración WebGPU (`fp16`).
- Integración en pipelines de `@huggingface/transformers` mediante el pipeline `translation`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en el navegador de contenidos web: el modelo puede traducir textos de interfaz o artículos de inglés a urdu directamente en el cliente con la variante `q8`, evitando enviar datos a un servidor.
- Aplicaciones de mensajería o chat con soporte multilingüe: integrado vía Transformers.js, permite traducir mensajes entrantes en inglés a urdu en tiempo real en el dispositivo del usuario.
- Formularios y atención al ciudadano: traducción de instrucciones y avisos administrativos en inglés a urdu en portales web, con despliegue estático y sin coste de servidor.
- Extensiones de navegador: traducción bajo demanda de fragmentos seleccionados en inglés a urdu usando WebGPU cuando esté disponible (`fp16`) y WASM como respaldo (`q8`).
- Procesamiento por lotes en Node.js: traducción de ficheros de documentación o catálogos en inglés a urdu en pipelines locales con `@huggingface/transformers`.
- Prototipado y evaluación de traducción de bajo coste: uso como línea base ligera para comparar calidad de traducción inglés–urdu antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la huella en memoria es reducida en ambas variantes.
- GPU recomendadas: no se especifican; la variante `fp16` está orientada a WebGPU, por lo que cualquier GPU con soporte WebGPU es candidata.
- GPU de consumo: el modelo es lo suficientemente pequeño para ejecutarse en GPUs de consumo y en CPU mediante WASM con la variante `q8`.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-ur` | no disponible | no disponible | Apache 2.0 | ONNX (q8, fp16) + tokenizer | Hugging Face, Transformers.js |
| `Helsinki-NLP/opus-mt-en-ur` | no disponible | no disponible | Apache 2.0 | PyTorch (upstream) | Hugging Face |
| Otros modelos OPUS-MT en-ur | no disponible | no disponible | Apache 2.0 | varía | Hugging Face |

La comparativa se limita al modelo upstream y a la familia OPUS-MT, ya que no se dispone de datos de parámetros, contexto ni benchmarks del resto de alternativas en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasas de alucinación ni limitaciones específicas de idioma o contexto.
- Solo se cubre la dirección inglés → urdu; no se indica soporte para la dirección inversa ni para otros idiomas.
- Al ser una exportación cuantizada, la variante `q8` puede presentar pérdida de calidad frente a los pesos originales en PyTorch.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream `Helsinki-NLP/opus-mt-en-ur`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación en producción.
- No se documentan requisitos de versión mínima de Transformers.js ni de WebGPU para las variantes incluidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-ur
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-ur
