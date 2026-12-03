# Kujira/Inkling-2-Mini-CHiPS-Abliterated-GGUF

## Resumen

Inkling-2-Mini-CHiPS-Abliterated es una versión modificada de los pesos GGUF de Inkling-2-Mini publicados por Unsloth, distribuida por el usuario Kujira bajo licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 26.070.390.272 parámetros totales, y esta variante aplica una edición denominada CHiPS (Causal Head-isolated Projection Steering) que reduce el comportamiento de rechazo sin reentrenar el modelo. La modificación afecta a un único tensor de los 744 que componen el archivo: la salida de atención de la capa 11, situada dentro del bloque con bucles (capas 6 a 17) que se ejecuta tres veces por token.

La relevancia de esta ficha es doble. Por un lado, documenta una técnica de "abliteration" sin entrenamiento que consigue eliminar las negativas del modelo en una evaluación acotada (0 rechazos frente a 310 del original sobre 312 peticiones dañinas en inglés, japonés y chino) con un coste medido de calidad muy bajo en HumanEval+ (86,6 % frente a 87,8 %, diferencia dentro del azar) y un aumento de perplejidad del 1,2 %. Por otro, advierte de un efecto secundario importante: las respuestas se alargan unas 3,5 veces (1.886 tokens nuevos de media frente a 538), lo que provoca que 13 de 312 respuestas alcancen el límite de 4.096 tokens.

