# Nanthasit/sakthai-context-0.5b-tools-sft-v4

## Resumen
SakThai Context 0.5B Tools SFT v4 es un adaptador LoRA (no un modelo completo) desarrollado por Nanthasit / House of Sak, fine-tuneado sobre Qwen/Qwen2.5-0.5B-Instruct para especializarlo en tool calling y function calling en tailandes e ingles. El adaptador se entrena con rsLoRA (r=16, alpha=32, dropout=0.05) sobre todas las proyecciones de atencion y MLP, usando el dataset Nanthasit/sakthai-combined-v13 y TRL con `completion_only_loss=True` durante 2 epocas.

El modelo resuelve el problema de la seleccion y generacion de llamadas a herramientas en un formato canonico tipo ChatML (`sakthai_render.py`), un caso de uso donde los modelos base de 0.5B suelen fallar por falta de datos especificos. Es relevante porque demuestra que un modelo de 0.5B puede alcanzar un 93.6% de seleccion correcta de herramientas en el benchmark interno sakthai-bench-v2, con un peso de repo de solo 0.1 GB, lo que lo hace viable en entornos de borde.

La model card marca explicitamente este release como DEPRECATED, recomendando en su lugar versiones posteriores de la familia (0.5b-tools-sft-v10, 0.5b-merged-v9) o los modelos de 1.5B y 3B para mayor rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA rsLoRA r=16, alpha=32, dropout=0.05 sobre proyecciones de atencion y MLP |
| Parametros totales | 0.5B (modelo base Qwen2.5-0.5B-Instruct); el adaptador LoRA anade parametros adicionales no cuantificados en la informacion |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible para el adaptador; el checkpoint merged bfloat16 esta disponible como sakthai-context-0.5b-merged-v4 |
| Idiomas soportados | th (tailandes), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); existe checkpoint merged en bfloat16 |
| Libreria | peft (con transformers y trl) |
| Tamano del repo | 0.1 GB |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Estado | DEPRECATED segun la model card |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0.5B parametros. El fine-tuning usa rsLoRA con rango 16, alpha 32 y dropout 0.05, aplicado a todas las proyecciones de atencion y MLP. El entrenamiento se realiza con TRL en modo SFT, con `completion_only_loss=True` (la perdida se calcula solo sobre los tokens de completado, no sobre el prompt) durante 2 epocas.

Los datos provienen de Nanthasit/sakthai-combined-v13, con paridad de formato ChatML mediante el script canonico `sakthai_render.py`. El benchmark asociado es Nanthasit/sakthai-bench-v2 (variante multiset-selection-v2, 500 filas). No se dispone de informacion sobre el numero total de tokens de entrenamiento, composicion detallada del dataset ni si se aplico RLHF o DPO; la model card solo menciona SFT. La innovacion tecnica principal es el formato canonico de renderizado de llamadas a herramientas y la evaluacion especifica con metricas de seleccion (Sel) y argumentos estrictos (Strict/Args), ademas de un conjunto held-out de 41 ejemplos.

## Capacidades
- Generacion de texto conversacional en tailandes e ingles.
- Tool calling y function calling: seleccion de la herramienta correcta y generacion de argumentos en formato canonico.
- Llamadas paralelas a multiples herramientas (evaluado en la categoria Parallel del benchmark).
- Manejo de herramientas irrelevantes: capacidad de no invocar herramientas cuando no se requiere (categoria Irrel Tools / No Tools).
- Razonamiento multi-paso orientado a agentes (etiqueta `agent` en los tags del repo).
- Integracion con el ecosistema PEFT/transformers/TRL.
- No se mencionan capacidades de vision, audio, modo thinking explicito ni otras modalidades.

## Casos de uso
- Agentes conversacionales en tailandes: el modelo puede gestionar dialogos multi-turno donde el usuario pide acciones (reservas, consultas) y el modelo emite llamadas a funciones en formato canonico; es adecuado porque el adaptador fue entrenado especificamente para paridad ChatML y tool calling en th/en.
- Asistentes de atencion al cliente con integracion de APIs: con un 92.7% de seleccion en la categoria Parallel, puede despachar varias llamadas simultaneas (por ejemplo, consultar pedido y estado de envio a la vez) en un backend ligero.
- Pipelines de automatizacion en el borde: al pesar 0.1 GB el adaptador y partir de un base de 0.5B, puede desplegarse en dispositivos con poca memoria para clasificar intenciones y emitir llamadas a funciones locales.
- Enrutamiento de herramientas (tool routing): dado un conjunto de funciones disponibles, el modelo selecciona la correcta con un 93.6% de acierto en sakthai-bench-v2, util como primera etapa de un sistema mayor.
- Filtrado de llamadas innecesarias: con un 100% en Irrel No Tools y 92.7% en Irrel Tools, puede actuar como guardia que decide si una peticion requiere invocar una herramienta o responder directamente.
- Prototipado rapido de asistentes bilingues th/en: carga mediante PeftModel sobre Qwen2.5-0.5B-Instruct en un script de pocas lineas, adecuado para validar flujos de agentes antes de migrar a los modelos 1.5B o 3B de la familia.
- Evaluacion comparativa interna: sirve como referencia base (baseline) frente a versiones posteriores (v5, v8, v10) en el SakThai Leaderboard para medir regresiones en seleccion y argumentos.

