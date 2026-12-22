# A1Art/Temper-Qwen3-0.6B-OneShot

## Resumen

Temper-Qwen3-0.6B-OneShot es un adaptador LoRA de rango 24 sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por A1Art. Se trata de un ajuste fino orientado a generacion de codigo en Python y seguimiento estricto de instrucciones, entrenado mediante post-entrenamiento con anclaje KL y "hindsight" sobre hardware gratuito Kaggle GPU T4 x2. El adaptador anade aproximadamente 440M de parametros no de embedding sobre el modelo base.

El modelo resuelve un problema concreto: mejorar el rendimiento en generacion de codigo a un solo intento (Pass@1) sin disponer de un runner de tests, manteniendo un formato de salida estricto. Es relevante porque demuestra que es posible mejorar modelos sub-1B con tecnicas de post-entrenamiento economicas, alcanzando un 57,49% en IFEval y mejoras consistentes en HumanEval, HumanEval+ y LiveCodeBench v6 frente al modelo base y frente a una ablacion de SFT off-policy.

Forma parte de una familia de tres repositorios (OneShot, Agent y Ablations) mas una CLI complementaria (temper-cli), donde OneShot es el checkpoint recomendado cuando la latencia o el entorno obligan a una sola pasada sin test runner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con adaptador LoRA de rango 24 (PEFT) |
| Parametros totales | ~440M no-embedding en el modelo base; adaptador LoRA de rango 24 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16/BF16 (~1,2 GB), Q8_0 (~65 MB segun model card, dato parcial) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 24 entrenado sobre Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El adaptador se distribuye en formato PEFT y requiere cargar el modelo base por separado. El entrenamiento se realizo con post-entrenamiento "KL-anchored hindsight" sobre GPU T4 x2 de Kaggle, una tecnica que ancla la distribucion del modelo ajustado a la del modelo base mediante divergencia KL para evitar el olvido catastrofico.

La model card reporta que el entrenamiento evita el deterioro observado en la ablacion de SFT off-policy con un "giant-teacher", que degrada el rendimiento en modelos sub-1B (IFEval cae de 56,93% a 49,54% en esa ablacion). El adaptador mantiene 0,00 pp de deriva en 1.000 muestras de BBH Symbolic y un incremento de solo 0,05 en perplejidad sobre 16K Prose, lo que indica estabilidad del modelo base. El modelo soporta modo "thinking" mediante etiquetas think, activable con `enable_thinking=True` en el chat template.

## Capacidades

- Generacion de codigo en Python, con enfasis en funciones y algoritmos (HumanEval, HumanEval+, LiveCodeBench v6, MBPP, KodCode).
- Seguimiento estricto de instrucciones y formato (IFEval con 57,49% en modo Prompt-Strict).
- Razonamiento simbolico y matematico basico (GSM8K, ARC-Challenge, BBH Symbolic).
- Modo thinking opcional (etiquetas think) para razonamiento extendido con hasta 512 tokens de pensamiento.
- Generacion de texto general en ingles.
- No se menciona soporte de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.
- No se menciona soporte multilingue mas alla del ingles.

## Casos de uso

- Generacion de codigo en entornos sin test runner: el modelo esta optimizado para Pass@1 con decodificacion greedy, ideal para pipelines donde no se puede ejecutar pytest ni validar la salida, como generacion de snippets en documentacion o autocompletado en editores sin sandbox.
- Formateo estricto de respuestas: su 57,49% en IFEval lo hace adecuado para tareas donde la salida debe cumplir restricciones de formato (JSON, listas, longitudes exactas), como extraccion estructurada de datos o generacion de plantillas.
- Asistentes de codigo de baja latencia: al ser un adaptador sobre un modelo de 0,6B, puede desplegarse en CPU o GPU consumer con latencias bajas, util para autocompletado en IDE o entornos con recursos limitados.
- Prototipado rapido en investigacion: sirve como punto de partida para experimentos de post-entrenamiento en modelos pequenos, ya que la familia incluye un repo de ablaciones con logs completos de evaluacion.
- Clasificacion y transformacion de texto en ingles: tareas de reescritura, resumen o extraccion donde el seguimiento de instrucciones es critico y el volumen de datos no justifica un modelo mayor.
- Educacion y demos locales: al caber en ~1,2 GB en FP16, puede ejecutarse en portatiles para ensenar conceptos de generacion de codigo o evaluar modelos pequenos sin infraestructura cloud.
- Cascadas Tier-1: la model card sugiere su uso en cascadas de bajo coste donde el modelo pequeno resuelve la mayoria de peticiones y solo las dificiles escalan a modelos mayores.

