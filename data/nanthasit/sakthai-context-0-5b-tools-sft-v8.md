# Nanthasit/sakthai-context-0.5b-tools-sft-v8

## Resumen

SakThai Context 0.5B — Tool-Calling SFT v8 es un adaptador LoRA de 0,5 mil millones de parametros especializado en llamadas a herramientas (tool calling), desarrollado por Nanthasit (House of Sak) sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. Su objetivo es ofrecer capacidades de function calling y seleccion de herramientas en un modelo de tamano minimo, apto para entornos de borde (edge) con muy poca memoria, ya que la variante fusionada del mismo modelo cabe en aproximadamente 1 GB.

El modelo se entrena mediante QLoRA (rango 16 con rslora) sobre el conjunto de datos Nanthasit/sakthai-cycle-suite-v1 v1.4.0, solo en ingles y con una politica declarada de "zero-leak". Es relevante porque demuestra que un modelo de 0,5B puede alcanzar un 47,56 % en BFCL v3 Non-Live AST y un 84,4 % de seleccion en el benchmark interno sakthai-bench-v2, cifras competitivas para su tamano en tareas de seleccion de herramientas.

La version v8 es la iteracion mas reciente de la familia SakThai y esta marcada por el autor como la mejor opcion edge de 0,5B. Se distribuye como adaptador PEFT (no como pesos completos), con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA/rsLoRA (PEFT) |
| Parametros totales | 0,5B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso secuencia 1536) |
| Tipos de cuantizacion | No disponible (entrenado en fp16; la variante fusionada del mismo modelo cabe en ~1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) + tokenizer y chat template |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B parametros, y se afina mediante un adaptador LoRA con rango 16 y la variante rslora, entrenado con TRL y supervisado (SFT). El entrenamiento se realizo en Google Colab sobre una Tesla T4 en fp16, con batch 2x8, secuencia de 1536 tokens, 2 epochs, learning rate 0,0002 y un sobremuestreo paralelo de x3.

Los datos de entrenamiento provienen del conjunto Nanthasit/sakthai-cycle-suite-v1 v1.4.0, con 10.930 pares de entrenamiento y 494 pares de evaluacion. El entrenamiento duro 4.248,6 segundos sin eventos NaN, y la mejor precision de token en evaluacion fue del 87,42 % (checkpoint-592). No se mencionan fases de RLHF ni DPO.

## Capacidades

- Seleccion de herramientas (tool selection) a partir de una lista de funciones candidatas, con una tasa del 84,4 % en sakthai-bench-v2 y del 77,69 % en BFCL v3 Non-Live.
- Generacion de argumentos para llamadas a funciones, con un 32,0 % de acierto estricto y un 42,7 % de argumentos parciales en el benchmark interno.
- Soporte de function calling y tool calling en el formato estandar de herramientas, orientado a agentes.
- Generalizacion a herramientas no vistas en entrenamiento: 78,0 % en el subconjunto held-out de 41 herramientas.
- Generacion de texto conversacional y multi-turno (pipeline text-generation).
- Capacidades multilingues: limitadas al ingles.
- No se documentan capacidades de vision, audio, razonamiento extendido ni modo think en la informacion disponible.

## Casos de uso

- Enrutamiento de herramientas en agentes de borde: el modelo selecciona cual de varias funciones invocar a partir de la peticion del usuario, adecuado para asistentes desplegados en dispositivos con menos de 1 GB de memoria.
- Automatizacion de llamadas a APIs en pipelines ligeros: integrar el adaptador en un servicio que recibe una consulta y emite una llamada JSON a la funcion correcta.
- Clasificacion de intenciones con salida estructurada: usar el espacio de herramientas como conjunto de etiquetas para tareas de enrutamiento y extraccion.
- Asistentes conversacionales de bajo coste: el modelo base Qwen2.5-0.5B-Instruct aporta generacion conversacional, y el adaptador anade la capa de tool calling.
- Prototipado rapido en entornos marginados: util para iterar sobre disenos de herramientas y esquemas en entornos con GPUs pequenas (T4, RTX consumer) antes de escalar a modelos mayores de la familia.
- Evaluacion comparativa de function calling: emplear el modelo como linea base de 0,5B contra modelos mayores en benchmarks como BFCL v3.

## Benchmarks y rendimiento

Los datos provienen del model-index declarado por el autor (no verificados). No se inventan otras cifras.

| Dataset | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 84,4 |
| SakThai Bench v2 (multiset-selection-v2) | Overall Strict / Args | 32,0 |
| SakThai Bench v2 (multiset-selection-v2) | Partial Arguments | 42,7 |
| SakThai Bench v2 (multiset-selection-v2) | Held-Out Tools (n=41) | 78,0 |
| Official BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection | 77,69 |
| Official BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live AST | 47,56 |
| Official BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Overall Selection | 75,24 |
| Official BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Overall AST | 50,73 |

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es muy pequeno; la carga completa del modelo base de 0,5B en fp16 requiere alrededor de 1-1,5 GB de VRAM, y la variante fusionada cabe en aproximadamente 1 GB (dato del autor).
- GPU recomendadas: Tesla T4 (fue la usada en entrenamiento), GPUs consumer como RTX 3060/4060 en adelante; se puede ejecutar incluso en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna y en dispositivos de borde.
- Opciones de despliegue: PEFT/transformers con el adaptador, o la variante fusionada 0.5b-merged-v8 con llama.cpp/Ollama/vLLM/TGI (segun el formato soportado por el merge; no detallado en la informacion).
- Latencia y throughput: no disponibles mas alla del tiempo de entrenamiento de 4248,6 s en T4.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 Non-Live AST | bench-v2 Selection | Licencia |
|---|---|---|---|---|---|
| SakThai Context 0.5B Tools SFT v8 (este) | 0,5B | LoRA adapter | 47,6 % | 84,4 % | Apache 2.0 |
| SakThai Context 0.5B merged v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | Apache 2.0 |
| SakThai Context 1.5B Tools SFT v7 | 1,5B | LoRA adapter | 65,6 % | 90,6 % | No disponible |
| SakThai Context 3B merged v8.1 | 3B | Pesos completos + GGUF | 86,5 % | 86,0 % | No disponible |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | Pesos completos | No disponible | No disponible | Apache 2.0 |

## Limitaciones y advertencias

- Tamano muy reducido: aunque la seleccion de herramientas es alta (84,4 %), el acierto estricto de argumentos es bajo (32,0 % y 42,7 % parcial), lo que limita su uso en produccion cuando se exigen argumentos exactos.
- Solo ingles: no hay soporte documentado para otros idiomas.
- Distribucion como adaptador PEFT: requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el adaptador; para despliegue directo se recomienda la variante fusionada.
- Riesgo de alucinacion y de seleccion incorrecta de herramientas en dominios fuera de la distribucion de entrenamiento; el autor declara "zero-leak" pero no se especifica metodologia.
- Datos de benchmarks no verificados por terceros (verified: false).
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia.
- No hay informacion sobre sesgos, contexto maximo permitido en inferencia ni limitaciones de idioma mas alla del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Variante fusionada 0.5B: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo insignia 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo 1.5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
