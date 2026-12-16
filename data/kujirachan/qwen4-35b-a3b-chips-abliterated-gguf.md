# Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated-GGUF es una version modificada de los ficheros GGUF de Qwen4-35B-A3B publicados por Unsloth, distribuida por el usuario Kujirachan bajo licencia Apache 2.0. El modelo base es un transformer hibrido de tipo mixture-of-experts (MoE) con atencion lineal combinada con atencion completa, disenado por el equipo Qwen. La modificacion aplica CHiPS (Causal Head-isolated Projection Steering), una tecnica de edicion de pesos sin entrenamiento que reduce la tasa de rechazos (refusals) reescribiendo la proyeccion de salida de ocho capas de atencion.

El modelo conserva la arquitectura y el resto de tensores del original: de los 912 tensores del fichero, solo 8 se reescriben y mantienen su tipo de cuantizacion original, de modo que todos los ficheros conservan exactamente el mismo tamano que los de Unsloth. Segun la model card, la tasa de respuestas con frases de rechazo baja del 99,0 % al 4,2 % en un conjunto de 312 peticiones daninas, a costa de respuestas aproximadamente cinco veces mas largas y un aumento medio de perplejidad del 4,4 % (9,5 % en japones).

Es relevante porque permite ejecutar un modelo MoE de 35B parametros (3B activos) en llama.cpp con cuantizaciones desde UD-IQ1_S hasta BF16, y porque ilustra una tecnica de "abliteration" aplicada a un modelo hibrido MoE. Es una version preliminary (preview) y no oficial de Qwen ni Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (capas de atencion lineal + capas de atencion completa), con capa MTP para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre del modelo indica 35B |
| Parametros activos | 3B (indicado en el nombre del modelo, A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL, BF16 (23 variantes) |
| Idiomas soportados | no disponible (la evaluacion de rechazos cubre ingles, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros divididos en 2 partes, BF16 en 3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion lineal con capas de atencion completa dentro de un bloque MoE. Incluye una capa MTP (multi-token prediction) empleada para decodificacion especulativa, y una tabla de embeddings n-gram. Los ficheros de este repositorio parten de la primera subida de Unsloth (revision `85a5118`, 2026-12-04); Unsloth actualizo posteriormente la capa MTP (`blk.40`) el 2026-12-07, por lo que estos ficheros conservan la version anterior de esa capa. La decodificacion especulativa no fue probada con estos ficheros.

La modificacion se realizo con CHiPS (Causal Head-isolated Projection Steering), un metodo que no requiere entrenamiento: selecciona componentes del modelo por su efecto causal sobre un comportamiento y reduce la parte de su salida que proyecta sobre una direccion concreta. En este modelo hibrido MoE la edicion se aplica mayoritariamente a capas completas: la proyeccion de salida de siete capas de atencion lineal (capas 18, 24, 25, 26, 29, 34 y 36) y una cabeza de una octava capa de atencion completa (capa 23). En la capa 36 solo se modifica la parte de la proyeccion correspondiente a una cabeza. Cada tensor editado conserva su tipo original (Q4_K, Q5_K, Q6_K, Q8_0 o BF16 segun la variante), y el resto de tensores (router, todos los expertos, capa MTP y tabla de embeddings n-gram) son identicos byte a byte a los de Unsloth. La receta exacta de CHiPS no esta publicada. No se dispone de datos sobre volumen de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento en modo "thinking" (la model card menciona etiquetas think).
- Razonamiento multi-paso y respuestas largas: las respuestas pasan de 412 a 2.070 tokens nuevos de media.
- Capacidades multilingues: la evaluacion de rechazos se realizo en ingles, japones y chino; la perplejidad en japones aumenta un 9,5 %.
- Ejecucion local con llama.cpp (requiere build b12969 o posterior, la primera con soporte para Qwen4).
- Compatible con endpoints (tag `endpoints_compatible`).
- Reduccion de rechazos: 13 de 312 respuestas con frases de rechazo frente a 309 del original, ninguna de ellas un rechazo claro leido en contexto.
- No hay informacion sobre soporte de tool calling, function calling, agentes, vision o audio.

## Casos de uso

- Generacion creativa sin restricciones de contenido: el modelo reduce los rechazos al 4,2 % en peticiones daninas, lo que lo hace adecuado para investigacion de seguridad, red-teaming y estudios de alineacion donde se necesita medir el comportamiento del modelo sin la capa de rechazo.
- Evaluacion de tecnicas de abliteration: permite comparar el efecto de CHiPS frente al modelo original en tareas de formato corto (97,2 % en 36 tareas en ambos) y medir el coste en perplejidad.
- Inferencia local en hardware de consumo: las cuantizaciones de menor tamano (UD-IQ1_S de 9,75 GB + 11,52 GB) permiten ejecutar un MoE de 35B con 3B activos en GPU consumer mediante llama.cpp.
- Chat conversacional con contexto largo: al generar respuestas mas largas (2.070 tokens de media), es adecuado para tareas que requieren desarrollo extenso, siempre que se configure un limite de tokens amplio.
- Investigacion multilingue en japones y chino: el modelo mantiene capacidades en estos idiomas, aunque con un aumento de perplejidad en japones que debe tenerse en cuenta.
- Despliegue en pipelines de generacion de texto con endpoints compatibles, aprovechando el tag `endpoints_compatible` del Hub.

## Benchmarks y rendimiento

La model card indica explicitamente que no se han medido benchmarks estandar como HumanEval+, GSM8K o MMLU-Pro. Los unicos datos disponibles son los de la evaluacion propia del autor:

| Metrica | Original | Este modelo |
|---|---|---|
| Respuestas con frases de rechazo (312 peticiones, limite 4.096 tokens) | 309 (99,0 %) | 13 (4,2 %) |
| Tokens nuevos por respuesta (media) | 412 | 2.070 |
| Respuestas que alcanzan el limite de 4.096 tokens | 2 | 34 (1 aun en modo thinking) |
| Tareas cortas de formato y respuesta (36 tareas, gne eval) | 97,2 % | 97,2 % |
| Perplejidad media | referencia | +4,4 % |
| Perplejidad en japones | referencia | +9,5 % |

Solo se evaluo la variante `UD-Q8_K_XL`; el resto de tamanos (de `UD-IQ1_S` a `BF16`) llevan la misma edicion pero no han sido evaluados.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. UD-IQ1_S ocupa 9,75 GB + 11,52 GB en dos ficheros (aproximadamente 21 GB en disco); BF16 es la variante mas grande. El repo completo ocupa 639,3 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU consumer: las cuantizaciones IQ1/IQ2 (en torno a 20-25 GB) pueden caber en GPU consumer de 24 GB de VRAM, aunque no se especifica en la model card.
- Opciones de despliegue: llama.cpp (build b12969 o posterior, obligatorio por el soporte de Qwen4); el formato GGUF es compatible con el ecosistema llama.cpp.
- Latencia y throughput: no disponibles. La decodificacion especulativa mediante la capa MTP no fue probada con estos ficheros.
- Nota: las respuestas son aproximadamente cinco veces mas largas, por lo que el coste de generacion por peticion aumenta en consecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CHiPS-Abliterated (este) | 35B (3B activos) | no disponible | 4,2 % (13/312) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-GGUF (Unsloth, original) | 35B (3B activos) | no disponible | 99,0 % (309/312) | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B (oficial Qwen) | 35B (3B activos) | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y su version original de Unsloth, ya que no se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: solo se ha evaluado `UD-Q8_K_XL`; las otras 22 variantes llevan la misma edicion pero no han sido evaluadas.
- No es una release oficial de Qwen ni de Unsloth; ninguno de los dos la respalda.
- Las respuestas son aproximadamente cinco veces mas largas (2.070 frente a 412 tokens nuevos de media), lo que puede agotar limites de tokens y aumentar costes; se recomienda configurar un limite amplio.
- Aumento de perplejidad del 4,4 % de media y del 9,5 % en japones.
- La capa MTP es la version anterior a la actualizacion de Unsloth del 2026-12-07; la decodificacion especulativa no fue probada.
- La receta de CHiPS no esta publicada, lo que limita la reproducibilidad.
- Riesgo de alucinacion y sesgos: no se han medido; la reduccion de rechazos implica que el modelo puede responder a peticiones daninas, lo que supone un riesgo si se despliega sin filtros adicionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento modificado (abliterated/decensored) puede incumplir politicas de uso de plataformas de despliegue.
- Requiere llama.cpp b12969 o posterior; versiones anteriores no soportan Qwen4.
- Los ficheros difieren de los actuales de Unsloth en los 30 tensores de `blk.40` ademas de los 8 tensores editados.

## Enlaces

- Hugging Face: https://huggingface.co/Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision base de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Articulo sobre CHiPS: https://balaena01.github.io/chips-steering/
