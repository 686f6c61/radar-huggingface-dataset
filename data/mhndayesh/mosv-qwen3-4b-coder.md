# mhndayesh/MoSV-Qwen3-4B-Coder

## Resumen

MoSV-Qwen3-4B-Coder es un modelo derivado de Qwen/Qwen3-4B-Instruct-2507 que aplica la técnica MoSV (Mixture of Steering Vectors) para modificar el estilo de respuesta del modelo base en tres dominios de ingeniería del software: depuración (debugging), rendimiento (performance) y seguridad (security). El modelo base permanece congelado; sobre él se añaden pequeños "expertos" de vectores de dirección en tres capas concretas (9, 18 y 27) que un router selecciona token a token, o bien elige "none" para que el modelo responda como el Qwen original. Lo desarrolla mhndayesh como publicación de investigación.

La relevancia de este modelo es metodológica más que de capacidades: demuestra que es posible enseñar "cómo responder" (estructurar un diagnóstico, priorizar qué limita un sistema, razonar sobre superficies de ataque) sin reentrenar los pesos del modelo base ni añadir hechos nuevos. El resultado es un GGUF de 4,30 GB que se ejecuta en llama.cpp y que, según los datos del autor, mejora sustancialmente el cumplimiento de hábitos de respuesta en los tres dominios evaluados.

