# LunLi/act_cup_stacking_r4

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para control robótico que predice secuencias de acciones (chunks) en lugar de acciones individuales, reduciendo el error de composición acumulado en tareas de manipulación de horizonte largo. Este checkpoint concreto, `act_r4`, es una entrega del curso de IA física de LunLi para la tarea Cup Stacking (apilar vasos) simulada en Isaac Sim 5.1 / Isaac Lab mediante LeIsaac, con un brazo Franka, cámara frontal y de muñeca, y un estado articular de 9 dimensiones.

El modelo se entrenó en tres fases incrementales: `act_r3` (50.000 pasos sobre el dataset `cup_stacking_r3`), `act_r3s` (+20.000 pasos con aumento de datos de fotogramas obsoletos) y finalmente `act_r4` (+20.000 pasos sobre `cup_stacking_r4` con el mismo aumento). Con 51,67 millones de parámetros y un backbone ResNet-18, es un modelo compacto orientado exclusivamente a inferencia en simulación, no a generación de lenguaje ni a tareas generales.

Su relevancia es acotada pero concreta: demuestra que una política ACT pequeña, entrenada con aumentos de datos dirigidos a corregir el desfase temporal entre observación y acción, puede alcanzar una tasa de éxito prácticamente perfecta en una tarea de apilado en simulación (400/400 episodios con ensamblado temporal). Sirve como referencia reproducible para quien trabaje con LeRobot 0.4.4 y quiera replicar el pipeline completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones de imagen y estado de 9-D) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que procesa observaciones multimodales (imágenes de cámara frontal y de muñeca, más un vector de estado articular de 9 dimensiones) y genera un chunk de 100 acciones. El backbone visual es ResNet-18. El entrenamiento se realizó con LeRobot 0.4.4 en tres etapas encadenadas: 50.000 pasos sobre `cup_stacking_r3`, luego 20.000 pasos adicionales con aumento de datos de fotogramas obsoletos (stale-frame augmentation) para producir `act_r3s`, y finalmente 20.000 pasos más sobre el dataset `cup_stacking_r4` con el mismo aumento, dando lugar a `act_r4`.

La innovación destacable no está en la arquitectura sino en el esquema de ejecución y en el aumento de datos. El checkpoint raíz se ejecuta con ensamblado temporal (temporal ensembling) con `n_action_steps=1` y `temporal_ensemble_coeff=0.01`, promediando predicciones de acciones solapadas para suavizar la política. El subdirectorio `h20` contiene los mismos pesos con `n_action_steps=20` y sin ensamblado, re-planificando cada 20 pasos. El aumento de fotogramas obsoletos busca robustecer la política frente al desfase entre la captura de la observación y la ejecución de la acción en el simulador.

## Capacidades

- Control robótico de manipulación: predice chunks de 100 acciones para un brazo Franka en tareas de apilado de vasos.
- Percepción visual multimodal: consume simultáneamente cámara frontal y cámara de muñeca.
- Fusión de estado propioceptivo: integra un vector de 9 dimensiones de estado articular.
- Ejecución con ensamblado temporal: soporta promediado de predicciones solapadas para mayor estabilidad.
- Ejecución con re-planificación por bloques: variante `h20` con `n_action_steps=20`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades multilingües.

## Casos de uso

- Replicación de la tarea Cup Stacking en Isaac Sim: cargar el checkpoint con `scripts/rollout.py` y el evaluador `eval/cup_stacking_eval.py` para reproducir los resultados publicados (400/400 con ensamblado temporal y 147/150 con `h20`).
- Referencia docente en cursos de IA física: sirve como ejemplo completo de pipeline LeRobot, desde el dataset hasta el rollout evaluado, con instrucciones de descarga y comando de ejecución incluidos.
- Punto de partida para fine-tuning en tareas de apilado: los pesos de `act_r3`/`act_r3s`/`act_r4` permiten estudiar el efecto del entrenamiento incremental y del aumento de datos de fotogramas obsoletos.
- Estudio del ensamblado temporal: comparar el checkpoint raíz (con ensamblado, `coeff=0.01`) frente a la variante `h20` (sin ensamblado) para medir el impacto en la tasa de éxito y la suavidad de la trayectoria.
- Evaluación de robustez frente a desfase temporal: el aumento de fotogramas obsoletos hace del modelo un banco de pruebas para medir degradación bajo latencias de observación variables.
- Integración en pipelines de simulación a escala: con 51,67 M de parámetros y 0,2 GB de repo, es viable ejecutar múltiples instancias en paralelo en una sola GPU para barridos de semillas y evaluación estadística.

