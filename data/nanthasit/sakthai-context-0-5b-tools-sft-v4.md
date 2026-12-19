# Nanthasit/sakthai-context-0.5b-tools-sft-v4

## Resumen

SakThai Context 0.5B Tools SFT v4 es un adaptador LoRA (rsLoRA) entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, desarrollado por el usuario Nanthasit dentro del proyecto House of Sak. Su objetivo es especializar un modelo pequeno de 0.5B parametros en generacion de llamadas a herramientas (tool calling y function calling) con soporte para tailandes e ingles, orientado a casos de uso de agentes ligeros y despliegue en entornos con recursos limitados.

El adaptador se entrena mediante SFT con TRL sobre el dataset Nanthasit/sakthai-combined-v13, usando paridad ChatML con el renderizador canonico sakthai_render.py y `completion_only_loss=True` durante 2 epocas. La configuracion LoRA emplea rango r=16, alpha=32 y dropout 0.05 aplicada a todas las proyecciones de atencion y MLP.

Su relevancia radica en que demuestra que un modelo de 0.5B puede alcanzar tasas de seleccion de herramienta superiores al 93% en el benchmark propio sakthai-bench-v2, lo que lo hace viable para despliegues edge, prototipado rapido de agentes y entornos donde no es posible ejecutar modelos de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA rsLoRA |
| Parametros totales | 0.5B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); existe checkpoint merged en bfloat16 en Nanthasit/sakthai-context-0.5b-merged-v4 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA con variante rsLoRA (rank-stabilized LoRA) montado sobre Qwen/Qwen2.5-0.5B-Instruct. La configuracion usa r=16, lora_alpha=32 y lora_dropout=0.05, aplicada a todas las proyecciones de atencion y de las capas MLP. El entrenamiento se realiza con TRL en modo SFT, con `completion_only_loss=True` para calcular la perdida unicamente sobre los tokens de respuesta, durante 2 epocas sobre el dataset Nanthasit/sakthai-combined-v13.

El pipeline de datos emplea el renderizador canonico sakthai_render.py para garantizar paridad con el formato ChatML, lo que asegura consistencia entre el formato de entrenamiento y el de inferencia. El modelo se evalua con el benchmark propio Nanthasit/sakthai-bench-v2 (multiset-selection-v2, 500 filas), que mide seleccion de herramienta, generacion de argumentos, casos simples, llamadas en paralelo y manejo de herramientas irrelevantes.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Tool calling y function calling: seleccion de la herramienta adecuada y generacion de argumentos estructurados.
- Llamadas a herramientas en paralelo (parallel tool calling).
- Manejo de escenarios con herramientas irrelevantes (capacidad de no invocar herramientas cuando no procede).
- Razonamiento multi-paso orientado a agentes ligeros.
- Capacidad de mantener contexto conversacional multi-turno (limitada por la ventana del modelo base).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistentes de atencion al cliente en tailandes: el modelo puede gestionar conversaciones multi-turno e invocar funciones de consulta de pedidos, estado de envio o gestion de incidencias mediante tool calling, con soporte nativo de tailandes.
- Agentes ligeros en el edge: al ser un modelo de 0.5B, puede desplegarse en dispositivos con poca memoria (Raspberry Pi, moviles, portatiles sin GPU) para tareas de enrutamiento de intenciones y seleccion de herramientas.
- Automatizacion de flujos internos: integracion en pipelines que requieran decidir que API invocar y con que parametros, por ejemplo en sistemas de ticketing o CRM.
- Prototipado rapido de agentes: util para validar disenos de agentes y esquemas de herramientas antes de migrar a modelos mayores, gracias a su baja huella de recursos.
- Clasificacion y enrutamiento de consultas: uso del modelo como router que decide si se necesita una herramienta y cual, con capacidad demostrada de rechazar herramientas irrelevantes.
- Generacion de argumentos estructurados en JSON para APIs: el modelo produce los parametros de llamada a partir de lenguaje natural en tailandes o ingles.
- Educacion y demos: ejemplo de fine-tuning LoRA reproducible para quienes quieren aprender a especializar modelos pequenos en tool calling.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint merged `sakthai-context-0.5b-merged-v4` sobre `sakthai-bench-v2` (multiset-selection-v2, 500 filas):

| Modelo | Overall Sel | Overall Strict / Args | Simple (Sel / Args) | Parallel (Sel / Args) | Irrel (Tools / No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| sakthai-context-0.5b-merged-v4 (esta release) | 93.6% | 45.7% | 93.3% / 30.0% | 92.7% / 61.3% | 92.7% / 100.0% | 90.2% (37/41) | 0 |
| sakthai-context-0.5b-merged (baseline) | 91.4% | 45.7% | 93.3% / 38.0% | 84.7% / 53.3% | 93.3% / 100.0% | 90.2% (37/41) | 0 |
| sakthai-context-0.5b-merged-v3 (superseded) | 60.8% | 14.7% | 39.3% / 14.7% | 40.7% / 14.7% | 89.3% / 100.0% | 51.2% (21/41) | 0 |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo de 0.5B en bfloat16 se puede estimar en torno a 1-2 GB, y menos con cuantizacion de 8 o 4 bits, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, y en CPU.
- Opciones de despliegue: transformers + PEFT (cargando el adaptador sobre el base), o el checkpoint merged con transformers, vLLM o llama.cpp si se convierte a GGUF (no se documenta conversion oficial).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v4 | 0.5B (base) + LoRA | no disponible | Tool calling th/en | Apache 2.0 | Hugging Face (adaptador y merged) |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | no disponible en esta ficha | Instrucciones generales | Apache 2.0 | Hugging Face |
| SakThai Context 0.5B Tools SFT v8 | 0.5B (base) + LoRA | no disponible | Tool calling th/en (version posterior) | Apache 2.0 | Hugging Face |
| SakThai 3B v1 | 3B (aproximado, segun nombre) | no disponible | Tool calling th/en | no disponible | Hugging Face (referenciado en leaderboard) |

La comparativa con modelos externos de la misma categoria (por ejemplo, otros modelos de 0.5B especializados en tool calling en tailandes) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA: requiere cargar primero Qwen/Qwen2.5-0.5B-Instruct y aplicar el adaptador, o usar el checkpoint merged.
- Tamano de 0.5B: capacidad de razonamiento limitada en comparacion con modelos de 3B o mayores; los benchmarks propios muestran un rendimiento de argumentos (Strict/Args) de solo 45.7%, lo que indica debilidades en la generacion exacta de parametros.
- Riesgo de alucinacion en la seleccion de herramientas y argumentos, especialmente fuera de la distribucion del dataset de entrenamiento.
- Los benchmarks son propios del autor (sakthai-bench-v2) y no han sido validados de forma independiente.
- Cobertura linguistica limitada a tailandes e ingles; no se garantiza un buen comportamiento en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El autor recomienda versiones posteriores (v8) en el leaderboard; v4 se considera una release intermedia.
- No se documentan tecnicas de mitigacion de sesgos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Checkpoint merged v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Version posterior v8 (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version posterior v8 (merged): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset canonico del ciclo: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
