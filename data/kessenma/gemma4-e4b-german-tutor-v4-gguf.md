# kessenma/gemma4-e4b-german-tutor-v4-gguf

## Resumen

Gemma 4 E4B German Tutor v4 (GGUF) es una cuantización en formato GGUF de un ajuste fino del modelo Gemma 4 E4B, publicado por el usuario kessenma. Está especializado en la enseñanza del alemán como lengua extranjera y forma parte del motor conversacional de la aplicación Die Kartei. El modelo parte de una versión de 4 bits en formato MLX (`kessenma/gemma4-e4b-german-tutor-v4-4bit`), que a su vez deriva de la familia Gemma 4 de Google, y se distribuye con pesos cuantizados para su uso con llama.cpp.

El repositorio contiene tres variantes de cuantización (Q4_K_M, Q4_0 y una referencia MLX 4-bit) y el autor reporta puntuaciones de una suite de evaluación propia de la aplicación sobre 203 frases. El modelo está pensado para ejecutarse localmente con `llama-server` y espera los system prompts específicos de la app; sin ellos se comporta como un modelo de chat genérico.

Con 7.518.069.290 parámetros reales según los safetensors del modelo base, un tamaño de repositorio de 10,5 GB y soporte únicamente para alemán e inglés, es una opción de despliegue ligero orientada a un caso de uso muy concreto: tutoría de idiomas en una aplicación de fichas de vocabulario y frases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles de capas y atención no disponibles) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q4_0 (GGUF); MLX 4-bit como referencia |
| Idiomas soportados | de, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF, safetensors (modelo base), MLX (modelo base 4-bit) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Gemma 4 E4B, una variante de la familia Gemma 4 de Google. La model card no detalla la arquitectura interna (número de capas, cabezas de atención, tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa), por lo que estos datos deben considerarse no disponibles. El proceso de ajuste fino se realizó sobre el modelo base de 4 bits en MLX y el autor remite a la model card de `kessenma/gemma4-e4b-german-tutor-v4-4bit` para conocer los datos de entrenamiento y el filtrado de salida de la aplicación.

Los archivos GGUF se generaron a partir de los pesos MLX 4-bit: primero se de-cuantizaron a bf16 y después se volvieron a cuantizar a Q4_K_M y Q4_0. El autor indica que las puntuaciones de estos GGUF son prácticamente idénticas a las del modelo MLX original, lo que sugiere que la doble cuantización no degradó de forma apreciable el rendimiento en su suite de evaluación. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en alemán e inglés, orientada a la tutoría de idiomas.
- Corrección y explicación de frases en alemán dentro del contexto de la aplicación Die Kartei.
- Gestión de conversaciones multi-turno con los system prompts específicos de la app.
- Evaluación de frases de práctica mediante una suite propia (core, extensión y frases reservadas).
- Compatibilidad con endpoints (`endpoints_compatible`) para su integración en servicios.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Tutor de alemán en aplicación móvil: el modelo gestiona diálogos de práctica con el alumno y evalúa sus respuestas, usando los system prompts de Die Kartei para mantener el rol de tutor y el filtro de salida de la app.
- Corrección de frases y ejercicios de vocabulario: integrado en la suite de evaluación de la aplicación (203 frases), puede puntuar y comentar las respuestas del estudiante sobre fichas de vocabulario.
- Despliegue local en escritorio: gracias a su tamaño de 5,2-5,3 GB en Q4, puede ejecutarse con `llama-server` en equipos de consumo sin depender de la nube, lo que resulta útil para aplicaciones de aprendizaje offline.
- Prototipado de asistentes lingüísticos: sirve como base para experimentar con ajustes finos adicionales o para comparar el comportamiento de un tutor especializado frente a un chat genérico.
- Evaluación comparativa de cuantizaciones: los tres artefactos publicados (Q4_K_M, Q4_0 y MLX 4-bit) permiten medir el impacto de la cuantización en una tarea concreta con la suite del autor.
- Integración en pipelines de CI para control de calidad: la puntuación sobre 203 frases puede automatizarse como test de regresión al modificar prompts o pesos.

## Benchmarks y rendimiento

| Modelo / formato | Tamano | Puntuacion (sobre 203) |
|---|---|---|
| GGUF Q4_K_M | 5,3 GB | 185 |
| GGUF Q4_0 | 5,2 GB | 184 |
| MLX 4-bit (referencia) | no disponible | 182 |

Las puntuaciones corresponden a la suite de evaluación propia de la aplicación (frases core, de extensión y reservadas), con el filtro de salida de la app activado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6,5 GB para Q4_K_M y Q4_0, incluyendo overhead de contexto; el repositorio completo ocupa 10,5 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); también viable en Apple Silicon vía Metal con llama.cpp.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en cuantización Q4.
- Opciones de despliegue: llama.cpp (`llama-server -m ... --jinja`), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF; el modelo base MLX requiere mlx-lm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 4 E4B German Tutor v4 (GGUF) | 7,52 B | no disponible | gemma | GGUF, MLX | Ajuste fino para tutoría de alemán |
| Gemma 4 E4B (base) | ~7,5 B (no confirmado) | no disponible | gemma | safetensors | Modelo generalista del que deriva; sin especialización en alemán |
| Modelos de tutoría de idiomas | no disponible | no disponible | variable | variable | No se dispone de comparativas publicadas en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El modelo espera los system prompts de la aplicación Die Kartei; sin ellos responde como un chat genérico y pierde su comportamiento de tutor.
- Solo soporta alemán e inglés; no se garantiza calidad en otros idiomas.
- La licencia Gemma impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los Gemma Terms of Use antes de desplegarlo en producción.
- Riesgo de alucinación en correcciones gramaticales o explicaciones lingüísticas, especialmente fuera del dominio de las frases de entrenamiento.
- La evaluación se basa únicamente en la suite interna del autor (203 frases), sin benchmarks estándar ni validación independiente.
- El proceso de doble cuantización (MLX 4-bit a bf16 y de nuevo a Q4) puede introducir pérdidas menores no cuantificadas fuera de la suite del autor.
- No se documentan sesgos específicos, pero al derivar de un modelo base generalista puede heredar sesgos de Gemma 4.
- El repositorio tiene pocas descargas (645) y ningún like, por lo que carece de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kessenma/gemma4-e4b-german-tutor-v4-gguf
- Modelo base 4-bit: https://huggingface.co/kessenma/gemma4-e4b-german-tutor-v4-4bit
- Licencia Gemma: https://ai.google.dev/gemma/terms
- llama.cpp: https://github.com/ggml-org/llama.cpp
