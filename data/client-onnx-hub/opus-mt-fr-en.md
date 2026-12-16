# client-onnx-hub/opus-mt-fr-en

## Resumen

`client-onnx-hub/opus-mt-fr-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-fr-en`, desarrollado originalmente por el grupo de investigación Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo resuelve la tarea de traducción de francés a inglés mediante una arquitectura transformer encoder-decoder de tipo Marian, empaquetada específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en entornos Node.js sin necesidad de un backend Python.

La relevancia de esta ficha radica en que el repositorio no contiene los pesos PyTorch originales, sino únicamente artefactos de runtime ONNX y el tokenizador, con variantes de precisión `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB. La licencia es Apache 2.0, heredada del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8 para WASM/CPU), fp16 (para WebGPU) |
| Idiomas soportados | Frances a ingles (par de traduccion); lista completa de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-fr-en`, un transformer encoder-decoder de la familia Marian entrenado para traducción automática neuronal. La exportación a ONNX incluye la fusión y deduplicación de grafos del decodificador cuando corresponde, y se ofrecen dos variantes de precisión: `q8` (cuantización INT8 pensada para ejecución en WASM/CPU) y `fp16` (media precisión para aceleración por WebGPU). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo upstream.

La innovación principal de este repositorio concreto no está en la arquitectura, sino en el empaquetado: se separan los artefactos de runtime ONNX del tokenizador para que Transformers.js pueda cargar el modelo directamente en el cliente, eliminando la dependencia de un servidor Python y facilitando despliegues en navegador.

## Capacidades

- Traducción automática de francés a inglés.
- Generación de texto secuencial (text2text-generation) dentro del pipeline de traducción.
- Ejecución en cliente mediante Transformers.js, tanto en navegador (WebGPU con `fp16`) como en entornos WASM/CPU (con `q8`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües limitadas al par francés-inglés; no hay evidencia de soporte para otros idiomas en la información disponible.

## Casos de uso

- Traducción en el navegador sin backend: integrar el modelo en una aplicación web que traduzca texto de francés a inglés localmente usando Transformers.js y la variante `q8` o `fp16`, evitando enviar datos a un servidor.
- Procesamiento de documentos en el cliente: traducir fragmentos de texto introducidos por el usuario en una interfaz web o en una extensión de navegador, con inferencia local y sin coste de API.
- Traducción en aplicaciones de escritorio Electron: empaquetar el modelo ONNX junto a una app de escritorio para ofrecer traducción offline francés-inglés.
- Preprocesado de contenido multilingüe en pipelines ligeros: normalizar textos franceses a inglés antes de alimentar otros modelos o índices de búsqueda en entornos con recursos limitados.
- Prototipado rápido de funcionalidades de traducción: evaluar la calidad de la traducción francés-inglés en un entorno JavaScript antes de decidir si se despliega un modelo mayor en servidor.
- Educación y demos interactivas: mostrar en una página web cómo funciona un modelo de traducción neuronal ejecutándose íntegramente en el cliente, sin infraestructura de backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa aproximadamente 0,4 GB, por lo que la variante `q8` debería caber en memoria de CPU/WASM y la `fp16` en GPU con WebGPU.
- GPU recomendadas: no se especifican; al ser un modelo pequeño orientado a cliente, se espera que funcione en GPUs integradas y discretas con soporte WebGPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con WebGPU; no hay datos concretos de modelos como RTX 4090 o similares.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador o Node.js; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-fr-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, ONNX para Transformers.js |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, pesos PyTorch |
| Otros modelos Marian fr-en de OPUS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Solo cubre el par de traducción francés-inglés; no es un modelo multilingüe general.
- No se han publicado métricas de calidad (BLEU, chrF u otras) en la información disponible.
- Riesgo de alucinación y errores de traducción inherente a los modelos Marian; no hay evaluación documentada en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream `Helsinki-NLP/opus-mt-fr-en`.
- Este repositorio solo contiene artefactos ONNX y tokenizador; no incluye los pesos PyTorch originales, que deben consultarse en el repositorio upstream.
- No hay información sobre sesgos conocidos ni sobre el dominio de entrenamiento del modelo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-fr-en
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
