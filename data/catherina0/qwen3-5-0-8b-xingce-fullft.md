# catherina0/Qwen3.5-0.8B-Xingce-FullFT

## Resumen

Qwen3.5-0.8B-Xingce-FullFT es un ajuste fino de parametros completos (full fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario catherina0. El modelo esta especializado en preguntas de opcion multiple en chino del estilo del examen administrativo chino Xingce (行测), y se presenta como un modelo de investigacion para razonamiento en ese dominio concreto.

El modelo parte de una arquitectura de transformer causal de 752.393.024 parametros (aproximadamente 0.8B) y ha sido entrenado mediante destilacion de logits de un profesor de 2B, consistencia en el orden de las opciones y ponderacion de ejemplos dificiles, usando el conjunto MC-13K. El resultado principal declarado es una mejora de 13,64 puntos porcentuales en precision de respuesta directa frente al modelo base en una reevaluacion de 154 preguntas (de 36,36% a 50,00%).

Es relevante como ejemplo de ajuste fino especializado de un modelo pequeno para una tarea de evaluacion acotada, y por documentar de forma transparente tanto las mejoras como los retrocesos en distintos protocolos de evaluacion (Mode F y Maj@5 empeoran). No obstante, el autor advierte explicitamente de que no puede afirmarse que el modelo tenga capacidad de razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3_5ForCausalLM, model_type qwen3_5_text) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el ejemplo de carga usa bfloat16) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible |
| Formato de pesos | safetensors (model.safetensors, SHA-256 054231135befe6e63b0d83e7ac8f32bf85a70714bb6394cf278eea9bb8c53817) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de la familia Qwen3.5 en su variante de texto (`qwen3_5_text`), con 752.393.024 parametros. El autor indica que se trata de un modelo de texto y que no se ha verificado capacidad multimodal, pese a que el config exportado usa la arquitectura `Qwen3_5ForCausalLM`.

El entrenamiento consistio en un ajuste fino de parametros completos (full-FT) sobre Qwen/Qwen3.5-0.8B, identificado en la model card como experimento `p9c_08b_fullft_cascade_2b`, con mejor checkpoint `best_model` seleccionado sobre dev-p8 en el paso de optimizacion 600. Se emplearon tres tecnicas: destilacion de logits desde un profesor de 2B, consistencia en el orden de las opciones (option-order consistency) y ponderacion de ejemplos dificiles. Los datos de entrenamiento incluyen el conjunto MC-13K, compuesto por 13.020 preguntas de opcion multiple, de las cuales 9.759 estan etiquetadas como LogiQA 2.0 en chino y 3.261 proceden de otras fuentes. No se detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto en chino orientada a preguntas de opcion multiple de estilo Xingce.
- Seleccion de respuesta entre opciones A/B/C/D, tanto de forma directa (Dir0) como mediante protocolos con permutacion de opciones (Perm4).
- Generacion de razonamiento previo a la seleccion (protocolo Mode F: generar razonamiento y luego elegir de forma restringida).
- Muestreo con votacion multiple (Maj@5 con temperature 0.6 y top-p 0.9), aunque en la reevaluacion de 2026 este protocolo rindio peor que en el modelo base.
- Capacidad de razonamiento general: no verificada; el autor limita explicitamente el uso a investigacion sobre preguntas de estilo Xingce.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo chino (zh).
- Capacidades especiales: no se documentan vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Investigacion academica sobre ajuste fino de modelos pequenos: el modelo sirve como referencia reproducible de un full-FT con destilacion de logits de un profesor de 2B sobre un conjunto de 13.020 preguntas, util para estudiar el efecto de la consistencia en el orden de opciones y la ponderacion de ejemplos dificiles.
- Evaluacion de protocolos de respuesta en opcion multiple: permite comparar protocolos (Dir0, Perm4, Mode F, Maj@5) sobre el mismo checkpoint y analizar por que algunos mejoran y otros empeoran respecto al modelo base.
- Banco de pruebas para investigacion en razonamiento en chino: el conjunto de validacion congelado de 2024 (277 preguntas) y el de 2025 (269 preguntas) permiten medir el comportamiento del modelo en preguntas de estilo Xingce fuera de dev-p8.
- Estudio de destilacion de profesor a estudiante: al haberse entrenado con logits de un profesor de 2B, el modelo es un caso practico para analizar hasta que punto un estudiante de 0.8B hereda capacidades de un profesor mas grande.
- Analisis de sobreajuste y seleccion de checkpoints: la model card documenta la seleccion del checkpoint 600 sobre dev-p8 y advierte de que dev-p8 y los conjuntos de validacion ya se usaron en comparaciones experimentales, lo que lo convierte en un caso de estudio sobre fuga de datos en la seleccion de modelo.
- Prototipado de evaluadores de opcion multiple en chino: el pipeline `multiple-choice` declarado en el Hub permite integrar el modelo en scripts de evaluacion automatica con restriccion de salida a opciones.
- Verificacion de carga y despliegue en entornos ligeros: el ejemplo de la model card demuestra carga offline en Python 3.11 con PyTorch 2.5.1 y Transformers 5.2.0, con forward en CPU y generacion de 4 tokens, util para pruebas de integracion.

