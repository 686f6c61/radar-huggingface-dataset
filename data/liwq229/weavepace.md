# liwq229/weavepace

## Resumen

WeavePace es un conjunto de checkpoints y datasets para modelos de visión-lenguaje-acción (VLA) orientados a robótica, publicado por el usuario liwq229. El modelo implementa la técnica descrita en el paper "WeavePace: Multiscale Wavelet Flow for Adaptive Action Pacing in Vision-Language-Action Models", que combina flow matching multiescala basado en wavelets con un esquema de ritmo adaptativo de acciones (pace) sobre una base π₀.₅. El repositorio incluye dos checkpoints entrenados: uno para la tarea 3D Push-T en ManiSkill3 y otro para vertido de fluidos simulado en MuJoCo.

La propuesta técnica central es el uso de acciones de orden dual Alpert-2 junto con un "Haar pace", un flujo asimétrico denominado Pace-First, y un mecanismo de modulación Causal Pace FiLM en dos etapas combinado con compuertas ortogonales de banda pre-proyección. Estos componentes se añaden sobre el backbone PaliGemma/Gemma de π₀.₅, que se mantiene en precisión de inferencia bfloat16 mientras las cabezas específicas de WeavePace operan en float32.

El modelo es relevante para investigadores en robótica y aprendizaje por imitación que trabajen con políticas VLA y quieran reproducir o extender resultados de manipulación fina (empuje de objetos y vertido de líquidos) con control de ritmo temporal de acciones. La licencia Apache 2.0 facilita su uso y modificación, aunque el tamaño del repositorio (17 GB) y la ausencia de benchmarks frente a otros modelos VLA limitan su evaluación comparativa directa.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ con backbone PaliGemma/Gemma, flow matching multiescala con wavelets (Alpert-2 + Haar pace), Causal Pace FiLM y compuertas ortogonales de banda |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en bfloat16 para backbone y float32 para cabezas/normas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone BF16, cabezas FP32) |

## Arquitectura y entrenamiento

WeavePace se construye sobre π₀.₅, un modelo VLA que combina un backbone de visión-lenguaje PaliGemma/Gemma con un cabezal de acciones. La innovación principal es el módulo de flow matching multiescala basado en wavelets: las acciones se representan mediante funciones de orden dual Alpert-2 y un esquema de ritmo Haar, lo que permite modelar la dinámica de acción a múltiples escalas temporales. El flujo asimétrico Pace-First separa la predicción del ritmo (pace) de la predicción de la acción propiamente dicha, y el mecanismo Causal Pace FiLM en dos etapas modula las representaciones internas de forma causal. Las compuertas ortogonales de banda pre-proyección actúan antes de la proyección final para preservar la separación espectral entre bandas de wavelet.

Los checkpoints incluidos corresponden a dos tareas: 3D Push-T en ManiSkill3 (entrenado hasta el paso 10.000, con evaluación a α = 2.5) y vertido de fluidos simulado en MuJoCo (paso 15.000). No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el entrenamiento parece ser de aprendizaje por imitación sobre demostraciones (100 semillas de entrenamiento en Push-T, 380 trayectorias RGB en vertido). Los pesos se almacenan en precisión de inferencia: backbone en bfloat16, embeddings de visión y todas las 37 cabezas/buffers de WeavePace en float32, con `spectral_path_mix = 1.0`.

## Capacidades

- Control robótico de manipulación: políticas de acción para tareas de empuje de objetos (Push-T) y vertido de fluidos, con salidas de 7 grados de libertad a 20 Hz.
- Percepción visión-lenguaje: el backbone PaliGemma/Gemma permite condicionar las acciones en observaciones visuales y posiblemente instrucciones en lenguaje, aunque la model card no detalla el uso de instrucciones textuales en las tareas incluidas.
- Modelado multiescala de acciones: representación de trayectorias de acción mediante wavelets Alpert-2 y ritmo Haar, adecuada para tareas con dinámica temporal heterogénea.
- Control de ritmo adaptativo: el esquema Pace-First permite ajustar la cadencia de predicción de acciones según la fase de la tarea.
- Evaluación closed-loop: los scripts incluidos permiten ejecutar evaluación en bucle cerrado en ManiSkill3 y MuJoCo.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito (thinking mode).

## Casos de uso

