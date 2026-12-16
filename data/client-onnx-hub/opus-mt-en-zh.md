# client-onnx-hub/opus-mt-en-zh

## Resumen

`client-onnx-hub/opus-mt-en-zh` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-zh`, empaquetada específicamente para su uso con `@huggingface/transformers` (Transformers.js) en el navegador o en entornos cliente. El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) y entrenada para traducción directa de inglés a chino.

El repositorio no contiene pesos PyTorch originales, sino únicamente artefactos de runtime ONNX y ficheros de tokenizador, con variantes de precisión `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). Su relevancia radica en que permite ejecutar traducción inglés-chino completamente en el cliente, sin llamadas a servidores externos, con un tamaño de repositorio de 0,4 GB.

La licencia es Apache 2.0, heredada del modelo upstream, lo que facilita su integración en productos comerciales. No se dispone de información sobre idiomas adicionales soportados más allá del par inglés-chino implícito en el nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ingles y chino (par de traduccion en-zh); no se detallan otros |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-zh`, un modelo de traducción neuronal de la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki. La arquitectura es Marian, un transformer encoder-decoder estándar para traducción automática, entrenado sobre corpus paralelos multilingües del proyecto OPUS. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de este repositorio concreto es la exportación a ONNX y el empaquetado para Transformers.js: se han fusionado y deduplicado grafos del decodificador cuando ha sido aplicable, y se han generado variantes cuantizadas (`q8` en INT8 para WASM/CPU y `fp16` para WebGPU) para reducir el coste de inferencia en el cliente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática directa de inglés a chino.
- Ejecución en el navegador mediante Transformers.js (WASM/CPU con `q8`, WebGPU con `fp16`).
- Inferencia en cliente sin dependencia de servidores externos.
- Compatible con el pipeline `translation` de la librería `transformers.js`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio).
- No se documenta modo de razonamiento (thinking) ni etiquetas think.

## Casos de uso

- Traducción en el navegador de contenido web en tiempo real: el modelo puede integrarse en una extensión o aplicación web que traduzca texto inglés a chino sin enviar datos a un servidor, usando la variante `q8` en WASM o `fp16` en WebGPU.
- Privacidad en traducción de documentos sensibles: al ejecutarse íntegramente en el cliente, permite traducir textos confidenciales (contratos, comunicaciones internas) sin que salgan del dispositivo del usuario.
- Aplicaciones offline o de bajo ancho de banda: útil en entornos sin conectividad estable donde se requiere traducción inglés-chino local.
- Preprocesado multilingüe en pipelines de datos: puede usarse para normalizar o traducir corpus ingleses a chino antes de alimentar otros modelos o índices de búsqueda.
- Traducción embebida en aplicaciones de escritorio o móviles basadas en web (Electron, PWA) que necesiten una función de traducción ligera sin backend.
- Prototipado rápido de funcionalidades de traducción en front-end: al estar empaquetado para Transformers.js, se integra con pocas líneas de código en proyectos JavaScript/TypeScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,4 GB, lo que da una idea del espacio en disco necesario para los artefactos ONNX y el tokenizador.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; con cuantización `q8` (INT8) el modelo debería ocupar del orden de cientos de MB en memoria, y con `fp16` aproximadamente el doble, aunque no se proporcionan cifras exactas.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, lo que implica GPUs integradas o dedicadas accesibles desde el navegador; la variante `q8` está pensada para WASM/CPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio (0,4 GB) y la cuantización, pero no se confirma con datos de la ficha.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con runtime ONNX; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-zh | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-en-zh | no disponible | no disponible | apache-2.0 | PyTorch (upstream) | Hugging Face |
| Otros modelos OPUS-MT en-zh | no disponible | no disponible | variable | PyTorch / ONNX | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Solo cubre el par de traducción inglés-chino; no se documenta soporte para otros idiomas.
- No se dispone de información sobre sesgos conocidos ni sobre tasas de alucinación en traducción.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de documentos largos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar el repositorio upstream para atribución y términos completos.
- Es una exportación de terceros (`client-onnx-hub`), no el repositorio oficial de Helsinki-NLP; la calidad de la conversión a ONNX y de la cuantización no está verificada con benchmarks en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validación comunitaria documentada.
- No se documentan opciones de despliegue en servidor (vLLM, TGI, etc.); está orientado exclusivamente a inferencia en cliente con Transformers.js.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-zh
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-zh
