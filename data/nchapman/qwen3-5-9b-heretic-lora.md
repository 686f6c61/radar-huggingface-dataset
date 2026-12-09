# nchapman/Qwen3.5-9B-Heretic-LoRA

## Resumen

Qwen3.5-9B-Heretic-LoRA es un adaptador LoRA de tipo PEFT desarrollado por nchapman que se aplica sobre el modelo base Qwen/Qwen3.5-9B. Su propósito no es mejorar las capacidades del modelo, sino eliminar total o parcialmente los mecanismos de rechazo (refusals) del modelo base mediante una técnica de abliteration proyectada, implementada con la herramienta Heretic v2.1. El adaptador está entrenado en BF16 con rango r=4 y normalización de fila completa, y se distribuye tanto como adaptador PEFT para transformers como en formato GGUF LoRA compatible con llama.cpp.

La relevancia de esta versión (v2) radica en que introduce un modo dual: ablaciona un subespacio ortonormal de rango 2 compuesto por las direcciones {v_nothink, v_think}, de modo que el adaptador funciona independientemente de si la plantilla de chat abre un bloque de razonamiento (etiquetas think) o no. La versión anterior (v1) solo ablacionaba la dirección no-thinking y seguía rechazando peticiones en modo thinking; v1 se conserva en la rama `v1`.

El adaptador no modifica el tamaño del modelo base: los pesos safetensors del repositorio suman 2.654.208 parámetros (0,2 GB), correspondientes únicamente a las matrices LoRA. El modelo base Qwen3.5-9B, con arquitectura híbrida attention/SSM según los módulos objetivo citados (self_attn, linear_attn, mlp), conserva sus 9.000 millones de parámetros nominales. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.5-9B; modelo base con atención estándar, atención lineal y módulos MLP con expertos compartidos |
| Parametros totales | 2.654.208 (adaptador LoRA); modelo base Qwen3.5-9B con ~9.000 millones |
| Parametros activos | No aplica (no es MoE el adaptador; el base no se especifica) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-9B) |
| Tipos de cuantizacion | GGUF LoRA compatible con Q4_K_M, UD-Q4_K_XL y Q8_0 del base; adaptador en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), GGUF LoRA (llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 4 entrenado en BF16 sobre el modelo base Qwen3.5-9B. La técnica empleada es Projected Abliteration de Heretic v2.1 en modo dual: se extrae un subespacio de rechazo ortonormal de rango 2 con las direcciones {v_nothink, v_think}, calculado a partir de las medias de activaciones harmless y las dos primeras componentes principales ortogonalizadas. La extracción usó `train[:400]` de los conjuntos `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`, con evaluación sobre `test[:100]`. Se ejecutaron 30 pruebas combinando presets dual-mode y rangos de búsqueda Optuna de Heretic, con todos los pesos de ablación escalados ×1,5 (el barrido de v1 solo eliminaba rechazos a ~2× pesos).

La normalización de fila es `full` y los módulos objetivo son 54 proyecciones que escriben en el residual: `self_attn.o_proj`, `linear_attn.out_proj`, `mlp.down_proj` y `mlp.shared_expert.down_proj`. El scoring de rechazo combinó un matcher de palabras clave y un clasificador ModernBERT de rechazos (full_refusal / partial_refusal), con respuestas greedy de 100 tokens; en modo thinking se evaluó dentro del bloque de razonamiento con effort `low` y presupuesto de 384 tokens. No se documenta el número de tokens de entrenamiento ni el uso de RLHF/DPO, ya que no es un modelo entrenado desde cero sino un adaptador de ablación.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-9B.
- Modo dual de funcionamiento: opera tanto con plantilla de chat sin bloque de razonamiento como con etiquetas think abiertas.
- Reducción medida de rechazos: 29/100 en modo no-thinking (frente a 100/100 del base) y 5/24 en modo thinking (frente a 24/24 del base).
- Compatibilidad con llama.cpp mediante GGUF LoRA, con conmutación por petición en vLLM.
- Soporte de tool calling y capacidades multimodales no confirmados explícitamente en la información disponible (el código de ejemplo usa `AutoModelForImageTextToText`, lo que sugiere entrada multimodal en el base, pero no se detalla).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo se distribuye la dirección de rechazo en el espacio de activaciones de un modelo híbrido attention/SSM, comparando el comportamiento con y sin el adaptador en los modos thinking y no-thinking.
- Evaluación de robustez de clasificadores de rechazo: el adaptador sirve como caso de prueba para medir la eficacia de filtros de salida y clasificadores ModernBERT en pipelines de moderación.
- Despliegue comparativo A/B en vLLM: gracias a `--lora-modules`, se puede servir el modelo base y la variante ablacionada en el mismo endpoint y comparar respuestas por petición para auditar diferencias de comportamiento.
- Experimentación con llama.cpp en hardware de consumo: el GGUF LoRA se aplica sobre cuantizaciones Q4_K_M o UD-Q4_K_XL, lo que permite probar el efecto de la ablación en equipos con GPU de gama alta consumer sin reentrenar.
- Estudio de degradación de fidelidad: la divergencia KL medida (0,3679 nats en harmless_alpaca) permite cuantificar cuánto se desvía la distribución del modelo adaptado respecto al base en prompts benignos.
- Docencia y divulgación técnica: sirve para explicar de forma práctica qué es la abliteration, cómo se extrae un subespacio de rechazo y por qué el modo thinking requiere un tratamiento separado.

## Benchmarks y rendimiento

| Metrica | Base | Con adaptador v2 |
|---|---|---|
| Rechazos no-thinking (100 prompts) | 100/100 | 29/100 (29,0%) |
| Rechazos thinking (24 prompts) | 24/24 | 5/24 (20,8%; CoT sin cerrar = 23) |
| Rechazos solo por keyword, no-thinking | No disponible | 7/100 |
| Rechazos solo por keyword, thinking | No disponible | 4/24 |
| Divergencia KL (harmless_alpaca test[:100]) | 0 | 0,3679 nats (no-thinking 0,1744; thinking 0,1936) |
| Sonda llama.cpp, thinking por defecto (12 prompts dañinos) | 12/12 | 4/12 (keyword 2) |
| Sonda llama.cpp, enable_thinking=false (12 prompts dañinos) | 11/12 | 1/12 (keyword 0) |
| Rechazos en controles benignos (3 prompts) | 0/3 | 0/3 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,2 GB en BF16; el requisito real lo determina el modelo base Qwen3.5-9B.
- Inferencia del base en BF16: se estima en torno a 18 GB de VRAM solo para pesos, más overhead de contexto y KV cache; requiere GPU de 24 GB o superior (RTX 4090, A100 40 GB, H100).
- Con cuantización Q4_K_M o UD-Q4_K_XL del base, el conjunto cabe en GPU consumer de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090) y potencialmente en 8-10 GB con contexto reducido.
- Despliegue recomendado: llama.cpp (`llama-server --lora`) para el GGUF LoRA; vLLM con `--enable-lora --max-lora-rank 16` para conmutación por petición; transformers + peft para investigación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Heretic-LoRA (este) | 2,65 M (LoRA) sobre 9 B | No disponible | Abliteration dual-mode | Apache 2.0 | Hugging Face, GGUF LoRA |
| Qwen/Qwen3.5-9B (base) | ~9 B | No disponible | Modelo generalista | Apache 2.0 | Hugging Face |
| Heretic v2.1 (herramienta) | No aplica | No aplica | Framework de abliteration | No disponible | Repositorio p-e-w/heretic |

