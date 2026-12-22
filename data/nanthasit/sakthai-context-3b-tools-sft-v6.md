# Nanthasit/sakthai-context-3b-tools-sft-v6

## Resumen

SakThai Context 3B Tools SFT v6 es un adaptador LoRA (QLoRA de 4 bits, rango 16) entrenado sobre el modelo base Qwen/Qwen2.5-3B-Instruct por el autor Nanthasit, dentro del proyecto SakThai / House of Sak. El objetivo es especializar un modelo de 3.000 millones de parámetros en tool calling y function calling en inglés, con enfasis en la seleccion correcta de herramientas, la generacion de llamadas en paralelo y la gestion de peticiones con multiples partes.

El modelo se entrena con SFT sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (version v1.8.0), que incluye el track parallel_complete con 400 filas orientadas a corregir errores de llamadas faltantes, llamadas extra y deriva de valores. El entrenamiento se realizo en una unica GPU Kaggle T4 en fp16, con batch 1x16, longitud de secuencia 1024, 2 epocas y tasa de aprendizaje 2e-4.

Su relevancia radica en que demuestra que un ajuste LoRA de bajo coste sobre un modelo de 3B puede alcanzar resultados competitivos en BFCL v3 (78,15 de AST global) con un repositorio de apenas 0,1 GB, lo que lo hace desplegable en hardware muy modesto. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA/QLoRA (r=16, 4-bit NF4) |
| Parametros totales | 3B en el modelo base; el adaptador LoRA ocupa 0,1 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento uso seq 1024; el modelo base Qwen2.5-3B-Instruct soporta hasta 32K, dato no confirmado en la ficha) |
| Tipos de cuantizacion | QLoRA 4-bit NF4 para entrenamiento; el adaptador se distribuye en safetensors PEFT |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante QLoRA (cuantizacion 4-bit NF4, rango 16) sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parametros. El adaptador se entrena con TRL SFT en una sola GPU Kaggle T4, en precision fp16, con batch 1x16, longitud de secuencia 1024, 2 epocas, paralelismo x2 y tasa de aprendizaje 2e-4.

El dataset de entrenamiento es Nanthasit/sakthai-cycle-suite-v1 v1.8.0, que agrega los tracks de la version v1.7.0 mas el track parallel_complete (400 filas) disenado para peticiones multiparte con valores explicitos por parte, atacando los fallos de missing_call, extra_call y value_drift. El autor declara un enfoque "zero-leak" y entrenamiento solo en ingles. No se especifica el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO; la informacion disponible indica unicamente SFT.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas, generacion de argumentos y llamadas en paralelo.
- Manejo de peticiones multiparte con valores explicitos por parte (track parallel_complete).
- Gestion de irrelevancia: el modelo puntua 75,42% en BFCL v3 irrelevance, es decir, reconoce cuando no debe invocar una herramienta.
- Razonamiento multi-paso orientado a agentes, segun el enfasis del dataset de entrenamiento en tool selection y AST.
- Capacidades multilingues: solo ingles declarado; no se reporta soporte para otros idiomas.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito (thinking mode).

## Casos de uso

- Agentes de atencion al cliente con invocacion de herramientas: el modelo selecciona la funcion correcta (93,12% en BFCL v3 Non-Live Selection) y genera llamadas con argumentos, adecuado para flujos de reserva, consulta de pedidos o gestion de tickets en ingles.
- Orquestacion de llamadas en paralelo: el track parallel_complete y el 85,3% de seleccion en benchmarks paralelos lo hacen util para asistentes que deben consultar varias APIs a la vez (por ejemplo, clima y calendario en una sola peticion).
- Pipelines de automatizacion con function calling: integrable en entornos tipo LangChain, LlamaIndex o frameworks de agentes para enrutar solicitudes a funciones internas con bajo coste de inferencia.
- Prototipado en hardware modesto: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 3B, permite experimentar con agentes de tool calling en una unica GPU T4 o en GPUs de consumo.
- Deteccion de irrelevancia en asistentes: el 75,42% en BFCL irrelevance permite filtrar peticiones que no requieren herramienta, reduciendo llamadas innecesarias.
- Generacion de codigo de llamada a funciones: el modelo puede emitir JSON de argumentos para APIs, util en generacion de clientes o scripts de integracion.
- Evaluacion comparativa de adaptadores: sirve como referencia para medir el impacto de tecnicas LoRA/QLoRA en tareas de tool calling frente al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 | Overall Selection | 89,4 |
| SakThai Bench v2 | Overall Strict | 34,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 |
| BFCL v3 (n=1240) | Non-Live Selection | 93,12 |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 77,31 |
| BFCL v3 (n=1240) | Overall AST (micro) | 78,15 |

Comparacion declarada por el autor frente a la version anterior 3b-v4: BFCL non-live AST 77,3 frente a 73,8 (+3,5); overall AST 78,2 frente a 75,4; irrelevance 75,4% frente a 73,3%; seleccion en benchmarks paralelos 85,3% frente a 69,3%; bench overall 89,4 frente a 90,6; held-out 90,2 frente a 92,7. El autor resume que v6 es claramente mejor en BFCL AST oficial y en completitud de llamadas paralelas, pero ligeramente inferior en seleccion de bench y held-out.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B-Instruct en fp16 requiere aproximadamente 6-7 GB de VRAM; en cuantizacion 4-bit (GGUF Q4) puede bajar a unos 2-3 GB. El adaptador LoRA anade un consumo minimo (0,1 GB).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM es suficiente en fp16; en 4-bit cabe en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB) o RTX 4090 (24 GB). Para produccion, A100 o H100 no son necesarias pero permiten mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion 4-bit; el autor entreno en una Kaggle T4 (16 GB).
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con la libreria `peft` sobre el modelo base; para servirlo se puede usar vLLM, TGI, llama.cpp u Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SakThai Context 3B Tools SFT v6 | 3B (base) + LoRA | No disponible (entrenado a 1024) | Si, especializado (BFCL v3 AST 78,15) | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32K (segun documentacion del base, no confirmado en esta ficha) | Si, generico | Apache 2.0 | Hugging Face |
| SakThai 3b-v4 (version anterior) | 3B (base) + LoRA | No disponible | Si (BFCL v3 AST 75,4) | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de la misma categoria (por ejemplo, Llama 3.2 3B Instruct o Gemma 2 2B) no esta disponible en la informacion proporcionada; no se dispone de datos de benchmarks de esos modelos en esta ficha.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse con cautela.
- El Overall Strict en SakThai Bench v2 es bajo (34,0%), lo que sugiere que la generacion exacta de argumentos puede fallar con frecuencia aunque la seleccion de herramienta sea alta.
- Riesgo de alucinacion en la generacion de argumentos y valores, especialmente en peticiones multiparte; el propio autor menciona fallos de value_drift como objetivo de entrenamiento.
- Es un adaptador LoRA, no un modelo completo: requiere cargar el modelo base Qwen/Qwen2.5-3B-Instruct y la libreria PEFT, lo que anade complejidad de despliegue.
- La longitud de contexto efectiva no esta documentada en la ficha; el entrenamiento se hizo con secuencia 1024, por lo que el rendimiento en contextos mas largos no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct tiene su propia licencia que debe respetarse.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito; no es adecuado para tareas multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL (Berkeley Function Calling Leaderboard): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
