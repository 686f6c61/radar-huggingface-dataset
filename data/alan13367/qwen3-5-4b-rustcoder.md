# alan13367/Qwen3.5-4B-RustCoder

## Resumen

Qwen3.5-4B-RustCoder es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario alan13367, orientado especificamente a la generacion de codigo Rust que compila, supera tests y pasa la verificacion de clippy. El modelo conserva el modo de razonamiento (thinking mode) del modelo base y se distribuye en formato bf16 safetensors con el layout original de Qwen3.5, lo que permite su uso con transformers y otras herramientas compatibles con checkpoints de Hugging Face.

Se trata de la version 2 (publicada el 20 de noviembre de 2026), que consiste en una fusion ponderada por pesos de dos ajustes finos LoRA, con una mejora de +3.2 puntos porcentuales sobre la primera version. El modelo tiene 4.539.265.536 parametros totales (aproximadamente 4.5B) y hereda la arquitectura multimodal del modelo base, con pipeline image-text-to-text, aunque su especializacion practica es la generacion de codigo en Rust.

Su relevancia radica en que aborda un problema concreto y medible: la tasa de acierto de codigo Rust funcional. Segun la model card, mejora al modelo base en +4.6 puntos sobre un conjunto de 180 tareas, con un rendimiento notablemente superior cuando se integra el compilador en el bucle de generacion (hasta un 43.0% de tasa de exito global). La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) heredada de Qwen3.5; ajuste fino mediante LoRA |
| Parametros totales | 4.539.265.536 (aprox. 4.5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (safetensors); MLX-8bit (version separada); GGUF (version separada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX-8bit |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B, un transformer de aproximadamente 4.5B parametros con capacidad multimodal (image-text-to-text). El ajuste fino se realizo mediante LoRA con rango 16, alpha 32 y dropout 0.05, aplicado sobre las ultimas 16 capas del decodificador, durante una epoca con tasa de aprendizaje 1e-4 y lotes de hasta 4096 tokens. El entrenamiento se ejecuto sobre la version MLX-8bit del modelo base y se incorporo como replay las respuestas propias del modelo base a prompts generales no relacionados con Rust, con el fin de preservar sus capacidades generales.

La version 2 es una fusion ponderada por pesos de dos ajustes finos LoRA: 0.7 veces la actualizacion de pesos del primer ajuste fino mas 0.3 veces la del segundo. La fusion es exacta (las dos actualizaciones de bajo rango se concatenan, con rango 32 en total) y no implica entrenamiento adicional. El primer ajuste fino (la primera version) uso 739 muestras y 784k tokens, incluyendo 238 intentos exitosos del propio modelo base y 277 autorreparaciones (el modelo corrigiendo sus propios intentos fallidos con la salida del compilador). Una innovacion clave es el uso de una compuerta de validacion: cada respuesta de entrenamiento se verifico compilando el codigo, ejecutando tests ocultos y aplicando lint, y las respuestas que no la superaban se descartaron.

## Capacidades

- Generacion de codigo en Rust que compila, supera tests ocultos y pasa la verificacion de clippy.
- Razonamiento en modo thinking (conserva el thinking mode del modelo base).
- Reparacion de codigo: autorreparacion de intentos fallidos a partir de la salida del compilador.
- Escritura de tests propios (modulos `#[cfg(test)]`) a partir de la descripcion de la tarea.
- Tareas de calidad: correccion de bugs, refactorizacion, escritura de tests y dominios nuevos.
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque no se documenta su uso especifico en esta ficha.
- Capacidades generales de texto preservadas (distribucion de tokens cercana al base: KL 0.024 nats/token y 94.3% de acuerdo top-1).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el flujo con compilador en el bucle sugiere uso iterativo.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Generacion de funciones Rust en produccion: el modelo escribe funciones como `pub fn median(xs: &mut [i64]) -> Option<f64>` que compilan y pasan tests, adecuado para integrarse en pipelines de generacion de codigo con validacion por compilador.
- Reparacion automatica de errores de compilacion: dado un intento fallido y la salida del compilador, el modelo repara su propio codigo, lo que permite bucles de reintento que casi duplican la tasa de exito (hasta 38.9% global con 4 respuestas y dos reintentos).
- Refactorizacion con garantia de lint: el modelo puede refactorizar codigo existente y el resultado solo se acepta si ademas pasa clippy, util para mantener la calidad en bases de codigo grandes.
- Generacion de tests unitarios: el modelo escribe modulos de test a partir de la descripcion de la tarea, lo que sirve para aumentar la cobertura en proyectos Rust sin tests previos.
- Asistente de codigo en IDE con validacion en bucle: integrado en un editor, el modelo propone codigo y un orquestador lo compila, aplica clippy y reintenta con los errores, aprovechando la mejora documentada con el compilador en el bucle.
- Correccion de bugs en dominios nuevos: la tier Quality (correccion de bugs, refactorizacion, tests y dominios nuevos) muestra la mayor mejora (+7.3 puntos), por lo que es adecuado para tareas de mantenimiento en codigo Rust desconocido.
- Evaluacion y seleccion de candidatos: el modelo puede generar multiples respuestas y escribir sus propios tests para clasificarlas, util en pipelines de generacion con ranking interno (hasta 43.0% global con 8 respuestas).

## Benchmarks y rendimiento

Tasa de acierto (pass rate): proporcion de respuestas cuyo codigo supera los tests ocultos de la tarea. Cada tarea se muestreo 4 veces en cada una de dos ejecuciones de evaluacion, con thinking activado y sin system prompt.

| Tasa de acierto | Easy (29 tareas) | Hard (40) | Quality (29) | Dev (82) | All (180) |
|---|---|---|---|---|---|
| Qwen3.5-4B (8-bit) | 43.5% | 6.9% | 8.6% | 20.1% | 19.1% |
| Qwen3.5-4B-RustCoder v2 | 53.0% | 8.1% | 15.9% | 23.6% | 23.7% |

Con compilador en el bucle (mismos tiers; los tests ocultos solo califican la respuesta conservada):

| Configuracion | Easy | Hard | Quality | Dev | All |
|---|---|---|---|---|---|
| Primera respuesta | 53.0% | 8.1% | 15.9% | 23.6% | 23.7% |
| 4 respuestas, conservar una que compile y pase clippy, hasta dos reintentos con errores del compilador | 81.2% | 22.4% | 33.1% | 34.0% | 38.9% |
| Igual con 8 respuestas, ordenadas por tests unitarios que el modelo escribe | 84.5% | 26.2% | 36.0% | 39.0% | 43.0% |

Capacidad general frente al base (subconjuntos de cada benchmark):

| | MMLU (200) | ARC-Challenge (150) | GSM8K (100) | HellaSwag (150) |
|---|---|---|---|---|
| Qwen3.5-4B (8-bit) | 69.5% | 89.3% | 91.0% | 80.7% |
| Qwen3.5-4B-RustCoder v2 | 69.5% | 90.0% | 94.0% | 80.7% |

Mejora sobre el base: +4.6 puntos agrupados en las 180 tareas (IC 95% +1.8 a +7.4); 52 tareas mejoraron y 25 empeoraron. Sobre la primera version: +3.2 puntos (IC 95% +1.0 a +5.3). Al menos 1 de 4 intentos pasa en el 86% de las tareas Easy y en el 21% de las Hard.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint bf16 pesa aproximadamente 18.2 GB (tamano del repo), por lo que la inferencia en bf16 requiere del orden de 18-20 GB de VRAM. La version MLX-8bit reduce el requisito a aproximadamente 9-10 GB y la version GGUF permite cuantizaciones adicionales.
- GPU recomendadas: A100, H100 o GPUs con al menos 24 GB de VRAM (RTX 3090, RTX 4090) para bf16; GPUs de 12-16 GB para cuantizaciones de 8 bits o inferiores.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) en bf16 y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: transformers (con soporte de Qwen3.5), llama.cpp (version GGUF), MLX (Apple Silicon, version MLX-8bit). vLLM, Ollama y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput estimados: no disponible. Las respuestas consumen de media unos 1.2k tokens (tareas Easy) a 1.8k tokens (tareas Hard) con thinking activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Rust (All 180) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-RustCoder v2 | 4.5B | no disponible | 23.7% (hasta 43.0% con compilador) | apache-2.0 | Hugging Face, GGUF, MLX |
| Qwen3.5-4B (base) | 4.5B | no disponible | 19.1% | apache-2.0 | Hugging Face |
| Qwen3.5-4B-RustCoder v1 | 4.5B | no disponible | 20.5% (inferido de +3.2 sobre v2) | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos especializados en Rust para una comparativa mas amplia; los datos de la tabla se limitan a los proporcionados en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede entrar en bucles de razonamiento; la model card advierte que un intento que alcanza el limite de tokens suele estar atascado en un bucle, por lo que conviene remuestrear en lugar de aumentar el limite.
- Limitaciones de contexto o idioma: la model card declara unicamente ingles; la longitud de contexto no esta disponible. El modelo esta especializado en Rust, por lo que su rendimiento en otros lenguajes no esta documentado.
- Restricciones de licencia: licencia Apache 2.0, que permite uso comercial; no obstante, conviene verificar las condiciones del modelo base Qwen3.5-4B.
- Caveats para produccion: se recomienda usar sin system prompt (un prompt de estilo largo provoco razonamiento desbocado en el modelo base), mantener thinking activado y limitar la salida a unos 4096 tokens, con temperatura 0.6, top-p 0.95 y top-k 20. La validacion con compilador mejora sustancialmente la tasa de exito y deberia incorporarse en produccion.
- Las tiers de evaluacion son pequenas, por lo que los margenes por tier son amplios; la mejora en la tier Hard (+1.2) no es concluyente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder
- Version MLX-8bit: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder-MLX-8bit
- Version GGUF: https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder-GGUF
- Primera version (revision fde9e38): https://huggingface.co/alan13367/Qwen3.5-4B-RustCoder/tree/fde9e383e70a64a83d83ab0fbe8dc0495bd1c821
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de transformers: https://github.com/huggingface/transformers
