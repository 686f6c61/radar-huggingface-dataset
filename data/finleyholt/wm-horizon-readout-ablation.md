# FinleyHolt/wm-horizon-readout-ablation

## Resumen

`FinleyHolt/wm-horizon-readout-ablation` es un repositorio de checkpoints de investigación (no un producto) que documenta un estudio de ablación sobre el horizonte de planificación y la profundidad de lectura en tres modelos de acción-mundo (*world-action models*) para robótica: Cosmos-Policy, LingBot-VA y Cosmos3-Edge. Cada brazo de la ablación se ha ajustado con parámetros completos sobre las mismas demostraciones: la mezcla M5 de LIBERO (las cuatro suites) y las demos de entrenamiento de LIBERO-Plus, con una partición de validación fija (`split.json`, sha256 `1a2fac92...`).

El propósito del repositorio es servir de material reproducible para comparar configuraciones de horizonte (K4 y K12) y profundidad de lectura, con metadatos por carpeta (`meta.json`) que registran brazo, paso, época, batch global, commit de código, hash del split y ejecución de W&B. La evaluación se realiza en bucle cerrado sobre LIBERO-MAX Lite.

El repositorio ocupa 315,6 GB y agrupa pesos derivados de tres modelos base con licencias distintas por carpeta, lo que lo hace relevante para investigadores en manipulación robótica que necesiten reproducir o extender el estudio, pero no adecuado como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de acción-mundo basados en transformer; detalles por familia en los modelos base) |
| Parametros totales | No disponible (Cosmos-Policy-LIBERO-Predict2-2B indica ~2B en el nombre; LingBot-VA y Cosmos3-Edge no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16 para Cosmos-Policy; formato torch DCP para Cosmos3-Edge) |
| Idiomas soportados | No disponible (modelos de robótica; no aplica en el sentido habitual) |
| Licencia | Mixta por carpeta: Apache-2.0 (`lingbot-va/`), NVIDIA One-Way Noncommercial License NSCLv1 (`cosmos-policy/`), OpenMDW-1.1 (`cosmos3-edge/`) |
| Formato de pesos | safetensors (Cosmos-Policy, bf16); torch DCP cargable por el action server de cosmos-framework (Cosmos3-Edge); solo transformer en `lingbot-va/` |

## Arquitectura y entrenamiento

Los tres modelos base pertenecen a la familia de *world-action models* para control robótico. LingBot-VA (Robbyant) se describe en el paper "Causal World Modeling for Robot Control" (arXiv:2601.21998) y en este repositorio solo se incluye el transformer ajustado, manteniendo VAE, codificador de texto y tokenizador del modelo base sin cambios. Cosmos-Policy (NVIDIA, variante LIBERO-Predict2-2B) se distribuye como `model.net` en bf16 con un `cpcoal_meta.json` que registra el diseño de slots y el nivel de lectura necesarios para la evaluación. Cosmos3-Edge (NVIDIA) se incluye como pesos EMA finales (`net_ema`) en formato DCP, junto con el codificador de visión y el procesador del modelo base.

