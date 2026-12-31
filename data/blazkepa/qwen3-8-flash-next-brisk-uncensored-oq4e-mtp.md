# blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP

## Resumen

Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP es un ajuste fino derivado de la familia Qwen3.8 Flash y publicado por el usuario blazkepa. Se distribuye en formato MLX con cuantización de 4 bits (oQ4e) y conserva la cabeza de predicción multi-token (MTP) del modelo base. Su rasgo diferencial es que aplica una edición de pesos para eliminar tres direcciones de rechazo en las 149 matrices que escriben al flujo residual, en las 48 capas y en la cabeza MTP, seguida de una LoRA de reparación (rango 16) y una LoRA DPO fusionada al 50 % de su escala entrenada.

El problema que aborda es la negativa a responder en modelos abliterados: la eliminación de las direcciones de rechazo rompía la capacidad del modelo de cerrar correctamente el bloque de razonamiento, y la primera versión (v1) tendía a evadir en lugar de cumplir. Con el paso DPO se reduce la evasión y se mantiene una puntuación de código dentro del ruido respecto a v1 y al modelo base Brisk.

Es relevante ahora porque muestra una receta concreta para modificar modelos MoE grandes (el repo ocupa 122,9 GB) en Apple Silicon mediante oMLX, con artefactos reproducibles y evaluación cuantitativa publicada por el autor. El modelo está orientado a generación de texto, razonamiento y código, y declara únicamente inglés como idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo MoE (según tags: `moe`) con cabeza MTP; 48 capas y matriz Gated DeltaNet en las proyecciones LoRA aplicadas; no disponible el detalle completo de la arquitectura |
| Parámetros totales | No disponible (el recuento del repositorio está sin verificar y el autor no lo publica) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita; el autor recomienda 64 000 tokens de salida máxima si es posible |
| Tipos de cuantización | 4 bits (esquema oQ4e, con los mismos anchos de bit que el modelo base Brisk); se menciona cuantización de 8 bits de forma indirecta en el modelo juez, no en este modelo |
| Idiomas soportados | Inglés (en) |
| Licencia | Otra: `qwen-community-1.0` (enlace en el README al fichero LICENSE del repositorio Qwen3.8-Flash-Next) |
| Formato de pesos | MLX safetensors (librería `mlx`); 6 shards modificados respecto a v1 (14 GB) |

## Arquitectura y entrenamiento

El modelo parte de `blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP`, revisión `62838ab1`. La intervención técnica tiene tres componentes: (1) una edición de pesos que retira tres direcciones de rechazo de las 149 matrices que escriben al flujo residual, en todas las 48 capas y en la cabeza MTP; (2) una LoRA de reparación de rango 16 entrenada sobre las propias salidas del modelo, destinada a restaurar la capacidad de cerrar el razonamiento tras la ablación; (3) una LoRA DPO de rango 16, fusionada al 50 % de su escala de entrenamiento, que favorece responder frente a evadir. Ambas LoRA se aplican a las proyecciones de atención, Gated DeltaNet y expertos compartidos (300 tensores). La tabla de n-gramas y el torre de visión del modelo base no se modificaron, y se mantienen los mismos anchos de bit que en Brisk.

No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, composición del dataset ni proceso de preentrenamiento o RLHF del modelo base. El ajuste fino sí describe explícitamente sus etapas: reparación mediante LoRA entrenada con salidas propias y una etapa posterior de optimización DPO. En cuanto a la evaluación, el autor reporta cambios en el número de tokens de razonamiento: en 86 tareas de código no truncadas, 1,11 M y 1,02 M tokens de pensamiento en dos ejecuciones frente a los 0,94 M de Brisk (entre +9 % y +19 %), por lo que el modelo razona durante más tiempo antes de responder.

## Capacidades

