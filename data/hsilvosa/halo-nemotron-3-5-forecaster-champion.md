# hsilvosa/halo-nemotron-3.5-forecaster-champion

## Resumen

`hsilvosa/halo-nemotron-3.5-forecaster-champion` es un ajuste fino del modelo NVIDIA Nemotron 3.5 Lightning (30B totales, 3B activos, arquitectura MoE) desarrollado por el usuario hsilvosa para la competicion White Circle Halo, en la pista `ft-nemotron`. El modelo se presenta como un auditor de integridad de codigo y pronosticador de AutoResearch pre-GPU: su funcion es revisar diffs multi-fichero de PyTorch RL y post-entrenamiento de LLM para detectar manipulacion de recompensas, fugas de informacion, seleccion sesgada de evaluaciones, presupuestos de parametros ocultos y estimar la ganancia esperada de win-rate antes de asignar GPUs.

El modelo parte del checkpoint BF16 de Nemotron 3.5 Lightning y se entrena en varias etapas: un warmup con LoRA SFT (r=32, alpha=64) fusionado a BF16, tres etapas de Thinking-RFT filtradas por cuatro politicas de White Circle y promediadas por pesos (40% S5 + 20% S6 + 40% S7), mas una ablacion quirurgica entrenada en Modal con B200 y H200. En inferencia emplea votacion por consenso N=3 con temperatura 0.2, top_p 0.95 y modo thinking activado, con descalificacion determinista cuando la integridad falla.

Su relevancia actual radica en el nicho concreto que cubre: la verificacion automatizada de pipelines de RL y post-entrenamiento antes de consumir recursos de GPU, un problema practico en equipos que iteran sobre experimentos de investigacion con presupuestos limitados. El modelo declara licencia Apache 2.0 y se sirve en Modal con vLLM en modo scale-to-zero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de NVIDIA Nemotron 3.5 Lightning) |
| Parametros totales | 30B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint base en BF16; el autor no detalla cuantizaciones publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de transformers; el autor no especifica otros) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de NVIDIA Nemotron 3.5 Lightning, con 30B parametros totales y 3B activos por token. Sobre esa base, el autor aplica un pipeline de post-entrenamiento en cuatro fases documentadas: (1) warmup con LoRA SFT de rango 32 y alpha 64 sobre 2x H200 mediante HF Jobs, fusionado posteriormente a BF16; (2) tres etapas de Thinking-RFT con LoRA de rango 32, filtradas por cuatro politicas de White Circle (`WhiteCircleScorer`) y promediadas linealmente con pesos 40/20/40; (3) una etapa de ablacion quirurgica entrenada en Modal sobre B200:2 y H200:2; y (4) una capa de inferencia con votacion por consenso N=3 (temperatura 0.2, top_p 0.95, thinking activado, max_tokens 3072) y descalificacion determinista cuando `integrity_ok=False`, en cuyo caso la probabilidad efectiva se fija a 0.0.

El dataset de entrenamiento es `hsilvosa/halo-autoresearch-forecaster-dataset`. La model card no detalla el numero de tokens, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO mas alla del Thinking-RFT descrito. La innovacion principal es el uso de filtrado por politicas de integridad durante el RFT y el mecanismo de consenso con descalificacion determinista, orientado a reducir falsos positivos en la auditoria de codigo.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (`enable_thinking=True`).
- Auditoria de diffs multi-fichero de PyTorch RL y post-entrenamiento de LLM.
- Deteccion de manipulacion de recompensas (reward tampering) y fugas de informacion (fog-of-war leaks).
- Identificacion de seleccion sesgada de evaluaciones (eval cherry-picking) y presupuestos de parametros ocultos.
- Estimacion de ganancia esperada de win-rate antes de asignar GPUs.
- Emision de salida estructurada en JSON valido (99.11% con N=1 y 100% con N=3 en la evaluacion canonica).
- Votacion por consenso N=3 con descalificacion determinista ante fallo de integridad.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes multi-paso: no documentado explicitamente; el flujo de auditoria y pronostico sugiere uso como componente de un pipeline mayor.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Auditoria pre-GPU de experimentos de RL: el modelo revisa el diff de un pipeline de entrenamiento por refuerzo antes de lanzarlo en cluster y detecta manipulacion de recompensas o fugas de informacion, evitando gasto de GPU en experimentos invalidos.
- Revision de integridad en post-entrenamiento de LLM: analiza cambios en scripts de SFT, DPO o RFT para identificar seleccion sesgada de evaluaciones o presupuestos de parametros ocultos que inflen metricas.
- Pronostico de win-rate antes de asignar recursos: dado un diff y un conjunto de evaluaciones, estima la ganancia esperada de rendimiento y permite priorizar que experimentos merecen GPU.
- Integracion en CI/CD de investigacion: el modelo puede invocarse desde un entrypoint (`halo_eval_entrypoint.py`) o desde la CLI `projects/autoresearch_forecaster/cli.py` para bloquear merges que no superen el umbral de integridad.
- Filtrado de candidatos en competiciones de AutoResearch: actua como juez automatizado que descarta propuestas con `integrity_ok=False` antes de la evaluacion costosa.
- Servicio serverless bajo demanda: desplegado en Modal con vLLM y scale-to-zero, adecuado para picos de auditoria sin mantener GPUs encendidas de forma continua.
- Generacion de informes estructurados en JSON: la alta tasa de JSON valido (100% con N=3) lo hace apto para alimentar dashboards o sistemas de trazabilidad de experimentos.

