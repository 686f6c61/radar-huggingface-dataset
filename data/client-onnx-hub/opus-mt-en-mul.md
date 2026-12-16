# client-onnx-hub/opus-mt-en-mul

## Resumen

`client-onnx-hub/opus-mt-en-mul` es una exportación a ONNX del modelo de traducción `Helsinki-NLP/opus-mt-en-mul`, empaquetada específicamente para su uso con `@huggingface/transformers` (Transformers.js). El modelo original es un sistema de traducción automática neuronal basado en la arquitectura Marian, desarrollado por el grupo Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS, y entrenado para traducir desde inglés hacia múltiples idiomas de destino.

El repositorio no contiene los pesos originales de PyTorch, sino únicamente los artefactos de runtime ONNX y los ficheros del tokenizador, con dos variantes de precisión: `q8` (INT8, orientada a WASM/CPU) y `fp16` (orientada a WebGPU). El tamaño total del repositorio es de aproximadamente 0,4 GB.

Su relevancia radica en que permite ejecutar traducción automática directamente en el navegador o en entornos cliente sin necesidad de un servidor con GPU, lo que facilita la integración de traducción multilingüe en aplicaciones web con inferencia local y sin envío de datos a terceros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8 (INT8) y fp16 |
| Idiomas soportados | no disponible (modelo en→mul, multilingüe de destino) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (layout `onnx/` con `tokenizer.json`) |

## Arquitectura y entrenamiento

El modelo subyacente, `Helsinki-NLP/opus-mt-en-mul`, emplea la arquitectura Marian, un transformer encoder-decoder diseñado para traducción automática neuronal. Es un modelo de traducción multilingüe de origen inglés hacia múltiples idiomas de destino, entrenado por Helsinki-NLP con datos del corpus OPUS.

Esta exportación concreta no modifica la arquitectura del modelo original: se limita a convertir los pesos a formato ONNX, fusionar y deduplicar grafos del decodificador cuando corresponde, y cuantizar para inferencia en cliente. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción automática de texto desde inglés hacia múltiples idiomas de destino (modelo en→mul).
- Generación de texto seq2seq orientada exclusivamente a tareas de traducción.
- Ejecución en navegador mediante Transformers.js con runtime ONNX.
- Inferencia en CPU/WASM con la variante `q8` y en WebGPU con la variante `fp16`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción local en aplicaciones web: integrar el modelo con Transformers.js para traducir contenido de inglés a otros idiomas directamente en el navegador, sin enviar texto a un servidor y preservando la privacidad del usuario.
- Traducción de interfaces de usuario en tiempo de ejecución: traducir cadenas de UI o contenido dinámico en aplicaciones cliente que necesitan soporte multilingüe sin backend dedicado.
- Procesamiento de documentos en el cliente: traducir fragmentos de texto introducidos por el usuario en herramientas web (editores, formularios, visores) antes de mostrarlos o almacenarlos.
- Prototipado rápido de pipelines de traducción: validar flujos de traducción en entornos sin GPU utilizando la variante `q8` sobre WASM/CPU.
- Aplicaciones de escritorio o extensiones de navegador: ejecutar traducción offline en entornos donde no hay conectividad o no se permite el envío de datos externos.
- Filtrado y normalización multilingüe en cliente: traducir contenido a un idioma común antes de aplicar reglas o clasificadores ligeros en el navegador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que la variante `q8` es apta para ejecución en CPU/WASM y la `fp16` para WebGPU.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU en navegadores compatibles.
- Compatibilidad con GPU de consumo: sí, al estar orientado a inferencia en cliente (CPU/WASM y WebGPU), aunque no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) con runtime ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-mul | no disponible | no disponible | apache-2.0 | ONNX (q8, fp16) | Hugging Face (Transformers.js) |
| Helsinki-NLP/opus-mt-en-mul | no disponible | no disponible | apache-2.0 | PyTorch (upstream) | Hugging Face |
| Otros modelos Marian de Helsinki-NLP | no disponible | no disponible | apache-2.0 | PyTorch | Hugging Face |

La diferencia principal frente al modelo upstream es el formato y la orientación a inferencia en cliente (ONNX + Transformers.js), no la arquitectura ni la calidad de traducción.

## Limitaciones y advertencias

- Es una exportación de terceros (`client-onnx-hub`), no el repositorio oficial de Helsinki-NLP; la calidad de la conversión a ONNX y la cuantización no está verificada en la información disponible.
- El modelo traduce únicamente desde inglés hacia múltiples idiomas de destino (en→mul); no cubre traducción hacia inglés ni entre idiomas que no sean inglés como origen.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de calidad por idioma.
- La longitud de contexto no está documentada; los modelos Marian suelen tener ventanas limitadas, pero no se confirma el valor concreto.
- La licencia apache-2.0 permite uso comercial, pero se recomienda consultar el repositorio upstream para la atribución completa y los términos aplicables.
- Al ser un modelo cuantizado (q8/fp16), puede haber una pérdida de calidad respecto a los pesos originales en PyTorch.
- El repositorio no presenta descargas ni likes, lo que sugiere que no ha sido ampliamente validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-mul
- Modelo upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-mul
- Transformers.js: https://github.com/huggingface/transformers.js
