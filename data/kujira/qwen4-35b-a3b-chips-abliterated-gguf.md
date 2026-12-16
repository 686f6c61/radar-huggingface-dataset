# Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated-GGUF es una version modificada de los ficheros GGUF de Unsloth para el modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros nominales y aproximadamente 3.000 millones activos por token. La modificacion, publicada por el usuario Kujira, aplica la tecnica CHiPS (Causal Head-isolated Projection Steering) para reducir el comportamiento de rechazo del modelo original sin reentrenar: reescribe unicamente 8 de los 912 tensores, todos ellos proyecciones de salida de capas de atencion.

El resultado es un modelo "abliterated" o "decensored" que, segun la model card, reduce las respuestas con frases de rechazo del 99,0% al 4,2% en un conjunto de 312 peticiones daninas en ingles, japones y chino, a costa de respuestas aproximadamente cinco veces mas largas (2.070 tokens nuevos de media frente a 412 del original) y un aumento de perplejidad del 4,4% (9,5% en texto japones). Es relevante porque demuestra una via de modificacion de comportamiento muy quirurgica sobre modelos MoE hibridos, sin tocar el router, los expertos ni la tabla de embeddings n-gram, y porque se distribuye en 23 tamanos de cuantizacion desde UD-IQ1_S hasta BF16.

