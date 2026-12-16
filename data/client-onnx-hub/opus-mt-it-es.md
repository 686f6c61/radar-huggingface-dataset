# client-onnx-hub/opus-mt-it-es

## Resumen

`client-onnx-hub/opus-mt-it-es` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-it-es`, desarrollado originalmente por el grupo de investigación Helsinki-NLP y empaquetado por el usuario `client-onnx-hub` para su uso con Transformers.js (`@huggingface/transformers`). El modelo realiza traducción de texto italiano a español mediante una arquitectura Marian, un transformer encoder-decoder de tipo seq2seq entrenado específicamente para tareas de traducción.

La relevancia de esta ficha radica en su orientación a inferencia en el cliente: el repositorio incluye variantes cuantizadas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU) junto con el `tokenizer.json`, lo que permite ejecutar la traducción directamente en el navegador o en entornos Node.js sin necesidad de servidor. El repo ocupa aproximadamente 0,4 GB e incluye únicamente los artefactos de runtime ONNX y el tokenizador; los pesos originales en PyTorch permanecen en el repositorio upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU) y fp16 (WebGPU) |
| Idiomas soportados | italiano (origen) y español (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-it-es`, un modelo Marian de traducción neuronal. Marian emplea una arquitectura transformer estándar encoder-decoder con atención completa, diseñada específicamente para traducción automática y entrenada sobre corpus paralelos multilingües del proyecto OPUS. El modelo está especializado en el par de idiomas italiano-español.

La versión aquí descrita no ha sido reentrenada: es una exportación a ONNX del modelo original, con grafos del decoder fusionados y deduplicados cuando ha sido aplicable, y cuantizada para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo upstream.

## Capacidades

- Traducción de texto italiano a español, tarea principal del modelo.
- Inferencia en navegador y en Node.js mediante Transformers.js, sin backend de servidor.
- Ejecución en CPU/WASM con la variante `q8` y en WebGPU con la variante `fp16`.
- Soporte de tokenización integrada mediante `tokenizer.json`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Traducción en el navegador de contenido italiano a español sin enviar datos a un servidor: útil para aplicaciones web que deben traducir texto introducido por el usuario manteniendo la privacidad.
- Traducción de documentación técnica o páginas web italianas dentro de una extensión de navegador o plugin de cliente, aprovechando la variante `q8` para entornos CPU/WASM.
- Localización de contenido generado por usuarios en aplicaciones web con WebGPU, usando la variante `fp16` para mayor precisión cuando el dispositivo lo permite.
- Procesamiento por lotes en Node.js de ficheros de texto italiano a español en pipelines ligeros sin infraestructura de servidor.
- Traducción offline en aplicaciones de escritorio basadas en Electron con Transformers.js, donde no se requiere conexión a red.
- Prototipado rápido de funcionalidades de traducción en front-end sin necesidad de desplegar un servicio de inferencia dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo completo ocupa 0,4 GB, por lo que la variante `q8` es apta para entornos con poca memoria y la `fp16` para GPU con WebGPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la variante `fp16`; la variante `q8` funciona en CPU mediante WASM.
- Cabe en GPU de consumo: sí, al tratarse de un modelo de traducción de tamaño contenido y cuantizado.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; el repositorio upstream `Helsinki-NLP/opus-mt-it-es` puede ejecutarse con frameworks PyTorch/Transformers si se necesitan los pesos originales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-it-es | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-it-es | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-es-it (dirección inversa) | no disponible | no disponible | apache-2.0 | PyTorch |
| Modelos NLLB de Meta para it-es | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream y a la dirección inversa del mismo par; no se dispone de datos numéricos de parámetros ni de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Es un modelo especializado únicamente en italiano a español; no soporta otras direcciones ni otros idiomas.
- Al ser una exportación cuantizada, puede existir una ligera pérdida de calidad respecto a los pesos originales en PyTorch, especialmente en la variante `q8`.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación cualitativa en la documentación proporcionada.
- La licencia apache-2.0 permite uso comercial, pero conviene consultar el repositorio upstream para la atribución completa y los términos aplicables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No incluye pesos PyTorch; para entrenamiento o fine-tuning debe acudirse al modelo upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-it-es
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-it-es
- Librería Transformers.js: https://github.com/huggingface/transformers.js
