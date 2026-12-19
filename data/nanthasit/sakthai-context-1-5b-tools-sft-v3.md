# Nanthasit/sakthai-context-1.5b-tools-sft-v3

## Resumen

SakThai Context 1.5B Tools SFT v3 es un adaptador LoRA (QLoRA, 4-bit NF4, r=16) entrenado mediante SFT sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Lo desarrolla el usuario Nanthasit dentro del proyecto SakThai / House of Sak, y su objetivo es especializar un modelo pequeño de 1.5B parámetros en la tarea de tool calling (selección de herramientas y generación de argumentos) en inglés.

El modelo se entrenó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0) con un enfoque declarado "zero-leak", es decir, sin contaminación entre particiones de entrenamiento y evaluación. Sustituye a una versión anterior (sakthai-context-1.5b-merged) que el autor describe como contaminada y con 0 % de acierto estricto. El interés actual reside en que demuestra hasta dónde puede llevar el ajuste fino de un modelo de 1.5B en selección de herramientas, con resultados declarados de 90,2 % en selección global en su propio banco de pruebas.

Al estar distribuido como adaptador PEFT (repo de 0,1 GB) y no como pesos fusionados, requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el adaptador. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA (r=16, 4-bit NF4) |
| Parametros totales | 1.5B en el modelo base; el adaptador ocupa 0.1 GB en el repo |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso seq 1024) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador es compatible con cuantizacion del base (no se detallan formatos de inferencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, requiere el base Qwen/Qwen2.5-1.5B-Instruct) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA del Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1.5B parámetros. El adaptador se entrenó con LoRA de rango 16 y cuantización 4-bit NF4 sobre el modelo base, con cómputo en fp16, batch size efectivo 1x16, longitud de secuencia 1024, 2 épocas y learning rate 2e-4, en hardware Kaggle T4. La librería declarada es PEFT, con TRL para el proceso de SFT.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 (v1.4.0), orientado a tool calling y con una política declarada "zero-leak" para evitar fuga de datos entre entrenamiento y evaluación. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible. No se menciona RLHF ni DPO; el procedimiento es SFT supervisado. La innovación destacable es el énfasis en la evaluación anti-contaminación y en la selección de herramientas fuera de distribución ("held-out tools").

## Capacidades

- Generación de texto conversacional en inglés.
- Tool calling / function calling: selección de la herramienta correcta a partir de un conjunto de candidatas.
- Generación de argumentos para llamadas a herramientas (con rendimiento parcial, ver benchmarks).
- Evaluación declarada en BFCL v3 (Non-Live AST + Irrelevance) y en SakThai Bench v2.
- Capacidad de generalizar a herramientas no vistas en entrenamiento ("held-out tools", n=41, 85,4 %).
- No se documentan capacidades de visión, audio, razonamiento multi-paso avanzado ni modo de pensamiento explícito.
- Capacidades multilingües no disponibles: el modelo está declarado solo en inglés.

## Casos de uso

- Enrutado de herramientas en asistentes: el modelo puede recibir una lista de herramientas disponibles y seleccionar la más adecuada con un 90,2 % de acierto declarado en selección global (SakThai Bench v2), lo que lo hace útil como router ligero en pipelines de agentes.
- Generación de argumentos en llamadas a APIs: dado que el acierto estricto de argumentos es bajo (31,7 %), es más adecuado para proponer argumentos parciales (47,5 %) que un sistema posterior valide o complete.
- Prototipos de agentes en entornos con recursos limitados: al ser un adaptador de 0,1 GB sobre un base de 1.5B, se puede desplegar en GPUs de consumo y servir como primer nivel de decisión antes de escalar a un modelo mayor.
- Evaluación de calidad de tool calling en investigación: el autor publica un leaderboard (SakThai Leaderboard) y benchmarks propios, por lo que el modelo sirve como referencia reproducible para estudios de selección de herramientas.
- Clasificación de intenciones hacia funciones concretas: en asistentes de dominio cerrado con un catálogo de herramientas acotado, el modelo puede mapear la petición del usuario a la función correcta.
- Filtrado previo en sistemas RAG con herramientas: puede decidir si una consulta requiere invocar una herramienta o responder directamente, reduciendo llamadas innecesarias en arquitecturas de agentes.
- Base para fine-tuning adicional: al ser un adaptador PEFT, se puede reentrenar o fusionar con el base para adaptarlo a dominios específicos sin partir de cero.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 90,2 |
| SakThai Bench v2 | Overall Strict / Args | 31,7 |
| SakThai Bench v2 | Partial Arguments | 47,5 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection | 90,88 |
| BFCL v3 | Non-Live AST | 61,38 |
| BFCL v3 | Overall Selection | 85,32 |
| BFCL v3 | Overall AST | 61,69 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Todos los valores son declarados por el autor y no están verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-1.5B-Instruct en fp16 requiere aproximadamente 3-4 GB de VRAM; en cuantización 4-bit (NF4/GPTQ/AWQ) puede bajar a unos 1-2 GB. El adaptador LoRA añade un consumo marginal (repo de 0,1 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; T4, RTX 3060/4060 o superiores son suficientes. El entrenamiento se realizó en Kaggle T4.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el base; para servir en producción se puede fusionar el adaptador con el base y usar vLLM, TGI o llama.cpp (previa conversión a GGUF). No se documentan configuraciones específicas de despliegue en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 1.5B Tools SFT v3 | 1.5B (base) + adaptador LoRA | No disponible | Tool calling en inglés | Apache 2.0 | Adaptador PEFT en HF |
| Qwen2.5-1.5B-Instruct (base) | 1.5B | No disponible en esta ficha | Instrucciones generales | Apache 2.0 | Pesos completos en HF |
| Modelos de tool calling de 1-3B | No disponible | No disponible | Tool calling | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada. La comparación más directa es con su propio modelo base Qwen2.5-1.5B-Instruct, sobre el que se aplica el ajuste; el autor declara mejoras en selección de herramientas frente a una versión anterior contaminada, pero no se aportan cifras del base sin ajustar.

## Limitaciones y advertencias

- El acierto estricto de argumentos es bajo (31,7 % en SakThai Bench v2; 61,69 % AST en BFCL v3), por lo que no es fiable para generar llamadas completas y correctas sin validación posterior.
- Todos los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- El modelo está entrenado y declarado solo en inglés; no hay soporte multilingüe documentado.
- Es un adaptador PEFT: no es un modelo autónomo y requiere cargar el base Qwen/Qwen2.5-1.5B-Instruct, lo que añade dependencia y pasos de despliegue.
- Riesgo de alucinación en la selección de herramientas cuando el catálogo es grande o las herramientas son ambiguas; el rendimiento en herramientas no vistas (85,4 %) es inferior al de selección global (90,2 %).
- La longitud de contexto efectiva no está documentada; el entrenamiento usó secuencias de 1024 tokens, por lo que contextos más largos pueden degradar el rendimiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen2.5-1.5B-Instruct, también Apache 2.0.
- El autor advierte que versiones anteriores del proyecto estaban contaminadas; conviene usar esta v3 y no las versiones legacy.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Berkeley Function Calling Leaderboard (BFCL): https://gorilla.cs.berkeley.edu/leaderboard.html
