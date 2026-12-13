# learner1119/gr00t-n1.7-posco-r2s-v6-dart-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-dart-square-joint27-50k` es una política robótica de una sola tarea derivada de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), ajustada por el usuario `learner1119`. La tarea es manipular un plato cuadrado ("square saggar") con el brazo y la mano derechos hasta depositarlo en la bandeja derecha. El modelo consume observaciones multimodales (cámaras de cabeza y muñeca) y emite acciones articulares absolutas de 27 dimensiones: 7 del brazo de trabajo más 20 de la mano.

El interés técnico reside en el pipeline de datos: el autor entrena con episodios de MuJoCo (MP_MuJoCo_DART v6) en los que se aplican perturbaciones tipo DART para sacar al robot de la trayectoria planificada, y la etiqueta es la replanificación de vuelta al camino del motion planner desde el estado medido. Esto convierte el ajuste en un ejercicio de recuperación de trayectoria robusta a perturbaciones, combinando datos simulados con episodios reales de los layouts compartidos.

Se trata de un artefacto de investigación con 0 descargas y 0 likes en el momento de la consulta, sin model card estándar ni licencia declarada, y con un repositorio de 42,9 GB en safetensors. No debe confundirse con un modelo de lenguaje: es una política de control (VLA) para un robot concreto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA, vision-language-action) sobre base `nvidia/GR00T-N1.7-3B`; VLM congelado durante el ajuste |
| Parámetros totales | 3B (modelo base); no se detalla el recuento del cabezal de acción |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (horizonte de acción: 30 pasos) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje de propósito general) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Estado / acción | joint27: 7 articulaciones del brazo de trabajo + 20 de la mano, objetivos articulares absolutos |
| Cámaras | cabeza + muñeca de trabajo (render MuJoCo) |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, semilla 42, checkpoints cada 10.000 pasos, una NVIDIA B200 |
| Tamaño del repositorio | 42,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del VLA GR00T N1.7 de NVIDIA, que combina un backbone visión-lenguaje congelado con un cabezal de acción que predice secuencias de acciones. En este ajuste el VLM permanece congelado y solo se entrena el módulo de acción, con un horizonte de 30 pasos y configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset.

Los datos provienen de tres fuentes: episodios MP_MuJoCo_DART v6 (episodios del motion planner v6 ejecutados con empujones estilo DART que desvían al robot de la trayectoria, etiquetados con la replanificación desde el estado medido, dataset `posco_square_round_tray_mp_dart_real2sim_mujoco_v6`), los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, con bandejas y el plato en el marco del brazo) y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, campo `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. La innovación principal es el uso de perturbaciones DART para enseñar al modelo a recuperar la trayectoria planificada en lugar de imitar ciegamente una ruta nominal.

## Capacidades

- Control robótico de una sola tarea: recoger el plato cuadrado con brazo y mano derechos y colocarlo en la bandeja derecha.
- Predicción de acciones articulares absolutas de 27 dimensiones (7 brazo + 20 mano).
- Fusión de observaciones de dos cámaras (cabeza y muñeca) con el estado articular medido.
- Recuperación ante perturbaciones: replanificación implícita desde estados desviados de la trayectoria nominal.
- Generalización limitada a los layouts de entrenamiento; no se documenta generalización a objetos o tareas distintas.
- No se documentan tool calling, capacidades de agente, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Investigación en recuperación de trayectoria: usar la política como banco de pruebas para medir la capacidad de un VLA de volver al plan tras perturbaciones DART, comparando checkpoints de 10k, 20k, 30k, 40k y 50k pasos.
- Evaluación sim-to-real de pick-and-place: desplegar la política en MuJoCo con los 10 layouts reservados y medir tasa de éxito antes de transferir a un robot físico.
- Generación de datos sintéticos de recuperación: ejecutar la política en simulación para producir episodios etiquetados de replanificación que alimenten ajustes posteriores.
- Estudio de congelación del VLM: analizar cuánto rendimiento se obtiene entrenando solo el cabezal de acción frente a un ajuste completo del backbone.
- Control de manos diestras: aprovechar las 20 articulaciones de mano para tareas de agarre fino sobre objetos cuadrados, evaluando la estabilidad del agarre en la fase de transporte.
- Referencia para pipelines GR00T: servir de plantilla de configuración (`modality.json`, config de tarea) para equipos que adapten GR00T N1.7 a nuevas tareas con horizonte 30.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento: una NVIDIA B200 para 50.000 pasos con batch 32.
- VRAM de inferencia: no disponible de forma explícita; el modelo base es de 3B parámetros y el repositorio ocupa 42,9 GB, lo que sugiere pesos en precisión alta y posiblemente varios checkpoints.
- GPU recomendadas: B200 para entrenamiento; para inferencia se requiere una GPU de datacenter con memoria suficiente para 3B parámetros más el estado de las cámaras, aunque no se especifica el mínimo.
- GPU de consumo: no confirmado; 3B parámetros en bf16 cabrían en GPUs de 24 GB, pero la política depende del stack GR00T y de MuJoCo, no solo del tamaño de pesos.
- Despliegue: stack GR00T N1.7 con MuJoCo para simulación; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas VLA).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-dart-square-joint27-50k | 3B (base) | horizonte 30 | Pick-and-place de una tarea con recuperación DART | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista de NVIDIA | no disponible en esta ficha | Hugging Face (modelo base) |
| Políticas de imitación tipo ACT / Diffusion Policy | variable (decenas de M) | horizonte corto | Manipulación de una tarea | habitualmente MIT/Apache | Repositorios públicos |

La comparación con el modelo base es la más directa: este ajuste hereda la arquitectura de GR00T N1.7 pero especializa el cabezal de acción a 27 dimensiones y a una única tarea. Frente a políticas de imitación ligeras (ACT, Diffusion Policy), la ventaja es la inicialización desde un VLA preentrenado; la desventaja es el coste de 42,9 GB de repositorio y la dependencia del stack GR00T.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otros objetos, bandejas ni brazos sin reentrenamiento.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor o con NVIDIA por la licencia del modelo base.
- Sin model card estándar ni métricas publicadas: no hay evidencia de tasa de éxito ni de robustez fuera de los layouts de entrenamiento.
- Dependencia de simulación: los datos de entrenamiento son mayoritariamente MuJoCo con perturbaciones sintéticas; la brecha sim-to-real no está cuantificada.
- Riesgo de sobreajuste a los layouts v6: solo 10 layouts reales por tarea quedan reservados para evaluación, lo que limita la significancia estadística.
- Riesgo de alucinación de acciones: como toda política neuronal, puede emitir trayectorias plausibles pero incorrectas ante estados fuera de distribución.
- Repositorio de 42,9 GB con checkpoints cada 10.000 pasos: coste de almacenamiento y de selección del checkpoint adecuado.
- Sin información sobre sesgos, idiomas ni salvaguardas: no aplica el marco habitual de modelos de lenguaje, pero tampoco hay garantías de seguridad física en despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-dart-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset citado (referencia en la model card): `posco_square_round_tray_mp_dart_real2sim_mujoco_v6`
- Configuración citada: `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, `modality.json`, `layout_real_v6.json` (sha256 `961b7a1b...`)
