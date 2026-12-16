# client-onnx-hub/opus-mt-en-it

## Resumen

`client-onnx-hub/opus-mt-en-it` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-it`, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). El modelo original pertenece a la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki, basada en la arquitectura Marian (transformer encoder-decoder) y entrenada para traducción de inglés a italiano.

El propósito de esta variante es facilitar la inferencia en el navegador o en entornos cliente (WASM/CPU y WebGPU) sin necesidad de un runtime de Python. Incluye variantes cuantizadas en INT8 (`q8`) para CPU/WASM y en FP16 para WebGPU, con el diseño de directorios `onnx/` y el archivo `tokenizer.json` que espera Transformers.js. El repositorio pesa aproximadamente 0,5 GB y solo contiene los artefactos ONNX y el tokenizador; los pesos originales en PyTorch permanecen en el repositorio upstream.

Es relevante porque demuestra el patrón de distribución de modelos de traducción ligeros y cuantizados para aplicaciones web sin servidor, un caso de uso creciente para traducción en el cliente con baja latencia y sin enviar texto a infraestructura externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 (`q8`) para WASM/CPU, FP16 para WebGPU |
| Idiomas soportados | inglés a italiano (dirección única) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/` layout) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-en-it`, un sistema de traducción neuronal de la familia OPUS-MT basado en Marian, una arquitectura transformer encoder-decoder con atención estándar. Los modelos OPUS-MT se entrenan sobre corpus paralelos extraídos de OPUS, un agregado de datasets multilingües de dominio público y fuentes web.

Esta variante concreta no introduce cambios en la arquitectura ni en los datos de entrenamiento: es una conversión de los pesos PyTorch originales a formato ONNX, con fusión y deduplicación de grafos del decodificador cuando aplica, y cuantización posterior para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. No se mencionan innovaciones técnicas adicionales más allá de la exportación y cuantización para Transformers.js.

## Capacidades

- Traducción automática de inglés a italiano, en dirección única.
- Generación de texto secuencial (seq2seq) orientada a traducción.
- Inferencia en navegador mediante Transformers.js con backend WASM/CPU (variante `q8`) o WebGPU (variante `fp16`).
- Ejecución local en el cliente sin dependencia de un servidor Python.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- No se documentan capacidades multimodales (visión, audio) ni multilingües más allá del par inglés-italiano.

## Casos de uso

- Traducción de contenido web en el navegador: el modelo puede ejecutarse íntegramente en el cliente con Transformers.js, traduciendo texto de interfaz o artículos de inglés a italiano sin enviar datos a un servidor, lo que reduce latencia y mejora la privacidad.
- Extensiones de navegador para traducción inline: la variante `q8` en WASM permite traducir párrafos seleccionados por el usuario en tiempo real dentro de una extensión, sin backend adicional.
- Traducción de documentación técnica en pipelines estáticos: integrado en un proceso de build que genera versiones en italiano de documentación en inglés, aprovechando que el modelo es pequeño y no requiere GPU.
- Prototipado de aplicaciones multilingües: útil para equipos que quieren validar flujos de traducción en el cliente antes de invertir en infraestructura de servidor o modelos de mayor tamaño.
- Traducción de mensajes en aplicaciones de mensajería o chat: al ejecutarse localmente, permite ofrecer traducción de mensajes entrantes sin exponer conversaciones a terceros.
- Evaluación comparativa de exportaciones ONNX: sirve como referencia para medir rendimiento de variantes cuantizadas (INT8 frente a FP16) en distintos backends (WASM frente a WebGPU) dentro de Transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa aproximadamente 0,5 GB, por lo que la huella en memoria de cada variante cuantizada será inferior a esa cifra.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU (GPU integradas o dedicadas con soporte WebGPU en el navegador).
- Compatibilidad con GPU de consumo: sí, en la medida en que el navegador del usuario soporte WebGPU; la variante `q8` funciona en CPU vía WASM sin GPU.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, ya que el formato es ONNX para runtime web.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `client-onnx-hub/opus-mt-en-it` | Marian (transformer seq2seq) | no disponible | en→it | apache-2.0 | ONNX (Transformers.js) |
| `Helsinki-NLP/opus-mt-en-it` | Marian (transformer seq2seq) | no disponible | en→it | apache-2.0 | PyTorch (safetensors/bin) |
| `Helsinki-NLP/opus-mt-en-ROMANCE` | Marian (transformer seq2seq) | no disponible | en→lenguas romances | apache-2.0 | PyTorch |

La diferencia principal frente al modelo upstream es el formato y el runtime objetivo: esta variante está optimizada para Transformers.js y ofrece cuantización INT8/FP16, mientras que el original está pensado para PyTorch/Hugging Face Transformers en Python. Frente a `opus-mt-en-ROMANCE`, esta variante cubre un único par de idiomas, lo que suele implicar menor tamaño y mayor especialización.

## Limitaciones y advertencias

- Traducción en una sola dirección (inglés a italiano); no soporta la dirección inversa.
- Modelo de tamaño reducido y especializado: la calidad en dominios muy técnicos o con jerga específica puede ser inferior a la de modelos de traducción de mayor tamaño.
- Riesgo de alucinación y de traducciones inexactas en frases ambiguas, nombres propios o terminología especializada, propio de los sistemas NMT de este tamaño.
- No se documenta la longitud máxima de contexto; las entradas muy largas pueden requerir segmentación previa.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar la atribución del modelo upstream y las condiciones de los datos OPUS subyacentes.
- Al ejecutarse en el navegador, el rendimiento depende del soporte de WebGPU o WASM del cliente; la variante `fp16` no funcionará en navegadores sin WebGPU.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-it
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-it
- Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
