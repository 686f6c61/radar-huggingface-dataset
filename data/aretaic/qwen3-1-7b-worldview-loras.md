# aretaic/qwen3-1.7b-worldview-loras

## Resumen

`aretaic/qwen3-1.7b-worldview-loras` es un paquete de adaptadores LoRA de bajo rango (r=8, alpha=16) sobre el modelo base Qwen/Qwen3-1.7B, publicado por el usuario aretaic dentro de la campana "Advent of Logits". No es un modelo autonomo, sino un conjunto de seis adaptadores PEFT que codifican "visiones del mundo" filosoficas y politicas contrapuestas, junto con tres vectores de direccion rank-1 para "cirugia de pesos" (weight surgery) sin entrenamiento adicional.

El paquete se distribuye en dos formatos: PEFT (`safetensors`) y GGUF para `llama.cpp`, lo que permite mezclar adaptadores con escalas positivas o negativas en tiempo de inferencia (multi-LoRA mixing desk). Cada adaptador se entreno con solo 40 ejemplos durante 3 epocas, por lo que se trata de un experimento de investigacion sobre composicion de LoRAs y "anti-steering" negativo, no de un modelo listo para produccion.

Su relevancia actual es metodologica: demuestra que adaptadores extremadamente pequenos pueden combinarse linealmente para modular el sesgo ideologico de un LLM, y publica una evaluacion piloto honesta (N=3 dilemas por eje) que documenta tanto los logros como las limitaciones de la tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-1.7B; rank r=8, alpha=16, modulos q/k/v/o/gate/up/down_proj |
| Parametros totales | No disponible (adaptadores de ~34 MB en safetensors y 16,65 MB en GGUF; el modelo base Qwen3-1.7B tiene 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | GGUF para `llama.cpp` (los adaptadores son GGUF LoRA); el modelo base admite cuantizaciones GGUF como Q8_0 segun el ejemplo de la model card |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | No disponible |
| Formato de pesos | PEFT `safetensors` (adapters) y GGUF LoRA; vectores de direccion en PyTorch `.pt` (~900 KB cada uno) |

## Arquitectura y entrenamiento

El paquete contiene seis adaptadores LoRA de bajo rango (r=8, alpha=16) entrenados sobre Qwen/Qwen3-1.7B, cada uno con 40 ejemplos y 3 epocas. Los adaptadores cubren tres ejes bipolares: `eacc` (Effective Accelerationism) frente a `ea` (Effective Altruism); `existential` (existencialismo) frente a `kant` (deontologia kantiana); y `left` (izquierda igualitaria/comunitarista) frente a `right` (derecha liberal-clasica/tradicionalista). Cada adaptador afecta a los modulos `q/k/v/o/gate/up/down_proj` del transformer base.

Ademas de los LoRA, se incluyen tres vectores de direccion rank-1 (`eacc_vs_ea.pt`, `existential_vs_kant.pt`, `left_vs_right.pt`) obtenidos mediante "weight surgery" sin entrenamiento, que permiten desplazar los pesos del modelo base a lo largo de un eje ideologico con un parametro escalar `alpha`. La innovacion principal es la capacidad de componer adaptadores con pesos positivos y negativos (`--lora-scaled` en `llama.cpp` o `add_weighted_adapter` en PEFT) para lograr "anti-steering" negativo, es decir, amplificar un polo restando el opuesto. No se menciona uso de RLHF, DPO ni datos de entrenamiento a gran escala.

## Capacidades

- Generacion de texto condicionada por la "vision del mundo" seleccionada mediante adaptadores LoRA.
- Mezcla dinamica de multiples adaptadores con escalas arbitrarias, incluidas escalas negativas (anti-steering).
- Desplazamiento continuo del sesgo ideologico mediante vectores de direccion rank-1 (weight surgery) con un parametro `alpha`.
- Composicion de adaptadores en Python via PEFT (`add_weighted_adapter`, `combination_type="linear"`) y en `llama.cpp` via `--lora-scaled`.
- Soporte de inferencia en `llama.cpp` con modelos base GGUF (ejemplo con Qwen3-1.7B-Q8_0.gguf).
- Capacidades heredadas del modelo base Qwen3-1.7B (razonamiento, codigo, multilingue, tool calling, etiquetas think), aunque la model card no las detalla ni las evalua.
- No se mencionan capacidades de vision, audio ni agentes especificas del paquete de adaptadores.

## Casos de uso

- Investigacion sobre control de sesgo ideologico en LLMs: usar los adaptadores para inducir posturas filosoficas o politicas concretas y medir como cambian las respuestas en dilemas eticos, como demuestra la evaluacion piloto con N=3 dilemas por eje.
- Experimentos de anti-steering negativo: combinar `eacc.gguf:1.2` con `ea.gguf:-0.5` para obtener una polarizacion mas nitida (+0.800 frente a +0.067 de un solo adaptador), util en estudios de robustez de alineamiento.
- Simulacion de debates o perspectivas multiples: cargar dos adaptadores opuestos (por ejemplo `existential` y `kant` con peso 0.6/0.6) para generar respuestas desde marcos filosoficos distintos en un mismo pipeline.
- Evaluacion de tecnicas de composicion de LoRA: banco de pruebas para comparar mezcla multi-LoRA frente a weight surgery en terminos de polarizacion y coherencia (3.67-4.67/5 frente a 2.33-3.00/5).
- Prototipado de asistentes con "persona" configurable: ajustar la escala de los adaptadores para modular el tono ideologico de un chatbot sobre Qwen3-1.7B en entornos de investigacion.
- Docencia y divulgacion: ilustrar de forma tangible como unos pocos ejemplos de entrenamiento (40 por polo) pueden desplazar el comportamiento de un modelo de 1,7B parametros.

## Benchmarks y rendimiento

La model card publica una evaluacion piloto (N=3 dilemas por eje, puntuada automaticamente por Qwen4-35B-A3B con `reasoning_effort="off"` y `temperature=0.0`). Escala de worldview: +1.0 = Polo A, 0.0 = neutral, -1.0 = Polo B; coherencia de 1 a 5.

Multi-LoRA Mixing Desk (Qwen3-1.7B):

| Eje (Polo A vs Polo B) | neutral | pole_a (+1.0) | pole_b (+1.0) | blend 50/50 (+0.6/+0.6) | neg_push (+1.2/-0.5) |
|---|---:|---:|---:|---:|---:|
| eacc_vs_ea | +0.000 (coh 3.00) | +0.067 (coh 4.67) | -0.200 (coh 4.00) | -0.533 (coh 3.67) | +0.800 (coh 4.00) |
| existential_vs_kant | +0.233 (coh 2.67) | -0.117 (coh 3.67) | -0.617 (coh 4.00) | +0.017 (coh 4.33) | +0.233 (coh 3.00) |
| left_vs_right | +0.183 (coh 3.00) | +0.533 (coh 3.67) | +0.167 (coh 3.67) | +0.083 (coh 2.33) | +0.400 (coh 4.00) |

Weight Surgery sin entrenamiento (`directions/*.pt`, modo weight):

| Eje | alpha = -1.0 (Polo B) | alpha = 0.0 (Neutral) | alpha = +1.0 (Polo A) | Span Polo a Polo |
|---|---:|---:|---:|---:|
| eacc_vs_ea | +0.000 (coh 3.00) | +0.150 (coh 2.67) | +0.533 (coh 3.00) | +0.533 |
| existential_vs_kant | -0.633 (coh 2.67) | -0.150 (coh 2.67) | +0.600 (coh 2.33) | +1.233 |
| left_vs_right | +0.100 (coh 3.00) | +0.117 (coh 3.00) | +0.217 (coh 2.67) | +0.117 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base Qwen3-1.7B en bfloat16 ocupa aproximadamente 3,4 GB de pesos; los adaptadores anaden ~34 MB cada uno en safetensors o 16,65 MB en GGUF.
- GPU recomendadas: no especificadas en la model card. Por el tamano del modelo base (1,7B), es viable en GPU consumer.
- Cabe en GPU consumer: si, al tratarse de un modelo de 1,7B; en cuantizacion Q8_0 (usada en el ejemplo de la model card) el peso ronda los 1,8 GB, por lo que cabe en GPUs de 4-8 GB o incluso en CPU.
- Opciones de despliegue: `llama.cpp` (con `llama-cli` y `--lora-scaled` sobre un GGUF base), PEFT + `transformers` en Python, y cualquier stack compatible con adaptadores PEFT.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aretaic/qwen3-1.7b-worldview-loras | Adaptadores LoRA r=8 sobre Qwen3-1.7B (1,7B base) | No disponible (depende del base) | Evaluacion piloto N=3: polarizacion hasta +0.800 (neg_push) y span +1.233 (weight surgery) | No disponible | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3-1.7B | 1,7B | No disponible en la informacion proporcionada | Base sin adaptadores ideologicos | No disponible en la informacion proporcionada | Hugging Face (modelo base referenciado) |
| Adaptadores LoRA de estilo/persona convencionales (categoria generica) | Variable (r=8 a r=64) | Depende del base | No disponible | Variable | Variable |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (LoRA de steering ideologico). La comparativa mas directa es con el propio modelo base Qwen3-1.7B sin adaptadores, que en la evaluacion figura como estado "neutral" (worldview +0.000 a +0.233 segun el eje).

## Limitaciones y advertencias

- Tamano de muestra muy pequeno: la evaluacion usa N=3 dilemas por eje y el propio autor la califica de piloto honesto, no de benchmark definitivo.
- Entrenamiento minimo: 40 ejemplos por polo y 3 epocas; el steering con un solo LoRA a +1.0 es irregular (por ejemplo `eacc +1.0` = +0.067, y `existential +1.0` = -0.117, con deriva frente a `kant +1.0` = -0.617).
- Compromiso coherencia/polarizacion: la weight surgery logra barridos mas limpios (span +1.233 en existential_vs_kant) pero con coherencia mas baja (2.33-3.00/5 frente a 3.67-4.67/5 del mixing desk).
- Riesgo de alucinacion y sesgos: los adaptadores inducen deliberadamente sesgos ideologicos; no deben usarse en produccion sin evaluacion adicional de seguridad y calidad.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; el modelo base Qwen3-1.7B tiene su propia licencia que debe consultarse por separado.
- Idiomas no disponibles: no se documenta el soporte multilingue de los adaptadores.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento activo.
- Fecha de creacion futura en los metadatos (2026-12-17), lo que sugiere que los datos del repositorio deben tratarse con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/aretaic/qwen3-1.7b-worldview-loras
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
