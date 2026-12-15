# binga/qwen3-4b-cyber-auth-sft

## Resumen

`binga/qwen3-4b-cyber-auth-sft` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario binga en el contexto de la competición White Circle Halo (equipo MenInBlack). La tarea especializada es la evaluación de autorizaciones: dado un policy escrito en OpenFGA o Cedar y una petición, el modelo debe razonar y responder ALLOW o BLOCK. El adaptador se entrenó con Halo 1.3.0 mediante SFT sobre 2.442 respuestas de razonamiento autogeneradas y correctas.

El modelo es relevante como caso de estudio metodológico más que por su rendimiento bruto: el propio autor publica que el SFT aporta solo +0,6 puntos en test (78,6 % frente a 78,0 % del base con prompt equivalente), una mejora no significativa (z = 1,24) y además 1,4 veces más lento por tarea al servirse sin fusionar. La ganancia real proviene del prompt de razonamiento (+10,3 puntos sobre respuesta directa), no del ajuste. Es un ejemplo transparente de evaluación rigurosa en un dominio de autorización de políticas.

El adaptador ocupa 0,1 GB y requiere cargar el modelo base Qwen3-4B-Instruct-2507 por separado. No se declaran idiomas soportados en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (adaptador LoRA r32, alpha 64; el base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se sirve en precision de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado a todas las proyecciones de atención y MLP del modelo base Qwen3-4B-Instruct-2507. El entrenamiento se realizó con Halo 1.3.0 (`sft.py`), learning rate 1e-4, una época (67 pasos), sobre una H100 en Modal con una duración de 12 minutos. El conjunto de entrenamiento contiene 2.442 respuestas de razonamiento correctas autogeneradas (self-sampling con filtrado por corrección) a partir de las 2.950 filas de verdictos de `train/sft_balanced_v9` del dataset `adityakm24/cyber-auth-halo-dataset`.

La evaluación se hizo sobre AuthorizationPairs (1.794 ítems: 419 dev, 1.375 test) con decodificación greedy y una respuesta por ítem. Se realizó una comprobación de fuga: 0 identificadores o entradas de evaluación aparecen en los prompts de entrenamiento. El autor documenta que el pipeline completo (muestreo de 4 respuestas por prompt, filtrado de correctas y SFT) es reproducible mediante `modal run app.py::rft_pipeline --run-id i2rft`.

## Capacidades

- Evaluación de autorizaciones: dado un policy OpenFGA o Cedar y una petición, razona y emite ALLOW o BLOCK.
- Razonamiento paso a paso (chain-of-thought): el prompt de razonamiento aporta la mayor parte de la mejora (+10,3 puntos sobre respuesta directa).
- Generación de texto conversacional en inglés (pipeline text-generation, tag conversational).
- Hereda las capacidades del base Qwen3-4B-Instruct-2507 (generación de texto, razonamiento, código), aunque no se documentan en la ficha del adaptador.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking específico en la información proporcionada.

## Casos de uso

- Auditoría de políticas de autorización: el modelo recibe un policy OpenFGA o Cedar y una petición concreta, y devuelve ALLOW o BLOCK con razonamiento. Adecuado para revisar reglas antes de desplegarlas en producción.
- Generación de casos de prueba para motores de autorización: usar el modelo para producir pares policy/petición etiquetados y validar el comportamiento de un motor como OpenFGA o Cedar.
- Asistente de revisión de cambios en políticas: integrar el adaptador en un pipeline de CI que evalúe si una modificación de policy cambia el veredicto esperado en un conjunto de peticiones de regresión.
- Formación de equipos de seguridad: explicar por qué una petición se permite o se bloquea, usando el razonamiento intermedio como material didáctico.
- Evaluación comparativa de técnicas de ajuste: el adaptador sirve como referencia reproducible para medir el efecto de SFT frente a RL (el autor publica también `binga/qwen3-4b-cyber-auth-rl`, que rinde algo mejor).
- Investigación sobre prompts de razonamiento: el caso demuestra que el prompt de razonamiento aporta +10,3 puntos frente a +1,1 del SFT, útil para diseñar estrategias de prompting en tareas de decisión binaria.
- Clasificación binaria de peticiones en entornos de laboratorio: con 78,6 % de precisión en test, es apto para prototipos y análisis, no para decisiones de producción sin supervisión humana.

## Benchmarks y rendimiento

Evaluación sobre AuthorizationPairs (1.794 ítems: dev 419, test 1.375), greedy, una respuesta por ítem:

| Modelo | Prompt | All | Dev | Test |
|---|---|---|---|---|
| Qwen3-4B base | respuesta directa | 68,6 % | 68,3 % | 68,7 % |
| Qwen3-4B base | razonamiento | 78,9 % | 84,2 % | 77,3 % |
| Este adaptador | razonamiento | 80,0 % | 84,5 % | 78,6 % |

Resumen comparativo del autor:

| Modelo | Test acc (%) | Dev acc (%) | Latencia / tarea (s) | Coste / 1k tareas ($) |
|---|---|---|---|---|
| Qwen3-4B base | 78,0 | 83,8 | 5,73 | 0,268 |
| Qwen3-4B + SFT (este adaptador) | 78,6 | 84,5 | 8,15 | 0,324 |

Notas del autor: la mejora de +0,6 puntos en test no es significativa (paired z = 1,24; 126 corregidos, 107 empeorados). La latencia es de una petición a la vez; el coste se midió con 256 peticiones simultáneas en una H200 a 5,00 $/h. La fila base usa el prompt de respuesta en caja; con el prompt exacto del adaptador, el base obtiene 77,3 en test. El RL (`binga/qwen3-4b-cyber-auth-rl`) rinde ligeramente mejor.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador pesa 0,1 GB, pero requiere cargar el base Qwen3-4B-Instruct-2507 (4B parámetros).
- GPU recomendadas: el autor usó una H100 para entrenar (12 minutos) y una H200 para la evaluación de latencia y coste.
- GPU de consumo: no se documenta; el base de 4B es compatible con GPUs de consumo en cuantización adecuada, pero no hay datos del adaptador.
- Opciones de despliegue: no se documentan explícitamente; al ser un adaptador PEFT sobre Qwen3-4B-Instruct-2507, requiere un runtime que soporte LoRA (por ejemplo, los habituales para modelos PEFT). El autor indica que el adaptador se sirve sin fusionar, lo que explica la penalización de latencia de 1,4x.
- Latencia y throughput: 8,15 s por tarea con una petición a la vez (adaptador sin fusionar) frente a 5,73 s del base; coste de 0,324 $ por 1.000 tareas con 256 peticiones concurrentes en una H200.

## Comparativa con modelos similares

| Modelo | Base | Test acc (%) | Licencia | Notas |
|---|---|---|---|---|
| Este adaptador (SFT) | Qwen3-4B-Instruct-2507 | 78,6 | Apache-2.0 | 1,4x más lento sin fusionar |
| Qwen3-4B base + prompt razonamiento | Qwen3-4B-Instruct-2507 | 77,3 | Apache-2.0 | Referencia sin ajuste |
| binga/qwen3-4b-cyber-auth-rl | Qwen3-4B-Instruct-2507 | No disponible (el autor indica que rinde algo mejor que SFT) | No disponible | Variante con RL |

No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La mejora del SFT sobre el base con prompt equivalente es de +0,6 puntos y no es estadísticamente significativa (z = 1,24); no debe presentarse como una mejora consolidada.
- El adaptador se sirve sin fusionar, lo que implica 1,4x más latencia por tarea que el base.
- La precisión en test es del 78,6 %, insuficiente para tomar decisiones de autorización en producción sin supervisión humana.
- El dominio está restringido a políticas OpenFGA y Cedar en inglés; no se documentan idiomas soportados ni capacidad multilingüe.
- No se documentan sesgos conocidos, riesgo de alucinación específico ni limitaciones de contexto en la información disponible.
- Licencia Apache-2.0, igual que el modelo base; permite uso comercial, pero el adaptador depende del cumplimiento de la licencia del base Qwen3-4B-Instruct-2507.
- El adaptador no es un modelo autónomo: requiere cargar el base por separado.
- Los datos de evaluación provienen de un único conjunto (AuthorizationPairs) y de un único autor; no hay validación externa independiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/binga/qwen3-4b-cyber-auth-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Copia del base: https://huggingface.co/binga/Qwen3-4B-Instruct-2507
- Variante RL: https://huggingface.co/binga/qwen3-4b-cyber-auth-rl
- Dataset de entrenamiento: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-train
- Dataset de evaluación: https://huggingface.co/datasets/Egbertjing/authorizationpairs
- Dataset de prompts: https://huggingface.co/datasets/adityakm24/cyber-auth-halo-dataset
- Ejecuciones de evaluación: https://huggingface.co/datasets/binga/cyber-auth-qwen3-4b-eval-runs
