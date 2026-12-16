# client-onnx-hub/opus-mt-tc-big-en-gmq

## Resumen

`client-onnx-hub/opus-mt-tc-big-en-gmq` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-tc-big-en-gmq`, empaquetada específicamente para su uso con `@huggingface/transformers` (Transformers.js). Se trata de un modelo Marian de tipo encoder-decoder entrenado para traducción de inglés a un conjunto de lenguas germánicas (el sufijo `gmq` corresponde al código ISO de lenguas germánicas septentrionales en la taxonomía OPUS), dentro de la familia de modelos "big" de Helsinki-NLP. El repositorio no contiene pesos en PyTorch: solo incluye artefactos de inferencia ONNX y el tokenizador, con el objetivo de permitir traducción en el navegador o en entornos cliente sin backend Python.

La relevancia de esta ficha radica en que demuestra el patrón de distribución de modelos de traducción cuantizados para inferencia en el cliente (WASM/CPU y WebGPU), un caso de uso creciente para aplicaciones web que necesitan traducción sin enviar texto a servidores externos. El modelo base es de tamaño "big" dentro de la familia OPUS-MT, lo que implica una calidad superior a los modelos estándar de la familia, a costa de un mayor consumo de memoria y cómputo.

El repositorio tiene un tamaño de 1,0 GB, lo que es coherente con un modelo Marian grande exportado en dos variantes de precisión (`q8` y `fp16`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `q8` (INT8, para WASM/CPU) y `fp16` (para WebGPU) |
| Idiomas soportados | no disponible (el sufijo `gmq` sugiere lenguas germánicas septentrionales como destino) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (layout `onnx/` + `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian, una arquitectura transformer encoder-decoder diseñada específicamente para traducción automática neuronal. La familia OPUS-MT de Helsinki-NLP se entrena sobre corpus paralelos de OPUS, con un pipeline de entrenamiento propio que incluye filtrado de datos, normalización y, en versiones "big", un mayor número de capas y dimensión de modelo que las variantes estándar. El sufijo `tc-big` indica que pertenece a la generación de modelos "big" de traducción multilingüe de OPUS-MT.

Esta exportación concreta no ha sido reentrenada: se ha exportado el grafo a ONNX, se han fusionado y deduplicado los grafos del decoder donde aplica, y se ha cuantizado para inferencia en cliente. No se dispone de información sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (en modelos Marian de traducción esto último es poco habitual; el entrenamiento suele ser supervisado con máxima verosimilitud). No se ha documentado ninguna innovación técnica adicional más allá de la propia exportación ONNX y la cuantización.

## Capacidades

- Traducción automática de texto de inglés a lenguas germánicas septentrionales (según el código `gmq` del modelo base).
- Generación de texto seq2seq mediante `text2text-generation`.
- Inferencia en navegador o en cliente mediante Transformers.js, con soporte para WASM/CPU (`q8`) y WebGPU (`fp16`).
- Ejecución sin backend Python ni servidor de inferencia.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción en aplicaciones web sin backend: integración directa con Transformers.js para traducir contenido de usuario en el navegador, evitando enviar texto a servidores externos y cumpliendo requisitos de privacidad.
- Traducción de documentación técnica en el cliente: procesamiento de manuales o guías en inglés a lenguas germánicas septentrionales dentro de una aplicación de escritorio o web con WebGPU.
- Extensiones de navegador para traducción de páginas: el modelo puede cargarse en una extensión y traducir fragmentos seleccionados sin depender de APIs de terceros.
- Procesamiento por lotes en entornos sin GPU: la variante `q8` permite ejecutar traducción en CPU/WASM en dispositivos de gama baja, útil para aplicaciones de escritorio ligeras.
- Traducción offline en aplicaciones móviles o PWA: el empaquetado ONNX y el tamaño de 1 GB permiten distribuir el modelo junto a la aplicación para uso sin conexión.
- Prototipado de pipelines de traducción multilingüe: uso como componente de traducción en experimentos de NLP donde se requiere una alternativa local y reproducible a servicios en la nube.
- Traducción de contenido generado por usuarios en foros o chats: integración en el cliente para moderación o visualización multilingüe sin latencia de red adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 1,0 GB e incluye dos variantes (`q8` y `fp16`), por lo que la variante `q8` debería requerir del orden de varios cientos de MB en memoria y la `fp16` aproximadamente el doble.
- GPU recomendadas: no disponible. La variante `fp16` está pensada para WebGPU, lo que implica GPUs integradas o dedicadas con soporte WebGPU en el navegador; la variante `q8` está pensada para WASM/CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU para la variante `fp16` y en CPU para `q8`, aunque no se han publicado requisitos mínimos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con backend ONNX Runtime Web (WASM/CPU o WebGPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX y la arquitectura Marian no es compatible con esos runtimes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-tc-big-en-gmq` | Marian (ONNX) | no disponible | CC-BY-4.0 | ONNX (`q8`, `fp16`) | Transformers.js |
| `Helsinki-NLP/opus-mt-tc-big-en-gmq` | Marian (PyTorch) | no disponible | CC-BY-4.0 | PyTorch/safetensors | Transformers (Python) |
| Modelos OPUS-MT estándar (no big) | Marian | no disponible | CC-BY-4.0 | PyTorch | Transformers (Python) |

La comparativa se limita al modelo base y a la familia OPUS-MT, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La diferencia clave frente al modelo base es el formato (ONNX frente a PyTorch) y la cuantización, que habilitan inferencia en cliente.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; los modelos de traducción entrenados con corpus OPUS pueden heredar sesgos de género y culturales presentes en los datos.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, repeticiones o traducciones incorrectas en segmentos ambiguos o fuera de dominio; no se han publicado evaluaciones específicas para esta exportación.
- Limitaciones de contexto o idioma: no se documenta la longitud máxima de contexto ni la lista exacta de lenguas de destino; el código `gmq` sugiere lenguas germánicas septentrionales, pero no se confirma en la model card.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución; es necesario conservar la atribución al modelo base `Helsinki-NLP/opus-mt-tc-big-en-gmq` y cumplir los términos de la licencia.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de mantenimiento continuado. La cuantización `q8` puede degradar ligeramente la calidad de traducción frente a `fp16` o a los pesos originales en PyTorch. No se documenta el proceso de validación de la exportación ONNX ni métricas de calidad (BLEU, COMET, etc.).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-tc-big-en-gmq
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-gmq
- Transformers.js (documentación de la librería): https://huggingface.co/docs/transformers.js
