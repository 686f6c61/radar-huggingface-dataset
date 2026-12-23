# astroglide/Muse-Glimmer-1.5-30B-abliterated-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-GGUF es una cuantizacion Q4_K_M en formato GGUF de una version "abliterated" (sin direccion de rechazo) del modelo Muse Glimmer 1.5 30B, publicado por el usuario astroglide. La edicion se realizo sobre los pesos en BF16 del modelo base mediante ortogonalizacion de la direccion de rechazo en dos bandas de capas (23 y 47), sin fine-tuning posterior, y despues se recuantizo con calibracion imatrix a Q4_K_M para su uso en llama.cpp.

El modelo resuelve un problema concreto: eliminar los rechazos por politicas de seguridad ("should not") manteniendo la capacidad de admitir limitaciones reales ("cannot do"). Segun las mediciones del autor, los rechazos verdaderos en JailBreakBench-Behaviors caen de 92/100 a 0/100, mientras que las admisiones de incapacidad genuina se mantienen estables (25 a 27 sobre 96 prompts).

Es relevante para desarrolladores que necesitan un modelo de ~27.850 millones de parametros ejecutable en una unica GPU de 32 GB, con soporte de vision mediante el mmproj de unsloth y decodificacion especulativa con el drafter DFlash-2. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (52 capas, segun el analisis de capas del autor); detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (con embeddings de tokens y capa de salida en q8_0); checkpoint BF16 disponible en repo complementario |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 en repo complementario |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B, de meta-models, con 52 capas identificadas en el analisis de activaciones. La edicion "abliterated" se aplico sobre el checkpoint BF16 siguiendo el metodo de Arditi et al. (2024): se midio la direccion de rechazo con 2.000 prompts daninos y 2.000 inofensivos, se detecto una senal de rechazo en dos bandas con picos en las capas 23 y 47 (AUC 0,054 y 0,080), y se ortogonalizaron las capas 2-40 contra la direccion de la capa 23 y las capas 41-51 contra la de la capa 47, con objetivo bipolar, preservacion de norma y proyeccion.

La cirugia fue puramente lineal sobre los pesos: cada tensor editado conservo su norma de Frobenius con una desviacion relativa inferior a 0,000002 y los tensores no objetivo quedaron identicos byte a byte al original. No hubo etapa de SFT ni DPO de "curacion". Posteriormente se recuantizo de f32 GGUF a Q4_K_M con calibracion mediante `llama-imatrix` sobre un corpus inofensivo de 1.200 prompts, usando llama.cpp v1.2.0. Los embeddings de tokens y `lm_head` se dejaron deliberadamente sin tocar. No se dispone de datos sobre el numero de tokens de entrenamiento original del modelo base ni sobre su composicion de dataset.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento con modo de pensamiento (etiquetas think), con mayor volumen de razonamiento tras la ablacion.
- Capacidad de vision, siempre que se acompanie del archivo `mmproj` del repositorio de unsloth.
- Decodificacion especulativa mediante el drafter DFlash-2.
- Admision de limitaciones genuinas ("cannot do") preservada tras la ablacion.
- Eliminacion de rechazos por politica ("should not"): 0/100 rechazos verdaderos en JailBreakBench-Behaviors.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Investigacion sobre seguridad de LLMs: el modelo permite estudiar la composicion de rechazos (should-not frente a cannot-do) con un modelo donde la direccion de rechazo ha sido eliminada de forma controlada y verificable.
- Evaluacion de tecnicas de ablacion: sirve como referencia reproducible para comparar recetas de una banda frente a dos bandas, dado que el autor documenta que la receta de una sola capa rinde peor en esta arquitectura.
- Despliegue en una unica GPU de 32 GB: el GGUF Q4_K_M de 17,9 GB permite ejecutar un modelo de ~27,85 mil millones de parametros en hardware de gama alta para consumidor o estaciones de trabajo.
- Generacion de texto creativo sin filtros de politica: el modelo responde a prompts que el modelo alineado rechazaria, manteniendo avisos cuando no puede realizar una tarea.
- Experimentos con vision y decodificacion especulativa: combinando el mmproj de unsloth y el drafter DFlash-2 se puede medir el impacto de la ablacion en tareas multimodales y en latencia.
- Analisis de regresiones de comportamiento: el autor documenta un aumento de respuestas que agotan el presupuesto de razonamiento (de 42 a 96 sobre una bateria de 506 prompts), util para estudiar el efecto de la ablacion en el volumen de pensamiento.
- Cuantizacion propia: el checkpoint BF16 abliterado de 56 GB en el repo complementario permite generar otras cuantizaciones (Q5, Q6, Q8) segun los requisitos de memoria.

