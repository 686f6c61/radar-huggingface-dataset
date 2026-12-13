# kartikgoyal/oncall-qwen3-4b-lora

## Resumen

oncall-qwen3-4b-lora es un adaptador LoRA entrenado sobre Qwen/Qwen3-4B-Instruct-2507, un modelo denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen. El adaptador lo publica el usuario kartikgoyal y su propósito es muy específico: convertir al modelo base en un agente capaz de resolver incidentes simulados en producción dentro del entorno On-Call (`kirito/oncall-env` del Prime Intellect Environments Hub), donde debe diagnosticar un sistema de microservicios averiado usando siete herramientas y aplicar la corrección de la causa raíz mediante una edición de configuración o un rollback.

El interés técnico del artefacto es que se trata de un estudio de aprendizaje por refuerzo sobre entornos agénticos: el adaptador se entrena con GRPO mediante el framework prime-rl y demuestra que el fallo principal del modelo base no era de diagnóstico sino de acción. Según la model card, el modelo base solía identificar correctamente la causa raíz y después describía la solución sin invocar ninguna herramienta (0,30 acciones de corrección por rollout), mientras que el adaptador ejecuta exactamente una corrección y verifica las métricas después (1,00 por rollout).

No es una herramienta operativa ni debe apuntarse a infraestructura real, tal como advierte el propio autor. Es un artefacto de investigación para estudiar RL en entornos agénticos con recompensas basadas en estado, y su relevancia actual radica en que ejemplifica el patrón de adaptar modelos pequeños (4B) a dominios agénticos concretos con LoRA de rango 32 y un coste de entrenamiento de dos GPU L40S.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-4B-Instruct-2507) + adaptador LoRA |
| Parámetros totales | 4B en el modelo base (no disponible el desglose exacto); adaptador con 66.060.288 parámetros entrenables (1,64 % del base) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (contexto de entrenamiento y configuración de servicio recomendada) |
| Tipos de cuantización | No disponible en la información proporcionada (los pesos del adaptador se guardan en float32) |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3-4B-Instruct-2507; la model card no los detalla) |
| Licencia | Apache-2.0 (igual que el modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA en float32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre las proyecciones q/k/v/o/gate/up/down de las 36 capas del modelo base, que permanece congelado. El entrenamiento se realizó con prime-rl sobre dos GPU L40S, con una pérdida de la familia GRPO (la por defecto de prime-rl), tasa de aprendizaje 1e-5, 8 rollouts por tarea, 128 rollouts por paso y un contexto de 8.192 tokens. La recompensa proviene de un grader basado en estado: 1,0 si se corrige la causa raíz y todos los servicios quedan sanos, menos 0,1 por cada cambio en un servicio que ya estaba sano (con un tope de 0,5), y 0 en caso contrario.

El entrenamiento se dividió en dos fases. Entre los pasos 0 y 40 se usaron tareas fáciles (4 servicios, sin ruido de historial, todas las alertas visibles) con un límite de 20 turnos. Entre los pasos 40 y 55 se continuó desde el paso 40 con un 75 % de tareas de alertas de borde (8 servicios, ruido de historial y solo alertas de `frontend`) y un 25 % de repetición de tareas fáciles, con un límite de 25 turnos. El adaptador se sirvió con el mismo servidor vLLM y la misma configuración que el modelo base para la evaluación comparativa.

## Capacidades

- Generación de texto y razonamiento sobre sistemas de microservicios: diagnóstico de causa raíz a partir de métricas, logs e historial.
- Uso de herramientas (tool calling) en el formato hermes de Qwen, con siete herramientas del entorno On-Call.
- Comportamiento agéntico multi-paso: investigación, aplicación de una única corrección y verificación posterior de métricas.
- Edición de configuración y ejecución de rollbacks como acciones de remediación.
- Razonamiento bajo alertas ambiguas: manejo de escenarios con solo alertas de `frontend` y ruido de historial.
- Capacidades generales del modelo base Qwen3-4B-Instruct-2507 (no detalladas en la model card de este adaptador).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido específicas para este adaptador.

## Casos de uso

- Investigación en aprendizaje por refuerzo agéntico: reproducir el pipeline de entrenamiento con prime-rl y el entorno `kirito/oncall-env` para estudiar cómo GRPO modifica la política de acción de un modelo pequeño; el adaptador sirve como referencia de checkpoint intermedio (paso 55).
- Evaluación de agentes con recompensas basadas en estado: usar el grader del entorno para medir si un modelo corrige la causa raíz sin tocar servicios sanos, comparando políticas antes y después del entrenamiento.
- Estudio del sesgo diagnóstico-acción: analizar por qué el modelo base diagnostica bien pero no actúa (0,30 acciones de corrección por rollout) y cómo el adaptador lo corrige (1,00 por rollout), útil para diseñar recompensas que penalicen la inacción.
- Docencia y divulgación sobre RL aplicado a agentes: el adaptador y su model card documentan de forma explícita el currículo de dificultad, los límites de turnos y las métricas, lo que facilita explicar el ciclo completo de entrenamiento.
- Pruebas de integración de vLLM con LoRA: servir el adaptador con `--enable-lora` y `--tool-call-parser hermes` para validar pipelines de inferencia con adaptadores PEFT en producción simulada.
- Desarrollo de entornos de simulación de incidentes: usar el adaptador como agente de referencia para validar nuevos simuladores o variantes del entorno On-Call antes de entrenar políticas propias.
- Comparación de backends de ejecución: la model card reporta resultados tanto en simulador como en procesos de servicio reales (backend experimental), lo que permite estudiar la transferencia de políticas entre runtimes.

## Benchmarks y rendimiento

Resultados publicados en la model card (semillas de validación a partir de 1.000.000, nunca vistas en entrenamiento; modelo base y adaptador servidos desde el mismo servidor vLLM con la misma configuración):

| Configuración | Modelo base | Adaptador (paso 55) |
|---|---|---|
| Tareas fáciles, simulador (30 tareas × 4) | 22–32 % | 99 % |
| Logs engañosos + alertas de borde, simulador, emparejado (30 × 4) | 52 % (adaptador del paso 40, antes del entrenamiento con alertas de borde) | 75 % |
| Tareas fáciles, procesos de servicio reales (10 × 4) | 32,5 % | 100 % |

Métrica de comportamiento: acciones de corrección por rollout de 0,30 en el modelo base frente a 1,00 en el adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 4B parámetros, por lo que en float16 requiere aproximadamente 8 GB solo para los pesos, más el adaptador (66 M de parámetros) y la caché KV para 8.192 tokens de contexto.
- GPU de entrenamiento utilizadas: dos L40S (según la model card).
- GPU recomendadas para servir: cualquier GPU con suficiente VRAM para el modelo base en la precisión elegida; el adaptador LoRA añade una sobrecarga mínima.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada; un modelo de 4B en cuantización de 4 bits podría caber en GPU de consumo, pero no se documentan cuantizaciones del adaptador.
- Opciones de despliegue: vLLM con `--enable-lora --max-lora-rank 32` y `--tool-call-parser hermes` (configuración recomendada por el autor); carga con PEFT y transformers para uso programático.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oncall-qwen3-4b-lora | 4B (base) + 66 M (adaptador) | 8.192 tokens | LoRA sobre Qwen3-4B-Instruct-2507 entrenado con GRPO para el entorno On-Call | Apache-2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-4B-Instruct-2507 (modelo base) | 4B | No disponible en la información proporcionada | Modelo instructivo generalista de Alibaba Qwen | Apache-2.0 | Hugging Face |
| Otros adaptadores LoRA para entornos agénticos de Prime Intellect | No disponible | No disponible | Adaptadores entrenados con prime-rl sobre entornos del hub | No disponible | Prime Intellect Environments Hub / Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es una herramienta operativa: el autor advierte explícitamente que no debe apuntarse a infraestructura real; es un artefacto de investigación.
- Las tareas "fáciles" no tenían ruido de historial, de modo que una sola llamada a `get_history()` nombraba el fallo; el modelo base tenía el mismo atajo y aun así fallaba, principalmente por no actuar.
- Las semillas de validación se usaron también para elegir checkpoints, por lo que las cifras son de estilo validación y no de test ciego.
- Las muestras son pequeñas (10–30 tareas) y cada ejecución de entrenamiento usó una sola semilla, lo que limita la significación estadística.
- El backend de procesos reales es experimental: sus logs imitan la redacción del simulador y sus fallos son más fáciles; los resultados muestran que la política mantiene su ventaja en un runtime real, no que transfiera a sistemas reales desconocidos.
- Debilidades conocidas: cambios ocasionales en servicios sanos cuando solo hay alertas de `frontend`, y exploración larga en grafos grandes.
- El adaptador rinde mejor con el prompt de sistema exacto, las siete herramientas del entorno y el formato de tool calling hermes de Qwen; otros formatos pueden degradar el comportamiento.
- Riesgo de alucinación: no evaluado en la información proporcionada; el dominio de microservicios simulados puede inducir diagnósticos plausibles pero incorrectos fuera del entorno de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador está diseñado para un entorno de simulación y su uso comercial fuera de ese contexto no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kartikgoyal/oncall-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Framework de entrenamiento prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Entorno On-Call (Prime Intellect Environments Hub): `kirito/oncall-env` (instalable con `prime env install kirito/oncall-env`)
