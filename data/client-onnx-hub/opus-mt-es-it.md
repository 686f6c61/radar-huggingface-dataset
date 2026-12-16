# client-onnx-hub/opus-mt-es-it

## Resumen

`client-onnx-hub/opus-mt-es-it` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-es-it`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. Se trata de un modelo seq2seq de la familia MarianNMT especializado en traducción directa de español a italiano, empaquetado específicamente para su ejecución en el navegador y en entornos cliente mediante la librería Transformers.js de Hugging Face.

El modelo resuelve la necesidad de traducción neuronal de calidad en entornos sin GPU de servidor, ofreciendo variantes cuantizadas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU) que reducen el tamaño del repositorio a unos 0,4 GB. Su relevancia radica en que permite integrar traducción es-it directamente en aplicaciones web, extensiones de navegador o dispositivos con recursos limitados sin depender de APIs externas ni de infraestructura de inferencia dedicada.

La arquitectura es un transformer encoder-decoder de tipo Marian, con licencia Apache 2.0 y soporte para el pipeline `translation` de Transformers.js. No se dispone de datos detallados sobre número de parámetros, longitud de contexto o composición del corpus de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (MarianNMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`) para WASM/CPU, FP16 (`fp16`) para WebGPU |
| Idiomas soportados | espanol e italiano (par de traduccion es-it) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-es-it`, un sistema de traducción neuronal de la familia MarianNMT. Marian utiliza una arquitectura transformer estándar encoder-decoder con atención multi-cabeza, optimizada para tareas de traducción automática y entrenada sobre corpus paralelos del proyecto OPUS. La exportación a ONNX realizada por `client-onnx-hub` mantiene la topología del modelo original, con grafos de decoder fusionados y deduplicados cuando corresponde, y añade variantes cuantizadas para inferencia en cliente.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO. El modelo original de Helsinki-NLP se entrenó con el pipeline estándar de Marian, que típicamente incluye normalización de texto, tokenización BPE/SentencePiece y entrenamiento supervisado sobre corpus paralelos. La innovación principal de esta ficha concreta es el empaquetado para Transformers.js, que permite ejecutar el modelo íntegramente en el navegador con WebAssembly o WebGPU.

## Capacidades

- Traducción automática directa de español a italiano.
- Ejecución en navegador mediante Transformers.js (`@huggingface/transformers`).
- Inferencia en CPU vía WASM con la variante cuantizada `q8` (INT8).
- Inferencia acelerada en GPU vía WebGPU con la variante `fp16`.
- Integración con el pipeline `translation` de la librería Transformers.js.
- Funcionamiento offline una vez descargado el modelo en el cliente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Traducción en aplicaciones web sin backend: integrar el modelo con Transformers.js para traducir texto de español a italiano directamente en el navegador del usuario, eliminando la necesidad de enviar datos a un servidor y reduciendo la latencia de red.
- Extensiones de navegador para lectura bilingüe: traducir párrafos seleccionados o contenido de páginas web en tiempo real usando la variante `q8` en WASM, adecuada para entornos donde WebGPU no está disponible.
- Privacidad en traducción de documentos sensibles: al ejecutarse en cliente, el contenido no sale del dispositivo, lo que resulta adecuado para documentos internos, comunicaciones personales o datos sujetos a normativa de protección de datos.
- Traducción en aplicaciones de escritorio Electron o Tauri: el formato ONNX y la compatibilidad con Transformers.js permiten empaquetar el modelo en aplicaciones de escritorio multiplataforma con inferencia local.
- Prototipado rápido de pipelines de traducción: para desarrolladores que quieren validar un flujo es-it en un entorno JavaScript/TypeScript sin montar infraestructura de servidor ni gestionar dependencias de Python.
- Traducción en dispositivos con recursos limitados: la variante `q8` reduce el peso a un tamaño manejable (repo de 0,4 GB) para su uso en equipos sin GPU dedicada o en entornos embebidos con WebAssembly.
- Educación y demos interactivas: integración en tutoriales o demos web que ilustran conceptos de traducción neuronal sin requerir backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, lo que da una cota superior aproximada del espacio en disco y memoria necesario para cargar los pesos.
- GPU recomendadas: cualquier GPU compatible con WebGPU para la variante `fp16`; para la variante `q8` no se requiere GPU, funciona en CPU vía WASM.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte WebGPU (incluidas integradas modernas), dado el tamaño reducido del modelo.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; el formato ONNX también permite su uso con ONNX Runtime en otros entornos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| client-onnx-hub/opus-mt-es-it | no disponible | no disponible | Apache 2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-es-it | no disponible | no disponible | Apache 2.0 | PyTorch (Hugging Face) |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | Apache 2.0 | PyTorch (Hugging Face) |
| Otros modelos Marian es-it | no disponible | no disponible | variable | variable |

La comparativa se limita al modelo upstream y a otros modelos de la familia OPUS/Marian, ya que no se dispone de datos de benchmarks ni de parámetros para establecer comparaciones cuantitativas con alternativas como NLLB, M2M-100 o modelos comerciales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; los modelos Marian entrenados sobre corpus OPUS pueden heredar sesgos de los datos paralelos de origen.
- Riesgo de alucinación: presente en modelos de traducción neuronal, especialmente con entradas ambiguas, fuera de dominio o con errores tipográficos.
- Limitaciones de contexto o idioma: el modelo está especializado únicamente en el par es-it; no soporta otros idiomas ni direcciones de traducción. La longitud máxima de secuencia no está documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; se recomienda revisar el repositorio upstream para los términos completos.
- Caveats para producción: el modelo se distribuye como exportación ONNX sin garantías de mantenimiento (0 descargas y 0 likes en el momento de la ficha); conviene validar la calidad de traducción en el dominio concreto antes de desplegarlo. La cuantización `q8` puede introducir una ligera pérdida de calidad frente a `fp16` o a los pesos originales en PyTorch.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-es-it
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-es-it
- Librería Transformers.js: https://www.npmjs.com/package/@huggingface/transformers
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
- Proyecto OPUS: https://opus.nlpl.eu/
- MarianNMT: https://marian-nmt.github.io/