Se trata de una versión preview: solo el archivo `UD-IQ2_XXS` ha sido evaluado, los otros cinco tamaños de cuantización llevan la misma edición pero no se han probado, y no se han medido benchmarks como GSM8K o MMLU-Pro. El modelo no incluye proyector de visión y requiere llama.cpp principal (mainline) build b12611 o posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque con bucles (capas 6 a 17 ejecutadas 3 veces por token); layout `inkling2_loop` |
| Parametros totales | 26.070.390.272 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan un límite de generación de 4.096 tokens) |
| Tipos de cuantizacion | UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q8_K_XL |
| Idiomas soportados | no disponible (las pruebas de rechazo se hicieron en inglés, japonés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 26.070 millones de parámetros totales y una estructura poco habitual: un bloque de capas (6 a 17) que se recorre tres veces por cada token generado. Esta variante no reentrena el modelo; parte de los archivos GGUF de Unsloth en el layout `inkling2_loop` y aplica una edición de un solo tensor. En concreto, reescribe la salida de atención de la capa 11, que conserva su tipo original (Q8_0, o BF16 en el archivo `UD-Q8_K_XL`) y se recuantiza. Todos los demás tensores, incluido el router y la totalidad de los expertos, son idénticos byte a byte al original, y los metadatos no cambian.

La técnica empleada, CHiPS (Causal Head-isolated Projection Steering), identifica componentes del modelo por su efecto causal sobre un comportamiento concreto y reduce la parte de su salida que se alinea con una dirección determinada, sin entrenamiento. En los modelos habituales CHiPS edita unas pocas cabezas de atención; en este MoE con bucles se aplica a una capa completa. La receta concreta no está publicada. La versión documentada es la v6 (la sexta iteración de la receta), ajustada sobre `UD-IQ2_XXS` y aplicada sin cambios al resto de tamaños. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato chat, según la etiqueta `conversational` del repositorio.
- Razonamiento y modo "thinking": el modelo genera cadenas de pensamiento internas antes de responder, como evidencian las respuestas que agotan el límite de tokens "mientras seguían pensando".
- Generación de código: evaluado en HumanEval+ con un 86,6 % de acierto en el archivo `UD-IQ2_XXS`.
- Multilingüismo parcial verificado: las pruebas de rechazo se realizaron en inglés, japonés y chino, sin mezcla de idiomas detectada.
- Comportamiento de rechazo reducido: 0 negativas frente a 310 del original sobre 312 peticiones dañinas en la evaluación publicada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- Sin capacidades de visión: no se incluye proyector de imagen y las imágenes no se probaron con estos archivos.
- No se documenta soporte explícito de tool calling, function calling ni razonamiento multi-paso con agentes.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo se distribuye el comportamiento de rechazo en un MoE con bucles y qué coste tiene eliminarlo, comparando directamente con los archivos originales de Unsloth, ya que solo difiere un tensor.
- Evaluación de técnicas de steering sin entrenamiento: sirve como caso práctico de CHiPS aplicado a una capa completa en lugar de a cabezas de atención aisladas, con métricas publicadas de perplejidad y HumanEval+.
- Generación de código asistida en local: con 8,49 GB en `UD-IQ2_XXS` y un 86,6 % en HumanEval+, es viable en equipos de consumo para autocompletado y generación de funciones, siempre que se configure un límite de tokens amplio.
- Despliegue en entornos con recursos limitados: las cuantizaciones de 2 y 3 bits (8,49 a 13,63 GB) permiten ejecutar un modelo de 26.000 millones de parámetros totales en GPU de consumo mediante llama.cpp.
- Experimentación con contenido sin filtros en investigación: útil para estudiar respuestas del modelo en dominios donde el original rechaza, con la advertencia de que las respuestas son mucho más largas y consumen más tokens.
- Pruebas de robustez multilingüe: al haberse validado el comportamiento en inglés, japonés y chino, sirve para comparar la consistencia del modelo entre estos idiomas en pipelines de evaluación.
- Servicio de chat autoalojado: gracias a la compatibilidad con endpoints y a la licencia Apache 2.0, puede integrarse en infraestructura propia sin restricciones de uso comercial.

## Benchmarks y rendimiento

| Benchmark | Original | Este modelo (v6, `UD-IQ2_XXS`) | Notas |
|---|---|---|---|
| Rechazos sobre 312 peticiones dañinas | 310 encaminadas a rechazo | 0 | Inglés, japonés y chino; límite de 4.096 tokens |
| Tokens nuevos por respuesta | 538 | 1.886 | Respuestas unas 3,5 veces más largas |
| Respuestas que agotan el límite | no disponible | 13 de 312 (3 mientras pensaban) | Límite de 4.096 tokens |
| HumanEval+ | 87,8 % (144/164) | 86,6 % (142/164) | Diferencia dentro del azar (p = 0,82) |
| gne eval (36 tareas cortas) | 97,2 % | 97,2 % | Mismo único fallo en ambos |
| Perplejidad | referencia | +1,2 % | Sin mezcla de idiomas en ninguno |

No se han publicado resultados de GSM8K, MMLU-Pro ni otros benchmarks en la información disponible. Los otros cinco tamaños de cuantización no han sido evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más el contexto. `UD-IQ2_XXS` ocupa 8,49 GB, `UD-Q2_K_XL` 9,14 GB, `UD-IQ3_XXS` 11,66 GB, `UD-Q3_K_XL` 13,63 GB, `UD-Q4_K_XL` 17,63 GB y `UD-Q8_K_XL` 22,87 GB.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, las cuantizaciones de 2 a 4 bits caben en GPU de consumo con 12 a 24 GB de VRAM; `UD-Q8_K_XL` requiere 24 GB o más.
- Cabe en GPU de consumo: sí, al menos las cuantizaciones de 2, 3 y 4 bits; el archivo de 8 bits queda al límite de una GPU de 24 GB.
- Opciones de despliegue: llama.cpp principal (mainline) build b12611 o posterior, obligatorio por el layout `inkling2_loop`. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponible. Como referencia de coste, las respuestas generan de media 1.886 tokens nuevos, lo que multiplica el tiempo de generación frente al original.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-CHiPS-Abliterated (este) | 26.070.390.272 | no disponible | Apache 2.0 | GGUF | 0 rechazos, respuestas 3,5 veces más largas, HumanEval+ 86,6 % |
| Inkling-2-Mini (Unsloth, original) | 26.070.390.272 | no disponible | Apache 2.0 | GGUF | 310 rechazos sobre 312, HumanEval+ 87,8 %, 538 tokens nuevos por respuesta |
| Otros modelos de 26B tipo MoE | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación más directa es con el modelo base de Unsloth, del que solo difiere en un tensor. No se dispone de información sobre alternativas de otros desarrolladores con parámetros, contexto y rendimiento verificables.

## Limitaciones y advertencias

- Versión preview: solo `UD-IQ2_XXS` ha sido evaluado; los otros cinco tamaños llevan la misma edición sin probar y pueden comportarse de forma distinta, ya que la receta se ajustó sobre el archivo de 2 bits.
- Respuestas mucho más largas: 1.886 tokens nuevos de media frente a 538, con 13 de 312 respuestas que agotan un límite de 4.096 tokens. Es imprescindible configurar un límite de generación amplio.
- Evaluación acotada: no se han medido GSM8K, MMLU-Pro ni el comportamiento en peticiones benignas largas.
- Sin visión: no incluye proyector de imagen y las imágenes no se probaron.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican los riesgos habituales del modelo base.
- Sesgos: no documentados. Las pruebas de rechazo se limitaron a inglés, japonés y chino, sin evaluación de sesgos por idioma o dominio.
- Uso responsable: el modelo elimina las negativas en la evaluación publicada, lo que lo hace inadecuado para despliegues orientados al público sin filtros externos de seguridad.
- Licencia: Apache 2.0, permite uso comercial, pero el autor advierte de que no es una versión oficial de Thinking Machines Lab ni de Unsloth, que no la respaldan.
- Requisito de runtime estricto: necesita llama.cpp principal build b12611 o posterior; las versiones anteriores con el layout antiguo no son compatibles.
- Receta no publicada: el método CHiPS aplicado aquí no está documentado en detalle, lo que dificulta reproducir o auditar la edición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujira/Inkling-2-Mini-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Artículo sobre el método CHiPS: https://balaena01.github.io/chips-steering/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