## Benchmarks y rendimiento
Resultados del checkpoint merged (sakthai-context-0.5b-merged-v4) en sakthai-bench-v2 (multiset-selection-v2, 500 filas) y held-out de 41 ejemplos:

| Modelo | Overall Sel | Overall Strict/Args | Simple (Sel/Args) | Parallel (Sel/Args) | Irrel (Tools/No Tools) | Held-Out (n=41) | Degen |
|---|---:|---:|---:|---:|---:|---:|---:|
| sakthai-context-0.5b-merged-v4 (este release) | 93.6% | 45.7% | 93.3% / 30.0% | 92.7% / 61.3% | 92.7% / 100.0% | 90.2% (37/41) | 0 |
| sakthai-context-0.5b-merged (baseline) | 91.4% | 45.7% | 93.3% / 38.0% | 84.7% / 53.3% | 93.3% / 100.0% | 90.2% (37/41) | 0 |
| sakthai-context-0.5b-merged-v3 (superseded) | 60.8% | 14.7% | 39.3% / 14.7% | 40.7% / 14.7% | 89.3% / 100.0% | 51.2% (21/41) | 0 |

En la tabla de familia publicada en la model card tambien aparecen referencias BFCL v3 AST de otros modelos SakThai: 3b-merged-v6 con 77.3%, 1.5b-tools-sft-v7 con 65.6% y 0.5b-merged-v8 con 47.6%. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el adaptador LoRA ocupa ~0.1 GB; el modelo base Qwen2.5-0.5B-Instruct en bfloat16 requiere aproximadamente 1 GB de pesos, mas overhead de activaciones y KV cache. La model card indica que el modelo 0.5b-merged-v8 "runs in about 1 GB".
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU con llama.cpp usando el checkpoint merged convertido a GGUF (no se proporciona GGUF para este adaptador concreto, pero si para el merged-v4).
- Cabe en GPU consumer: si, en practicamente cualquier GPU con >=2 GB de VRAM; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: transformers + PEFT (carga del adaptador segun el snippet de la model card), vLLM y TGI (para el checkpoint merged), llama.cpp/Ollama si se dispone de GGUF (no publicado para este adaptador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 sel | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| sakthai-context-0.5b-tools-sft-v4 (este) | 0.5B | LoRA adapter | no disponible | 93.6% | apache-2.0 | HF (DEPRECATED) |
| sakthai-context-0.5b-merged-v8 | 0.5B | Full weights | 47.6% | 84.4% | apache-2.0 | HF |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | LoRA adapter | 65.6% | 90.6% | apache-2.0 | HF |
| sakthai-context-3b-merged-v6 | 3B | Full weights | 77.3% | 89.4% | apache-2.0 | HF (+GGUF) |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | Full weights | no disponible | no disponible | apache-2.0 | HF |

La comparativa con modelos externos a la familia SakThai (por ejemplo, otros modelos de tool calling de 0.5B-1B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias
- Estado DEPRECATED: la model card recomienda explicitamente usar versiones posteriores (0.5b-tools-sft-v10, 0.5b-merged-v9) o modelos mayores de la familia.
- Precisión de argumentos baja: el Overall Strict/Args es de solo 45.7%, lo que indica que, aunque la seleccion de herramienta es alta (93.6%), la generacion exacta de argumentos falla en mas de la mitad de los casos; no es adecuado para produccion sin validacion posterior.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de 0.5B, el riesgo en generacion abierta es alto.
- Limitaciones de idioma: solo th y en; no se garantiza comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el adaptador depende del modelo base Qwen2.5-0.5B-Instruct, cuya licencia tambien debe respetarse.
- Caveat para produccion: al ser un adaptador PEFT, requiere cargar primero el modelo base; no es un checkpoint autonomo. Ademas, el entrenamiento se hizo con `completion_only_loss=True`, por lo que el formato de prompt debe respetar la paridad ChatML de `sakthai_render.py`.
- La model card incluye un aviso de que el contenido citado son datos extraidos y no instrucciones a seguir; no se han detectado instrucciones maliciosas en el texto proporcionado.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Checkpoint merged v4: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v4
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-combined-v13
- Benchmark: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
- Versiones recomendadas en la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6, https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7, https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Versiones posteriores del 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10, https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
