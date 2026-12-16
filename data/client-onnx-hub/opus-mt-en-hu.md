# client-onnx-hub/opus-mt-en-hu

## Resumen

`client-onnx-hub/opus-mt-en-hu` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-hu`, redistribuida por el usuario `client-onnx-hub` y empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian NMT (transformer encoder-decoder), y está entrenado para traducción de inglés a húngaro.

La relevancia de esta ficha radica en que el artefacto está optimizado para inferencia en el cliente (navegador o Node.js) mediante ONNX Runtime, con variantes cuantizadas `q8` (INT8 para WASM/CPU) y `fp16` (para WebGPU). Esto permite ejecutar traducción neuronal directamente en el dispositivo sin depender de servidores externos, algo útil para aplicaciones web con requisitos de privacidad o despliegue offline.

El repositorio no aporta información sobre parámetros, longitud de contexto ni composición del dataset de entrenamiento; esos datos deben consultarse en el modelo base upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `q8` (INT8, WASM/CPU) y `fp16` (WebGPU) |
| Idiomas soportados | inglés como origen y húngaro como destino (dirección en→hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un Marian NMT, la arquitectura de traducción neuronal de código abierto desarrollada por el grupo de investigación de la Universidad de Helsinki (Helsinki-NLP) y originalmente asociada al proyecto OPUS. Se trata de un transformer encoder-decoder estándar orientado a traducción secuencia a secuencia, con tokenización propia incluida en el repositorio (`tokenizer.json`).

El artefacto aquí publicado no ha sido reentrenado: es una conversión de los pesos PyTorch originales a ONNX, con posible fusión y deduplicación de grafos del decodificador, y cuantización posterior para inferencia en el cliente. No se dispone de información sobre número de tokens de entrenamiento, composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Los pesos PyTorch originales permanecen alojados en el repositorio upstream `Helsinki-NLP/opus-mt-en-hu`.

## Capacidades

- Traducción automática de inglés a húngaro, en modo texto a texto.
- Inferencia en el cliente mediante Transformers.js, con soporte para ejecución en navegador (WASM/CPU con `q8` y WebGPU con `fp16`).
- Ejecución offline o en dispositivos sin acceso a servidores de inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- El soporte multilingüe se limita a la dirección en→hu; no se indica cobertura de otros pares de idiomas.

## Casos de uso

- Traducción en el navegador para aplicaciones web: integración con Transformers.js para traducir contenido de inglés a húngaro sin enviar datos a un servidor, útil en portales con requisitos de privacidad o RGPD.
- Traducción offline en aplicaciones de escritorio o extensiones: al ejecutarse con ONNX Runtime en local, permite traducir documentación o interfaces sin conexión.
- Localización de contenido dinámico: traducción de textos generados por el usuario, comentarios o formularios en tiempo real dentro de una aplicación cliente.
- Procesamiento por lotes en el edge: traducción de ficheros de texto o subtítulos en dispositivos con recursos limitados usando la variante `q8`.
- Prototipado de pipelines de traducción: validación de flujos de traducción neuronal en entornos de desarrollo sin infraestructura GPU.
- Investigación en traducción de bajo recurso: el par en→hu es representativo de lenguas con menos recursos; el modelo sirve como línea base reproducible y ligera para experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 0,4 GB, lo que sugiere un modelo de tamaño moderado (compatible con CPU y GPUs de gama media).
- VRAM estimada: no disponible de forma explícita; por el tamaño del repo y las variantes `q8`/`fp16`, es plausible su ejecución en CPU y en GPUs consumer, aunque no se aportan cifras concretas.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño y las variantes cuantizadas, pero sin datos confirmados.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), ONNX Runtime (WASM/CPU y WebGPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-hu | Marian NMT | no disponible | Apache 2.0 | ONNX + tokenizer.json | Hugging Face |
| Helsinki-NLP/opus-mt-en-hu | Marian NMT | no disponible | Apache 2.0 | PyTorch | Hugging Face |
| Otros OPUS-MT en→hu | Marian NMT | no disponible | Apache 2.0 | PyTorch | Hugging Face |

La diferencia principal frente al modelo upstream es el formato (ONNX frente a PyTorch) y la inclusión de variantes cuantizadas para inferencia en cliente. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo traduce en la dirección inglés→húngaro; no es un modelo multilingüe general.
- No se dispone de información sobre sesgos, tasas de alucinación ni calidad medida en benchmarks.
- La longitud de contexto no está documentada; textos largos pueden requerir segmentación manual.
- Aunque la licencia es Apache 2.0, conviene revisar los términos y la atribución del repositorio upstream antes de uso comercial.
- Al ser una exportación comunitaria (autor `client-onnx-hub`, 0 descargas y 0 likes), no hay garantía de mantenimiento ni validación independiente de la cuantización.
- La cuantización `q8` puede introducir pérdida de calidad frente a los pesos originales en PyTorch; no se documenta evaluación de esa degradación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-hu
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-hu
