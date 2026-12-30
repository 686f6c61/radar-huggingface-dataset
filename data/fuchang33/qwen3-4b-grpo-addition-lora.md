# fuchang33/Qwen3-4B-GRPO-Addition-LoRA

## Resumen

Qwen3-4B-GRPO-Addition-LoRA es un adaptador LoRA (PEFT) publicado por el usuario fuchang33 sobre el modelo base Qwen/Qwen3-4B. Ha sido entrenado mediante GRPO (Group Relative Policy Optimization) con TRL para una tarea muy concreta: responder correctamente a sumas de dos dígitos ("What is a + b?") en modo no-thinking y con un límite de 160 tokens nuevos.

El problema que aborda es de eficiencia, no de capacidad bruta: el Qwen3-4B sin modificar acierta el 100% de las sumas si se le dan 256 tokens, pero solo el 33,6% si se le corta a 160, porque sus explicaciones paso a paso son demasiado largas. El adaptador reduce la longitud media de respuesta de 148,6 a 102,9 tokens y eleva la precisión dentro de 160 tokens del 33,6% al 98,4% en 500 problemas no vistos.

Es relevante como ejemplo reproducible de ajuste por refuerzo con recompensa verificable (rule-based verifier sobre el último `\boxed{}`) ejecutado en hardware modesto: 8 actualizaciones en 4 núcleos de CPU en 64 minutos, con un repositorio de solo 0,1 GB. Forma parte de una serie de cuatro adaptadores equivalentes sobre Qwen3-0.6B, 1.7B, 4B y 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B |
| Parametros totales | no disponible (adaptador LoRA; modelo base Qwen3-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con límites de generación de 160 y 256 tokens nuevos) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base se cita en bfloat16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3-4B |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo acoplado a Qwen/Qwen3-4B (relación `adapter` respecto al base). El entrenamiento emplea GRPO, un algoritmo de optimización de política por refuerzo sin crítico que compara respuestas muestreadas dentro de un grupo, implementado con TRL y el código de qwen4-reasoning-lab. La recompensa es una verificación determinista: la respuesta es correcta si el último bloque `\boxed{}` contiene la suma, sin juez de modelo.

El entrenamiento consistió en 8 actualizaciones sobre 4 núcleos de CPU en 64 minutos. El conjunto de entrenamiento contiene 2.000 pares (a, b) con a y b entre 10 y 99, extraídos de un pool de 8.100 pares; se excluyen todas las parejas de entrenamiento en ambos órdenes, dejando 4.622 candidatos para test, de los que se muestrearon 500 con semilla 12345. El límite de 160 tokens se eligió como el más corto en el que el Qwen3-4B sin entrenar ya acierta aproximadamente un 20% (0% a 48 tokens, 2% a 96, 8% a 128, 20% a 160, 95% a 192, 100% a 256), de modo que GRPO dispone de señal de recompensa contrastada dentro del grupo.

## Capacidades

- Generación de texto en inglés con formato de razonamiento paso a paso y respuesta final en `\boxed{}`.
- Aritmética restringida: suma de dos números de dos dígitos (10-99) en modo no-thinking.
- Concisión controlada: respuestas que terminan dentro de 160 tokens en el 98,0% de los casos (frente al 30,8% del base).
- Compatibilidad con el ecosistema PEFT/Transformers: se carga como adaptador sobre Qwen3-4B.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo thinking entrenado.
- Capacidad multilingüe: no disponible (declarado solo en inglés).

## Casos de uso

- Evaluación de pipelines de RL con recompensa verificable: sirve como referencia reproducible para validar implementaciones de GRPO con TRL, ya que incluye el script de evaluación, las respuestas generadas y la regla de grading en el repositorio.
- Enseñanza de ajuste fino eficiente: demuestra que un adaptador LoRA de 0,1 GB entrenado en CPU durante 64 minutos puede modificar de forma medible el comportamiento de un modelo de 4B, útil en cursos y talleres de post-entrenamiento.
- Control de verbosidad en asistentes matemáticos: el adaptador ilustra cómo penalizar respuestas excesivamente largas sin perder precisión, aplicable a sistemas con presupuesto estricto de tokens por consulta.
- Benchmark de comparación entre tamaños: la serie de cuatro adaptadores (0.6B, 1.7B, 4B, 8B) permite estudiar cómo escala la eficacia de GRPO con el tamaño del modelo bajo un mismo prompt, recompensa y tasa de aprendizaje.
- Pruebas de regresión de infraestructura de inferencia: al tener una métrica objetiva (precisión dentro de 160 tokens) y un conjunto de test fijo de 500 problemas, es útil para validar cambios en servidores de inferencia (vLLM, TGI) o en cuantización.
- Generación de datos sintéticos verificados: las respuestas con `\boxed{}` correcto pueden filtrarse automáticamente para construir datasets de razonamiento aritmético con etiquetas fiables.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), decodificación greedy, modo no-thinking, prompt de entrenamiento, pesos en bfloat16, evaluados con el verificador basado en reglas del proyecto.

