# amit7000/hebrew-gemma-3-1b-onnx

## Resumen

hebrew-gemma-3-1b-onnx es un fine-tune en hebreo de google/gemma-3-1b-it (cargado via unsloth/gemma-3-1b-it) exportado a ONNX para inferencia en navegador con @huggingface/transformers (Transformers.js v4.4+, WASM). Lo publica el usuario amit7000 en Hugging Face y esta pensado para ejecucion local o en navegador, no en servidor.

El modelo resuelve el problema de disponer de un modelo conversacional en hebreo y de tamano reducido (1B parametros) que pueda correr con cuantizacion q4 en entornos con recursos limitados, incluido WASM. El autor aplica un entrenamiento en dos fases: continuacion de preentrenamiento con 150M tokens mayoritariamente en hebreo y posterior SFT conversacional con 15.000 ejemplos, lo que reduce la perplejidad en hebreo de 24,31 a 6,54 en el conjunto combinado.

Es relevante para desarrolladores que quieran integrar un asistente conversacional multilingue (hebreo e ingles) directamente en el navegador sin infraestructura GPU, y para investigadores interesados en adaptacion linguistica de modelos pequenos mediante continuacion de preentrenamiento y replay de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (gemma3_text), derivado de google/gemma-3-1b-it |
| Parametros totales | 1B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX hybrid q4/int8: MatMulNBits 4-bit block-wise (block_size=32) en capas transformer e int8 block-wise en embeddings/LM head |
| Idiomas soportados | hebreo (he), ingles (en) |
| Licencia | Gemma Terms of Use (license: gemma) |
| Formato de pesos | ONNX (con 10 chunks de datos externos <90 MB) y tokenizer/configs |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-1b-it, un transformer decoder de 1B parametros, cargado mediante unsloth/gemma-3-1b-it. El autor realiza dos fases de fine-tune en una NVIDIA A100 80GB. La fase 1, continuacion de preentrenamiento, usa 150M tokens con lr=3e-5 y schedule coseno, compuestos por 50% Wikipedia en hebreo (wikimedia/wikipedia, 20231101.he), 35% FineWeb-2 hebreo (HuggingFaceFW/fineweb-2, heb_Hebr) y 15% FineWeb-Edu en ingles (HuggingFaceFW/fineweb-edu).

La fase 2 es SFT conversacional con 15.000 ejemplos, 1 epoch, lr=5e-6. La mezcla se compone en un 30% de replay de texto de la fase 1 (Wikipedia y FineWeb-2 en hebreo) para mitigar el olvido catastrofico, y un 70% de chat/QA: 40% CohereLabs/aya_collection_language_split (hebreo, filtrado, sesgo Dolly), 35% Etelis/HeQ_v1 (comprension lectora nativa en hebreo) y 25% HuggingFaceTB/smoltalk (chat en ingles). La exportacion ONNX aplica cuantizacion hibrida: MatMuls en 4-bit block-wise y embeddings/LM head atados en 8-bit.

## Capacidades

- Generacion de texto en hebreo e ingles.
- Conversacion multi-turno (chat SFT).
- Comprension lectora en hebreo (entrenado con Etelis/HeQ_v1).
- Razonamiento y QA bilingue derivado de smoltalk y aya_collection.
- Inferencia en navegador via Transformers.js (WASM) o en local.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Modo de pensamiento o agentes multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistentes conversacionales embebidos en aplicaciones web: mediante Transformers.js con dtype q4 y device wasm, el modelo puede ejecutarse integramente en el navegador del usuario sin enviar datos a un servidor, adecuado para privacidad y uso offline.
- Correctores y asistentes de escritura en hebreo: el fine-tune de continuacion de preentrenamiento reduce la perplejidad de 24,31 a 6,54 en el conjunto combinado, lo que lo hace util para sugerencia y completado en hebreo.
- Aplicaciones educativas de comprension lectora: entrenado con Etelis/HeQ_v1 (comprension lectora nativa), puede servir para responder preguntas sobre textos en hebreo en apps de aprendizaje.
- Prototipado local sin GPU: el modelo ONNX ~862,5 MB con q4 cabe en entornos de CPU, util para desarrolladores que quieran exponer una API de generacion sin infraestructura GPU.
- Demos interactivas en paginas estaticas: el formato ONNX con Transformers.js permite incluir un chatbot en un sitio estatico con WASM.
- Evaluacion de tecnicas de adaptacion linguistica: el modelo y su receta de dos fases (continuacion + SFT con replay) sirven como referencia para aplicar la misma metodologia a otros idiomas de bajos recursos.
- Traduccion informal y asistencia bilingue hebreo-ingles: la mezcla de datos en ambos idiomas permite tareas auxiliares de reescritura y aclaracion entre ambos idiomas.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de perplejidad (held-out), no de benchmarks estandar:

