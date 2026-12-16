# client-onnx-hub/opus-mt-fr-de

## Resumen

`client-onnx-hub/opus-mt-fr-de` es una exportacion a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-fr-de`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traduccion de frances a aleman mediante una arquitectura Marian transformer encoder-decoder entrenada sobre corpus paralelos de OPUS. Este repositorio no contiene pesos PyTorch originales, sino artefactos de runtime ONNX y ficheros de tokenizacion listos para ejecutarse con `@huggingface/transformers` (Transformers.js) en navegador o Node.js.

La relevancia de esta ficha radica en que permite inferencia de traduccion completamente en cliente, sin servidor, con variantes cuantizadas `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU). El tamano del repositorio es de aproximadamente 0,4 GB, lo que facilita su despliegue en entornos web y aplicaciones de escritorio. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | frances (origen) y aleman (destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`) y tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian transformer, una arquitectura seq2seq encoder-decoder disenada especificamente para traduccion automatica neuronal. Marian fue desarrollado por el grupo de Helsinki como una implementacion optimizada de transformers para tareas de traduccion, con atencion multi-cabeza estandar y mecanismos de copia/cobertura en algunas variantes. No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el entrenamiento original de los modelos OPUS-MT se basa en corpus paralelos de OPUS y tecnicas de destilacion y ajuste fino, pero estos datos no estan confirmados en la ficha disponible.

La modificacion principal de este repositorio respecto al modelo upstream consiste en la exportacion a ONNX, la fusion y deduplicacion de grafos del decoder cuando aplica, y la cuantizacion para inferencia en cliente. Se incluyen dos variantes de precision: `q8` con cuantizacion INT8 orientada a WASM y CPU, y `fp16` para aceleracion por WebGPU. No se mencionan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Traduccion de texto de frances a aleman, unica direccion soportada por este modelo.
- Generacion de texto seq2seq mediante el pipeline `translation` de Transformers.js.
- Ejecucion en navegador y en Node.js gracias al formato ONNX y al runtime de Transformers.js.
- Inferencia en CPU via WASM con la variante `q8` y en GPU via WebGPU con la variante `fp16`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No se documentan capacidades multilingues mas alla del par frances-aleman.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Traduccion en cliente web sin backend: integrar el modelo en una aplicacion web mediante Transformers.js para traducir texto de frances a aleman directamente en el navegador del usuario, evitando enviar datos a un servidor y reduciendo la latencia de red.
- Extension de navegador para traduccion de paginas: usar la variante `q8` en WASM para traducir fragmentos de texto en tiempo real dentro de una extension, con un footprint de aproximadamente 0,4 GB descargable bajo demanda.
- Procesamiento de documentos confidenciales: traducir documentos legales o internos en frances a aleman localmente en el dispositivo, sin exponer el contenido a servicios externos, gracias a la ejecucion ONNX en cliente.
- Aplicaciones de escritorio con Electron o Tauri: empaquetar el modelo ONNX junto a la aplicacion para ofrecer traduccion offline de frances a aleman en entornos sin conectividad.
- Pipeline de preprocesamiento en Node.js: usar el modelo en un servicio Node.js para traducir lotes de texto frances a aleman antes de alimentar otros sistemas, aprovechando la variante `fp16` con WebGPU si hay GPU disponible.
- Demos educativas y prototipos de traduccion automatica: emplear el modelo como ejemplo reproducible de un pipeline seq2seq Marian en Transformers.js para ensenar conceptos de traduccion neuronal y despliegue en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa aproximadamente 0,4 GB e incluye variantes `q8` y `fp16`, por lo que el consumo de memoria sera del orden de cientos de MB segun la variante cargada.
- GPU recomendadas: no se especifican modelos concretos; la variante `fp16` esta pensada para WebGPU, por lo que cualquier GPU con soporte WebGPU en navegador (por ejemplo, GPUs integradas o dedicadas recientes) podria utilizarse.
- Cabe en GPU consumer: si, al tratarse de un modelo de traduccion de tamano reducido y con variantes cuantizadas; no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js con runtime ONNX; no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-fr-de | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-fr-de | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros modelos OPUS-MT fr-de | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo upstream, ya que no se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al tratarse de un modelo entrenado sobre corpus OPUS, puede heredar sesgos de dichos datos.
- Riesgo de alucinacion: no se documenta; en traduccion automatica el riesgo principal es la traduccion incorrecta o la omision de contenido, no la alucinacion generativa clasica.
- Limitaciones de contexto o idioma: solo soporta el par frances-aleman; no se especifica la longitud maxima de contexto, lo que limita la traduccion de textos muy largos sin segmentacion previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; se recomienda revisar el repositorio upstream para los terminos completos.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es una exportacion reciente y poco validada; no se han publicado benchmarks ni evaluaciones de calidad de la cuantizacion `q8` frente a la version original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-fr-de
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-fr-de
- Transformers.js: https://github.com/huggingface/transformers.js
