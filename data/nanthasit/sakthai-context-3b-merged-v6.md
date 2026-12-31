# Nanthasit/sakthai-context-3b-merged-v6

## Resumen
SakThai Context 3B — Merged v6 es un ajuste fino de Qwen/Qwen2.5-3B-Instruct orientado especificamente a tool calling y function calling, desarrollado por el usuario Nanthasit. Se distribuye como pesos completos fusionados (no como adaptador LoRA) a partir de un entrenamiento QLoRA con rango 16 sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (version 1.8.0). El modelo esta pensado para agentes conversacionales que deben seleccionar y emitir llamadas a funciones de forma fiable.

El modelo mantiene la arquitectura Qwen2 de 3B parametros del modelo base, con licencia Qwen Research (solo uso no comercial), y esta disponible tanto en formato safetensors como en cuantizaciones GGUF (Q4_K_M y Q8_0) para su despliegue con Ollama o llama.cpp. Su relevancia actual radica en que ofrece un modelo de 3B especializado en seleccion de herramientas con resultados declarados de 93,12% en BFCL v3 Non-Live Selection y 89,4% en SakThai Bench v2, aunque el propio autor advierte que no supera a su modelo base en AST en BFCL v3.

La ficha debe leerse con cautela: el autor ha corregido afirmaciones previas de la model card (la licencia no es Apache 2.0 sino Qwen Research, y el modelo no mejora al base en llamadas a herramientas en BFCL v3). Existe ademas una version posterior, sakthai-context-3b-merged-v8.1, que obtiene 86,5% en el mismo test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste fino de Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3B (segun el modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M, GGUF Q8_0; pesos en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (solo uso no comercial) |
| Formato de pesos | safetensors; GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3B parametros. Sobre el se aplico un ajuste fino QLoRA con rango 16 durante 2 epocas, con un dataset llamado sakthai-cycle-suite-v1 en su version 1.8.0, que incluye 8 pistas de entrenamiento (incluyendo parallel_complete con oversampling x2) y solo datos en ingles con control de fugas (leak-checked). La fusion QLoRA se realizo en una Colab T4 en CPU en precision fp16, generando pesos completos directamente utilizables.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO. La innovacion principal es la especializacion en tool calling y la publicacion de cuantizaciones GGUF listas para uso con Ollama y llama.cpp, ademas de un benchmark propio (SakThai Bench v2) y una evaluacion externa sobre BFCL v3.

## Capacidades
- Generacion de texto conversacional en ingles.
- Tool calling y function calling: seleccion de funciones y emision de llamadas estructuradas, con enfasis en la capacidad de no emitir llamada cuando ninguna herramienta encaja (76,3% en preguntas de irrelevancia de BFCL v3).
- Soporte para agentes y razonamiento multi-paso basado en el bucle de llamadas a herramientas.
- Llamadas paralelas (parallel_complete) incluidas en el entrenamiento.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking) segun la informacion disponible.

## Casos de uso
- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y decide cuando invocar APIs de consulta de pedidos, devoluciones o soporte; su punto fuerte es la seleccion de herramienta correcta y la abstención cuando no hay herramienta aplicable.
- Agentes de automatizacion de tareas internas: integracion en flujos donde el asistente debe llamar a funciones de calendario, correo o bases de datos mediante function calling estructurado.
- Generacion de codigo asistida por herramientas: el modelo puede emitir llamadas a funciones de ejecucion de codigo o linting en pipelines de desarrollo, aunque no es un modelo de generacion pura de codigo.
- Chatbots sobre bases de conocimiento: uso combinado con llamadas a herramientas de busqueda documental para responder consultas en ingles.
- Sistemas de enrutamiento de intenciones: clasificacion de la consulta y seleccion de la API o microservicio correspondiente antes de delegar en otro sistema.
- Evaluacion comparativa de modelos: como baseline de 3B en experimentos de tool calling sobre BFCL v3 o benchmarks propios, dado que el autor publica resultados detallados.
- Prototipado de agentes en edge: gracias a las cuantizaciones GGUF Q4_K_M y Q8_0, puede desplegarse en equipos con recursos limitados para pruebas de agentes conversacionales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500 casos) | Overall Selection | 89,4 |
| SakThai Bench v2 | Overall Strict | 34,0 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 90,2 |
| BFCL v3 Non-Live (n=1240) | Selection macro | 93,12 |
| BFCL v3 Non-Live (n=1240) | AST macro | 77,31 |
| BFCL v3 (n=1240) | Overall AST micro | 78,15 |
| BFCL v3 (n=1240) | Irrelevance | 75,4 (el autor advierte que probablemente esta inflado) |

El autor indica ademas que con la plantilla de chat original de Qwen, el modelo base Qwen2.5-3B-Instruct obtiene 84,1% AST en BFCL v3 frente a 78,1% de este modelo, y aclara que la diferencia previa de +10,9 puntos se debia a una evaluacion incorrecta del base con el prompt SakThai. En abstención, el modelo obtiene 76,3% frente a 64,6% del base.

## Requisitos de hardware
- VRAM estimada: aproximadamente 6 GB en fp16 para un modelo de 3B; al no disponerse de datos oficiales, esta cifra es una estimacion basada en el tamano del modelo, no en especificaciones publicadas.
- Cuantizacion Q4_K_M: deberia caber en GPU consumer de 4 GB o menos en teoria, aunque el autor no publica requisitos exactos; los datos de llama.cpp no estan disponibles.
- Cuantizacion Q8_0: entorno a 3-4 GB, segun el formato estandar de llama.cpp (no confirmado en la model card).
- GPU recomendadas: Colab T4 (el autor uso T4 y CPU para la fusion); no se publican recomendaciones para A100, H100 o RTX 4090.
- Opciones de despliegue confirmadas: transformers, text-generation-inference (tags del repo), Ollama y llama.cpp mediante el repositorio GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | Bench-v2 selection | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 78,15% | 89,4% | Qwen Research | HF + GGUF |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | 86,5% | 86,0% | Qwen Research | HF + GGUF |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65,6% | 90,6% | Qwen Research | HF |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6% | 84,4% | Qwen Research | HF |
| Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1% (con plantilla Qwen) | no disponible | Qwen Research | HF |

## Limitaciones y advertencias
- La licencia Qwen Research solo permite uso no comercial; no es apta para produccion comercial sin licencia adicional.
- El modelo solo soporta ingles.
- El autor advierte que la puntuacion de irrelevancia en BFCL v3 (75,4%) esta probablemente inflada por contaminacion del dataset de entrenamiento; debe leerse como cota superior.
- No supera al modelo base Qwen2.5-3B-Instruct en AST en BFCL v3 (78,1% frente a 84,1%) con la plantilla oficial; solo mejora en capacidad de no-emitir-llamada.
- Existe una version posterior (merged-v8.1) con mejor rendimiento (86,5% AST), por lo que v6 esta parcialmente obsoleta para nuevos despliegues.
- La model card anterior contenia errores corregidos (licencia Apache 2.0 declarada por error; comparativa sesgada con el base). El autor ha publicado correcciones en diciembre de 2026.
- Riesgo de alucinacion en generacion libre: no se han publicado evaluaciones de generacion general ni de seguridad.
- El repo pesa 11,4 GB, lo que incluye pesos y artefactos; el recuento de parametros no esta verificado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo SFT previo (base de la fusion): https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Version posterior: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Resultados de evaluacion (calibracion BFCL): https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- BFCL (Berkeley Function Calling Leaderboard): https://github.com/ShishirPatil/gorilla
