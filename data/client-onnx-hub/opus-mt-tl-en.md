# client-onnx-hub/opus-mt-tl-en

## Resumen

`client-onnx-hub/opus-mt-tl-en` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-tl-en`, un transformer Marian entrenado para traducir de tagalo (tl) a inglés (en). El modelo original lo desarrolla el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS, y esta variante la publica el repositorio `client-onnx-hub` empaquetada específicamente para su uso con Transformers.js y `@huggingface/transformers` en entornos cliente (navegador o Node.js).

La relevancia de esta ficha radica en que permite ejecutar traducción neuronal directamente en el cliente, sin backend GPU, gracias a la inclusión de variantes cuantizadas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU). El repositorio ocupa unos 0,4 GB e incluye el layout `onnx/` y el `tokenizer.json` necesarios para la librería. No se trata de un modelo nuevo: es un artefacto de despliegue derivado del modelo upstream, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8, WASM/CPU) y fp16 (WebGPU) |
| Idiomas soportados | tagalo (tl) como origen, ingles (en) como destino |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo upstream es un transformer encoder-decoder de la familia Marian, la arquitectura usada por Helsinki-NLP para sus modelos OPUS-MT de traducción automática neuronal. Esta variante no ha sido reentrenada: el autor ha exportado los pesos originales a ONNX, ha fusionado y deduplicado los grafos del decoder cuando ha sido aplicable y ha cuantizado el modelo para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta réplica no los detalla y remite al repositorio upstream.

La innovación técnica de esta ficha es de despliegue, no de modelado: separar las precisiones `q8` y `fp16` permite elegir entre ejecución en CPU/WASM (INT8, menor huella y compatible con navegadores sin aceleración) y ejecución en WebGPU (FP16, mayor precisión y rendimiento en GPU del cliente).

## Capacidades

- Traducción de texto de tagalo a inglés, tarea única para la que fue entrenado el modelo.
- Generación seq2seq con tokenización propia incluida (`tokenizer.json`).
- Ejecución en navegador y en Node.js mediante Transformers.js.
- Inferencia en CPU/WASM (variante `q8`) y en WebGPU (variante `fp16`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento, visión ni audio.
- Capacidad multilingüe limitada al par tl-en; no se ha documentado soporte para otros idiomas.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo con Transformers.js en una web para traducir texto tagalo a inglés en local, evitando enviar contenido a un servidor y reduciendo costes de infraestructura.
- Extensión o plugin de navegador para lectura: traducir al vuelo reseñas, comentarios o artículos en tagalo mientras el usuario navega, aprovechando la variante `q8` para no depender de GPU.
- Preprocesado en pipelines de datos: normalizar corpus en tagalo a inglés antes de alimentar un sistema de búsqueda o de análisis, ejecutando la traducción en el propio entorno de procesamiento con ONNX Runtime.
- Aplicaciones de mensajería o chat en cliente: traducir mensajes entrantes en tagalo a inglés en una app web o de escritorio con Electron, usando `fp16` en WebGPU para menor latencia.
- Herramientas de accesibilidad y educación: asistir a estudiantes o usuarios que reciben material en tagalo con una traducción inmediata y offline, sin depender de APIs externas.
- Prototipado y demos: validar rápidamente una funcionalidad de traducción tl-en en una demo web estática (por ejemplo, Hugging Face Spaces o GitHub Pages) sin desplegar servidores de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,4 GB, por lo que la huella en memoria de cada variante es del orden de cientos de MB.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, ejecutable en GPUs integradas y dedicadas de consumo.
- Cabe en GPU de consumo: sí, al tratarse de un modelo Marian de traducción de tamaño moderado; no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; ONNX Runtime; cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-tl-en | no disponible | no disponible | Traducción tl→en | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-tl-en | no disponible | no disponible | Traducción tl→en | apache-2.0 | PyTorch (upstream) |
| Helsinki-NLP/opus-mt-en-tl | no disponible | no disponible | Traducción en→tl | apache-2.0 | PyTorch (dirección inversa) |
| Otros modelos OPUS-MT tl-* | no disponible | no disponible | Traducción desde tagalo a otros idiomas | apache-2.0 | PyTorch / ONNX según réplica |

La comparativa se limita a variantes del mismo modelo y a la dirección inversa del par, ya que no se dispone de datos de parámetros, contexto ni benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es una réplica de despliegue: cualquier mejora o corrección debe venir del modelo upstream `Helsinki-NLP/opus-mt-tl-en`.
- Solo traduce de tagalo a inglés; no es un modelo multilingüe general ni admite instrucciones.
- Riesgo de alucinación y errores de traducción inherente a los modelos NMT, especialmente en textos largos, dominios especializados o con jerga.
- No se ha documentado la longitud máxima de secuencia; textos muy largos pueden requerir troceado manual.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la atribución y términos del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de uso en producción.
- No se ofrecen métricas de calidad (BLEU, chrF) en esta ficha; deben consultarse en el repositorio upstream.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tl-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-tl-en
- Librería Transformers.js: https://github.com/huggingface/transformers.js
- Paquete npm: https://www.npmjs.com/package/@huggingface/transformers