## Benchmarks y rendimiento

Reevaluacion de 2026 sobre 154 preguntas de Xingce, comparando el modelo base de la misma escala con el Full-FT (generacion de hasta 384 tokens nuevos; muestreo con temperature 0.6 y top-p 0.9):

| Protocolo | Base 0.8B | Full-FT | Cambio en aciertos |
|---|---:|---:|---:|
| Dir0 (respuesta directa) | 56/154 (36,36%) | 77/154 (50,00%) | +21 |
| Perm4 (cuatro ordenes de opciones) | 64/154 (41,56%) | 80/154 (51,95%) | +16 |
| Mode F (generar y luego elegir restringido) | 71/154 (46,10%) | 62/154 (40,26%) | -9 |
| Maj@5 (votacion de cinco muestras) | 77/154 (50,00%) | 64/154 (41,56%) | -13 |

Evaluacion con Perm4 (cuatro ordenes de opciones por pregunta):

| Conjunto | Preguntas | Precision Perm4 | Aciertos |
|---|---:|---:|---:|
| dev-p8 | 186 | 57,53% | 107/186 |
| frozen-valid-2024 | 277 | 54,87% | 152/277 |
| valid-2025 | 269 | 52,42% | 141/269 |

Evaluacion unificada con Mode F (generar razonamiento y luego seleccion restringida A/B/C/D): 51,08% en dev-p8 y 48,74% en el conjunto de validacion de 2024, frente a 39,25% y 44,04% respectivamente para el modelo base original de 0.8B.

Advertencia del autor: dev-p8 se uso para seleccionar modelo y checkpoint, y los demas conjuntos de validacion tambien se emplearon en comparaciones experimentales, por lo que ninguno debe considerarse una prueba ciega final. Existe un conjunto ciego de 270 preguntas sellado sin resultados publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo de 752 millones de parametros en bfloat16 ocupa aproximadamente 1,5 GB de pesos; el repositorio completo ocupa 1,5 GB.
- GPU recomendadas: no disponibles. El autor solo documenta una prueba de forward en CPU con PyTorch 2.5.1 y Transformers 5.2.0, y no reporta mediciones en GPU.
- Encaje en GPU de consumo: no verificado por el autor; el tamano de pesos (1,5 GB en bfloat16) es compatible con GPUs de consumo, pero no hay datos de rendimiento publicados.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM` y `AutoTokenizer` de Transformers (version probada 5.2.0). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni versiones GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Xingce-FullFT | 752.393.024 | No disponible | Dir0 50,00% en 154 preguntas; Perm4 51,95% | No disponible | Hugging Face (catherina0) |
| Qwen/Qwen3.5-0.8B (base) | 0.8B (escala) | No disponible | Dir0 36,36%; Perm4 41,56% en las mismas 154 preguntas | No disponible | Hugging Face (Qwen) |
| Profesor de 2B usado en destilacion | 2B (escala) | No disponible | No se reportan resultados propios del profesor | No disponible | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El autor limita explicitamente el uso a investigacion sobre preguntas de estilo Xingce en chino y advierte de que no puede afirmarse que el modelo tenga capacidad de razonamiento general.
- El modelo no ha sido validado para decisiones de alto riesgo.
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento se apoya en MC-13K, con 9.759 de 13.020 preguntas procedentes de LogiQA 2.0 en chino, lo que concentra el dominio y el idioma.
- Riesgo de alucinacion: no se reporta una evaluacion especifica; el modelo es de 0.8B y esta ajustado a una tarea de opcion multiple, por lo que la generacion libre no esta respaldada por datos de evaluacion.
- Limitaciones de contexto e idioma: solo chino (zh); la longitud de contexto no esta disponible.
- Restricciones de licencia: la licencia del modelo no esta disponible. Ademas, el autor senala que LogiQA 2.0 etiqueta sus datos como CC BY-NC-SA 4.0, lo que introduce una restriccion no comercial sobre parte de los datos de entrenamiento y debe tenerse en cuenta antes de cualquier uso comercial.
- Caveats para produccion: dev-p8 se uso para seleccion de modelo y checkpoint; los conjuntos de validacion de 2024 y 2025 tambien se usaron en comparaciones experimentales; el conjunto ciego de 270 preguntas no tiene resultados publicados. Los protocolos Mode F y Maj@5 empeoran respecto al modelo base en la reevaluacion de 2026 (-9 y -13 aciertos), por lo que el beneficio del ajuste depende del protocolo de inferencia.
- La model card indica que no se ha verificado capacidad multimodal ni se han probado entradas de imagen o video, pese a que el config usa la arquitectura `Qwen3_5ForCausalLM`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/catherina0/Qwen3.5-0.8B-Xingce-FullFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Proyecto LogiQA 2.0: https://github.com/csitfun/LogiQA2.0
