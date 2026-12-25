# inclusionAI/Ling-3.3-flash-dspark

## Resumen

Ling-3.3-flash-dspark es un modelo borrador (draft model) disenado para decodificacion especulativa sobre Ling-3.3-flash, el modelo multimodal texto-imagen desarrollado por inclusionAI. No se trata de un modelo autonomo, sino de un componente que acelera la inferencia del modelo objetivo proponiendo hasta cinco tokens en paralelo por cada ronda de verificacion. El modelo procede de inclusionAI, un laboratorio de investigacion en inteligencia artificial.

Arquitectonicamente es un transformer MoE de tres capas que procesa los estados ocultos de las tres ultimas capas CSA del modelo objetivo. Cada capa usa atencion de ventana deslizante (SWA) sobre hasta 2.048 tokens previos y activa 4 de 128 expertos enrutados por token, lo que da aproximadamente 6.43B parametros totales y 0.58B activos por token, excluyendo los embeddings compartidos y la cabeza LM. Incluye una cabeza Markov de bajo rango para modelar dependencias entre tokens dentro de cada bloque y una cabeza de confianza que estima la probabilidad de aceptacion por token para verificacion adaptativa.

Es relevante porque, pese a su reducido coste computacional (0.58B parametros activos), ofrece longitudes de aceptacion cercanas a 4.6 tokens sobre 5 propuestos en tareas de codigo y matematicas, lo que lo convierte en una pieza practica para reducir la latencia de despliegue de Ling-3.3-flash en produccion, tanto en tareas de texto como de vision-lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 3 capas, SWA, cabeza Markov de bajo rango y cabeza de confianza |
| Parametros totales | ~6.43B (sin embeddings compartidos ni LM head) |
| Parametros activos | ~0.58B por token |
| Longitud de contexto | Atencion sobre hasta 2.048 tokens previos por capa; entrenado con secuencias de 512K tokens |
| Tipos de cuantizacion | Pesos en BF16 (cuantizables a FP8 para inferencia); entrenado en FP8 mixed precision |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | Safetensors (custom_code, libreria sglang) |

## Arquitectura y entrenamiento

El modelo es un draft model de tres capas MoE Transformer que consume los estados ocultos de las tres ultimas capas CSA de Ling-3.3-flash. Cada capa aplica sliding window attention sobre hasta 2.048 tokens precedentes y enruta cada token a 4 de 128 expertos. Sobre la salida se anaden dos componentes: una cabeza Markov de bajo rango que modela las dependencias entre tokens dentro de cada bloque de propuesta (lo que permite proponer bloques coherentes de hasta cinco tokens) y una cabeza de confianza que estima la probabilidad de aceptacion por token para ajustar dinamicamente la verificacion.

El entrenamiento se realizo con precision mixta FP8 y secuencias de 512K tokens sobre una mezcla de datos solo-texto y vision-lenguaje, alineada con las capacidades del modelo objetivo. Los pesos liberados estan en BF16 y pueden cuantizarse a FP8 para inferencia. No se dispone de informacion detallada sobre el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion especulativa de hasta cinco tokens en paralelo por ronda para su verificacion por el modelo objetivo.
- Soporte de tareas solo-texto y vision-lenguaje (pipeline image-text-to-text).
- Cabeza de confianza para verificacion adaptativa (ajuste del numero de tokens propuestos segun la aceptacion esperada).
- Modelado de dependencias intra-bloque mediante cabeza Markov de bajo rango.
- Integracion nativa con SGLang mediante DSpark para despliegue de decodificacion especulativa.
- Capacidades multilingues limitadas a ingles y chino.
- No es un modelo conversacional autonomo: no genera respuestas finales ni ejecuta tool calling por si mismo; su funcion es exclusivamente acelerar la decodificacion del modelo objetivo.

## Casos de uso

- Aceleracion de inferencia en produccion de Ling-3.3-flash: el draft model propone bloques de hasta cinco tokens que el modelo objetivo verifica en una sola pasada, reduciendo la latencia por token en tareas de texto y vision.
- Servicio de codigo asistido de baja latencia: con longitudes de aceptacion de 4.671 en HumanEval y 4.608 en MBPP, es adecuado para completar codigo en editores y pipelines de CI/CD donde la latencia percibida es critica.
- Razonamiento matematico interactivo: aceptaciones de 4.624 en MATH-500 y 4.332 en AIME 2025 permiten servir resolucion de problemas paso a paso con menor coste por respuesta.
- Analisis de documentos e imagenes en produccion: al cubrir tareas vision-lenguaje (MMMU-Pro 3.563, MathVision 3.704, CharXiv 4.289), acelera modelos multimodal que procesan graficos, tablas e imagenes.
- Procesamiento de contexto largo: con aceptacion de 4.346 en AA-LCR, es util en pipelines que trabajan con documentos extensos, resumenes largos o recuperacion aumentada con contexto amplio.
- Despliegue economicamente eficiente en clusters compartidos: al activar solo 0.58B parametros por token, puede acompanar al modelo objetivo en servidores con GPU de gama alta sin consumir una fraccion significativa de VRAM adicional.
- Evaluacion y benchmarking interno: servir como referencia para medir ganancias de aceptacion y throughput al integrar decodificacion especulativa en una infraestructura existente basada en SGLang.

