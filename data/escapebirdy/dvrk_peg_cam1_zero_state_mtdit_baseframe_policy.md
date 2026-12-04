# escapebirdy/dvrk_peg_cam1_zero_state_mtdit_baseframe_policy

## Resumen

`escapebirdy/dvrk_peg_cam1_zero_state_mtdit_baseframe_policy` es una política robótica entrenada con LeRobot y publicada en Hugging Face por el usuario escapebirdy. No se trata de un modelo de lenguaje: es un policy de control para un robot manipulador, en concreto para una tarea de inserción de una clavija (peg) en el entorno DVRK (da Vinci Research Kit), con una única cámara (`cam1`), estado inicial cero (`zero_state`) y representación en marco base (`baseframe`). El modelo resuelve el problema de aprendizaje por imitación: mapear observaciones (imágenes y estado del robot) a acciones de control.

La arquitectura declarada es `multi_task_dit`, un transformer de difusión multi-tarea, con 220.584.714 parámetros almacenados en safetensors (0,9 GB de repositorio). La licencia es Apache 2.0 y la librería de referencia es LeRobot, lo que permite entrenar y evaluar la política con las herramientas estándar de Hugging Face para robótica.

Su relevancia es acotada: es un checkpoint de investigación con 21 descargas y sin likes, orientado a reproducir un experimento concreto de manipulación quirúrgica asistida. La model card es una plantilla sin rellenar, por lo que la mayor parte de los metadatos técnicos (idiomas, datos de entrenamiento, benchmarks) no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | multi_task_dit (transformer de difusión multi-tarea) |
| Parametros totales | 220.584.714 |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | escapebirdy/dvrk_peg_cam012_baseframe |
| Tamano del repositorio | 0,9 GB |
| Descargas / likes | 21 / 0 |
| Fecha de creacion | 2026-11-30 |

## Arquitectura y entrenamiento

El nombre del modelo indica una arquitectura `multi_task_dit`, es decir, un Diffusion Transformer (DiT) adaptado a múltiples tareas de manipulación. En el contexto de LeRobot, este tipo de políticas generan trayectorias de acción mediante un proceso de difusión condicionado por las observaciones (imágenes de cámara y estado del robot), en lugar de predecir una acción determinista. El sufijo `baseframe` sugiere que las acciones y el estado se expresan en el marco de referencia base del robot, y `zero_state` que la condición de estado inicial se fija a cero, probablemente para forzar a la política a depender más de la percepción visual.

No hay información publicada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este dominio). El dataset asociado, `escapebirdy/dvrk_peg_cam012_baseframe`, contiene demostraciones de la tarea de inserción de clavija con tres cámaras, aunque esta política concreta usa solo `cam1`. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura DiT y el flujo de entrenamiento estándar de LeRobot (`lerobot-train`).

## Capacidades

- Control robótico por imitación: genera secuencias de acciones para un manipulador a partir de observaciones visuales y de estado.
- Tarea específica de inserción de clavija (peg-in-hole) en el entorno DVRK.
- Condicionamiento visual con una única cámara (`cam1`).
- Representación de acciones en el marco base del robot.
- Entrenamiento y evaluación integrados en el ecosistema LeRobot (`lerobot-train`, `lerobot-record`).
- No soporta tool calling, function calling, agentes de lenguaje, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión general, audio ni modo de razonamiento.

## Casos de uso

- Reproducción de experimentos de peg-in-hole: cargar la política con `lerobot-record` y `--policy.path` para replicar la tarea de inserción sobre un robot DVRK o un seguidor SO-100, sirviendo como línea base para comparar nuevas políticas.
- Investigación en aprendizaje por imitación: usar el checkpoint como referencia de una política DiT multi-tarea entrenada con un dataset concreto y medir el efecto de variar cámaras o el estado inicial.
- Evaluación de robustez visual: al depender de una sola cámara y de estado cero, permite estudiar cómo afecta la reducción de observaciones al éxito de la tarea.
- Transferencia a hardware de bajo coste: el flujo de LeRobot permite probar la política en robots tipo SO-100 antes de escalar a plataformas quirúrgicas.
- Generación de datos sintéticos de evaluación: ejecutar la política en simulación o en banco de pruebas para producir trayectorias etiquetadas y ampliar el dataset.
- Docencia y formación en robótica: ejemplo completo y reproducible de un pipeline de entrenamiento y despliegue de políticas con LeRobot y safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,9 GB en safetensors; en precisión completa (fp32) los 220,6 M de parámetros ocupan aproximadamente 0,88 GB, y en fp16/bf16 alrededor de 0,44 GB, más el coste de activaciones y del proceso de difusión (varias pasos de denoising por acción).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento se recomienda una RTX 3090/4090 o superior (A100/H100 para lotes grandes).
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`) como vía principal; también es posible cargar los safetensors con PyTorch directamente. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; dependen del número de pasos de difusión, del tamaño de imagen de entrada y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (multi_task_dit, DVRK peg) | 220,6 M | no disponible | Peg-in-hole con 1 cámara | Apache 2.0 | Hugging Face (21 descargas) |
| Políticas ACT de LeRobot | variable (típicamente decenas de M) | no disponible | Manipulación por imitación | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy (referencia) | variable | no disponible | Manipulación por imitación | MIT/Apache según implementación | Repositorios académicos |

No se dispone de datos de rendimiento comparativo publicados para este checkpoint, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Model card incompleta: es una plantilla sin rellenar ("Model type not recognized"), sin detalles de entrenamiento, métricas ni instrucciones específicas.
- Especialización extrema: solo resuelve la tarea de inserción de clavija en el entorno DVRK con una cámara concreta; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de una sola cámara y de estado inicial cero: puede degradarse si cambia la configuración de sensores o la posición inicial.
- Sin datos de sesgo ni de alucinación en el sentido de modelos de lenguaje, pero sí riesgo de fallos de política ante distribuciones de observación no vistas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la procedencia del dataset antes de uso en producción.
- No apta para aplicaciones clínicas reales sin validación exhaustiva: se trata de un artefacto de investigación con 21 descargas y sin revisión por pares documentada.
- Sin información sobre idiomas ni interfaz de texto: no debe evaluarse como modelo generativo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/dvrk_peg_cam1_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/dvrk_peg_cam012_baseframe
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
