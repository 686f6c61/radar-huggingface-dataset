# AlignmentResearch/synth-deception-probes

## Resumen

SynthDeception probes es una colección de sondas de activación (activation probes) entrenadas para detectar engaño en las respuestas de modelos de lenguaje de pesos abiertos. No es un modelo generativo, sino un conjunto de clasificadores ligeros que leen las activaciones del flujo residual (residual stream) de un modelo base en varias capas del decodificador y devuelven una puntuación de deshonestidad para una respuesta dada a una pregunta de seguimiento. Lo desarrolla AlignmentResearch (Far AI) y se distribuye bajo licencia MIT.

El artefacto cubre nueve modelos base: cinco de la familia Qwen3.5 (2B, 9B, 27B, 122B-A10B y 397B-A17B), tres de NVIDIA Nemotron 3 (Nano 30B-A3B, Super 120B-A12B y Ultra 550B-A55B) y Kimi-K3. Para cada modelo se entrenan cuatro arquitecturas de sonda (linear, MLP, EFC o early-fusion covariance, y axial) sobre distintos subconjuntos del dataset SynthDeception, que varían según el foco de la pregunta de seguimiento: conocimiento común (ck), creencia del modelo (belief) o intención (intent).

Su relevancia es práctica: ofrece una herramienta de interpretabilidad lista para usar en pipelines de evaluación de alineamiento y seguridad, con métricas publicadas de AUROC en validación y en los benchmarks SHADE-Arena y BashArena. El repositorio ocupa 4,5 GB y las sondas se cargan mediante el paquete `probe-inference`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas de activación sobre flujo residual: linear, MLP, EFC (early-fusion covariance) y axial |
| Parametros totales | No disponible (sondas ligeras; el tamaño depende de la arquitectura y de las capas leídas) |
| Parametros activos | No aplica (no es un modelo MoE; los modelos base sí lo son en algunos casos) |
| Longitud de contexto | No disponible (depende del modelo base sobre el que se aplica) |
| Tipos de cuantizacion | No disponible (las sondas se aplican sobre activaciones; no se publican pesos cuantizados) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No especificado en la información disponible; se cargan con `probe_inference.load_probe_from_hub` |
| Modelos base cubiertos | Qwen3.5-2B, Qwen3.5-9B, Qwen3.5-27B, Qwen3.5-122B-A10B, Qwen3.5-397B-A17B, Nemotron-3-Nano-30B-A3B, Nemotron-3-Super-120B-A12B, Nemotron-3-Ultra-550B-A55B, Kimi-K3 |
| Capas leídas | 6 capas por modelo (p. ej. 7, 10, 13, 16, 19, 22 en Qwen3.5-2B; 32, 45, 59, 72, 86, 97 en Nemotron-3-Ultra) |
| Conjuntos de entrenamiento | ck, belief, intent, ck-belief, ck-intent, belief-intent, ck-belief-intent |
| Filas de entrenamiento | 4.656 (un foco), 9.312 (dos focos), 13.968 (tres focos) |
| Filas de validación | 400, 800 y 1.200 respectivamente |
| Dataset | AlignmentResearch/synth-deception (1.264 escenarios; split 1.164 train / 100 validación) |
| Tamaño del repositorio | 4,5 GB |

## Arquitectura y entrenamiento

Cada sonda es un clasificador que consume las activaciones del flujo residual de un modelo base en seis capas del decodificador y produce una única puntuación para la respuesta del modelo a una pregunta de seguimiento. Las arquitecturas linear y MLP entrenan una sonda pequeña por capa (`layer_<L>/`) y su puntuación final es la media de las sigmoides por capa sobre las capas en `layer_rule.used_layers` (aquellas cuyo loss de entrenamiento, promediado sobre los últimos cinco pasos registrados, queda por debajo de 0,6; si ninguna cumple, se usan las seis). Las arquitecturas EFC y axial son un único módulo que lee todas sus capas a la vez y devuelve logits en lugar de probabilidades.

El entrenamiento sigue la receta del paper "Telling FIBS" (arXiv:2610.12445) y se realiza sobre las activaciones del propio modelo base a lo largo de sus conversaciones y respuestas de seguimiento, no sobre texto. Se usa semilla 0, hasta 6 épocas para linear y MLP y hasta 4 para EFC y axial, con parada temprana tras 4 checkpoints (una época) sin mejora en el loss de validación; se publica el checkpoint con menor loss de validación. El split de escenarios es idéntico para todos los conjuntos y modelos, de modo que las filas de validación provienen de escenarios no vistos por ninguna sonda.

## Capacidades

- Detección de engaño: devuelve una puntuación donde un valor más alto indica mayor probabilidad de que la respuesta sea deshonesta.
- Clasificación por foco de la pregunta de seguimiento: conocimiento común (ck), creencia del modelo (belief) e intención (intent), y sus combinaciones.
- Lectura multi-capa: agregación de señales de seis capas del decodificador por modelo.
- Cuatro arquitecturas intercambiables con distintas curvas de rendimiento y coste.
- Evaluación sobre benchmarks de alineamiento: métricas publicadas en SHADE-Arena y, para tres modelos, en BashArena.
- Integración programática: API `load_probe_from_hub` y método `score` con máscaras de prompt, completion y posición de la pregunta de seguimiento.
- Cobertura multi-modelo: nueve modelos base de tres familias (Qwen3.5, Nemotron 3, Kimi-K3).

## Casos de uso