## Benchmarks y rendimiento

Los unicos datos publicados son longitudes de aceptacion (Acceptance Length, tokens generados por ronda incluyendo el token bonus) con 5 tokens especulativos, temperature=1.0, top_p=0.95 y top_k=20, agregados en modo Token Micro:

| Grupo | Benchmark | Longitud de aceptacion (5 tokens) |
|---|---|---:|
| NLP | GSM8K | 4.616 |
| NLP | MATH-500 | 4.624 |
| NLP | AIME 2025 | 4.332 |
| NLP | HumanEval | 4.671 |
| NLP | MBPP | 4.608 |
| NLP | LiveCodeBench | 4.129 |
| NLP | MT-Bench | 3.334 |
| NLP | Alpaca | 3.103 |
| NLP | Arena-Hard-v2 | 3.306 |
| VL | MMMU-Pro | 3.563 |
| VL | MathVision | 3.704 |
| VL | CharXiv | 4.289 |
| Contexto largo | AA-LCR | 4.346 |
| Contexto largo | HLE-NLP | 3.676 |
| Contexto largo | HLE-VL | 3.469 |

No se han publicado resultados de benchmarks de precision o calidad generativa del modelo objetivo en la informacion disponible, ya que el draft model no produce respuestas finales sino candidatos verificados por Ling-3.3-flash. Tampoco se proporcionan comparativas con otros draft models.

## Requisitos de hardware

- VRAM estimada: ~12.9 GB en BF16 para los ~6.43B parametros totales; ~6.5 GB si se cuantiza a FP8. Los embeddings y la LM head son compartidos con el modelo objetivo, por lo que no se duplican en la practica.
- GPU recomendadas: NVIDIA A100, H100 o H200 para servir junto a Ling-3.3-flash en produccion; el modelo objetivo consume la mayor parte de la VRAM.
- GPU de consumo: cabe en RTX 4090 (24 GB) en FP8 o BF16 si se sirve aislado; para el sistema completo (target + draft) se requieren GPUs de mayor capacidad o tensor parallelism.
- Opciones de despliegue: SGLang con DSpark es el camino soportado oficialmente (libreria declarada: sglang); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no se publican cifras directas de throughput ni de latencia; la ganancia esperada se deriva de las longitudes de aceptacion (hasta ~4.6 tokens aceptados por cada 5 propuestos, lo que implica un factor de aceleracion aproximado de 4x en la fase de decodificacion bajo esas condiciones).
- Memoria adicional para el contexto: la atencion SWA limita el coste a 2.048 tokens previos por capa, por lo que el crecimiento de memoria por contexto es minimo en comparacion con el modelo objetivo.

## Comparativa con modelos similares

No se han encontrado en la informacion disponible otros draft models especificos para Ling-3.3-flash ni datos comparativos con draft models de otros ecosistemas (por ejemplo, variantes EAGLE o MTP de otros modelos).

| Modelo | Parametros totales | Parametros activos | Licencia | Pipeline | Disponibilidad |
|---|---:|---:|---|---|---|
| Ling-3.3-flash-dspark | ~6.43B | ~0.58B | MIT | image-text-to-text | Hugging Face (sglang) |
| Ling-3.3-flash (objetivo) | no disponible | no disponible | no disponible | no disponible | Hugging Face (inclusionAI) |
| Otros draft models | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es autonomo: solo funciona emparejado con Ling-3.3-flash como draft model; no puede usarse para generacion directa.
- Idiomas: solo ingles y chino; no se garantiza el rendimiento en otros idiomas.
- La longitud de aceptacion cae en tareas de conversacion abierta (Alpaca 3.103, Arena-Hard-v2 3.306, MT-Bench 3.334), lo que reduce la ganancia de velocidad en esos escenarios frente a codigo o matematicas.
- La atencion SWA sobre 2.048 tokens puede limitar la calidad de las propuestas en contextos muy largos si las dependencias relevantes quedan fuera de la ventana.
- Entrenado en FP8 y publicado en BF16: es necesario cuantizar a FP8 o servir en BF16; no se documentan recetas de cuantizacion alternativas (GGUF, AWQ, GPTQ).
- Licencia MIT: permite uso comercial con atribucion, sin restricciones conocidas adicionales; se recomienda revisar los terminos del modelo objetivo Ling-3.3-flash, cuya licencia no aparece en la informacion disponible.
- Al ser un draft model, los errores en las propuestas se corrigen por verificacion con el modelo objetivo, pero una tasa de aceptacion baja degrada la aceleracion en lugar de reducir la calidad.
- El repositorio tiene un tamano de 25.7 GB y requiere `custom_code`; es necesario confiar en el codigo remoto de SGLang/inclusionAI para cargarlo.
- Riesgo de alucinacion no aplica directamente al modelo, ya que todas las propuestas se verifican; sin embargo, cualquier fallo en la integracion DSpark/SGLang podria afectar a la correccion de la salida.

## Enlaces

- Hugging Face: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- Modelo objetivo Ling-3.3-flash: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Quickstart de servicio con DSpark: https://huggingface.co/inclusionAI/Ling-3.3-flash#quickstart
