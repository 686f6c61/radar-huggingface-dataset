# client-onnx-hub/opus-mt-ru-es

## Resumen

`client-onnx-hub/opus-mt-ru-es` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-ru-es`, desarrollado originalmente por el grupo de investigación de la Universidad de Helsinki (Language Technology) en el marco del proyecto OPUS. El modelo traduce de ruso (ru) a español (es) mediante una arquitectura Marian, un transformer encoder-decoder entrenado específicamente para traducción neuronal. Esta versión concreta, publicada por el repositorio `client-onnx-hub`, empaqueta los pesos en el formato `onnx/` requerido por Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la traducción directamente en el navegador o en entornos Node.js sin necesidad de backend Python.

La relevancia de esta ficha radica en su orientación a inferencia en cliente: incluye variantes cuantizadas `q8` (INT8, pensada para WASM/CPU) y `fp16` (para WebGPU), con un tamaño de repositorio de 0,4 GB. Al estar bajo licencia Apache 2.0 y heredar el modelo base de Helsinki-NLP, es una opción práctica para aplicaciones web que necesiten traducción ru→es con privacidad local, sin enviar texto a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | ruso (ru) como origen, español (es) como destino |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-ru-es` emplea la arquitectura Marian, un transformer encoder-decoder con atención completa, diseñado específicamente para traducción neuronal. Marian es la arquitectura utilizada por la familia OPUS-MT de Helsinki-NLP, entrenada sobre corpus paralelos multilingües del proyecto OPUS. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos deben consultarse en la model card del repositorio upstream.

La modificación introducida por `client-onnx-hub` consiste en la exportación a ONNX con fusión y deduplicación de grafos del decodificador cuando resulta aplicable, junto con la cuantización a INT8 (`q8`) y fp16. No se ha añadido decodificación especulativa ni técnicas de atención lineal; el objetivo es la portabilidad a entornos JavaScript/WASM y WebGPU.

## Capacidades

- Traducción de texto de ruso a español, tarea principal del modelo.
- Ejecución en navegador mediante Transformers.js y en Node.js con `@huggingface/transformers`.
- Inferencia en WASM/CPU con la variante `q8` y en WebGPU con la variante `fp16`.
- Procesamiento por lotes de frases o párrafos cortos (limitado por la longitud de contexto del modelo base, no especificada).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo text2text de traducción.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al par ru→es; no es un modelo multilingüe general.

## Casos de uso

- Traducción de contenido en aplicaciones web sin backend: el modelo puede cargarse en el navegador vía Transformers.js y traducir texto introducido por el usuario sin enviar datos a un servidor, lo que resulta adecuado para documentos sensibles o entornos con requisitos de privacidad.
- Localización de interfaces y documentación técnica ru→es en pipelines de build: integrable en scripts Node.js para traducir cadenas de recursos (JSON, YAML) de forma automatizada antes del despliegue.
- Atención al cliente en ruso con salida en español: útil en chats o formularios donde el usuario escribe en ruso y se requiere una respuesta o resumen en español, aprovechando la inferencia local para reducir latencia y coste.
- Procesamiento de correos y mensajes en ruso: traducción por lotes de bandejas de entrada o tickets de soporte en un servicio backend ligero (Node.js) antes de su clasificación o enrutamiento.
- Traducción de reseñas y comentarios de usuarios: integrable en una extensión de navegador o en un panel de análisis que traduzca reseñas rusas a español para su moderación o análisis de sentimiento.
- Herramientas educativas y de estudio de idiomas: ejercicios interactivos ru→es en el navegador con corrección inmediata, sin coste de API ni dependencia de red.
- Prototipado rápido de sistemas de traducción: al ser un ONNX ligero (0,4 GB) y con licencia Apache 2.0, sirve como base para experimentar con cuantización y despliegue en cliente antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, lo que sugiere que la variante `q8` puede ejecutarse en CPU/WASM con menos de 1 GB de RAM y la `fp16` en WebGPU con memoria moderada.
- GPU recomendadas: no disponible; al estar orientado a WebGPU, funciona en GPUs integradas y dedicadas de navegador (por ejemplo, Apple Silicon, GPUs AMD/NVIDIA con soporte WebGPU), pero no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con soporte WebGPU; no hay datos de requisitos mínimos confirmados.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; también puede ejecutarse con ONNX Runtime en otros entornos compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-ru-es | no disponible | no disponible | ru→es | Apache 2.0 | Hugging Face (ONNX, Transformers.js) |
| Helsinki-NLP/opus-mt-ru-es | no disponible | no disponible | ru→es | Apache 2.0 | Hugging Face (PyTorch original) |
| Helsinki-NLP/opus-mt-en-es | no disponible | no disponible | en→es | Apache 2.0 | Hugging Face |
| Otros modelos OPUS-MT ru→es | no disponible | no disponible | ru→es | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia OPUS-MT porque no se dispone de datos de benchmarks ni de parámetros para contrastar con modelos de traducción de mayor tamaño (por ejemplo, NLLB o M2M-100). La ventaja diferencial de esta ficha es el empaquetado ONNX para ejecución en cliente.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre corpus OPUS, puede heredar sesgos de los datos paralelos.
- Riesgo de alucinación: propio de modelos de traducción neuronal; puede producir traducciones fluidas pero incorrectas en frases ambiguas o dominios especializados.
- Limitaciones de contexto o idioma: solo traduce ru→es; no es multilingüe general. La longitud máxima de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; deben respetarse los términos del repositorio upstream.
- Caveats para producción: el modelo está pensado para inferencia en cliente; el rendimiento en WASM/CPU puede ser limitado para textos largos. La variante `fp16` requiere WebGPU, que no está disponible en todos los navegadores. No se han publicado métricas de calidad (BLEU, COMET) en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una exportación reciente y sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-ru-es
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-ru-es
- Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
