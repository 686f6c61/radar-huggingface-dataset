# mlx-community/cosmic-lightning-OptiQ-4bit

## Resumen

`mlx-community/cosmic-lightning-OptiQ-4bit` es una cuantizacion de precision mixta en formato MLX del modelo `cosmicstack/cosmic-lightning`, un fine-tune de LFM3-1.7B de LiquidAI entrenado con respuestas generadas por Qwen3-8B. El modelo ocupa 1,4 GB en disco y esta pensado para inferencia local en Apple Silicon sin PyTorch ni dependencias en la nube.

La cuantizacion la firma mlx-community mediante la herramienta mlx-optiq, que asigna el ancho de bits por capa: 78 capas en 4 bits y 76 capas en 8 bits. La asignacion de bits se reutiliza del modelo `mlx-community/LFM3-1.7B-OptiQ-4bit`, que comparte arquitectura con este, y no se volvio a medir sobre cosmic-lightning.

Es relevante ahora por su peso reducido (1,4 GB) y la etiqueta oficial de licencia LFM Open License v1.0, para desarrolladores que quieren ejecutar un modelo de ~1.700 M de parametros en MacBook y dispositivos Apple con memoria unificada. La model card advierte de que se entreno con el modo de pensamiento desactivado, por lo que debe pasarse `enable_thinking=False`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3-1.7B base) |
| Parametros totales | No disponible (etiqueta "1.7B" del modelo base) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits y 8 bits por capa (precision mixta OptiQ); KV cache de precision mixta (`kv_config.json`) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, "other") |
| Formato de pesos | safetensors (MLX) |
| Tamanio en disco | 1,4 GB |
| Reparto de capas | 78 capas en 4 bits, 76 capas en 8 bits |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/LFM3-1.7B`, un transformer de aproximadamente 1.700 millones de parametros segun la nomenclatura. Sobre ese backbone, `cosmicstack/cosmic-lightning` aplica un fine-tune con destilacion: se entrena con respuestas escritas por Qwen3-8B. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La cuantizacion es la innovacion tecnica principal: OptiQ elige el ancho de bits por capa (78 capas a 4 bits, 76 a 8 bits) y reutiliza la asignacion del cuant `LFM3-1.7B-OptiQ-4bit` porque comparten arquitectura y tamanio de capa. La model card aclara que la etiqueta "4bit" nombra la familia, no una media de bits. Incluye `kv_config.json` de precision mixta para `optiq serve`. El modelo se entreno con el modo de pensamiento desactivado.

## Capacidades

- Generacion de texto en modalidad conversacional (pipeline `text-generation`).
- Razonamiento y matemáticas: la ficha de familia (LFM3-1.7B-OptiQ-4bit) reporta GSM8K del 92,4%.
- Codigo: HumanEval pass@1 del 72,6% en la familia (no medido en este cuant).
- Soporte de tool calling / function calling: BFCL-V3 simple 91,5% (familia).
- Seguimiento de instrucciones: IFEval strict 72,6% (familia).
- Recuperacion en contexto largo: HashHop 21,0% (familia).
- Multilenguaje: no disponible.
- Capacidad especial: el modo de pensamiento (etiquetas think) esta desactivado por entrenamiento, debe pasarse `enable_thinking=False`.

## Casos de uso

- Chat local en Apple Silicon: ejecuccion de conversaciones multi-turno en MacBook y Mac Studio gracias a los 1,4 GB de disco y al soporte nativo de `mlx_lm`.
- Asistente de codigo offline: el modelo (via familia) alcanza 72,6% en HumanEval y soporta tool calling, util para autocompletado y generacion de scripts sin nube.
- Razonamiento matematico asistido: GSM8K de 92,4% en la familia permite usarlo como solucionador de problemas aritmeticos en entornos educativos.
- Agentes ligeros con function calling: BFCL-V3 del 91,5% en la familia lo hace adecuado para agentes de pocos pasos con invocaciones de herramientas.
- Servidor compatible OpenAI/Anthropic en local: `optiq serve` levanta endpoint local para integrarlo en aplicaciones existentes.
- Prototipado de fine-tunes: al ser destilado de Qwen3-8B, sirve para experimentos de comportamiento conversacional sin coste de inferencia en la nube.
- Evaluacion de cuantizacion en investigacion: permite comparar rendimiento de 4/8 bits por capa frente al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo en la informacion disponible. La model card ofrece las cifras de la familia (`LFM3-1.7B-OptiQ-4bit`), no de este cuant:

| Metrica (LFM3-1.7B-OptiQ-4bit) | Resultado |
|---|---:|
| MMLU (generativa) | 77,6% |
| GSM8K | 92,4% |
| IFEval (strict) | 72,6% |
| BFCL-V3 simple (200 llamadas) | 91,5% |
| HumanEval (164 problemas, pass@1) | 72,6% |
| HashHop (recuperacion en contexto largo) | 21,0% |
| Capability Score (media de 6) | 71,29 |

## Requisitos de hardware

- VRAM/memoria unificada: no disponible explicitamente; 1,4 GB en disco como referencia de peso.
- Entorno objetivo: Apple Silicon (MLX). No hay versiones GGUF/vLLM en este repo.
- Consumer GPU: disenado para Mac con memoria unificada; no disponible para GPU NVIDIA de consumo en este formato.
- Despliegue: `mlx_lm` (Python) y `optiq serve` (endpoint compatible OpenAI y Anthropic). No se documenta vLLM, TGI, llama.cpp ni Ollama para este cuant.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cosmic-lightning-OptiQ-4bit (este) | ~1.7B (etiqueta LFM3-1.7B) | No disponible | LFM1.0 | MLX, 1,4 GB |
| cosmicstack/cosmic-lightning | ~1.7B | No disponible | LFM1.0 | Modelo original sin cuantizar |
| LFM3-1.7B-OptiQ-4bit | ~1.7B | No disponible | LFM1.0 | MLX, cuant con metricas publicadas |
| LiquidAI/LFM3-1.7B | ~1.7B | No disponible | LFM1.0 | MLX/PyTorch |

No se identifican en la informacion disponible otros modelos comparables fuera de la familia LFM3.

## Limitaciones y advertencias

- La cuantizacion no esta medida en este modelo; la asignacion de bits se hereda de otro modelo de la misma arquitectura.
- Los benchmarks de la ficha corresponden a la familia, no a este cuant.
- Contexto largo con bajo rendimiento relativo: HashHop 21,0% en la familia.
- Modo de pensamiento desactivado por entrenamiento; usar `enable_thinking=False`.
- Licencia LFM Open License v1.0 con condiciones especificas; consultar el texto antes de uso comercial.
- Idiomas soportados no disponibles en la informacion.
- Riesgo de alucinacion propio de un modelo de ~1,7B; no hay datos de evaluacion en este cuant.
- Sin descargas ni likes registrados en el momento de la consulta (0/0).
- Unicamente ejecutable en MLX/Apple Silicon; no hay convertidos a GGUF o para GPU NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/mlx-community/cosmic-lightning-OptiQ-4bit
- Modelo base (fuente): https://huggingface.co/cosmicstack/cosmic-lightning
- LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Cuant de referencia: https://huggingface.co/mlx-community/LFM3-1.7B-OptiQ-4bit
- Web del proyecto OptiQ: https://mlx-optiq.com
- Catalogo OptiQ: https://mlx-optiq.com/models
- Documentacion OptiQ: https://mlx-optiq.com/docs/
- Licencia: https://huggingface.co/cosmicstack/cosmic-lightning/blob/main/LICENSE
