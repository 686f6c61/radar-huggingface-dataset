# client-onnx-hub/opus-mt-pl-en

## Resumen

`client-onnx-hub/opus-mt-pl-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-pl-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce texto de polaco a inglés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un backend Python.

La arquitectura subyacente es Marian, una red transformer encoder-decoder de tipo secuencia a secuencia optimizada para traducción neuronal. El repositorio incluye únicamente los artefactos de runtime ONNX y el tokenizador, con variantes de precisión `q8` (INT8, pensada para WASM y CPU) y `fp16` (pensada para WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB.

Su relevancia radica en que facilita la traducción polaco-inglés totalmente en el cliente, sin llamadas a API externas, con licencia Apache 2.0 y un formato listo para integrarse en aplicaciones web mediante Transformers.js. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha publicado información detallada sobre idiomas soportados ni sobre el proceso de entrenamiento en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder secuencia a secuencia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | no disponible (el modelo base traduce polaco a inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-pl-en` emplea la arquitectura Marian, un transformer encoder-decoder entrenado para traducción neuronal. Esta exportación no modifica la arquitectura: se limita a convertir los pesos originales a ONNX, fusionar y deduplicar grafos del decodificador cuando aplica, y cuantizar los pesos para inferencia en el cliente. Las variantes incluidas son `q8` (INT8, orientada a WASM y CPU) y `fp16` (orientada a WebGPU).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineación como RLHF o DPO, ni innovaciones técnicas específicas más allá de la exportación a ONNX y la cuantización. Los pesos originales en PyTorch permanecen alojados en el repositorio upstream de Helsinki-NLP; este repositorio solo replica los artefactos de runtime ONNX y los archivos del tokenizador.

## Capacidades

- Traducción automática de polaco a inglés.
- Generación de texto secuencia a secuencia (pipeline `translation`).
- Ejecución en navegador y en Node.js mediante Transformers.js.
- Inferencia en CPU/WASM con la variante `q8` y en WebGPU con la variante `fp16`.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles; el modelo base está orientado al par polaco-inglés.

## Casos de uso

- Traducción en el navegador de contenido polaco a inglés sin backend: el modelo puede cargarse con Transformers.js y ejecutarse en el cliente mediante WASM (`q8`) o WebGPU (`fp16`), evitando enviar texto a servidores externos.
- Localización de interfaces web en tiempo real: integrado en una aplicación frontend, permite traducir cadenas o mensajes de usuario en polaco a inglés sin latencia de red adicional.
- Procesamiento de formularios y documentos en el cliente: traducción de campos de texto introducidos por usuarios polacos antes de enviarlos a un servicio que solo acepta inglés.
- Moderación y análisis de contenido: traducción previa de comentarios o publicaciones en polaco a inglés para alimentar clasificadores entrenados en inglés.
- Prototipado y demos educativas: ejemplo ligero de traducción neuronal ejecutada íntegramente en el navegador para mostrar el funcionamiento de Transformers.js.
- Extensiones de navegador: traducción bajo demanda de fragmentos de página seleccionados por el usuario, con inferencia local y sin dependencia de APIs de terceros.
- Pipelines de preprocesamiento en entornos sin Python: uso en scripts Node.js para normalizar texto polaco a inglés antes de otras etapas de un flujo de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,4 GB e incluye las variantes `q8` y `fp16`; la variante `q8` reduce el uso de memoria frente a `fp16`.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, por lo que requiere un navegador con soporte de WebGPU y una GPU compatible.
- Cabe en GPU de consumo: sí, en principio, dado el tamaño reducido del repositorio y la disponibilidad de cuantización INT8; no se especifican modelos concretos de GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; también puede ejecutarse con runtimes ONNX compatibles, aunque la model card solo documenta el empaquetado para Transformers.js.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-pl-en | no disponible | no disponible | no disponible | apache-2.0 | ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-pl-en | no disponible | no disponible | no disponible | apache-2.0 | PyTorch (upstream) |
| Otros modelos de traducción polaco-inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo upstream `Helsinki-NLP/opus-mt-pl-en`, del que esta ficha es una exportación ONNX cuantizada. No se dispone de datos de benchmarks ni de especificaciones de parámetros o contexto para comparar con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no documentado; al tratarse de un modelo de traducción, el riesgo principal es la traducción incorrecta o la omisión de contenido, no la generación de texto libre.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada y el modelo base está orientado al par polaco-inglés; no se garantiza soporte de otros idiomas.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y cumplimiento de los términos de la licencia; debe consultarse el repositorio upstream para la atribución completa.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha (2026-12-16), por lo que no hay evidencia de uso o validación en producción. La model card indica que los pesos PyTorch originales están en el upstream y que aquí solo se replican artefactos ONNX y el tokenizador. No se documentan métricas de calidad de traducción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-pl-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-pl-en
