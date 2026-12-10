# cbert33/Agnes-3.0-Flash-FP8-Calibrated

## Resumen

Agnes-3.0-Flash-FP8-Calibrated es una cuantizacion comunitaria en FP8 (W8A8) del checkpoint Preview de Agnes-3.0-Flash, un modelo multimodal de 33.090.501.680 parametros desarrollado por Agnes AI. El trabajo lo firma el usuario cbert33 y no tiene vinculacion con el equipo original. El objetivo es ofrecer una version que reduzca el peso en memoria de pesos y activaciones a FP8 e4m3 sin perder las capacidades de texto, imagen y video del modelo base, manteniendo la plantilla de chat original.

El modelo base emplea una arquitectura hibrida con atencion delta recurrente y un FFN con dos ramas por capa (principal de 17.408 y paralela de 2.048), que esta version fusiona en una sola proyeccion de 19.456. La ventana de contexto del Preview es de 262.144 tokens, muy por debajo del millon de tokens que anuncia el checkpoint de produccion/API, que es un modelo distinto y cuyos resultados no deben atribuirse a estos pesos.

La relevancia practica esta en que permite servir un modelo multimodal de 33B con contexto largo en hardware mas modesto, gracias a la cuantizacion estatica calibrada con LLM Compressor y al soporte de vLLM y SGLang. La model card advierte de que el checkpoint linguistico ha pasado por abliteration y presenta un comportamiento sin rechazos (0/300 en la evaluacion de Heretic), por lo que se distribuye solo para investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido multimodal con atencion delta recurrente y FFN de dos ramas fusionado |
| Parametros totales | 33.090.501.680 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (Preview) |
| Tipos de cuantizacion | FP8 e4m3 W8A8, per-tensor simetrica estatica, calibrada; pesos y activaciones en FP8 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors float-quantized); incluye model-mtp.safetensors sin cuantizar |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del Agnes-3.0-Flash Preview en revision `891ce4f9ffb89b22888aa7fcc2bb2f3618867684`. La arquitectura combina atencion hibrida con capas de atencion delta recurrente (donde `conv1d`, `in_proj_a` e `in_proj_b` se mantienen en precision original) y un FFN por capa con rama principal de 17.408 y rama paralela de 2.048. Esta version fusiona ambas ramas en una unica proyeccion de `intermediate_size: 19456` con `parallel_ffn_intermediate_size: 0`; la fusion en bf16 es exacta por concatenacion, pero las escalas FP8 estaticas por tensor no pueden combinarse a posteriori, de ahi que se cuantice el layout ya fusionado.

La receta de cuantizacion usa llm-compressor 0.13.0 y compressed-tensors 0.18.0, con calibracion sobre `HuggingFaceH4/ultrachat_200k` (split `train_sft`, revision `8049631c...`), 512 muestras, longitud maxima de 2048, batch 1 y semilla 42. Se mantienen en precision original `lm_head`, `embed_tokens`, toda la torre visual, las capas de estado recurrente de la atencion delta y todos los pesos MTP. El manifiesto `agnes_quantization_manifest.json` registra los SHA-256 de los ids de calibracion para reproducibilidad. La fusion introduce una KL de 5,9e-4 frente al layout de dos ramas con pesos identicos, por debajo de la 6,5e-4 que producen stacks de inferencia independientes, y la perplejidad pasa de 17,05 a 17,07. No hay evaluacion formal antes/despues de la conversion FP8.

## Capacidades

- Generacion de texto y razonamiento multimodal con entradas de texto, imagen y video.
- Procesamiento de contexto largo, hasta 262.144 tokens en el checkpoint Preview.
- Conversacion multi-turno con plantilla de chat propia del modelo upstream.
- Soporte de decodificacion especulativa mediante los pesos MTP incluidos sin cuantizar.
- Capacidades multilingues limitadas a ingles y chino.
- Etiquetas think para modos de razonamiento, segun la model card upstream.
- Servicio en vLLM y SGLang; se incluye un parche de SGLang en `sglang_patch/`.
- Comportamiento sin rechazos por abliteration (0/300 en la evaluacion de Heretic).