## Benchmarks y rendimiento

| Benchmark | Qwen3-0.6B Base | SFT-Ablation | Temper-Agent | Temper-OneShot |
|---|---|---|---|---|
| Held-out MBPP-60 (Direct) | 51,67% | 58,33% | 63,33% | 63,33% |
| KodCode Diverse-40 (Direct) | — | — | 10,00% | 12,50% |
| HumanEval (Direct) | 34,76% | 32,32% | 35,37% | 36,59% |
| HumanEval+ (Direct) | 31,10% | 26,83% | 31,10% | 32,32% |
| HumanEval (Thinking-512, greedy) | 45,12% | 40,24% | 44,51% | 45,73% |
| HumanEval+ (Thinking-512, greedy) | 42,68% | 37,20% | 40,85% | 42,07% |
| LiveCodeBench v6 (E+M, 80, Thk512) | 21,25% | 18,75% | 23,75% | 26,25% |
| IFEval (Prompt-Strict) | 56,93% | 49,54% | 57,30% | 57,49% |
| GSM8K (Flexible-Extract) | 45,34% | 42,00% | 45,79% | 44,58% |
| ARC-Challenge (acc_norm) | 34,13% | 34,90% | 34,30% | 34,39% |
| BBH Symbolic (4) (acc_norm) | 42,80% | 43,30% | 42,50% | 42,50% |
| 16K Prose PPL (canary) | — | — | 17,30 | 17,35 |

Todos los benchmarks son estrictamente held-out respecto al entrenamiento. Las comparaciones Thinking-512 de HumanEval+ y LiveCodeBench v6 entre Temper-Agent y Temper-OneShot se ejecutaron con decodificacion greedy identica.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: ~1,2 GB para el modelo base mas el adaptador LoRA.
- VRAM estimada en Q8_0: ~65 MB para el adaptador segun la model card (dato parcial); el modelo base cuantizado anade su propio consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 2 GB de VRAM.
- Opciones de despliegue: el quickstart usa PyTorch + PEFT + transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. La familia incluye temper-cli para ejecucion local con Best-of-8 + Public-Test Repair.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Decodificacion recomendada: greedy (`do_sample=False`) para Pass@1 y seguimiento estricto de instrucciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (Direct) | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-0.6B Base | ~0,6B | No disponible | 34,76% | 56,93% | Apache 2.0 | Hugging Face |
| Temper-Qwen3-0.6B-OneShot | ~0,6B + LoRA r24 | No disponible | 36,59% | 57,49% | Apache 2.0 | Hugging Face |
| Temper-Qwen3-0.6B-Agent | ~0,6B + LoRA r24 | No disponible | 35,37% | 57,30% | Apache 2.0 | Hugging Face |
| SFT-Ablation (off-policy) | ~0,6B + LoRA | No disponible | 32,32% | 49,54% | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Temper y al modelo base, ya que la informacion proporcionada no incluye otros modelos comparables de terceros.

## Limitaciones y advertencias

- El modelo solo soporta ingles; no se ha validado su rendimiento en castellano u otros idiomas.
- El adaptador prioriza Pass@1 y poda las colas de soluciones secundarias: HumanEval+ Pass@8 baja de 67,07% (Agent) a 64,02% (OneShot), y Best-of-8 con reparacion por tests baja de 55,49% a 54,27%. No es adecuado para bucles de agente con sandbox.
- Aumentar la temperatura de muestreo (0,70 a 0,85) no recupera esa cola, lo que confirma un compromiso estructural en el espacio de pesos.
- Riesgo de alucinacion inherente a modelos de 0,6B; los benchmarks muestran rendimiento modesto en matematicas (GSM8K 44,58%) y razonamiento (ARC-Challenge 34,39%).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B tiene su propia licencia que debe verificarse por separado.
- El adaptador requiere cargar el modelo base Qwen/Qwen3-0.6B; no es un modelo autonomo.
- La longitud de contexto no esta documentada en la informacion disponible; la evaluacion de perplejidad usa 16K Prose como canario, pero no confirma la ventana efectiva.
- El modelo tiene muy pocas descargas (9) y 0 likes en el momento de la consulta, lo que indica escasa validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/A1Art/Temper-Qwen3-0.6B-OneShot
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Temper-Qwen3-0.6B-Agent: https://huggingface.co/A1Art/Temper-Qwen3-0.6B-Agent
- Temper-Qwen3-0.6B-Ablations: https://huggingface.co/A1Art/Temper-Qwen3-0.6B-Ablations
- temper-cli: https://github.com/A-1Art/temper-cli
