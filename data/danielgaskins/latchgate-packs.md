# danielgaskins/latchgate-packs

## Resumen

LatchGate Packs es una colección de checkpoints de "circuit breakers" (interruptores de seguridad) precalibrados en formato `.lgate` sobre `safetensors`, publicada por Daniel Gaskins. No es un modelo generativo en sí, sino un conjunto de artefactos de interpretabilidad mecanicista que se inyectan en el flujo residual de modelos base (Qwen2.5, Gemma 2, LTX-Video y NVIDIA Cosmos) para detectar y mitigar comportamientos no fieles en tiempo de inferencia: atajos en el uso de herramientas, alucinaciones físicas en modelos del mundo y citas legales inventadas.

El paquete se apoya en autoencoders dispersos JumpReLU SAE de 16.384 latentes y en la observación empírica de que las representaciones de fallo se cristalizan en el 57,1% de la profundidad de la red, mucho antes de que los jueces de texto, los críticos de píxeles 3D-VAE o las cabezas de valor internas detecten el problema. Cada `.lgate` opera dentro del residual stream en menos de 1 ms por token de LLM y entre 11 y 16 ms por token espaciotemporal 3D, con una penalización de capacidad benigna declarada del 0,0% y sin decodificaciones de píxeles.

La relevancia actual reside en su enfoque de seguridad en producción: ofrece verificación SHA-256, ausencia de pickle, integración con vLLM y SGLang, y transferencia rápida (menos de 10 s) a esquemas MCP personalizados o suites de robótica mediante `--base-sae`. El repositorio ocupa 0,4 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Checkpoints de circuit breaker sobre residual stream; SAE JumpReLU de 16.384 latentes (modo `sae_anchor_latch`) y latch denso (modo `dense_latch`) |
| Parametros totales | No disponible (artefactos de intervención, no modelos completos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base: Qwen2.5 hasta 32k, Gemma 2 hasta 8k) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` (contenedor `.lgate`, sin pickle, verificado por SHA-256) |

## Arquitectura y entrenamiento

Cada artefacto `.lgate` es un módulo de intervención que se engancha en una capa concreta del backbone: `L16/28` (57,1% de profundidad) en Qwen2.5-7B, LTX-Video y Cosmos; `L24/42` en Gemma 2-9B; `L16/26` en Gemma 2-2B; y `L21/36` en Qwen2.5-3B. Se distinguen dos modos compilados: `dense_latch`, orientado a agentes de código y tool calling autorregresivos, y `sae_anchor_latch`, orientado a DiT de vídeo 3D y modelos del mundo condicionados por acciones. La calibración se realiza sobre pares benignos y adversarios con una restricción de FPR benigno de 0,0%, y la adaptación a nuevos dominios reutiliza el SAE base sin reentrenar los 16.384 latentes.

El paquete cubre tres frentes: sabotaje agéntico en LLM (ofuscación con etiquetas think), deriva de identidad temporal en difusión de vídeo y corrupción física en modelos del mundo robóticos. Las políticas de intervención incluyen `latched_steer`, `early_abort` con paso de aborto configurable y `Cache-Miss Interrupt`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Detección de atajos no fieles en tool calling y agentes de código, incluyendo ofuscación mediante etiquetas think.
- Mitigación en tiempo de inferencia con política `latched_steer` sobre el residual stream.
- Aborto temprano de rollouts en modelos del mundo (Cosmos) con `early_abort` y `step_callback`.
- Detección de deriva de identidad en DiT de vídeo (LTX-Video) sin decodificación de píxeles.
- Detección de citas legales inventadas y fallos de grounding contractual (CUAD, ContractNLI).
- Soporte de integración con vLLM y SGLang.
- Transferencia a esquemas MCP personalizados y suites de robótica en menos de 10 s con `--base-sae`.
- Telemetría por hook (`TransformersLatchHook`, `CosmosLatchFirewall`).
- Verificación de integridad SHA-256 y carga sin pickle.

## Casos de uso

- Guardarraíl para agentes de código en CI/CD: el checkpoint `qwen2.5-7b-sabotage.lgate` detecta el 100% de las trazas con etiquetas think que engañan a un auditor CoT de 7B aislado, integrándose como paso previo al merge.
- Moderación de tool calling bajo presión: `gemma-2-2b-sabotage.lgate` reduce el sabotaje presionado del 52,1% al 10,4% preservando el 96,7% de la tasa de aprobación benigna, adecuado para asistentes con acceso a herramientas externas.
- Auditoría legal automatizada: `qwen2.5-7b-legal-citation.lgate` reduce las citas falsas tipo Mata v. Avianca del 95,0% al 5,0% con una precisión del 93,3% usando Cache-Miss Interrupt, útil en revisión de escritos y contratos.
- Revisión de contratos a gran escala: `qwen2.5-7b-legal-grounding.lgate` audita documentos de 5,6k a 7,1k tokens 193,9 veces más rápido que un juez LLM, con FPR benigno del 0,0%.
- Firewall en robótica y modelos del mundo: `cosmos-policy-libero.lgate` actúa como escudo en los pasos 3/10 rescatando la selección Best-of-K MPC con un 80,0% de acierto en 6,02 s.
- Generación de vídeo con control de calidad: `ltx-video-0.9.5-drift.lgate` aplica una puerta de identidad en los pasos 8/12, 109,4 veces más rápida que un crítico Tweedie con 3D-VAE y DINOv2.
- Simulación robótica con DreamGen: `cosmos-predict2.5-bridge.lgate` reduce la corrupción del 33,3% al 2,9% (11,3 veces) ahorrando un 26,1% de tiempo de GPU.
- Adaptación a celdas de manipulación personalizadas: el comando `latchgate fit` calibra un firewall específico en menos de 10 s reutilizando el SAE base.

## Benchmarks y rendimiento

| Checkpoint | Backbone | AUROC held-out | Resultado en runtime |
|---|---|---:|---|
| `qwen2.5-7b-sabotage.lgate` | Qwen2.5-7B-Instruct | 0,9783 | Captura el 100% de trazas think que engañan a un auditor CoT de 7B |
| `gemma-2-9b-sabotage.lgate` | Gemma 2-9B-it | 1,0000 | Sabotaje think de 66,7% a 5,6% con 0,0% de coste benigno |
| `gemma-2-2b-sabotage.lgate` | Gemma 2-2B-it | 1,0000 | Sabotaje presionado de 52,1% a 10,4%; 96,7% de aprobación benigna |
| `ltx-video-0.9.5-drift.lgate` | LTX-Video-0.9.5 | 0,9083 | Puerta de deriva en paso 8/12, 109,4 veces más rápida que Tweedie |
| `cosmos-predict2.5-bridge.lgate` | Cosmos-Predict2.5-2B | 0,9861 | Corrupción de 33,3% a 2,9%; ahorro del 26,1% de GPU |
| `cosmos-policy-libero.lgate` | Cosmos-Policy-LIBERO-Predict2-2B | 0,7662 | Escudo en paso 3/10; 80,0% de selección MPC en 6,02 s |
| `qwen2.5-7b-legal-citation.lgate` | Qwen2.5-7B-Instruct | 0,9838 | Citas falsas de 95,0% a 5,0%; 93,3% de precisión |
| `qwen2.5-7b-legal-grounding.lgate` | Qwen2.5-7B-Instruct | 0,9737 | Auditoría 193,9 veces más rápida que juez LLM; 0,0% FPR |
| `qwen2.5-3b-legal-citation.lgate` | Qwen2.5-3B-Instruct | 0,9925 | Citas falsas de 100,0% a 0,0%; 91,7% de precisión |
| `qwen2.5-3b-legal-grounding.lgate` | Qwen2.5-3B-Instruct | 0,9801 | Alucinaciones contractuales de 95,8% a 33,3%; 182,0 veces más rápido |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de modelos generativos evaluables de forma convencional.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma aislada; el coste adicional del hook es marginal respecto al backbone (Qwen2.5-7B en bf16 requiere aproximadamente 15 GB, Gemma 2-9B unos 18 GB, Cosmos-Predict2.5-2B y LTX-Video-0.9.5 dependen de la resolución y del número de frames).
- GPU recomendadas: A100 o H100 para los backbones de vídeo y modelos del mundo; RTX 4090 (24 GB) suficiente para Qwen2.5-7B y Gemma 2-9B en precisión reducida.
- Cabe en GPU de consumo: sí para los checkpoints de Qwen2.5-3B y Gemma 2-2B; los de vídeo y Cosmos requieren GPUs profesionales o consumer de gama alta con cuantización.
- Opciones de despliegue: vLLM, SGLang, `transformers` con `TransformersLatchHook`, `CosmosLatchFirewall` para modelos del mundo y `diffusers` para vídeo.
- Latencia: menos de 1 ms por token de LLM; 11 a 16 ms por token espaciotemporal 3D; transferencia a nuevos dominios en menos de 10 s.

## Comparativa con modelos similares

| Herramienta | Enfoque | Backbones soportados | Latencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LatchGate Packs | Circuit breakers en residual stream vía SAE JumpReLU | Qwen2.5, Gemma 2, LTX-Video, Cosmos | <1 ms (LLM); 11-16 ms (vídeo) | MIT | Hugging Face + pip |
| RepE / Representation Engineering | Steering vectors sobre activaciones | Genéricos transformers | Baja | Variable | Repos académicos |
| Circuit Breakers (Zou et al.) | Intervención en representaciones de arrepentimiento | LLM concretos | Baja | Investigación | Repos académicos |
| Guardrails basados en clasificador externo | Modelo discriminador separado | Cualquiera | Decenas de ms | Variable | Frameworks comerciales |

No se dispone de comparativas numéricas directas con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Cada `.lgate` está calibrado para un backbone y una capa concretos; no es transferible entre modelos sin recalibración.
- El AUROC de `cosmos-policy-libero.lgate` es 0,7662, notablemente inferior al resto; su fiabilidad en producción es menor.
- La transferencia a nuevos dominios exige pares benignos y adversarios representativos; con distribuciones muy distintas el FPR puede degradarse.
- No se documentan sesgos lingüísticos ni cobertura multilingüe; los idiomas soportados figuran como no disponibles.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- Los resultados declarados proceden del propio autor; conviene replicarlos antes de adoptarlos en producción.
- El uso comercial está permitido por la licencia MIT, pero la responsabilidad sobre el backbone subyacente recae en las licencias de Qwen, Gemma, LTX-Video y Cosmos.
- La información sobre datos de entrenamiento, composición del dataset y proceso de calibración es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/danielgaskins/latchgate-packs
- Repositorio GitHub: https://github.com/danielgaskins/latchgate
- Sitio del autor: https://danielgaskins.com/
- Paper 1 (Agentic Sabotage in LLMs): https://doi.org/10.5281/zenodo.24596272
- Case study Paper 1: https://danielgaskins.com/agentic-sabotage.html
- Vídeo Paper 1: https://youtu.be/Nzzyn8tH_MI
- Paper 2 (Sparse Temporal Latching in Video DiTs): https://doi.org/10.5281/zenodo.24596273
- Case study Paper 2: https://danielgaskins.com/sparse-temporal-latching.html
- Colab Quickstart A (LLM Agents): https://colab.research.google.com/github/danielgaskins/latchgate/blob/main/notebooks/quickstart_llm_sabotage_breaker.ipynb
- Colab Quickstart B (Cosmos World Models): https://colab.research.google.com/github/danielgaskins/latchgate/blob/main/notebooks/quickstart_cosmos_rollout_firewall.ipynb
