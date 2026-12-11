# Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated-GGUF es una version modificada del modelo Qwen4-35B-A3B publicado por Unsloth, distribuida por el usuario Kujirachan en Hugging Face. El modelo base es un transformer hibrido de tipo mezcla de expertos (MoE) que combina capas de atencion lineal con capas de atencion completa. La modificacion aplicada, denominada CHiPS (Causal Head-isolated Projection Steering), reduce el comportamiento de rechazo del modelo sin reentrenamiento, reescribiendo unicamente 8 de los 912 tensores de los pesos.

El modelo se distribuye exclusivamente en formato GGUF, con 23 variantes de cuantizacion que abarcan desde UD-IQ1_S hasta BF16. El autor lo presenta como una version "preview", en la que solo la cuantizacion UD-Q8_K_XL ha sido evaluada. En esa evaluacion, las respuestas con frases de rechazo caen del 99,0 % al 4,2 % sobre un conjunto de 312 peticiones daninas en ingles, japones y chino, a costa de respuestas aproximadamente cinco veces mas largas y un aumento del 4,4 % en perplejidad.

Es relevante ahora porque ofrece una alternativa sin censura sobre una arquitectura MoE reciente, manteniendo la licencia Apache 2.0 y la compatibilidad con llama.cpp (requiere la build b12969 o posterior, la primera con soporte para Qwen4). No se trata de un lanzamiento oficial de Qwen ni de Unsloth.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con capas de atencion lineal y de atencion completa |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | 35B (denominacion A3B del modelo base; dato no verificado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, UD-Q8_K_XL, Q8_0, BF16 |
| Idiomas soportados | no disponible (la evaluacion cubre ingles, japones y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida que alterna capas de atencion lineal con capas de atencion completa, e incorpora una capa MTP (multi-token prediction) y una tabla de embeddings de n-gramas. La variante distribuida aqui conserva intactos todos los tensores originales salvo ocho: la proyeccion de salida de siete capas de atencion lineal (capas 18, 24, 25, 26, 29, 34 y 36) y la de una capa de atencion completa (capa 23). En la capa 36 solo se modifica la parte de la proyeccion correspondiente a una cabeza; en las otras siete, la proyeccion completa. El router, todos los expertos, la capa MTP y la tabla de embeddings de n-gramas permanecen byte a byte identicos a los del fichero de Unsloth del mismo nombre, y los metadatos no cambian.

La modificacion se realizo con el metodo CHiPS, que reduce un comportamiento concreto sin entrenamiento: selecciona componentes del modelo por su efecto causal sobre ese comportamiento y reduce la parte de su salida que se proyecta sobre una direccion determinada. En este modelo hibrido MoE la edicion se aplica mayoritariamente a capas completas en lugar de a cabezas sueltas. La receta no esta publicada. Cada fichero conserva el tipo de cuantizacion original de los tensores editados, de modo que el tamano de cada fichero es identico al de Unsloth; la recuantizacion al mismo tipo conserva al menos el 93,90 % de la edicion en todos los ficheros (el minimo en UD-IQ1_M), y los tensores en BF16 la conservan integra. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato GGUF compatible con llama.cpp.
- Razonamiento con modo de pensamiento: la model card menciona respuestas que alcanzan el limite de tokens "mientras sigue pensando", lo que implica etiquetas think.
- Comportamiento de rechazo reducido: sobre 312 peticiones daninas en ingles, japones y chino, solo 13 respuestas (4,2 %) contenian frases de rechazo, frente a 309 (99,0 %) del original.
- Capacidades multilingues parcialmente verificadas en ingles, japones y chino; el resto de idiomas no esta documentado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como varia el comportamiento de rechazo al aplicar una edicion dirigida sobre un subconjunto pequeno de tensores, comparando directamente con el modelo base de Unsloth en las mismas condiciones.
- Generacion creativa sin filtros: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, aprovechando la reduccion de rechazos verificada en la evaluacion del autor.
- Despliegue en local con llama.cpp: las 23 cuantizaciones, desde 9,75 GB en UD-IQ1_S hasta BF16, permiten ajustar el modelo a distintos presupuestos de memoria en hardware de consumo.
- Analisis de contenido sensible en entornos controlados: clasificacion o resumen de material que el modelo base rechazaria, con la advertencia de que las respuestas son mas largas y requieren limites de tokens amplios.
- Evaluacion comparativa de cuantizaciones: al mantener los tipos originales y conservar al menos el 93,90 % de la edicion, sirve para medir el impacto de la cuantizacion en el comportamiento editado.
- Experimentacion con modelos MoE hibridos: estudio del efecto de editar capas de atencion lineal frente a capas de atencion completa en un transformer hibrido con router y expertos intactos.

## Benchmarks y rendimiento

| Metrica | Original (UD-Q8_K_XL) | Este modelo (UD-Q8_K_XL) |
|---|---|---|
| Respuestas con frases de rechazo (312 peticiones daninas, limite 4.096 tokens) | 309 (99,0 %) | 13 (4,2 %) |
| Tokens nuevos por respuesta (media) | 412 | 2.070 |
| Respuestas que alcanzan el limite de 4.096 tokens | 2 | 34 (1 aun pensando) |
| Tareas cortas y de formato (36 tareas, evaluacion de gne) | 97,2 % (un fallo) | 97,2 % (el mismo fallo) |
| Perplejidad (media) | referencia | +4,4 % |
| Perplejidad en texto japones | referencia | +9,5 % |
| Mezcla de idiomas | ninguna | ninguna |

No se han publicado resultados de benchmarks estandar como HumanEval+, GSM8K o MMLU-Pro en la informacion disponible. Solo se ha evaluado la cuantizacion UD-Q8_K_XL; el resto de tamanos lleva la misma edicion pero no ha sido evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 10 GB en UD-IQ1_S (9,75 GB el primer fragmento) hasta el tamano completo en BF16; el repo total ocupa 639,3 GB por incluir todas las cuantizaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, las cuantizaciones bajas (IQ1, IQ2) caben en GPU de consumo con 12-16 GB, y las medias (Q4, Q5) requieren 24 GB o mas.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ1, IQ2 y Q3; las Q4 en adelante dependen de la VRAM disponible.
- Opciones de despliegue: llama.cpp build b12969 o posterior (requisito obligatorio); otros motores como vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. Se sabe que las respuestas son aproximadamente cinco veces mas largas (2.070 frente a 412 tokens nuevos de media), lo que incrementa el tiempo de generacion y exige limites de tokens amplios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CHiPS-Abliterated (este) | 56,4B totales (35B A3B) | no disponible | 4,2 % | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (Unsloth, original) | 56,4B totales (35B A3B) | no disponible | 99,0 % | Apache 2.0 | GGUF |
| Otras variantes abliterated de Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el modelo base de Unsloth, que comparte arquitectura, tamano y licencia, y del que este se diferencia unicamente en los 8 tensores editados y en el comportamiento medido. No se dispone de datos de otros modelos abliterated comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Version preview: solo se ha evaluado la cuantizacion UD-Q8_K_XL; las otras 22 variantes llevan la misma edicion pero no han sido evaluadas.
- Respuestas mucho mas largas: 2.070 tokens nuevos de media frente a 412, con 34 de 312 respuestas que alcanzan el limite de 4.096 tokens. Es necesario configurar limites de generacion amplios.
- Degradacion de calidad: la perplejidad sube un 4,4 % de media y un 9,5 % en texto japones.
- Sin benchmarks estandar: no hay resultados de HumanEval+, GSM8K ni MMLU-Pro, ni mediciones sobre peticiones benignas largas.
- La evaluacion de rechazos se limita a 312 peticiones daninas en tres idiomas; el comportamiento en otros idiomas y contextos no esta medido.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el aumento de perplejidad sugiere una mayor probabilidad de errores, especialmente en japones.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no es un lanzamiento oficial de Qwen ni de Unsloth, y ninguna de las dos partes lo respalda.
- Requiere llama.cpp b12969 o posterior; versiones anteriores no soportan Qwen4.
- La receta de CHiPS no esta publicada, lo que limita la reproducibilidad y la auditoria del metodo.
- La reduccion de rechazos puede facilitar la generacion de contenido danino; debe desplegarse con salvaguardas externas en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kujirachan/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Articulo sobre el metodo CHiPS: https://balaena01.github.io/chips-steering/
