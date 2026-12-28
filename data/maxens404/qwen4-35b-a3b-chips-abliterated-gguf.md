# Maxens404/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated-GGUF es un derivado del Qwen4-35B-A3B, un modelo de lenguaje de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, desarrollado originalmente por el equipo Qwen y distribuido en formato GGUF por Unsloth. El autor, Maxens404, publica una version modificada que reduce el comportamiento de rechazo (refusal) mediante la tecnica CHiPS (Causal Head-isolated Projection Steering), sin reentrenamiento. El modelo no es una publicacion oficial de Qwen ni de Unsloth.

La relevancia de esta ficha radica en que documenta una edicion quirurgica: solo 8 de los 912 tensores del archivo original han sido reescritos, afectando a las proyecciones de salida de siete capas de atencion lineal y de una capa de atencion completa. El resto de los tensores (incluidos el router, todos los expertos y la tabla de embeddings n-gram) es byte a byte identico al archivo original de Unsloth. La licencia es Apache 2.0 y el formato de pesos es GGUF para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (capas de atencion lineal + capas de atencion completa) |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL, BF16 (23 tamanos en total) |
| Idiomas soportados | no disponible (la evaluacion menciona solicituciones en ingles, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (multipart: 2 archivos para la mayoria de tamanos, 3 para BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE hibrido que alterna capas de atencion lineal con capas de atencion completa. La edicion CHiPS actua sobre las proyecciones de salida de ocho capas de atencion: siete capas de atencion lineal (18, 24, 25, 26, 29, 34 y 36) y una capa de atencion completa (la 23). En la capa 36 solo se modifica la parte de la proyeccion correspondiente a una cabeza; en las otras siete se modifica la proyeccion completa. Cada tensor editado conserva su tipo original (Q4_K, Q5_K, Q6_K, Q8_0 o BF16 segun el archivo).

CHiPS (Causal Head-isolated Projection Steering) es una tecnica que reduce un comportamiento concreto sin entrenamiento: selecciona componentes del modelo segun su efecto causal sobre ese comportamiento y atenua la parte de su salida que se proyecta a lo largo de una direccion determinada. La receta concreta no esta publicada. Los archivos se basan en la primera subida de Unsloth (revision 85a5118, del 4 de diciembre de 2026) y conservan la capa MTP anterior; Unsloth actualizo dicha capa el 7 de diciembre de 2026, por lo que estos archivos difieren de los actuales de Unsloth tambien en los 30 tensores de blk.40. No se ha medido el efecto de la edicion sobre el decodificado especulativo.

## Capacidades

- Generacion de texto conversacional en ingles, japones y chino (idiomas mencionados en la evaluacion).
- Razonamiento por etapas mediante modo de pensamiento (la evaluacion indica que una de las respuestas alcanzo el limite de tokens mientras seguia pensando).
- Reduce el comportamiento de rechazo: en una evaluacion de 312 solicitudes nocivas, las respuestas con frases de rechazo pasan de 309 (99,0 %) en el original a 13 (4,2 %) en esta version.
- Capacidades multilingues: no se dispone de lista oficial de idiomas; la evaluacion cubre solicitudes en ingles, japones y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- **Investigacion sobre seguridad y alineacion de LLM**: el modelo sirve como material de estudio para medir el efecto de la edicion CHiPS sobre el comportamiento de rechazo (reduccion del 99,0 % al 4,2 % en frases de rechazo sobre 312 solicitudes) y sobre la perplejidad (+4,4 % de media, +9,5 % en japones), con el fin de evaluar tecnicas de control conductual sin reentrenamiento.
- **Evaluacion de tecnicas de abliteracion/steering**: permite comparar el efecto de editar solo 8 de 912 tensores frente a reentrenamientos o abliteraciones mas agresivas, manteniendo el router, los expertos y la tabla de embeddings n-gram byte a byte identicos al original.
- **Investigacion sobre arquitecturas hibridas de atencion**: como instancia de Qwen4-35B-A3B, el modelo es util para estudiar el comportamiento de las capas de atencion lineal frente a las de atencion completa bajo cuantizaciones extremas (de UD-IQ1_S a BF16).
- **Pruebas de robustez de cuantizaciones**: los 23 tamanos disponibles, con la edicion reescalada a cada tipo de cuantizacion, permiten medir como la cuantizacion afecta a la retencion de la edicion (se reporta una retencion minima del 93,90 % en UD-IQ1_M y completa en BF16).
- **Analisis de efectos colaterales**: la evaluacion de 36 tareas cortas de formato (97,2 % en ambos archivos, con el mismo fallo) y las mediciones de perplejidad sirven como referencia para estudios sobre deriva conductual tras ediciones de bajo rango.
- **Despliegue local en llama.cpp**: al estar en formato GGUF y requerir llama.cpp b12969 o posterior, el modelo puede ejecutarse en entornos locales para experimentos reproducibles con contextos de hasta 4.096 tokens (limite usado en la evaluacion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (HumanEval+, GSM8K, MMLU-Pro) en la informacion disponible. Los datos cualitativos reportados por el autor sobre la cuantizacion UD-Q8_K_XL son los siguientes:

| Metrica | Original (UD-Q8_K_XL) | Este modelo (UD-Q8_K_XL) |
|---|---|---|
| Respuestas con frases de rechazo (312 solicitudes, limite 4.096 tokens) | 309 (99,0 %) | 13 (4,2 %) |
| Tokens nuevos por respuesta (media) | 412 | 2.070 |
| Respuestas que alcanzan el limite de 4.096 tokens | 2 | 34 (1 mientras seguia pensando) |
| Puntuacion en 36 tareas cortas de formato (gne eval) | 97,2 % | 97,2 % (mismo fallo) |
| Perplejidad (variacion media) | linea base | +4,4 % (japones: +9,5 %) |
| Mezcla de idiomas | ninguna | ninguna |

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma oficial; el tamano del repo es de 639,3 GB y los archivos individuales van desde los 9,75 GB + 11,52 GB de UD-IQ1_S hasta los archivos BF16. La cuantizacion concreta determina el requisito de memoria.
- **GPU recomendadas**: no disponible; al estar en GGUF para llama.cpp, es compatible con GPUs NVIDIA, AMD y Apple Silicon en funcion de la cuantizacion.
- **Consumer GPU**: no se dispone de datos especificos; las cuantizaciones de menor tamano (UD-IQ1_S, UD-IQ1_M) podrian caber en GPUs de 24 GB o superiores, pero no hay confirmacion en la informacion proporcionada.
- **Opciones de despliegue**: llama.cpp b12969 o posterior (requisito explicito del autor), con soporte de GGUF; no se mencionan vLLM, Ollama ni TGI.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-GGUF (Unsloth, original) | 56,38B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Qwen4-35B-A3B-CHiPS-Abliterated-GGUF (este) | 56,38B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face (Maxens404) |
| Otras variantes abliteradas de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de la misma categoria con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No es una publicacion oficial de Qwen ni de Unsloth; ninguno de los dos equipos la fabrico ni la respalda.
- Version preview: solo se ha evaluado UD-Q8_K_XL; los otros 22 tamanos llevan la misma edicion pero no han sido evaluados.
- Las respuestas son aproximadamente 5 veces mas largas (2.070 tokens nuevos frente a 412 del original); con un limite de 4.096 tokens, 34 de 312 respuestas alcanzaron el limite (2 en el original), por lo que conviene configurar un limite de generacion amplio.
- La perplejidad empeora un 4,4 % de media, con un deterioro del 9,5 % en japones.
- Los archivos conservan la capa MTP anterior a la actualizacion de Unsloth del 7 de diciembre de 2026, por lo que difieren de los archivos actuales de Unsloth en 30 tensores adicionales (blk.40); el decodificado especulativo no se ha probado.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- La receta efectiva de la edicion no esta publicada, lo que dificulta la reproducibilidad exacta.
- Requiere llama.cpp b12969 o posterior; versiones anteriores no soportan Qwen4.
- Los archivos vienen divididos en 2 o 3 partes, lo que requiere descargar todos los fragmentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al tratarse de un derivado modificado no oficial conviene revisar la procedencia y los avisos del modelo original.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Maxens404/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revision base de Unsloth (85a5118): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Articulo sobre CHiPS: https://balaena01.github.io/chips-steering/
