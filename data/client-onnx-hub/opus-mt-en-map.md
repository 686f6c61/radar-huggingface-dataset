# client-onnx-hub/opus-mt-en-map

## Resumen

`client-onnx-hub/opus-mt-en-map` es una exportación a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-map`, empaquetada específicamente para su uso con `@huggingface/transformers` (Transformers.js) en entornos de cliente (navegador y Node.js). El modelo original pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian (transformer encoder-decoder) entrenada sobre corpus paralelos de OPUS para traducción neuronal.

El repositorio no contiene pesos nuevos ni entrenamiento adicional: es un espejo de artefactos de runtime ONNX (variantes `q8` en INT8 para WASM/CPU y `fp16` para WebGPU) junto con el `tokenizer.json` necesario para la inferencia. Su relevancia radica en que permite ejecutar traducción neuronal directamente en el cliente sin servidor, con un tamaño de repositorio de aproximadamente 0,4 GB.

El par de idiomas es inglés a "map" (probablemente una lengua austronesia/malayo-polinesia del Pacífico, según la convención de códigos ISO 639-3 de OPUS-MT), aunque la model card no lo explicita. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, seq2seq) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (`q8`, para WASM/CPU) y FP16 (`fp16`, para WebGPU) |
| Idiomas soportados | ingles y "map" (codigo OPUS-MT; no se detalla el idioma destino exacto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (layout `onnx/`), mas `tokenizer.json` |
| Libreria | transformers.js |
| Tarea | text2text-generation / translation |
| Tamano del repositorio | ~0,4 GB |
| Modelo base | Helsinki-NLP/opus-mt-en-map |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Marian, un transformer encoder-decoder estándar para traducción automática neuronal, tal como se implementa en la familia OPUS-MT de Helsinki-NLP. El modelo original se entrenó sobre corpus paralelos del proyecto OPUS para el par inglés → "map". No se dispone en la información proporcionada de detalles sobre número de tokens de entrenamiento, composición del dataset, ni si hubo etapas de fine-tuning con RLHF o DPO (en modelos de traducción Marian habitualmente no las hay, pero no se confirma aquí).

La exportación a ONNX realizada por `client-onnx-hub` incluye, según la model card, la fusión y deduplicación de grafos del decodificador cuando aplica, y la cuantización a INT8 (`q8`) y FP16 (`fp16`) para inferencia en cliente. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática de inglés a "map" (texto a texto).
- Ejecución en navegador y en Node.js mediante Transformers.js, sin backend de servidor.
- Inferencia con cuantización INT8 sobre WASM/CPU y con FP16 sobre WebGPU.
- Soporte de tokenización incluida (`tokenizer.json`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al par inglés → "map"; no se listan otros idiomas.

## Casos de uso

- Traducción en el navegador de contenido de usuario: el modelo puede traducir texto introducido en una aplicación web directamente en el cliente con Transformers.js y la variante `q8` en WASM, evitando enviar datos a un servidor.
- Procesamiento de formularios o mensajes en aplicaciones offline: al ejecutarse en cliente, permite traducir mensajes de inglés a "map" en entornos sin conectividad o con requisitos de privacidad estrictos.
- Prototipado de interfaces multilingües: integración rápida en demos con `@huggingface/transformers` para validar flujos de traducción antes de desplegar un servicio dedicado.
- Enriquecimiento de contenido en aplicaciones PWA: traducción de etiquetas, avisos o textos cortos generados dinámicamente en el cliente con la variante `fp16` en WebGPU cuando hay GPU disponible.
- Preprocesado en pipelines de datos en Node.js: uso del modelo como paso de traducción dentro de scripts de procesamiento por lotes con ONNX Runtime, sin dependencias de PyTorch.
- Evaluación comparativa de calidad OPUS-MT: servir como referencia para medir la degradación introducida por la cuantización `q8` frente a `fp16` en el par inglés → "map".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio completo ocupa ~0,4 GB; la variante `q8` (INT8) reduce el peso en memoria frente a `fp16`, pero no se proporcionan cifras exactas de huella en runtime.
- GPU recomendadas: no se especifican; la variante `fp16` está pensada para WebGPU, lo que incluye GPUs integradas y dedicadas con soporte WebGPU en navegador.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo (familia OPUS-MT de traducción), aunque no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: Transformers.js (`@huggingface/transformers`) en navegador y Node.js; ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| client-onnx-hub/opus-mt-en-map | no disponible | no disponible | en → map | Apache 2.0 | ONNX (q8, fp16) | Hugging Face (0 descargas, 0 likes) |
| Helsinki-NLP/opus-mt-en-map | no disponible | no disponible | en → map | Apache 2.0 | PyTorch (safetensors/bin) | Hugging Face (modelo base upstream) |
| Otros OPUS-MT en→lenguas austronesias | no disponible | no disponible | pares específicos | Apache 2.0 (habitual) | PyTorch / ONNX | Hugging Face |

La comparativa se limita al modelo upstream y a la familia OPUS-MT; no se dispone de datos de rendimiento ni de parámetros para establecer comparaciones cuantitativas con alternativas.

## Limitaciones y advertencias

- El idioma destino "map" no se describe con precisión en la model card; conviene verificar en el repositorio upstream a qué lengua corresponde exactamente antes de usarlo en producción.
- No hay datos publicados de benchmarks ni de calidad de traducción para esta exportación concreta; la cuantización `q8` puede degradar la calidad respecto al modelo original en PyTorch.
- Riesgo de alucinación y errores de traducción propio de modelos Marian pequeños, especialmente en textos largos o dominios especializados.
- Longitud de contexto no documentada; los modelos OPUS-MT suelen tener ventanas cortas, pero no se confirma aquí.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-16; es un espejo de terceros sin validación comunitaria aparente.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la atribución y términos del repositorio upstream `Helsinki-NLP/opus-mt-en-map`.
- Solo se ofrecen artefactos ONNX y tokenizer; no se incluyen los pesos PyTorch originales en este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/client-onnx-hub/opus-mt-en-map
- Modelo base upstream: https://huggingface.co/Helsinki-NLP/opus-mt-en-map
- Librería Transformers.js: https://github.com/huggingface/transformers.js
- Documentación de `@huggingface/transformers`: https://huggingface.co/docs/transformers.js
