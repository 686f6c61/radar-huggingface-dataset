# client-onnx-hub/opus-mt-zh-en

## Resumen

`client-onnx-hub/opus-mt-zh-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-zh-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de chino a inglés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un servidor Python.

El repositorio incluye variantes cuantizadas en precisión `q8` (INT8, pensada para WASM/CPU) y `fp16` (para WebGPU), junto con el `tokenizer.json` necesario para el pipeline de traducción. El tamaño total del repositorio es de aproximadamente 0,4 GB. Este paquete es relevante para desarrolladores que necesitan traducción zh-en de baja latencia en el cliente, sin depender de APIs externas ni de infraestructura de servidor.

La arquitectura subyacente es Marian, un transformer encoder-decoder especializado en traducción automática neuronal. La licencia es CC-BY-4.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | chino a ingles (zh-en) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-zh-en` emplea la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal. Marian es la arquitectura utilizada en la familia OPUS-MT de Helsinki-NLP, entrenada sobre datos paralelos del corpus OPUS. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La modificación introducida en este repositorio consiste en la exportación a formato ONNX, la fusión y deduplicación de grafos del decoder (cuando aplica) y la cuantización para inferencia en el cliente. Se ofrecen dos variantes de precisión: `q8` (INT8) orientada a ejecución en WASM/CPU y `fp16` orientada a WebGPU. Los pesos originales en PyTorch permanecen en el repositorio upstream; este paquete solo replica los artefactos de runtime ONNX y los ficheros del tokenizador.

## Capacidades

- Traducción automática de chino a inglés (text2text-generation).
- Ejecución en el cliente mediante Transformers.js, tanto en navegador (WASM/WebGPU) como en Node.js.
- Soporte de dos variantes de precisión: `q8` para CPU/WASM y `fp16` para WebGPU.
- Pipeline de traducción integrado en la librería `transformers.js`.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Traducción en el navegador sin servidor: integrar el modelo en una aplicación web para traducir texto chino a inglés directamente en el cliente mediante Transformers.js y WebGPU, eliminando la necesidad de enviar datos a una API externa.
- Procesamiento de documentos en local: traducir ficheros de texto o subtítulos en un entorno Node.js con la variante `q8` para CPU, útil en pipelines de preprocesamiento de datos multilingües.
- Extensiones de navegador: añadir traducción zh-en bajo demanda en páginas web sin depender de servicios cloud, usando la variante `fp16` con WebGPU cuando esté disponible.
- Aplicaciones de privacidad: traducir contenido sensible (mensajes, documentos internos) sin salir del dispositivo del usuario, aprovechando la inferencia local.
- Prototipado rápido de pipelines de traducción: usar el paquete ONNX para validar flujos de traducción en entornos JavaScript antes de escalar a un servicio de servidor.
- Educación y demos interactivas: ejecutar demos de traducción en vivo en entornos sin backend, por ejemplo en cuadernos o páginas estáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` debería caber en menos de 1 GB de memoria y la `fp16` en torno a 0,5-1 GB.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU; la `q8` para WASM/CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con soporte WebGPU o en CPU mediante WASM, dado el tamaño reducido del modelo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también es compatible con runtime ONNX estándar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-zh-en | no disponible | no disponible | cc-by-4.0 | ONNX (q8, fp16) | Hugging Face |
| Helsinki-NLP/opus-mt-zh-en | no disponible | no disponible | cc-by-4.0 | PyTorch | Hugging Face |
| Helsinki-NLP/opus-mt-en-zh | no disponible | no disponible | cc-by-4.0 | PyTorch | Hugging Face (dirección inversa) |
| Otros modelos Marian OPUS-MT | no disponible | no disponible | cc-by-4.0 | PyTorch/ONNX | Hugging Face |

La diferencia principal frente al modelo upstream es el formato ONNX y la cuantización para inferencia en cliente; el modelo en-zh es la dirección inversa y no es directamente comparable para la tarea zh-en.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica; al ser un modelo entrenado sobre corpus OPUS, puede heredar sesgos de los datos paralelos.
- Riesgo de alucinación: en traducción automática, el riesgo se manifiesta como traducciones incorrectas o inventadas en segmentos ambiguos o de dominio especializado.
- Limitaciones de contexto o idioma: el modelo solo cubre chino a inglés; no se dispone de la longitud máxima de contexto.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario mantener la atribución al modelo upstream y al autor original.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad; conviene verificar la calidad de las variantes cuantizadas antes de usarlas en producción. Los pesos originales están en el repositorio upstream y este paquete solo contiene artefactos ONNX y tokenizador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-zh-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Librería Transformers.js: https://github.com/huggingface/transformers.js
