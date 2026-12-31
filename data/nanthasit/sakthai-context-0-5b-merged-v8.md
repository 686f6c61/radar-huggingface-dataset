# Nanthasit/sakthai-context-0.5b-merged-v8

## Resumen
SakThai Context 0.5B — Merged v8 es un modelo de generacion de texto de 0,5B parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como merge de pesos completos (full-weight merge) del modelo base Qwen/Qwen2.5-0.5B-Instruct y del adapter LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v8 (r16, 2 epocas). Resuelve el problema de ejecutar agentes ligeros y llamadas a funciones en entornos con recursos muy limitados.

El modelo esta pensado para despliegue edge: el repositorio completo ocupa 1,0 GB y las cuantizaciones permiten ejecutarlo en alrededor de 1 GB de memoria, lo que lo hace viable en portatiles, CPU o GPUs de gama baja. Su licencia Apache 2.0 y el soporte de transformers y text-generation-inference facilitan la integracion en pipelines existentes.

Es relevante ahora porque la familia publica una evaluacion externa completa en el benchmark BFCL v3 (n=1240) ademas de un benchmark propio, algo poco habitual en modelos tan pequenos, y el autor lo marca como la variante recomendada de 0.5B frente a la version posterior v9, que obtiene puntuaciones menores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2 / Qwen2.5), pesos completos fusionados via merge de LoRA |
| Parametros totales | 494.032.768 (aproximadamente 0,5B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de aproximadamente 494 millones de parametros, y se obtiene fusionando sus pesos con el adapter LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v8 (rank 16, 2 epocas, con datos de entrenamiento de tipo simple x3 y paralelo x3). Al tratarse de un merge de pesos completos, no requiere cargar el adapter en inferencia y puede servirse como un checkpoint estandar de transformers.

No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO. El ajuste se orienta especificamente a la generacion correcta de llamadas a herramientas, incluyendo llamadas en paralelo y la capacidad de no invocar funciones cuando no procede (la evaluacion incluye el subconjunto de irrelevancia de BFCL v3). No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades
- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos en formato AST.
- Llamadas a herramientas en paralelo (los datos de SFT incluyen casos paralelos x3).
- Deteccion de irrelevancia: capacidad de responder sin invocar herramientas cuando la peticion no requiere ninguna.
- Soporte de agentes y razonamiento multi-paso en escenarios sencillos, condicionado por el tamano de 0,5B.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- Compatible con Text Generation Inference y endpoints compatibles.
- No se documentan capacidades de vision ni audio.

## Casos de uso
- Enrutamiento de herramientas en agentes ligeros: el modelo elige que funcion invocar a partir de una lista de herramientas en el prompt, con un 77,69% de seleccion macro en BFCL v3 Non-Live, adecuado para asistentes locales donde no cabe un modelo mayor.
- Despliegue en dispositivos edge o CPU: con aproximadamente 1 GB de huella y licencia Apache 2.0, puede ejecutarse en portatiles, Raspberry Pi o contenedores sin GPU para tareas de automatizacion.
- Automatizacion de tareas domesticas o personales: interpretar ordenes del usuario y traducirlas a llamadas a funciones de calendario, clima o control del hogar, con capacidad de detectar cuando no se necesita ninguna herramienta.
- Filtrado y clasificacion previa en pipelines de agentes: usar el 0.5B como primera etapa para decidir si una consulta requiere invocar una funcion o puede responderse directamente, delegando el resto a modelos mayores.
- Prototipado rapido de integrantes de function calling: validar esquemas de herramientas y prompts con un modelo de bajo coste antes de migrar a la variante de 3B de la familia.
- Sistemas con restricciones de latencia y memoria: al ser un merge sin adapters y con soporte TGI, se integra en servicios de inferencia con requisitos de memoria muy bajos.
- Educacion e investigacion sobre merging de LoRA: sirve como caso reproducible de fusion de un adapter de tool calling sobre un modelo base publico.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor del modelo y no estan verificados por un tercero.

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 84,4% |
| SakThai Bench v2 (500) | Overall Strict | 32,0% |
| SakThai Bench v2 (500) | Partial | 42,7% |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 78,0% |
| SakThai Bench v2 (500) | Degeneraciones | 0 |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 77,69% |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 47,56% |
| BFCL v3 (n=1240) | Overall Selection | 75,24% |
| BFCL v3 (n=1240) | Overall AST (micro) | 50,73% |

El autor indica que la evaluacion de BFCL v3 se ejecuto en 287,2 segundos sobre una GPU Kaggle T4. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- Memoria estimada para inferencia: alrededor de 1 GB en cuantizacion de 4 bits; el repositorio en safetensors ocupa 1,0 GB en precision completa (fp16/bf16), por lo que en fp16 el peso ronda 1 GB y requiere aproximadamente 1,5-2 GB de VRAM contando activaciones y cache KV.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM, como GTX 1050 Ti, RTX 3050, RTX 4060 o superiores; tambien funciona en GPU de datacenter (T4, A100, H100), aunque no las aprovecha por su tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y en CPU mediante cuantizacion.
- Opciones de despliegue: transformers, Text Generation Inference (TGI, segun los tags), llama.cpp/Ollama mediante conversion a GGUF no incluida en el repo, y endpoints compatibles.
- Latencia y throughput: el autor reporta 287,2 segundos para las 1240 muestras de BFCL v3 en una T4, lo que indica una inferencia muy rapida por muestra; no se publican cifras formales de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 selection | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v8 (este) | 0,5B | Pesos completos | 47,6% | 84,4% | Apache 2.0 |
| sakthai-context-0.5b-merged-v9 | 0,5B | Pesos completos | 44,2% | 83,8% | no disponible en la informacion |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adapter LoRA | 65,6% | 90,6% | no disponible en la informacion |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5% | 86,0% | no disponible en la informacion |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0,5B | Pesos completos | no disponible | no disponible | Apache 2.0 |

El modelo supera a la variante v9 de la misma familia en ambas metricas (47,6% frente a 44,2% en AST y 84,4% frente a 83,8% en seleccion) y queda por debajo de las variantes de 1,5B y 3B en AST, a cambio de un consumo de memoria mucho menor.

## Limitaciones y advertencias
- Identidad mal calibrada: segun el autor, sin mensaje de sistema el modelo afirma ser Qwen (10 de 10 preguntas de nombre en una prueba del 30 de diciembre de 2026) porque su plantilla de chat empieza con la frase de identidad de Qwen. Con una linea de SakThai en el mensaje de sistema deja de hacerlo, pero solo acierta el nombre SakThai en 6 de 10 casos y atribuye la autoria a Google en 3.
- Idiomas: solo ingles declarado; no hay soporte verificado de castellano ni de otros idiomas.
- Tamano reducido: con 0,5B de parametros, el razonamiento complejo, el seguimiento de instrucciones largas y la generacion de codigo avanzado son limitados; el 32,0% de Overall Strict en bench-v2 refleja la dificultad para producir argumentos exactos.
- Riesgo de alucinacion en argumentos de herramientas: el 47,56% de AST macro en BFCL v3 implica que mas de la mitad de las llamadas no coinciden exactamente en estructura, por lo que en produccion conviene validar y reparar las llamadas antes de ejecutarlas.
- Longitud de contexto no documentada: no se indica la ventana maxima soportada para este checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Qwen2.5 conviene revisar las condiciones del modelo base.
- Metadatos de evaluacion: las puntuaciones tienen `verified: false` y estan declaradas por el autor; el benchmark propio (SakThai Bench v2) no es independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adapter LoRA de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Version posterior: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Variante 1,5B: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Variante 3B flagship: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Benchmark SakThai Bench v2: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Berkeley Function Calling Leaderboard (BFCL v3): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
