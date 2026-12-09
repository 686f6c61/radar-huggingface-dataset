# iFaz/eqm-aloha_transfer_cube-seed3-half

## Resumen

eqm-aloha_transfer_cube-seed3-half es una política de imitación robótica entrenada con LeRobot sobre el conjunto de datos `lerobot/aloha_sim_transfer_cube_human`. No es un modelo de lenguaje: es un controlador visuomotor que mapea observaciones (imágenes de cámaras e estado de las articulaciones del robot ALOHA) a acciones de control de bajo nivel para la tarea de transferir un cubo en simulación MuJoCo. Lo desarrolla el usuario iFaz y se publica bajo licencia Apache 2.0.

El modelo emplea una política de tipo `eqm` (energy-based model) con una arquitectura interna `k_wells` y 8 pozos, según la configuración de entrenamiento declarada. Con 18.808.824 parámetros totales, es un modelo compacto orientado a inferencia en tiempo real en el bucle de control del robot, no a generación de texto. El entrenamiento se realizó durante 70.000 pasos con batch de 8 y semilla 3.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una política de imitación para el benchmark ALOHA Transfer Cube, con resultados de evaluación declarados (68,8 % de tasa de éxito en 16 episodios) y soporte de registro de detección de fuera de distribución (OOD) mediante umbral z de 3,0. Es útil para investigadores que comparan métodos de imitación en robótica simulada dentro del ecosistema LeRobot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de imitación `eqm` (energy-based model) con `k_wells` de 8 pozos; integrada en LeRobot |
| Parámetros totales | 18.808.824 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la política y el dataset) |
| Tipos de cuantización | No disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible como modelo lingüístico; la model card declara `en` |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 7,7 GB) |

## Arquitectura y entrenamiento

La política pertenece a la familia `eqm` implementada en LeRobot, un modelo basado en energía con configuración `k_wells` y 8 componentes. El modelo consume observaciones del entorno ALOHA (cámaras e información proprioceptiva) y produce acciones de control; el número exacto de dimensiones de observación y acción no se detalla en la información disponible. La integración con `pytorch_model_hub_mixin` permite cargar los pesos directamente desde el Hub mediante la librería LeRobot.

El entrenamiento se realizó sobre el dataset `lerobot/aloha_sim_transfer_cube_human` durante 70.000 pasos, con batch size de 8, 4 workers de carga de datos y semilla 3. No se declara el número de tokens ni la composición exacta del dataset más allá de su identificador. La evaluación configurada usa 16 episodios con batch de 8 en el entorno `AlohaTransferCube-v0`, con registro OOD activado (`ood_z_threshold` de 3,0) y calibración almacenada en `eqm_calibration.json`. No se especifica si hubo RLHF, DPO ni fases de ajuste posteriores; se trata de aprendizaje por imitación supervisado a partir de demostraciones humanas.

## Capacidades

- Control visuomotor para la tarea de transferencia de cubo en el entorno simulado ALOHA (`AlohaTransferCube-v0`).
- Aprendizaje por imitación a partir de demostraciones humanas del dataset `aloha_sim_transfer_cube_human`.
- Detección de fuera de distribución (OOD) mediante puntuación z con umbral configurable de 3,0.
- Registro de métricas OOD en CSV para análisis posterior.
- Inferencia en GPU CUDA (el entrenamiento se realizó en `cuda`).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües; no es un modelo generativo de texto.

## Casos de uso

- Evaluación reproducible de políticas de imitación: sirve como punto de referencia con semilla fija (3) y configuración documentada para comparar variantes de `eqm` frente a otras políticas de LeRobot en la misma tarea.
- Investigación en modelos basados en energía para robótica: permite estudiar el comportamiento de la formulación `k_wells` con 8 pozos en una tarea de manipulación concreta y analizar su tasa de éxito del 68,8 %.
- Detección de anomalías en ejecución: el registro OOD con umbral z de 3,0 permite monitorizar desviaciones de la distribución de entrenamiento durante el despliegue simulado y activar salvaguardas.
- Docencia y formación en robótica simulada: el modelo y su configuración de entrenamiento (70.000 pasos, batch 8) son un ejemplo completo y ligero para ilustrar el flujo de LeRobot de extremo a extremo.
- Pruebas de integración en pipelines de simulación MuJoCo: al ser un checkpoint de 18,8 M de parámetros, se puede cargar y ejecutar en bucles de evaluación con 16 episodios en aproximadamente 1.934 segundos según la model card.
- Base para ajuste fino en tareas relacionadas: al estar bajo Apache 2.0 y en safetensors, puede reentrenarse sobre otros datasets de manipulación de LeRobot como inicialización o línea base.

## Benchmarks y rendimiento

Resultados de evaluación declarados en la model card para el entorno `AlohaTransferCube-v0`:

| Métrica | Valor |
|---|---|
| Episodios evaluados | 16 |
| Tasa de éxito | 68,8 % |
| Recompensa suma media | 206,25 |
| Recompensa máxima media | 3,12 |
| Tiempo de evaluación | 1.933,8 s |
| Batch de evaluación | 8 |
| Umbral OOD (z) | 3,0 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 18,8 M de parámetros en precisión completa el peso de los pesos ronda decenas de MB, aunque el repo ocupa 7,7 GB por artefactos adicionales (checkpoints, calibración, registros).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA es suficiente por el tamaño del modelo; el entrenamiento se realizó en `cuda`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna con CUDA; no se especifica el mínimo exacto.
- Opciones de despliegue: LeRobot (carga mediante `pytorch_model_hub_mixin`), PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el tiempo de evaluación declarado (1.933,8 s para 16 episodios con batch 8) incluye la simulación MuJoCo y no aísla la latencia de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría (políticas de imitación para ALOHA Transfer Cube en LeRobot) con los que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para `AlohaTransferCube-v0` en simulación; no generaliza a otras tareas ni a robots reales sin reentrenamiento.
- Tasa de éxito del 68,8 % sobre 16 episodios: la muestra es pequeña y el intervalo de confianza es amplio; no debe interpretarse como rendimiento robusto en producción.
- Sesgos: no se documentan sesgos específicos, pero al derivarse de demostraciones humanas puede heredar sesgos de la política de recogida de datos.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución; el propio autor habilita detección OOD con umbral z de 3,0, lo que sugiere que el modelo puede encontrarse con estados no vistos.
- Limitaciones de idioma: la model card declara `en`; no hay capacidades multilingües.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no se declaran restricciones adicionales.
- Caveat para producción: los resultados proceden de simulación MuJoCo; el traslado a hardware real requiere validación adicional y no está documentado.
- Configuración de evaluación con `eval_freq` de 0 durante el entrenamiento: no hubo evaluaciones intermedias, por lo que no se dispone de curva de aprendizaje publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iFaz/eqm-aloha_transfer_cube-seed3-half
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Dataset: https://huggingface.co/datasets/lerobot/aloha_sim_transfer_cube_human