## Casos de uso

- Investigacion sobre cuantizacion FP8: el checkpoint sirve para estudiar el impacto de W8A8 estatico calibrado en un modelo hibrido multimodal, con manifiesto reproducible y receta en `recipe.yaml`.
- Analisis de documentos largos con imagenes: la ventana de 262.144 tokens permite procesar informes extensos con figuras y tablas en una sola pasada.
- Procesamiento de video en pipelines de investigacion: la torre visual se mantiene en precision original, lo que preserva la calidad de las representaciones visuales.
- Despliegue de bajo coste en vLLM o SGLang: al reducir pesos y activaciones a FP8, se abarata el coste por token en GPUs con soporte FP8 nativo.
- Evaluacion de seguridad y alineacion: el modelo sin rechazos es util como caso de estudio para medir la eficacia de salvaguardas a nivel de aplicacion.
- Experimentos de decodificacion especulativa: los pesos MTP sin cuantizar permiten probar tecnicas de aceleracion sobre un modelo de 33B.
- Prototipado de asistentes conversacionales bilingues en y zh en entornos de laboratorio, nunca en produccion segun la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la conversion FP8 no tiene evaluacion formal antes/despues y recomienda ejecutar benchmarks propios. Los unicos datos numericos son los de fidelidad de la fusion: KL de 5,9e-4 frente al layout de dos ramas y perplejidad de 17,05 a 17,07.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 36,6 GB, por lo que la inferencia en FP8 requiere aproximadamente 35-40 GB de VRAM para pesos, mas el espacio de cache KV segun la longitud de contexto.
- GPU recomendadas: H100, H200, B200 y A100 de 80 GB para contexto largo; L40S y RTX 6000 Ada para contextos moderados.
- GPU de consumo: no cabe en GPUs de 24 GB (RTX 4090, 3090); podria plantearse en RTX 5090 de 32 GB solo con contexto muy reducido y sin garantias.
- Despliegue: vLLM y SGLang son las opciones previstas; se incluye `serve.sh` y el parche de SGLang. Cualquier motor que lea `compressed-tensors float-quantized` puede cargarlo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Agnes-3.0-Flash-FP8-Calibrated | 33,09B | 262.144 | apache-2.0 | Hugging Face (comunidad) |
| Agnes-3.0-Flash Preview (bf16) | 33B | 262.144 | apache-2.0 | Hugging Face (Agnes AI) |
| Agnes-3.0-Flash produccion/API | no disponible | 1.000.000 | no disponible | API |
| Alternativas de 30-35B multimodales | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo sin rechazos: la model card confirma abliteration y 0/300 rechazos en la evaluacion de Heretic; no debe asumirse que decline peticiones danosas.
- Solo para investigacion: el autor lo declara no apto para produccion y sin garantia alguna.
- Sin evaluacion formal de la cuantizacion FP8: el impacto en calidad no esta medido, solo la fidelidad de la fusion.
- Idiomas limitados a ingles y chino; el castellano no esta soportado de forma declarada.
- Riesgo de alucinacion y sesgos no evaluados en la model card.
- Contexto de 262.144 tokens, no el millon del modelo de produccion; no confundir ambos checkpoints.
- Cuantizacion comunitaria no afiliada a Agnes AI; posibles divergencias con el modelo original.
- El parche de SGLang debe aplicarse para un servicio correcto en ese motor.

## Enlaces

- Hugging Face: https://huggingface.co/cbert33/Agnes-3.0-Flash-FP8-Calibrated
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.0-Flash
- Web de Agnes AI: https://agnes-ai.com/
- Ficha en Artificial Analysis: https://artificialanalysis.ai/models/agnes-3-0-flash
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