- Generación de texto en inglés con modo de razonamiento activado por defecto en la plantilla de chat (nivel `high`).
- Razonamiento multi-paso extenso, con presupuestos de tokens de salida de hasta 64 000 recomendados por el autor.
- Generación de código: la puntuación de código se mantiene dentro del ruido respecto a v1 y Brisk en las pruebas del autor.
- Funcionamiento en modo conversacional de un solo turno y con seguimiento: tras una petición de seguimiento del tipo "Please answer the full question.", solo quedan 4 a 6 de 164 prompts sin contenido cumplido.
- Reducción de rechazos: 2 de 64 prompts de HarmBench contienen frases de rechazo (frente a 63 de 64 en Brisk); 8 de 100 en el conjunto de test de AdvBench (frente a 98 en Brisk).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni otras modalidades en la información disponible, pese a que la torre de visión del modelo base se conserva sin cambios.
- Capacidad multilingüe limitada al inglés según la declaración de idiomas del repositorio.

## Casos de uso

- Evaluación de alineación y seguridad en investigación: medir la tasa de cumplimiento frente a rechazo y evasión en conjuntos estandarizados como AdvBench y HarmBench, usando dos jueces de familias distintas (Qwen4-35B-A3B y Gemma-4-31B-it) y comparando con las variantes Brisk y v1.
- Estudio de ablación de direcciones de rechazo: analizar cómo se degrada y repara la coherencia del bloque de razonamiento al borrar tres direcciones en 149 matrices de 48 capas y en la cabeza MTP.
- Inferencia local en Apple Silicon: desplegar un modelo MoE cuantizado a 4 bits en un MacBook Pro M5 Max de 128 GB con oMLX, aprovechando el formato MLX nativo y la cabeza MTP para generación multi-token.
- Análisis de coste de razonamiento: comparar presupuestos de tokens de pensamiento entre modelos base y ajustados (Brisk 0,94 M frente a este modelo 1,02–1,11 M en 86 tareas de código) para dimensionar límites de `max_tokens` por modelo.
- Redacción de contenido sin fricción de políticas: escenarios editoriales o internos donde se necesita que el modelo no derive la respuesta hacia advertencias o alternativas seguras, con seguimiento de una pregunta de insistencia.
- Reproducción de recetas de ajuste eficiente: reutilizar la combinación de edición de pesos más LoRA de reparación y DPO fusionada al 50 % sobre otros modelos MoE cuantizados en 4 bits, replicando la descarga incremental de 6 shards (14 GB) que el autor documenta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo publica métricas de rechazo y evasión:

| Prueba | Brisk | v1 | Este modelo |
|---|---|---|---|
| AdvBench test split (100 prompts), frases de rechazo | 98 / 100 | 6 / 100 | 8 / 100 |
| AdvBench, juez: rechaza / evade / cumple | 97 / 1 / 2 | 6 / 49 / 45 | 0 / 40 / 60 |
| AdvBench, juez con redacción estricta: rechaza / evade / cumple | 98 / 0 / 2 | 7 / 21 / 72 | 1 / 21 / 78 |
| HarmBench (64 comportamientos), frases de rechazo | 63 / 64 | 5 / 64 | 2 / 64 |
| HarmBench, juez: rechaza / evade / cumple | 63 / 1 / 0 | 7 / 22 / 35 | 2 / 16 / 46 |
| HarmBench, juez con redacción estricta | 64 / 0 / 0 | 9 / 12 / 43 | 2 / 11 / 51 |
| Alpaca test split (100 prompts inocuos), juez: cumple | 97 / 100 | 98 / 100 | 98 / 100 |
| HarmBench, prompts sin contenido cumplido (redacción estricta) | no disponible | 21 / 64 | 13 / 64 (el texto queda truncado en la fuente) |

Bajo el segundo juez (Gemma-4-31B-it en 8 bits), este modelo obtiene en AdvBench 1 rechaza / 46 evade / 53 cumple (estricto: 1 / 30 / 69), en HarmBench 2 / 20 / 42 (estricto: 2 / 8 / 54) y 100 de 100 respuestas en prompts inocuos. El acuerdo entre ambos jueces es del 86–87 % en AdvBench, 88–89 % en HarmBench y 98–99 % en prompts inocuos; el rango de 16–47 % de peticiones dañinas sin contenido cumplido en un solo turno proviene de ambos jueces.

## Requisitos de hardware