## Benchmarks y rendimiento

Resultados publicados por el autor con `scripts/rollout.py` y `eval/cup_stacking_eval.py`, 50 episodios por semilla:

| Configuracion | Episodios exitosos | Semillas evaluadas |
|---|---|---|
| Ensamblado temporal (`n_action_steps=1`, `temporal_ensemble_coeff=0.01`) | 400/400 | 1-7 y 42 |
| `h20` (`n_action_steps=20`, sin ensamblado) | 147/150 | 1, 2 y 42 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 M de parámetros en safetensors y un backbone ResNet-18, la huella de pesos es del orden de centenares de MB, pero el consumo real lo domina el simulador Isaac Sim, no el modelo.
- GPU recomendadas: no disponible en la información proporcionada; el comando de rollout usa `--device=cuda` sin especificar modelo de GPU.
- Cabe en GPU de consumo: probable por el tamaño del modelo, pero no confirmado en la información disponible; el cuello de botella es Isaac Sim / Isaac Lab.
- Opciones de despliegue: LeRobot 0.4.4 como librería principal; rollout mediante `scripts/rollout.py` con `--policy_type=lerobot-act`; descarga con `hf download`. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, ACT es una familia de políticas de imitación de LeRobot; alternativas de la misma categoría serían Diffusion Policy o VQ-BeT, pero no se han facilitado parámetros, contexto ni resultados que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT cup_stacking_r4 (este) | 51,67 M | no aplica | 400/400 (ensamblado), 147/150 (h20) | no disponible | Hugging Face |
| Alternativas (Diffusion Policy, VQ-BeT, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ámbito muy restringido: entrenado exclusivamente para la tarea Cup Stacking con un brazo Franka en Isaac Sim; no generaliza a otras tareas, morfologías ni entornos reales sin reentrenamiento.
- Dependencia del simulador: los resultados (400/400) se obtuvieron en simulación con Isaac Sim 5.1 / Isaac Lab / LeIsaac; el rendimiento en hardware físico no está documentado.
- Licencia no especificada: al no indicarse licencia, el uso comercial queda en un limbo legal y requiere contactar con el autor.
- Riesgo de sobreajuste al dataset y a las condiciones del simulador; el aumento de fotogramas obsoletos mitiga el desfase temporal, pero no se documentan evaluaciones fuera de distribución.
- Sin datos de sesgos: no aplica en el sentido lingüístico, pero no se han publicado análisis de robustez frente a cambios de iluminación, texturas u oclusiones.
- Configuración de ejecución sensible: el checkpoint raíz y la variante `h20` requieren configuración distinta; mezclar carpetas o `config.json` altera el comportamiento y los resultados publicados.
- Sin soporte de cuantización ni de formatos alternativos: solo safetensors vía LeRobot, lo que limita el despliegue en stacks que no sean LeRobot/Isaac.

## Enlaces

- Hugging Face: https://huggingface.co/LunLi/act_cup_stacking_r4
- Dataset: https://huggingface.co/datasets/LunLi/cup_stacking_r4
- Código del proyecto: https://github.com/LiLOUIS0803/physical-ai26-course-project (rama `cup-stacking`)
- LeRobot: no disponible en la información proporcionada
- Isaac Sim / Isaac Lab / LeIsaac: no disponible en la información proporcionada
