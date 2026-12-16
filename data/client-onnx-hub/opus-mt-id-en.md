# client-onnx-hub/opus-mt-id-en

## Resumen

`client-onnx-hub/opus-mt-id-en` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-id-en`, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. El modelo traduce de indonesio a inglés y está empaquetado específicamente para su uso con Transformers.js (`@huggingface/transformers`), lo que permite ejecutar la inferencia directamente en el navegador o en Node.js sin necesidad de un servidor con Python.

La arquitectura subyacente es MarianMT, un transformer encoder-decoder de tipo seq2seq entrenado para traducción neuronal. El repositorio no incluye los pesos originales en PyTorch, sino únicamente los artefactos de runtime ONNX y el tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB.

Su relevancia radica en que facilita el despliegue de traducción indonesio-inglés en entornos cliente (extensiones de navegador, aplicaciones web, herramientas de escritorio basadas en Electron) con licencia Apache 2.0, sin depender de APIs externas ni de infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MarianMT (transformer encoder-decoder seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8), fp16 |
| Idiomas soportados | indonesio (origen) e ingles (destino) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-id-en` emplea la arquitectura MarianMT, un transformer encoder-decoder diseñado para traducción neuronal. El entrenamiento se realizó sobre corpus paralelos del proyecto OPUS, aunque la model card de esta exportación no detalla el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO.

La contribución de este repositorio es exclusivamente de empaquetado e inferencia: se exportaron los pesos a ONNX, se fusionaron y deduplicaron los grafos del decoder cuando fue aplicable y se generaron variantes cuantizadas para ejecución en cliente. La variante `q8` está pensada para WASM/CPU y la `fp16` para WebGPU. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de indonesio a inglés (texto a texto).
- Ejecución en navegador y en Node.js mediante Transformers.js.
- Inferencia en cliente con ONNX Runtime (WASM/CPU con `q8`, WebGPU con `fp16`).
- Soporte de tokenización integrada mediante `tokenizer.json`.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción en extensiones de navegador: el modelo puede integrarse en una extensión que traduzca contenido en indonesio a inglés directamente en el cliente, sin enviar texto a un servidor, gracias a la variante `q8` para WASM.
- Aplicaciones web multilingües: un sitio web puede ofrecer traducción bajo demanda de reseñas o comentarios en indonesio usando Transformers.js y WebGPU con la variante `fp16`.
- Herramientas de escritorio con Electron: aplicaciones de productividad pueden incorporar traducción offline de documentos o mensajes en indonesio sin requerir conexión a internet.
- Procesamiento de soporte técnico: un sistema que reciba tickets en indonesio puede traducirlos a inglés en el cliente antes de enviarlos a un pipeline de clasificación o enrutamiento.
- Moderación de contenido: traducción previa de publicaciones en indonesio a inglés para aplicar clasificadores entrenados en inglés en un entorno de navegador o edge.
- Prototipado y demos educativas: ejemplos interactivos de traducción neuronal que se ejecutan íntegramente en el navegador, útiles para enseñar conceptos de NLP sin infraestructura backend.
- Análisis de datos en hojas de cálculo o notebooks web: traducción de columnas de texto en indonesio dentro de herramientas basadas en JavaScript.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio es de 0,4 GB, por lo que la variante `q8` debería ocupar del orden de cientos de MB en memoria y la `fp16` aproximadamente el doble.
- GPU recomendadas: no se especifican; al estar orientado a WebGPU y WASM, funciona en GPUs integradas y discretas compatibles con WebGPU en navegador.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con soporte WebGPU; también en CPU mediante WASM.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`), ONNX Runtime (WASM/CPU y WebGPU). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-id-en | no disponible | no disponible | Apache 2.0 | ONNX (q8, fp16) | Hugging Face, Transformers.js |
| Helsinki-NLP/opus-mt-id-en | no disponible | no disponible | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face, servidor Python |
| Otros modelos de traducción indonesio-inglés | no disponible | no disponible | no disponible | no disponible | no disponible |

La diferencia principal frente al modelo upstream es el formato y el entorno de ejecución: el original está pensado para PyTorch en servidor, mientras que esta exportación está optimizada para inferencia en cliente con Transformers.js.

## Limitaciones y advertencias

- Solo cubre la dirección indonesio a inglés; no traduce en sentido inverso ni entre otros pares de idiomas.
- No se documentan sesgos específicos, pero al ser un modelo de traducción entrenado con corpus OPUS puede reflejar sesgos presentes en los datos paralelos.
- Riesgo de alucinación y errores de traducción en textos ambiguos, dominio técnico o jerga no representada en el corpus de entrenamiento.
- La longitud de contexto no está documentada; los modelos Marian suelen tener ventanas limitadas, por lo que textos largos pueden requerir segmentación.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido ampliamente validado por la comunidad.
- Al ser una exportación cuantizada, puede haber una ligera pérdida de calidad respecto a los pesos originales en PyTorch, especialmente en la variante `q8`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-id-en
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-id-en
- Transformers.js: https://github.com/huggingface/transformers.js