| Metrica | Qwen3-4B | Con este adaptador |
|---|---|---|
| Precisión dentro de 160 tokens (500 problemas) | 33,6% | 98,4% |
| Intervalo de confianza al 95% | 29,6-37,9% | 96,9-99,2% |
| Respuestas que terminan dentro de 160 tokens | 30,8% | 98,0% |
| Tokens por respuesta | 148,6 | 102,9 |
| Precisión dentro de 256 tokens (primeros 100 problemas) | 100,0% | 100,0% |
| Tokens por respuesta (límite 256) | 158,3 | 98,5 |

Serie completa del autor, cada tamaño evaluado con su propio límite sobre los mismos 500 problemas:

| Adaptador | Límite (tokens) | Sin adaptador | Con adaptador | Actualizaciones |
|---|---|---|---|---|
| Qwen3-0.6B | 48 | 22,8% | 100,0% | 8 |
| Qwen3-1.7B | 96 | 37,2% | 85,6% | 8 |
| Qwen3-4B | 160 | 33,6% | 98,4% | 8 |
| Qwen3-8B | 104 | 23,8% | 97,2% | 16 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia del modelo base Qwen3-4B en bfloat16, se requiere aproximadamente 8-9 GB de VRAM para los pesos, más el overhead de KV cache y activaciones; el adaptador LoRA añade un consumo marginal (repositorio de 0,1 GB).
- GPU recomendadas: no disponible. El entrenamiento se realizó en 4 núcleos de CPU durante 64 minutos, lo que sugiere que el ajuste LoRA con GRPO es viable sin GPU para este tamaño de tarea.
- GPU de consumo: no disponible de forma explícita; el modelo base de 4B en bfloat16 cabe en GPUs de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090) con cuantización o en bfloat16 ajustado.
- Opciones de despliegue: PEFT + Transformers (carga del adaptador sobre Qwen/Qwen3-4B); el autor no documenta otras opciones como vLLM, llama.cpp u Ollama. La fusión del adaptador en el modelo base permitiría usar los backends estándar de Qwen3-4B.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suma de dos dígitos (160 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-GRPO-Addition-LoRA (este) | LoRA sobre 4B | no disponible | 98,4% (500 problemas) | apache-2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3-4B (base) | 4B | no disponible | 33,6% (160 tokens); 100% (256 tokens) | apache-2.0 | Hugging Face |
| Qwen3-0.6B-GRPO-Addition-LoRA | LoRA sobre 0.6B | no disponible | 100,0% (límite 48 tokens) | apache-2.0 | Hugging Face |
| Qwen3-8B-GRPO-Addition-LoRA | LoRA sobre 8B | no disponible | 97,2% (límite 104 tokens) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Alcance extremadamente estrecho: solo responde correctamente a sumas de dos dígitos en el formato de prompt de entrenamiento; no es un modelo de propósito general.
- Modo no-thinking únicamente: el adaptador no se ha entrenado para el modo de razonamiento extendido de Qwen3.
- Solo inglés declarado; el comportamiento en otros idiomas no está documentado.
- Riesgo de alucinación en dominios fuera de la tarea: el ajuste puede degradar o no mejorar el rendimiento general del base en otras tareas; no se han publicado evaluaciones al respecto.
- Errores residuales: de las 8 respuestas incorrectas del adaptador, 4 se cortaron por el límite y 4 terminaron con una suma errónea, la mitad de ellas por un acarreo perdido (10 o 100 de diferencia).
- Los resultados de benchmarks están declarados por el autor con `verified: false`; no han sido replicados de forma independiente.
- El límite de 160 tokens está calibrado para este modelo y prompt concretos; con otros prompts o longitudes de respuesta el comportamiento puede variar.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe respetarse.
- El autor indica explícitamente que no es un resultado de Qwen4: los adaptadores Qwen4-35B-A3B no se han entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Adaptador Qwen3-0.6B: https://huggingface.co/fuchang33/Qwen3-0.6B-GRPO-Addition-LoRA
- Adaptador Qwen3-1.7B: https://huggingface.co/fuchang33/Qwen3-1.7B-GRPO-Addition-LoRA
- Adaptador Qwen3-8B: https://huggingface.co/fuchang33/Qwen3-8B-GRPO-Addition-LoRA
- Código GRPO de referencia: https://github.com/Risingrode/qwen4-reasoning-lab
- Datos de evaluación: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/tree/main/eval
- Sonda de evaluación: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/blob/main/eval/probe.json
- Gráfica de precisión: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/resolve/main/assets/heldout_accuracy.png
- Gráfica de la serie: https://huggingface.co/fuchang33/Qwen3-4B-GRPO-Addition-LoRA/resolve/main/assets/series.png