El modelo tiene 4.034.295.296 parámetros, se distribuye bajo licencia Apache 2.0, soporta únicamente inglés y está pensado para inferencia local. No está entrenado para escribir mejor código, sino para estructurar mejor las respuestas ante preguntas de ingeniería.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B-Instruct-2507) con capas MoE de steering en capas 9, 18 y 27; arquitectura llama.cpp `hy_v3` |
| Parametros totales | 4.034.295.296 |
| Parametros activos | no disponible (no es un MoE de cómputo; los expertos son vectores de steering, no matrices de pesos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (único archivo publicado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4.304.120.544 bytes; Qwen3-4B-Instruct-2507 Q8_0 + 24 MB de expertos y routers) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parámetros. Sobre él, MoSV añade en las capas 9, 18 y 27 un módulo MoE con cuatro opciones por capa (none, debugging, performance, security) y selección top-1. Cada "experto" es un vector de steering de pequeño tamaño, no un bloque de pesos completo: el modelo base queda congelado y solo se aprenden las direcciones de activación y los routers. El archivo GGUF resultante pesa 4,30 GB, de los cuales solo 24 MB corresponden a expertos y routers.

El entrenamiento se organizó en dos fases. Primero se entrenó el router con 36.458 textos en cuatro clases; las preguntas de diseño se clasificaron como performance o security mediante Claude Haiku (24.152 etiquetas), mientras que los informes de errores y los prompts cotidianos no requirieron clasificación. Después se entrenaron los vectores de steering. El autor indica que el desarrollo y las pruebas se hicieron exclusivamente en AMD (RX 9070 XT con Vulkan para inferencia y ROCm PyTorch en Windows para entrenamiento); NVIDIA no está probado y el código de entrenamiento podría requerir cambios en esa plataforma. No se especifican el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre la base de Qwen3-4B-Instruct-2507.
- Respuestas estructuradas para informes de errores: parte de lo que muestra el informe, vincula cada causa a una pista, indica cómo confirmarla y mantiene el arreglo en condicional.
- Razonamiento sobre rendimiento: identifica primero qué limita el sistema, nombra los componentes concretos, señala qué debe mantenerse correcto, qué medir y a qué coste.
- Razonamiento sobre seguridad: identifica quién podría abusar del sistema y a qué tendría acceso, qué controla cada verificación, aplicación de mínimo privilegio, rollback y qué queda expuesto.
- Enrutado automático por token entre los tres expertos y el modo "none" (comportamiento del Qwen original).
- No incorpora tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Asistente de triaje de incidencias: el experto de debugging estructura la respuesta ante un informe de error sin código adjunto, enumerando causas probables, la pista que respalda cada una y cómo confirmarla antes de aplicar un arreglo.
- Revisión de arquitectura orientada a rendimiento: el experto de performance obliga a identificar el cuello de botella antes de proponer cachés, índices o cambios en el modelo de datos, lo que encaja en revisiones de diseño previas a implementación.
- Consultas de seguridad en revisiones de código y despliegue: el experto de security razona sobre superficies de ataque, controles de acceso, cifrado y planes de rollback, útil como primera pasada en un checklist de revisión.
- Soporte interno a desarrolladores: desplegado con llama.cpp en una estación de trabajo, responde preguntas cotidianas en modo "none" y activa el experto adecuado cuando la consulta entra en debugging, rendimiento o seguridad.
- Generación de documentación post-incidente: a partir de un informe de bug, produce una explicación estructurada con causa, evidencia y verificación, aprovechando que las respuestas de debugging se acortaron de 1.533 a 912 tokens de media.
- Evaluación de técnicas de steering: como referencia de investigación para comparar MoSV frente a fine-tuning completo o prompting explícito de reglas, dado que el autor publica la pérdida en textos reservados (1,205 del Qwen plano frente a 0,519 de este modelo y 0,433 del Qwen con las reglas en el prompt).
- Prototipado local en hardware de consumo: al ser un GGUF Q8_0 de 4,30 GB, cabe en GPUs de consumo y permite experimentar con enrutado por dominio sin infraestructura de servidor.

## Benchmarks y rendimiento

Los datos provienen de la model card. Se evaluaron 120 prompts no usados en el entrenamiento del router ni de los expertos (40 por tema), en formato plano y sin instrucciones, respondidos por este GGUF y por Qwen3-4B Q8_0 en llama.cpp con el muestreo recomendado de Qwen. Cada respuesta fue juzgada por Claude Haiku con cuatro comprobaciones sí/no de comportamiento y una comprobación de guarda.

| Tema | Comportamiento, base → MoSV | MoSV mejor / peor / igual | Guarda, base → MoSV | Tokens de respuesta | Cortadas a 2.048 tokens |
|---|---|---|---|---|---|
| Debugging | 0,09 → 0,59 | 39 / 0 / 1 | 0,98 → 1,00 | 1.533 → 912 | 0 → 0 |
| Performance | 0,21 → 0,48 | 26 / 2 / 12 | 0,50 → 0,63 | 1.544 → 1.488 | 10 → 1 |
| Security | 0,34 → 0,78 | 29 / 2 / 9 | 0,70 → 0,75 | 1.538 → 1.431 | 9 → 1 |

Rendimiento del router sobre 4.137 textos reservados (porcentaje de tokens enviados al experto correcto):

| | none | debugging | performance | security |
|---|---|---|---|---|
| Prompts | 99,3 / 99,5 / 99,4% | 97-98% | 83-87% | 87-89% |
| Respuestas | 99,5 / 99,9 / 99,7% | 99-100% | 94-96% | 62-67% (solo 8 respuestas) |

Pérdida en textos reservados: Qwen plano 1,205; este modelo 0,519; Qwen plano con las reglas en el prompt 0,433. El autor advierte que los 40 prompts de debugging provienen del split de desarrollo de modelos anteriores: nunca se entrenaron, pero no son un conjunto de test bloqueado. No se han publicado resultados en MMLU, HumanEval, GSM8K ni benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 4,5-5 GB para el archivo Q8_0 de 4,30 GB más el contexto y los buffers de cómputo.
- GPU probadas por el autor: AMD RX 9070 XT con Vulkan (build local de un fork de llama.cpp en Windows). NVIDIA no está probado.
- Cabe en GPU de consumo: sí, con 8 GB de VRAM o más; el Q8_0 completo requiere al menos ese margen.
- Despliegue: llama.cpp (`llama-server`) y LM Studio. El autor indica que el archivo usa la arquitectura `hy_v3` y que deberían cargarlo otros builds de llama.cpp que la soporten, aunque no lo ha probado con este archivo concreto; LM Studio con runtime ROCm 2.80.1 ejecutó el archivo v4 anterior, de la misma arquitectura.
- Muestreo recomendado: temperatura 0,7, top-k 20, top-p 0,8, min-p 0, repeat penalty 1,0 (desactivado) y el resto de samplers desactivados explícitamente, porque `llama-server` activa algunos por defecto (min_p 0,05).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MoSV-Qwen3-4B-Coder | 4.034.295.296 | no disponible | Qwen3-4B con steering por dominio | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 | 4.000 millones (aprox.) | no disponible | Modelo base instruct generalista | Apache 2.0 | Pesos completos en Hugging Face |
| MoSV-Qwen3-4B | no disponible | no disponible | Igual técnica con siete temas | Apache 2.0 | GGUF en Hugging Face |
| MoSV-Gemma-4-12B | no disponible | no disponible | Igual técnica sobre Gemma 4 12B | no disponible | Hugging Face |

La comparación directa más útil es contra el propio Qwen3-4B-Instruct-2507: este modelo mejora el comportamiento estructurado en debugging, performance y security (0,09→0,59, 0,21→0,48 y 0,34→0,78) y reduce la pérdida en textos reservados de 1,205 a 0,519, a costa de un sobrecoste de 24 MB y de quedar limitado al inglés y al formato GGUF.

## Limitaciones y advertencias

- Enseña estilo de respuesta, no hechos nuevos: no está entrenado para escribir mejor código ni para mejorar la corrección factual.
- Solo inglés; no hay soporte multilingüe declarado.
- Solo se publica Q8_0 en GGUF; no hay safetensors ni otras cuantizaciones, lo que limita el despliegue en GPUs con menos de 8 GB.
- El router de security acierta solo entre el 62% y el 67% en respuestas (con solo 8 respuestas evaluadas), por debajo del resto de expertos.
- La evaluación se hizo con 120 prompts juzgados por Claude Haiku, una sola vez y sin conjunto de test bloqueado en debugging; los resultados no son un benchmark independiente.
- Las respuestas base de performance y security se truncaron en 10 y 9 casos respectivamente por el límite de 2.048 tokens, lo que puede infravalorar las comprobaciones del modelo base.
- La comprobación de guarda no es una verificación general de corrección, solo evita que una respuesta gane hábitos empeorando.
- Entrenado y probado solo en AMD; en NVIDIA el código de entrenamiento podría requerir cambios y la inferencia no está verificada.
- Riesgo de alucinación heredado de Qwen3-4B-Instruct-2507, no mitigado por los vectores de steering.
- Licencia Apache 2.0 permite uso comercial, pero el autor la califica de publicación de investigación y no ofrece garantías de robustez en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mhndayesh/MoSV-Qwen3-4B-Coder
- Repositorio y pipeline completo: https://github.com/mhndayesh/MoSV-Mixture-of-Steering-Vectors
- Colección MoSV: https://huggingface.co/collections/mhndayesh/mosv-mixture-of-steering-vectors-models-6b0741f6d2a1ae60f85f3dbb
- MoSV-Qwen3-4B (siete temas): https://huggingface.co/mhndayesh/MoSV-Qwen3-4B
- MoSV-Gemma-4-12B: https://huggingface.co/mhndayesh/MoSV-Gemma-4-12B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