- Investigación en políticas VLA: reproducción de los resultados de WeavePace sobre Push-T y vertido simulado usando los checkpoints y datasets incluidos, con scripts de evaluación listos para ejecutar.
- Manipulación fina en simulación: entrenamiento y evaluación de políticas de empuje de objetos con inicio lejano (far-start) en ManiSkill3, aprovechando el dataset completo con dos valores de α (1.0 y 2.5).
- Vertido de líquidos controlado: uso del checkpoint `sim_pour` para tareas que requieren precisión volumétrica (1.59 mL MAE, 0.00 mL de derrame en la evaluación reportada), útil como baseline en robótica de fluidos.
- Estudio de representaciones wavelet en control: experimentación con las cabezas Alpert-2/Haar y el mecanismo Causal Pace FiLM para analizar cómo afecta la descomposición multiescala al rendimiento de la política.
- Benchmarking de flow matching en robótica: comparación de la formulación Pace-First frente a flujos estándar en tareas de imitación con horizonte temporal variable.
- Desarrollo de pipelines de evaluación closed-loop: reutilización de los scripts `eval_pusht_3d.sh` y `eval_sim_pour.sh` como plantilla para evaluar otras políticas VLA en los mismos entornos.
- Generación de datos sintéticos de demostración: el dataset de 380 trayectorias RGB de vertido (43.8 GB) puede emplearse para preentrenar o aumentar otros modelos de imitación.

## Benchmarks y rendimiento

| Tarea | Checkpoint | Paso | Métrica | Resultado |
|---|---|---|---|---|
| ManiSkill3 3D Push-T (far-start, 20 Hz, 7-DoF) | `checkpoints/pusht_3d/` | 10.000 | Tasa de éxito @600 (α = 2.5) | 51,7 % (31/60) |
| ManiSkill3 3D Push-T (far-start, 20 Hz, 7-DoF) | `checkpoints/pusht_3d/` | 10.000 | Cobertura (α = 2.5) | 0,686 |
| MuJoCo Simulated Fluid Pouring (20 Hz, 7-DoF + gripper) | `checkpoints/sim_pour/` | 15.000 | Éxito estricto (α = 2.5) | 75,0 % (15/20) |
| MuJoCo Simulated Fluid Pouring (20 Hz, 7-DoF + gripper) | `checkpoints/sim_pour/` | 15.000 | MAE volumétrico | 1,59 mL |
| MuJoCo Simulated Fluid Pouring (20 Hz, 7-DoF + gripper) | `checkpoints/sim_pour/` | 15.000 | Derrame | 0,00 mL |

No se han publicado resultados comparativos frente a otros modelos VLA (MMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cada checkpoint ocupa 7,48 GB en disco (backbone BF16 + cabezas/normas FP32); se requiere al menos esa cantidad de VRAM más el overhead de activaciones y del simulador. No se dispone de una estimación oficial de VRAM total.
- GPU recomendadas: no especificadas en la model card. Por el tamaño del checkpoint, una GPU con 16 GB o más (por ejemplo, RTX 4090, A100, H100) debería poder cargar los pesos; la evaluación closed-loop añade la carga del simulador (ManiSkill3 o MuJoCo), que puede requerir recursos adicionales de CPU/GPU.
- Cabe en GPU de consumo: probablemente sí en GPUs con 16 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: los scripts de evaluación incluidos (`scripts/launch/eval_pusht_3d.sh` y `eval_sim_pour.sh`) junto con los entornos ManiSkill3 y MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para políticas VLA con salidas de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeavePace (liwq229) | VLA con flow matching wavelet | no disponible | no disponible | Apache 2.0 | Hugging Face (repo liwq229/weavepace) |
| π₀.₅ (base) | VLA | no disponible | no disponible | no disponible | no disponible |
| Otros VLA de manipulación (p. ej. OpenVLA, RT-2) | VLA | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a π₀.₅ ni a otros modelos VLA en la información proporcionada; la comparativa se limita a la relación arquitectónica (WeavePace extiende π₀.₅) y a la licencia.

## Limitaciones y advertencias

- Solo se han publicado evaluaciones en dos tareas simuladas (Push-T y vertido de fluidos); no hay evidencia de generalización a otros entornos o tareas del mundo real.
- El rendimiento en Push-T es moderado (51,7 % de éxito a 600 pasos), lo que sugiere que la política aún no es robusta para producción.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado en simulación con datasets limitados (100 semillas en Push-T), puede heredar sesgos de las distribuciones de demostración.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero las políticas VLA pueden producir acciones no válidas fuera de la distribución de entrenamiento.
- No se especifican idiomas soportados ni capacidades multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del backbone PaliGemma/Gemma, cuyos términos de licencia deben verificarse por separado (no disponibles en esta información).
- El repositorio es de 17 GB e incluye datasets; el dataset completo de vertido (43,8 GB) está en un repositorio separado.
- No hay información sobre latencia, throughput ni requisitos mínimos de hardware para despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/liwq229/weavepace
- Dataset completo de vertido simulado: https://huggingface.co/datasets/liwq229/weavepace-sim-pour
- Paper de referencia (mencionado en la model card, sin URL directa): "WeavePace: Multiscale Wavelet Flow for Adaptive Action Pacing in Vision-Language-Action Models"
