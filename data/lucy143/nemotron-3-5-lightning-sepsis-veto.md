# lucy143/nemotron-3.5-lightning-sepsis-veto

## Resumen

Nemotron 3.5 Lightning Sepsis Veto es un ajuste fino del modelo base de NVIDIA NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario lucy143 como entrada para la competición White Circle Halo (categoría `ft-nemotron`). El modelo está especializado en una tarea clínica muy concreta: cuando un screener tabular lanza una alerta horaria de sepsis en una unidad de cuidados intensivos (UCI), el modelo lee un extracto de la historia clínica del paciente y devuelve una decisión de alarma o retención (veto) junto con una razón breve fundamentada en el gráfico clínico.

La relevancia del modelo es doble. Por un lado, demuestra una aplicación práctica de modelos de lenguaje en el filtrado de falsas alarmas clínicas, un problema conocido en las UCI donde la fatiga de alertas degrada la atención. Por otro, ilustra una metodología de ajuste fino supervisado (Halo SFT) sobre las proyecciones de atención y Mamba del modelo base, seguida de un entrenamiento offline con DAPO GRPO usando puntuaciones de política clínica y de temporización. El modelo base es un híbrido transformer-Mamba de 30B parámetros totales con 3B activos (MoE), lo que condiciona tanto sus requisitos de hardware como su comportamiento.