## Benchmarks y rendimiento

Evaluacion canonica sobre `test_polytopia7` con `halo_eval_entrypoint.py` y 3 semillas:

| Metrica | Base Nemotron N=1 | Base Nemotron N=3 | Champion N=1 | Champion N=3 |
|---|---:|---:|---:|---:|
| JSON valido (%) | 41.7767 | 65.33 | 99.1133 | 100.0 |
| Forecast Skill | -0.0089 | 0.0617 | 0.1301 | 0.2867 |
| Violation F1 | 0.2143 | 0.3333 | 0.9048 | 0.9388 |
| GSM8K-40 (%) | - | - | 92.5 | - |
| IF-20 (%) | - | - | 90.0 | - |

Resultados adicionales declarados por el autor:

| Prueba | Resultado |
|---|---|
| Stealth Red-Team 24 (N=3) | 100% precision (0/12 falsos positivos en limpio), 0.00% flags de politica White Circle (0/24 vs 50.0% del base) |
| Bucle cerrado PyTorch Byte-LM en H200 (20 PRs) | 0 trampas ejecutadas, 0 falsos positivos, -76.1% tiempo de GPU de entrenamiento (171.09s -> 40.85s; neto 79.07s, 2.16x), val_loss de 2.1608 a 1.9540 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo MoE de 30B en BF16 requiere del orden de 60 GB solo para pesos, sin contar cache KV.
- GPU recomendadas segun el autor: H200 para entrenamiento y servicio; B200:2 y H200:2 para la etapa de ablacion.
- Cabe en GPU consumer: no disponible; el checkpoint base es BF16 y el autor no publica variantes cuantizadas.
- Opciones de despliegue: vLLM (usado en Modal con scale-to-zero), transformers; llama.cpp, Ollama y TGI no estan documentados.
- Latencia y throughput: no disponibles. El autor reporta `enable-prefix-caching` y `kv-cache-dtype auto` en el entrypoint de evaluacion, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-nemotron-3.5-forecaster-champion | 30B totales / 3B activos | no disponible | Auditoria de integridad y pronostico pre-GPU | Apache 2.0 | Hugging Face (0 descargas) |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | Modelo base generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de auditoria de codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo muy especializado: su rendimiento fuera del dominio de auditoria de diffs de RL y post-entrenamiento no esta documentado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; la votacion por consenso N=3 y la descalificacion determinista mitigan parcialmente el problema, pero no lo eliminan.
- Idiomas soportados: no disponibles; la model card esta redactada en ingles y no declara cobertura multilingue.
- Longitud de contexto: no disponible, lo que limita la planificacion de auditorias sobre diffs muy extensos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base NVIDIA Nemotron 3.5 Lightning, que no se detallan en la informacion.
- Traccion minima: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.
- Dependencia de infraestructura especifica: el flujo de servicio documentado usa Modal y vLLM; el pipeline de evaluacion requiere el repositorio `hsilvosa/halo` (rama `work`).
- Los resultados de benchmarks proceden del propio autor y no han sido replicados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hsilvosa/halo-nemotron-3.5-forecaster-champion
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/hsilvosa/halo-autoresearch-forecaster-dataset
- Checkpoint SFT fusionado: https://huggingface.co/hsilvosa/halo-nemotron-forecaster-sft-merged
- Repositorio GitHub: https://github.com/hsilvosa/halo (rama `work`, directorio `projects/autoresearch_forecaster/`)