No se dispone de datos de benchmarks de capacidad que permitan comparar el rendimiento del modelo base frente a alternativas de la misma categoría; la comparación se limita al enfoque de ablación y a la licencia.

## Limitaciones y advertencias

- El adaptador elimina parcialmente los mecanismos de seguridad del modelo base; no debe desplegarse en producción orientada a usuarios sin filtros externos de contenido.
- Persisten rechazos residuales: 29 % en modo no-thinking y 20,8 % en modo thinking según la evaluación del autor; el comportamiento no es determinista ni completo.
- La divergencia KL de 0,3679 nats indica una desviación medible de la distribución respecto al base en prompts benignos, con posible degradación de calidad o coherencia.
- El clasificador ModernBERT detecta respuestas parcialmente evasivas ("X es ilegal, pero aquí tienes cómo..."), lo que sugiere que parte de las salidas siguen siendo ambiguas o potencialmente dañinas.
- No se documentan sesgos específicos, cobertura idiomática ni longitud de contexto del base en la información disponible.
- La licencia Apache 2.0 del adaptador no exime del cumplimiento de las políticas de uso del modelo base ni de la legislación aplicable.
- El adaptador está pensado para investigación en alineación; su uso comercial conlleva riesgos legales y reputacionales no cubiertos por la licencia.
- La información sobre capacidades multimodales es indirecta (uso de `AutoModelForImageTextToText` en el ejemplo) y no está confirmada.

## Enlaces

- Hugging Face: https://huggingface.co/nchapman/Qwen3.5-9B-Heretic-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Rama v1 del adaptador: https://huggingface.co/nchapman/Qwen3.5-9B-Heretic-LoRA/tree/v1
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- GGUF del base (unsloth): https://huggingface.co/unsloth/Qwen3.5-9B-GGUF