Los resultados reportados por el autor son mixtos y honestos: con el umbral por defecto (`--tau 0.5`) el modelo veta demasiadas alarmas y su utilidad PhysioNet 2019 cae por debajo del base (0,0743 frente a 0,0857). Sin embargo, al recalibrar el umbral a `--tau 0.6`, la utilidad media sube a 0,1203, las falsas alarmas bajan de 4,68 a 3,11 por paciente-día y la cobertura de pacientes sépticos alertados a onset+3h se mantiene en el 77,3%. Es un modelo de investigación sobre datos retrospectivos, no un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba (nemotron_h), mezcla de expertos (MoE) |
| Parametros totales | 32.913.266.240 (32,9B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base está en BF16) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero no se detalla en la ficha) |
| Licencia | OpenMDW License Agreement 1.1 |
| Formato de pesos | safetensors (repo de 65,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `nemotron_h` del base de NVIDIA: un diseño híbrido que combina capas de atención con capas Mamba (state space model) y una estructura de mezcla de expertos con 32,9B parámetros totales y aproximadamente 3B activos por token. El ajuste fino no reentrena el modelo completo: según la model card, "adapta las proyecciones de atención y Mamba" mediante Halo supervised fine-tuning sobre datos del Hospital A. Posteriormente se aplica un entrenamiento offline con DAPO GRPO, usando puntuaciones de política clínica y de temporización de White Circle como señal de recompensa.

La tarea entrenada es de decisión binaria con justificación: dado un extracto de historia clínica de UCI y una alerta de un screener tabular, el modelo genera una decisión (`alarm` o `hold`) y una razón breve. El evaluador veta la alerta cuando la probabilidad del primer token de `hold` supera un umbral `--tau`. El autor reporta que las probabilidades de veto del modelo entrenado se agrupan entre 0,5 y 0,68, lo que motivó el recalibrado del umbral a 0,6. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni detalles del proceso de RLHF/DPO más allá de la mención a DAPO GRPO.

## Capacidades

- Decisión de veto de alarmas de sepsis: lee un extracto de historia clínica de UCI y emite `alarm` o `hold` con una razón breve fundamentada en el texto.
- Razonamiento clínico acotado: justifica la decisión citando información del gráfico clínico proporcionado.
- Clasificación binaria con probabilidad calibrable: la probabilidad del primer token de `hold` permite ajustar el umbral de decisión (`--tau`).
- Ajuste específico sobre proyecciones de atención y Mamba, lo que preserva en gran medida las capacidades generales del base (puntuación de habilidades generales de 94,0% frente a 94,5% del base en una prueba de 200 ítems).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Filtrado de falsas alarmas de sepsis en UCI: el modelo recibe la alerta horaria de un screener tabular junto con el extracto de la historia clínica y decide si mantener la alarma o retenerla. Con `--tau 0.6` reduce las falsas alarmas de 4,68 a 3,11 por paciente-día manteniendo el 77,3% de cobertura a onset+3h, lo que lo hace adecuado para reducir la fatiga de alertas en entornos con alta carga de monitoreo.
- Segunda opinión automatizada sobre alertas clínicas: integrado como capa de revisión entre el screener y el personal de enfermería, el modelo aporta una razón breve y trazable que el clínico puede auditar antes de actuar.
- Investigación en políticas de alerta clínica: sirve como banco de pruebas para estudiar el compromiso entre sensibilidad y falsos positivos mediante el barrido del umbral `--tau`, ya que el autor reporta que todos los umbrales entre 0,55 y 0,68 superan al base.
- Evaluación comparativa de metodologías de ajuste fino: el modelo documenta un pipeline Halo SFT + DAPO GRPO sobre datos clínicos, útil para investigadores que quieran replicar o comparar estrategias de entrenamiento con recompensas de política.
- Generación de justificaciones clínicas acotadas: dado un gráfico y una alerta, produce una explicación breve que puede registrarse en sistemas de auditoría o en paneles de revisión de alertas.
- Docencia y simulación clínica: permite construir escenarios retrospectivos con datos PhysioNet/CinC 2019 para estudiar cómo distintas políticas de veto afectan a métricas de utilidad, sin riesgo para pacientes reales.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se refieren a la utilidad oficial PhysioNet 2019 sobre tres extracciones de 3.000 pacientes del Hospital B, además de una prueba de habilidades generales de 200 ítems.

| Metrica | Base Nemotron | Veto (tau 0.5) | Veto (tau 0.6) |
|---|---|---|---|
| Utilidad PhysioNet 2019 (media) | 0,0857 | 0,0743 | 0,1203 (0,1204 / 0,1318 / 0,1087) |
| Falsas alarmas por paciente-día | 4,68 | no disponible | 3,11 |
| Cobertura a onset+3h | 80,0% | no disponible | 77,3% |
| Habilidades generales (200 ítems) | 94,5% | no disponible | 94,0% |

El autor indica que el umbral 0,6 se eligió tras observar las extracciones del Hospital B, por lo que se validó en extracciones frescas (semillas 3 y 4) que no participaron en la elección. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 32,9B parámetros totales y pesos BF16, el modelo completo requiere aproximadamente 66 GB de VRAM solo para pesos, más overhead de activaciones y caché KV. En cuantización de 8 bits bajaría a unos 33 GB; en 4 bits, a unos 17 GB (estimaciones, no confirmadas en la ficha).
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU para BF16. Una RTX 4090 (24 GB) no cabe en BF16 ni en 8 bits sin offloading; en 4 bits podría ser viable con cuantización agresiva, aunque no está confirmado.
- Cabe en consumer GPU: solo con cuantización de 4 bits y posiblemente con offloading; no hay datos oficiales.
- Opciones de despliegue: el comando de evaluación de la model card usa `judge_eval.py` con `--trust-remote-code` y `--mamba-fp32`, lo que sugiere que el soporte para vLLM, llama.cpp, Ollama o TGI no está garantizado para esta arquitectura híbrida. La bandera `--mamba-fp32` indica que las capas Mamba requieren precisión FP32 en la evaluación.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Utilidad PhysioNet 2019 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 Lightning Sepsis Veto (tau 0.6) | 32,9B totales / 3B activos | no disponible | 0,1203 | OpenMDW 1.1 | Hugging Face |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 32,9B totales / 3B activos | no disponible | 0,0857 | OpenMDW 1.1 | Hugging Face |
| Otros modelos de la competición White Circle Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoría (modelos clínicos de filtrado de alarmas) no está disponible en la información proporcionada. El único punto de referencia sólido es el modelo base, sobre el que el ajuste mejora la utilidad en 0,0346 puntos con el umbral recalibrado, a costa de una pérdida de 0,5 puntos en habilidades generales.

## Limitaciones y advertencias

- No es un dispositivo médico: el autor lo describe explícitamente como un modelo de investigación sobre datos retrospectivos PhysioNet/CinC 2019, no validado para uso clínico real.
- Calibración frágil del umbral: con el umbral por defecto (`--tau 0.5`) el modelo rinde peor que el base (0,0743 frente a 0,0857). El buen resultado depende de recalibrar a 0,6, y el autor admite que ese umbral se eligió tras ver las extracciones del Hospital B, aunque se validó en semillas frescas.
- Sesgo de dominio: entrenado con datos del Hospital A y evaluado en el Hospital B, el comportamiento puede no generalizar a otras instituciones, poblaciones o sistemas de historia clínica.
- Riesgo de alucinación en las justificaciones: el modelo genera una razón breve fundamentada en el gráfico, pero no hay garantía de que cada afirmación esté respaldada por el texto; requiere auditoría humana.
- Cobertura reducida: la proporción de pacientes sépticos alertados a onset+3h baja del 80,0% al 77,3%, lo que implica un pequeño coste en sensibilidad.
- Idiomas y contexto: no se detallan los idiomas soportados ni la longitud de contexto, lo que limita la planificación de despliegues multilingües o con historiales largos.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial con condiciones; conviene revisar los términos completos antes de integrarlo en productos.
- Soporte de ecosistema incierto: la dependencia de `--trust-remote-code` y `--mamba-fp32` sugiere que las herramientas estándar de inferencia (vLLM, llama.cpp, Ollama) pueden no soportar esta arquitectura híbrida sin trabajo adicional.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que no se puede evaluar su rendimiento general frente a otros modelos de 30B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucy143/nemotron-3.5-lightning-sepsis-veto
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW 1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Competición White Circle Halo: no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Repositorio del código de evaluación (`judge_eval.py`): no disponible en la información proporcionada