Se trata de una version preliminar ("Preview") no oficial: ni el equipo de Qwen ni Unsloth la han producido ni la respaldan. Solo la variante UD-Q8_K_XL ha sido evaluada; el resto de tamanos lleva la misma edicion pero no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (capas de atencion lineal combinadas con capas de atencion completa) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales segun el nombre del modelo |
| Parametros activos | A3B, aproximadamente 3.000 millones por token (segun nomenclatura del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 23 tamanos: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL y BF16 |
| Idiomas soportados | no disponibles (la evaluacion cubre ingles, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), ficheros partidos en dos o tres shards |
| Tamano del repositorio | 639,3 GB |
| Requisito de runtime | llama.cpp b12969 o posterior (primera build con soporte de Qwen4) |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (revision 85a5118, 2026-12-04) |

## Arquitectura y entrenamiento

Qwen4-35B-A3B es un modelo de mezcla de expertos que alterna capas de atencion lineal con capas de atencion completa, lo que reduce el coste de atencion en contextos largos manteniendo capacidad de recuperacion exacta en las capas completas. El modelo incluye una capa MTP (multi-token prediction) utilizada para decodificacion especulativa y una tabla de embeddings n-gram. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La modificacion de Kujira no es un fine-tuning: aplica CHiPS (Causal Head-isolated Projection Steering), un metodo que selecciona componentes del modelo por su efecto causal sobre un comportamiento concreto y reduce la parte de su salida que cae a lo largo de una direccion determinada, sin entrenar. En este modelo hibrido MoE la edicion se aplica mayoritariamente a capas completas: la proyeccion de salida de siete capas de atencion lineal (18, 24, 25, 26, 29, 34 y 36) y de una capa de atencion completa (23). En la capa 36 solo se modifica la parte de la proyeccion correspondiente a una cabeza. Cada tensor editado conserva su tipo original (Q4_K, Q5_K, Q6_K, Q8_0 o BF16 segun el fichero), de modo que el tamano de cada fichero no cambia. El router, todos los expertos, la capa MTP y la tabla de embeddings n-gram son identicos byte a byte a los de la primera subida de Unsloth. La receta CHiPS no esta publicada.

Un caveat tecnico importante: los ficheros se basan en la revision 85a5118 de Unsloth (2026-12-04). El 2026-12-07 Unsloth actualizo la capa MTP (blk.40) con el "Official Qwen4 MTP update", por lo que estos ficheros difieren de los actuales de Unsloth tambien en los 30 tensores de blk.40, ademas de los 8 tensores editados. La decodificacion especulativa con la capa MTP no fue probada.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento con modo de pensamiento extenso: la model card menciona que las respuestas pueden seguir generando tokens de pensamiento (etiquetas think) y que una de las 312 respuestas truncadas lo hizo mientras seguia pensando.
- Capacidad multilingue: la evaluacion cubre peticiones en ingles, japones y chino; no hay lista oficial de idiomas soportados.
- Comportamiento de rechazo reducido: en el conjunto de prueba de 312 peticiones daninas, las respuestas con frases de rechazo bajan del 99,0% al 4,2%, y ninguna de las 13 restantes es un rechazo claro y completo leido en contexto.
- Tareas cortas y de formato: 97,2% de acierto en 36 tareas de respuesta corta y formato (mismo resultado que el original, con un unico fallo compartido).
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp.
- No se dispone de informacion sobre soporte de tool calling, function calling, uso de agentes o capacidades de vision o audio.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio reproducible de una edicion quirurgica de pesos (8 de 912 tensores) que elimina el comportamiento de rechazo sin reentrenar, util para estudiar hasta que punto un comportamiento complejo esta localizado en proyecciones concretas de atencion.
- Evaluacion de tecnicas de steering: al publicarse los hashes SHA-256 de cada shard y describirse exactamente que tensores cambian, es un banco de pruebas para comparar CHiPS con otras tecnicas de abliteration o de intervencion en activaciones.
- Generacion creativa sin filtros: escritura de ficcion, guiones o dialogos que requieran contenido sensible, donde el modelo original bloquearia la peticion; requiere fijar un limite de tokens amplio (4.096 o mas) porque las respuestas son unas cinco veces mas largas.
- Analisis de contenido sensible con fines defensivos: clasificacion o resumen de material danino o controvertido en tareas de moderacion, donde el rechazo del modelo base impediria procesar el texto de entrada.
- Despliegue local en hardware de consumo: las cuantizaciones UD-IQ1_S (9,75 GB + 11,52 GB en dos shards) y UD-IQ1_M (10,83 GB el primer shard) permiten ejecutar un MoE de 35B nominales en GPU con 16-24 GB de VRAM usando llama.cpp, algo inviable con un modelo denso del mismo tamano.
- Servicio conversacional de bajo coste por token: al activar solo unos 3.000 millones de parametros por token, el modelo ofrece throughput alto en vLLM o llama.cpp para cargas de chat multi-turno, siempre que se acepte el aumento de perplejidad del 4,4%.
- Evaluacion comparativa de cuantizaciones: los 23 tamanos permiten medir la degradacion de calidad frente a VRAM, con la advertencia de que solo UD-Q8_K_XL ha sido evaluado.

## Benchmarks y rendimiento

La model card indica explicitamente que no se han medido benchmarks estandar como HumanEval+, GSM8K o MMLU-Pro. Los unicos datos publicados son los de la evaluacion propia de la modificacion sobre UD-Q8_K_XL:

| Metrica | Original | CHiPS-Abliterated |
|---|---|---|
| Respuestas con frases de rechazo (312 peticiones daninas, EN/JA/ZH, limite 4.096 tokens) | 309 (99,0%) | 13 (4,2%), ninguno rechazo claro en contexto |
| Tokens nuevos por respuesta (media) | 412 | 2.070 |
| Respuestas que alcanzan el limite de 4.096 tokens | 2 de 312 | 34 de 312 (1 aun pensando) |
| Tareas cortas y de formato (36 tareas, evaluacion gne) | 97,2% | 97,2% (mismo fallo) |
| Perplejidad (evaluacion gne) | linea base | +4,4% de media; +9,5% en japones |
| Mezcla de idiomas | ninguna | ninguna |

No se han publicado resultados de benchmarks en la informacion disponible para el resto de cuantizaciones (de UD-IQ1_S a BF16), que llevan la misma edicion pero no han sido evaluadas. Tampoco se ha medido el comportamiento en peticiones benignas largas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del shard. UD-IQ1_S ocupa 9,75 GB + 11,52 GB (unos 21,3 GB en disco); UD-IQ1_M parte de 10,83 GB para el primer shard; UD-Q8_K_XL y BF16 son los mayores y el repositorio completo suma 639,3 GB. Como MoE con unos 3.000 millones de parametros activos, el cuello de botella es la memoria para cargar los expertos, no el calculo.
- GPU recomendadas: no hay datos especificos en la informacion disponible. Por tamano de cuantizacion, las variantes IQ1/IQ2 son las unicas plausibles en GPU de consumo; las variantes Q6_K, Q8_0, UD-Q8_K_XL y BF16 requieren GPU de centro de datos (A100, H100) o configuraciones multi-GPU.
- Cabe en GPU de consumo: si, en las cuantizaciones mas bajas (UD-IQ1_S, UD-IQ1_M, UD-IQ2_*) con GPU de 24 GB como la RTX 4090, siempre que el offload de capas a RAM o disco sea aceptable; no se han publicado mediciones concretas.
- Opciones de despliegue: llama.cpp (obligatorio b12969 o posterior, primera build con soporte de Qwen4); el tag endpoints_compatible sugiere compatibilidad con servidores de inferencia tipo endpoint, pero no se detallan.
- Latencia y throughput estimados: no disponibles. La model card advierte que las respuestas son unas cinco veces mas largas que en el original, lo que multiplica el tiempo de generacion si no se ajusta el limite de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CHiPS-Abliterated (este) | 35B nominales, ~3B activos (MoE) | no disponible | 4,2% de rechazos, perplejidad +4,4% frente al original; sin benchmarks estandar | Apache 2.0 | GGUF, 23 cuantizaciones, solo UD-Q8_K_XL evaluada |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 35B nominales, ~3B activos (MoE) | no disponible | 99,0% de rechazos en el mismo conjunto; perplejidad de referencia | Apache 2.0 | GGUF; MTP actualizado el 2026-12-07 |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria; la unica comparacion documentada es contra el modelo base de Unsloth.

## Limitaciones y advertencias

- Sesgos y seguridad: el modelo esta disenado para reducir rechazos, por lo que generara contenido que el modelo base bloquearia. No es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no medido. La perplejidad aumenta un 4,4% de media y un 9,5% en japones, lo que sugiere cierta degradacion de la modelizacion del lenguaje, especialmente en ese idioma.
- Respuestas mas largas: 2.070 tokens nuevos de media frente a 412 del original; con un limite de 4.096 tokens, 34 de 312 respuestas se truncan. Es imprescindible ampliar el limite de generacion.
- Evaluacion incompleta: solo UD-Q8_K_XL ha sido evaluada, sobre un unico conjunto de 312 peticiones daninas y una comprobacion pequena de efectos secundarios. No hay datos de HumanEval+, GSM8K, MMLU-Pro ni de peticiones benignas largas.
- Capa MTP desactualizada: los ficheros conservan la capa MTP anterior al "Official Qwen4 MTP update" de Unsloth (2026-12-07); la decodificacion especulativa no fue probada y puede comportarse de forma distinta a los ficheros actuales de Unsloth.
- Receta no publicada: el metodo CHiPS se describe en un articulo externo, pero la receta concreta aplicada a este modelo no se ha publicado, lo que limita la reproducibilidad.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no es una release oficial de Qwen ni de Unsloth y ninguna de las dos partes lo respalda; conviene revisar tambien los terminos del modelo base.
- Requisito de runtime: necesita llama.cpp b12969 o posterior; versiones anteriores no cargaran el modelo.
- Idiomas: no hay lista oficial de idiomas soportados; la evaluacion solo cubre ingles, japones y chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujira/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision base utilizada (85a5118): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Articulo sobre el metodo CHiPS: https://balaena01.github.io/chips-steering/