| Conjunto de evaluacion | Base | Tras fase 1 | Final (tras fase 2) |
|---|---:|---:|---:|
| Hebrew Wikipedia | 23.65 | 6.27 | 6.26 |
| Hebrew FineWeb-2 | 27.75 | 8.13 | 8.09 |
| Hebrew Combined | 24.31 | 6.56 | 6.54 |
| English FineWeb-Edu | 31.33 | 17.29 | 17.73 |
| SFT Eval (assistant-only) | 18.82 | 5.25 | 3.29 |

La verificacion de la cuantizacion ONNX frente a PyTorch reporta un 95,8% de acuerdo en el argmax del siguiente token (46/48 posiciones) y una divergencia KL media de 0,025 nats. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Descarga total: ~862,5 MB (ONNX ~828 MB + 10 chunks externos de <90 MB + ~34,5 MB de tokenizer/configs).
- VRAM estimada: no disponible de forma explicita. Con cuantizacion q4/int8 el modelo (1B parametros) es compatible con inferencia en CPU y en navegador via WASM.
- GPU recomendadas: no especificadas; el objetivo del autor es WASM en navegador. Para inferencia nativa puede ejecutarse en cualquier GPU consumer con memoria suficiente para un modelo de 1B cuantizado, o en CPU.
- Cabe en GPU consumer: no disponible en la informacion; por tamano, un modelo 1B q4 (~0,8-1 GB) es ejecutable en GPU consumer actuales.
- Opciones de despliegue: Transformers.js v4.4+ con WASM (documentado en la model card); para PyTorch se requiere reexportar o usar el base google/gemma-3-1b-it (la model card solo documenta Transformers.js).
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| amit7000/hebrew-gemma-3-1b-onnx | 1B (base) | no disponible | Perplejidad Hebrew Combined 6,54; SFT Eval 3,29 | Gemma Terms of Use | ONNX (Hugging Face) |
| google/gemma-3-1b-it | 1B | no disponible en la informacion | Perplejidad base Hebrew Combined 24,31 | Gemma Terms of Use | PyTorch/safetensors (Hugging Face) |
| unsloth/gemma-3-1b-it | 1B | no disponible en la informacion | no disponible | Gemma Terms of Use | Hugging Face |

No se dispone de otros modelos comparables en hebreo de 1B en la informacion proporcionada; la comparativa detallada con alternativas de misma tarea y tamano queda no disponible.

## Limitaciones y advertencias

- Licencia: derivado de Gemma 3, sujeto a Gemma Terms of Use; el uso comercial requiere revisar y cumplir dichos terminos.
- Contexto: la longitud de contexto no se documenta en la informacion; no asumir ventanas superiores a las del base sin verificacion.
- Idioma: el fine-tune se enfoca en hebreo e ingles; el rendimiento en otros idiomas no esta garantizado y probablemente se degrade.
- Riesgo de alucinacion: como todo modelo generativo de 1B parametros, puede producir respuestas plausibles pero incorrectas; la perplejidad baja en hebreo no garantiza exactitud factual.
- Sesgos: no hay evaluacion de sesgos publicada; los datos (Wikipedia, FineWeb, aya, smoltalk) pueden introducir sesgos de contenido.
- Compromiso bilingue: el ingles empeora ligeramente tras el SFT (FineWeb-Edu pasa de 17,29 tras fase 1 a 17,73 en el final), por lo que la calidad en ingles puede ser menor que en el base.
- Despliegue: la cuantizacion ONNX introduce diferencias respecto a PyTorch (95,8% de acuerdo en argmax, 0,025 nats KL); para casos sensibles se recomienda validar la salida.
- Documentacion limitada: 0 descargas y 0 likes en la fecha de creacion; sin benchmarks estandar ni evaluaciones de seguridad publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/amit7000/hebrew-gemma-3-1b-onnx
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Repositorio usado para la carga: no disponible en la informacion (mencionado como unsloth/gemma-3-1b-it en la model card, sin enlace)
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Dataset Hebrew Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset aya_collection_language_split: https://huggingface.co/datasets/CohereLabs/aya_collection_language_split
- Dataset HeQ_v1: https://huggingface.co/datasets/Etelis/HeQ_v1
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