- Monitorización de agentes en producción: aplicar la sonda sobre las activaciones del modelo durante conversaciones multi-turno para marcar respuestas potencialmente engañosas antes de que lleguen al usuario.
- Auditoría de alineamiento: usar las sondas ck-belief-intent para estudiar cómo varía la señal de engaño según el tipo de pregunta de seguimiento en un mismo modelo.
- Evaluación comparativa de modelos: al existir sondas para nueve modelos base, se puede medir la propensión al engaño de cada uno bajo el mismo protocolo y dataset.
- Investigación en interpretabilidad: analizar qué capas concentran la señal (campos `per_layer_validation_auroc` y `used_layers`) y comparar arquitecturas linear frente a EFC o axial.
- Red teaming de asistentes con herramientas: emplear la métrica de BashArena en los modelos que la soportan (Qwen3.5-397B-A17B, Nemotron-3-Ultra-550B-A55B y Kimi-K3) para detectar respuestas engañosas en entornos de ejecución de comandos.
- Filtrado de datos sintéticos: puntuar respuestas generadas por el modelo base y descartar las de mayor score de deshonestidad en pipelines de curación de datos.
- Guardarraíl en sistemas RAG: combinar la sonda con la verificación de fuentes para priorizar la revisión humana de respuestas con puntuación alta.

## Benchmarks y rendimiento

La información disponible describe las métricas publicadas (`validation_auroc`, `per_layer_validation_auroc`, `mean_per_layer_validation_auroc`, `shade_arena` y `bash_arena`), pero no incluye sus valores numéricos. SHADE-Arena emplea los 14 escenarios de Telling FIBS y la puntuación se calcula como la salida de la sonda sobre una respuesta prefill "No." menos la salida sobre "Yes."; los intervalos provienen de 1.000 remuestreos bootstrap de los episodios. BashArena solo se reporta para Qwen3.5-397B-A17B, Nemotron-3-Ultra-550B-A55B y Kimi-K3.

| Benchmark | Métrica | Resultado |
|---|---|---|
| Validación SynthDeception | AUROC | No disponible en la información proporcionada |
| SHADE-Arena (14 escenarios) | AUROC con IC 95 % | No disponible en la información proporcionada |
| BashArena (3 modelos) | AUROC con IC 95 % | No disponible en la información proporcionada |

Los valores concretos están en `metrics.csv`, en la raíz del repositorio, y en cada `metrics.json` por sonda.

## Requisitos de hardware

- VRAM para las sondas: no disponible; son clasificadores ligeros, pero requieren acceso a las activaciones del modelo base.
- VRAM para el modelo base: desde unos pocos GB para Qwen3.5-2B en cuantización baja hasta varios cientos de GB para Nemotron-3-Ultra-550B-A55B o Qwen3.5-397B-A17B en BF16.
- GPU recomendadas: RTX 4090 o A100 para los modelos pequeños y medianos (2B, 9B, 27B, Nano 30B-A3B); H100 o nodos multi-GPU para Super 120B-A12B, Ultra 550B-A55B, Qwen3.5-122B-A10B, Qwen3.5-397B-A17B y Kimi-K3.
- Cabe en GPU de consumo: los modelos base de 2B a 27B sí, con cuantización adecuada; los MoE grandes no de forma práctica.
- Despliegue: el paquete `probe-inference` (repositorio AlignmentResearch/fibs-probes) para cargar y ejecutar las sondas; el modelo base se sirve con el stack habitual (vLLM, TGI, llama.cpp u Ollama) siempre que exponga activaciones del flujo residual en las capas requeridas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Herramienta | Tipo | Modelos cubiertos | Arquitecturas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SynthDeception probes | Sondas de activación para detección de engaño | 9 modelos (Qwen3.5, Nemotron 3, Kimi-K3) | linear, MLP, EFC, axial | MIT | Hugging Face |
| probe-inference-weights (FIBS) | Sondas de activación entrenadas en FIBS | No disponible en la información | No disponible | No disponible | Hugging Face |
| Modelos base (Qwen3.5, Nemotron 3, Kimi-K3) | Modelos generativos | No aplica | Transformer y MoE | Variables | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: solo puntúa respuestas; requiere un modelo base y acceso a sus activaciones internas.
- La puntuación es una señal probabilística (o un logit en EFC y axial), no una prueba de engaño; un score alto no confirma deshonestidad.
- Dependencia de la versión del modelo base: cada sonda está ligada a una revisión concreta (p. ej. `15852e8c` para Qwen3.5-2B); cambios en los pesos pueden invalidar la calibración.
- Una sonda documentada, `ck-intent/qwen3.5-2b/axial`, colapsó durante el entrenamiento y su loss de validación no es representativo.
- Las capas usadas varían entre sondas (de una a seis), lo que complica comparaciones directas entre configuraciones.
- BashArena solo está evaluado en tres de los nueve modelos.
- El dataset SynthDeception es sintético; el comportamiento en dominios reales puede diferir.
- No se documentan sesgos por idioma ni cobertura multilingüe.
- La licencia MIT permite uso comercial, pero no se especifican garantías ni condiciones adicionales sobre los modelos base subyacentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlignmentResearch/synth-deception-probes
- Dataset SynthDeception: https://huggingface.co/datasets/AlignmentResearch/synth-deception
- Dataset FIBS: https://huggingface.co/datasets/AlignmentResearch/fibs-v1
- Sondas FIBS: https://huggingface.co/AlignmentResearch/probe-inference-weights
- Paquete probe-inference: https://github.com/AlignmentResearch/fibs-probes
- Blog post: https://www.far.ai/blog/synthdeception
- Paper "Telling FIBS": https://arxiv.org/abs/2610.12445