El entrenamiento consistió en un ajuste fino de parámetros completos sobre la mezcla M5 de LIBERO más LIBERO-Plus, con batch global 80 y commit de código `eaa71aa`. La ablación cruza dos horizontes de planificación (K4 y K12) con distintas profundidades de lectura, y se registran checkpoints en los pasos 250, 355 (época 2), 500, 750 y 888 (época 5). No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Planificación y control robótico en entornos de manipulación simulados (LIBERO y LIBERO-Plus).
- Evaluación en bucle cerrado sobre LIBERO-MAX Lite.
- Ablación sistemática de horizonte de planificación (K4, K12) y profundidad de lectura.
- Reproducibilidad mediante metadatos por carpeta (`meta.json`) con paso, época, batch, commit y ejecución de W&B.
- Integración con el action server de cosmos-framework mediante `--checkpoint-path` (Cosmos3-Edge).
- No disponible: generación de texto, código, matemáticas, visión general, tool calling, agentes o capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Reproducción de experimentos de ablación: investigadores pueden descargar los checkpoints de cada brazo (K4/K12, pasos 250 a 888) y replicar la evaluación en LIBERO-MAX Lite usando el `split.json` con hash fijo para garantizar comparabilidad.
- Estudio del efecto del horizonte de planificación: comparar los checkpoints K4 y K12 en el mismo paso permite aislar el impacto del horizonte en la tasa de éxito de tareas de manipulación.
- Estudio del efecto de la profundidad de lectura: los checkpoints de Cosmos-Policy incluyen `cpcoal_meta.json` con el nivel de lectura, lo que permite analizar cómo varía el rendimiento según la profundidad de lectura configurada.
- Desarrollo de políticas robóticas sobre LingBot-VA: al estar bajo Apache-2.0, los pesos de `lingbot-va/` pueden reutilizarse como punto de partida para nuevos ajustes finos en tareas de manipulación, siempre que se respete la licencia del modelo base.
- Integración en pipelines de simulación con cosmos-framework: los pesos DCP de `cosmos3-edge/` se cargan directamente en el action server, lo que facilita desplegar el modelo en entornos de evaluación simulados.
- Análisis de curvas de entrenamiento: los metadatos de paso, época y ejecución de W&B permiten correlacionar el rendimiento en bucle cerrado con el progreso de entrenamiento y detectar sobreajuste entre las épocas 2 y 5.
- Referencia metodológica: el repositorio sirve como plantilla de organización de ablaciones con licencias mixtas por carpeta y trazabilidad completa de splits y commits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona evaluación en bucle cerrado sobre LIBERO-MAX Lite, pero no incluye cifras de éxito ni comparativas numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio completo ocupa 315,6 GB, pero cada carpeta contiene un checkpoint individual; Cosmos-Policy-LIBERO-Predict2-2B sugiere ~2B parámetros en bf16 (aproximadamente 4-5 GB de pesos), mientras que LingBot-VA y Cosmos3-Edge no tienen tamaño declarado.
- GPU recomendadas: no disponible. Por el tamaño de los modelos base, se espera que requieran GPU con al menos 16-24 GB de VRAM para inferencia en bf16, pero no hay datos confirmados.
- Cabe en GPU de consumo: no disponible; depende del tamaño real de cada checkpoint.
- Opciones de despliegue: cosmos-framework action server con `--checkpoint-path` (para Cosmos3-Edge); para LingBot-VA y Cosmos-Policy no se especifican servidores de inferencia en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FinleyHolt/wm-horizon-readout-ablation | No disponible (~2B en Cosmos-Policy) | No disponible | No disponible | Mixta por carpeta | Hugging Face |
| robbyant/lingbot-va-posttrain-libero-long | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| nvidia/Cosmos-Policy-LIBERO-Predict2-2B | ~2B | No disponible | No disponible | NSCLv1 (no comercial) | Hugging Face |
| nvidia/Cosmos3-Edge | No disponible | No disponible | No disponible | OpenMDW-1.1 | Hugging Face |

Los tres modelos base son las alternativas directas; el repositorio de ablación es un derivado de ellos y no un modelo independiente. No se dispone de datos de rendimiento para establecer comparativas numéricas.

## Limitaciones y advertencias

- Son checkpoints de investigación, no productos: el autor lo indica explícitamente y no deben usarse en producción sin validación adicional.
- Licencias mixtas por carpeta: `cosmos-policy/` está bajo NSCLv1, que restringe el uso comercial; `lingbot-va/` es Apache-2.0; `cosmos3-edge/` es OpenMDW-1.1. Es imprescindible revisar la licencia de cada carpeta antes de reutilizar los pesos.
- Los pesos de `lingbot-va/` solo incluyen el transformer; el VAE, el codificador de texto y el tokenizador deben obtenerse del modelo base.
- Los pesos de `cosmos3-edge/` están en formato DCP y requieren el action server de cosmos-framework para cargarse.
- El repositorio ocupa 315,6 GB, lo que implica un coste de almacenamiento y descarga considerable.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de contexto o idioma, ya que no es un modelo de lenguaje general.
- La evaluación se limita a LIBERO-MAX Lite; no hay datos de generalización a otros entornos o robots reales.
- El hash del split (`1a2fac92...`) debe respetarse para que los resultados sean comparables con los del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FinleyHolt/wm-horizon-readout-ablation
- Licencias por carpeta: https://huggingface.co/FinleyHolt/wm-horizon-readout-ablation/blob/main/README.md#licenses-per-folder
- Paper de LingBot-VA (Causal World Modeling for Robot Control): https://huggingface.co/papers/2601.21998
- Repositorio LingBot-VA: https://github.com/Robbyant/lingbot-va
- Modelo base LingBot-VA: https://huggingface.co/robbyant/lingbot-va-posttrain-libero-long
- Modelo base Cosmos-Policy: https://huggingface.co/nvidia/Cosmos-Policy-LIBERO-Predict2-2B
- Licencia NSCLv1: https://github.com/NVlabs/HMAR/blob/main/LICENSE
- Modelo base Cosmos3-Edge: https://huggingface.co/nvidia/Cosmos3-Edge
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ejecuciones de W&B (LingBot-VA): https://wandb.ai/mjf-su-stanford-university/wm-horizon-readout-ablation-lingbot/runs/wmabl-lingbot-va-horizon-k12-1a2fac92