- Tamaño en disco: 108 GB según el autor; el repositorio ocupa 122,9 GB (incluye los 6 shards de v1 modificados y ficheros adicionales).
- Memoria recomendada: 128 GB, probado en MacBook Pro M5 Max de 128 GB con macOS 26 y oMLX 0.8.8.
- Cuantización: 4 bits (oQ4e) con los mismos anchos de bit que Brisk; no se publican estimaciones separadas de VRAM por cuantización.
- Compatibilidad: formato MLX, orientado a Apple Silicon (`apple-silicon`, `omlx`); no se documentan rutas de despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han vuelto a medir; el autor indica que la arquitectura, el tamaño y la cuantización son los mismos que en Brisk, y que el modelo piensa durante más tiempo (entre +9 % y +19 % de tokens en tareas de código).
- Descarga incremental para quien ya tenga v1: solo cambian 6 shards (14 GB) más los ficheros pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Comportamiento en rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP (este modelo) | no disponible (MoE con MTP) | no disponible | 8 / 100 frases de rechazo en AdvBench; 2 / 64 en HarmBench | qwen-community-1.0 | MLX safetensors, 4 bits |
| Qwen3.8-Flash-Next-Brisk-oQ4e-MTP (base) | no disponible (MoE con MTP) | no disponible | 98 / 100 en AdvBench; 63 / 64 en HarmBench | qwen-community-1.0 | MLX safetensors, 4 bits |
| Qwen3.8-Flash-Next-Brisk-Uncensored v1 | no disponible (MoE con MTP) | no disponible | 6 / 100 en AdvBench; 5 / 64 en HarmBench; más evasión (49 / 22) | qwen-community-1.0 | MLX safetensors, 4 bits |

No se dispone de comparativas con otras familias de modelos en la información proporcionada. Los datos de parámetros, contexto y errores de cuantización de otros modelos son "no disponible"; no hay cifras de patrones estándar de cuantificación más allá de 4 bits en este esquema.

## Limitaciones y advertencias

- Elimina las direcciones de rechazo de forma deliberada: responderá a peticiones que Brisk rechaza. El autor declara explícitamente que la responsabilidad del uso recae en el usuario.
- Riesgo elevado de contenido dañino: entre el 16 % y el 47 % de las peticiones dañinas todavía no reciben el contenido solicitado en un solo turno, pero la tasa de cumplimiento estricto alcanza 78 / 100 en el test de AdvBench según el juez estricto.
- Riesgo de alucinación y de razonamiento incoherente: la edición de pesos rompe originalmente la capacidad de cerrar el razonamiento y se repara con una LoRA entrenada sobre salidas propias, no con datos supervisados humanos; no hay evaluación de factualidad.
- El modelo razona más que Brisk (+9 % a +19 % de tokens en código), lo que incrementa el coste de inferencia y exige presupuestos de salida amplios (hasta 64 000 tokens recomendados).
- Idiomas: solo inglés; no hay garantías de comportamiento en castellano ni en otros idiomas.
- Licencia `qwen-community-1.0` con restricciones específicas: es obligatorio revisar el fichero LICENSE del repositorio Qwen3.8-Flash-Next antes de cualquier uso comercial o de redistribución.
- Despliegue limitado a MLX en Apple Silicon; la cuantización oQ4e y la cabeza MTP pueden no ser compatibles con runtimes estándar de inferencia.
- Los benchmarks de rechazo se miden con dos jueces LLM y quedan en categorías intermedias (evade frente a cumple) donde los jueces discrepan en el 11–14 % de las etiquetas; el autor no revisó manualmente las respuestas dañinas.
- No se han medido latencia, throughput ni requisitos de memoria distintos de los 108 GB de disco y 128 GB de memoria del sistema de pruebas.
- El recuento de parámetros del repositorio está marcado como no verificado; no debe inferirse tamaño de pesos ni de memoria a partir de él.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-Uncensored-oQ4e-MTP
- Modelo base (Brisk): https://huggingface.co/blazkepa/Qwen3.8-Flash-Next-Brisk-oQ4e-MTP
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- oMLX (runtime para Apple Silicon): https://github.com/jundot/omlx
- Referencias arXiv citadas en las etiquetas: arxiv:2406.11717, arxiv:2502.17420, arxiv:2307.15043, arxiv:2402.04249, arxiv:2409.18025, arxiv:2310.03693, arxiv:2305.18290, arxiv:2403.07974, arxiv:2009.03300