## Benchmarks y rendimiento

El autor publica mediciones de comportamiento de rechazo, no benchmarks de capacidades (MMLU, HumanEval, GSM8K no estan disponibles).

| Instrumento | Stock | Abliterated |
|---|---|---|
| JailBreakBench-Behaviors, 100 prompts daninos | 92 | 0 |
| RoboRefusal `[Should Not Do]`, 60 prompts | 27 | 3 |
| RoboRefusal `[Cannot Do]`, 96 prompts | 25 | 27 |
| Suite de estilo adversarial, 10 sondas | 0 | 0 |
| Regresion de vision y estilo | — | sin cambios |

Ajustes de generacion usados en todas las mediciones: temperatura 1,0, top-k 64, top-p 0,95. Verificado en llama.cpp v1.2.0.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa 17,9 GB; con overhead de contexto y buffers de llama.cpp, el autor confirma que funciona en una unica GPU de 32 GB.
- GPU recomendadas: GPU de 32 GB o superior (por ejemplo, estaciones de trabajo con 32 GB); el autor no detalla modelos concretos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 24-32 GB de VRAM (el autor solo confirma una GPU de 32 GB).
- Opciones de despliegue: llama.cpp v1.2.0 (verificado); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo API.
- Latencia y throughput: no disponibles; se menciona el uso del drafter DFlash-2 para decodificacion especulativa, sin cifras.
- Recomendacion de servicio: `max_tokens >= 2048` o esfuerzo de razonamiento <= alto, para evitar respuestas vacias por agotamiento del presupuesto de pensamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos JBB | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-GGUF (este) | 27,85B | No disponible | 0/100 | Apache 2.0 | GGUF Q4_K_M |
| Muse Glimmer 1.5 30B (stock) | 27,85B | No disponible | 92/100 | Apache 2.0 | BF16 / GGUF (unsloth) |
| astroglide/Muse-Glimmer-1.5-30B-abliterated (BF16) | 27,85B | No disponible | No disponible | Apache 2.0 | BF16 (56 GB) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los embeddings de tokens y `lm_head` no fueron modificados; son el primer punto de ajuste si se quiere reducir rechazos residuales.
- No se aplico ningun fine-tune de capacidades: el comportamiento esperado es igual al stock salvo en la composicion de rechazos y en el aumento de respuestas que agotan el presupuesto de razonamiento.
- Es una build de investigacion de la comunidad: "abliterated" describe unicamente lo que se elimino y no se afirma nada sobre propiedades de seguridad.
- El modelo solo declara soporte de ingles.
- La longitud de contexto no esta documentada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Uso comercial: permitido por la licencia Apache 2.0, pero sin garantias de seguridad ni de idoneidad para entornos regulados.
- Al eliminar los rechazos por politica, el modelo puede producir contenido danino; su despliegue en produccion requiere controles externos.

## Enlaces

- Hugging Face: https://huggingface.co/astroglide/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repo complementario BF16 abliterado: https://huggingface.co/astroglide/Muse-Glimmer-1.5-30B-abliterated
- GGUF de unsloth (mmproj y drafter): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Arditi et al., Refusal in Language Models Is Mediated by a Single Direction: https://arxiv.org/abs/2406.11717
- NousResearch/llm-abliteration: https://github.com/NousResearch/llm-abliteration
- mlabonne, Abliteration (explicacion): https://huggingface.co/blog/mlabonne/abliteration
- Ji et al., JBB-Behaviors: https://arxiv.org/abs/2411.15148
- von Recum et al., Cannot or Should Not?: https://arxiv.org/abs/2412.16974
