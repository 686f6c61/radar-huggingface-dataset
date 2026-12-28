# Nanthasit/sakthai-context-3b-merged-v3

## Resumen

SakThai Context 3B — Merged v3 es un modelo de generacion de texto obtenido por fusion (merge) de pesos completos de Qwen/Qwen2.5-3B-Instruct con el adaptador QLoRA r16 Nanthasit/sakthai-context-3b-tools-sft-v3, entrenado durante 3 epocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 (v1.4.0, solo ingles y con comprobacion de fugas). Lo desarrolla el usuario Nanthasit (House of Sak) y esta especializado en tool calling y function calling para agentes.

El modelo tiene 3B de parametros sobre arquitectura Qwen2 e ingles como unico idioma declarado. Es relevante porque ofrece un tamano pequeno (3B) con soporte explicito para invocacion de funciones y flujos de agente, pero el propio autor lo marca como obsoleto y desaconseja su uso: la version v8.1 de la misma familia obtiene 86,5 % en BFCL v3 AST frente al 74,3 % de esta v3, y ademas el autor reconocio el 25 de diciembre de 2026 que el modelo base sin ajuste (Qwen2.5-3B-Instruct con su plantilla nativa) alcanza 84,1 % AST en BFCL v3.

La licencia es la Qwen Research License (no comercial para uso comercial); la model card corrige una indicacion previa erronea que mencionaba Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base: Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (según denominacion del autor; recuento de parametros sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | GGUF Q4_K_M (repositorio separado sakthai-context-3b-merged-v3-GGUF); pesos completos en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es una fusion de pesos completos realizado en CPU (Colab) a fp16: se parte de Qwen/Qwen2.5-3B-Instruct y se le aplica un adaptador QLoRA de rango 16 entrenado durante 3 epocas sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, solo en ingles y con verificacion de fugas. El entrenamiento del adaptador se realizo en una GPU Kaggle T4 durante 3 epocas.

No se detallan en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni el uso de tecnicas como RLHF o DPO. Tampoco se documentan innovaciones de arquitectura propias: las capacidades de tool calling provienen del ajuste supervisado sobre el modelo base. El modelo esta marcado como "PREV" y "Deprecated / Superseded" por el autor, que recomienda la version sakthai-context-3b-merged-v8.1.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling y function calling, con evaluacion especifica en BFCL v3 y en el banco interno SakThai Bench v2.
- Soporte para casos de agente, reflejado en las etiquetas agent, tool-calling y function-calling del repositorio.
- Capacidad de seleccion de herramientas: 94,44 % en BFCL v3 Non-Live Selection y 88,6 % en SakThai Bench v2 Overall Selection.
- Generacion de llamadas en formato AST (argumentos correctos): 74,31 % en BFCL v3 Non-Live AST y 73,39 % en BFCL v3 Overall AST.
- Generalizacion a herramientas no vistas en entrenamiento: 78,0 % en Held-Out Tools (n=41) segun el banco interno.
- No se declaran capacidades de vision, audio, razonamiento extendido ni modo think.

## Casos de uso

- Automatizacion de atencion al cliente con agentes: el modelo puede decidir que funcion del catalogo invocar y con que argumentos en conversaciones en ingles, gracias a su evaluacion en BFCL v3 (94,44 % de seleccion de funcion), aunque con fiabilidad limitada en la generacion exacta de argumentos (74,31 % AST).
- Orquestacion de herramientas en pipelines internos: util como capa de enrutamiento entre APIs en prototipos de agentes de 3B de parametros, donde el coste y el tamano importan.
- Generacion asistida de llamadas a API en entornos de desarrollo: proporciona borradores de llamadas con argumentos JSON que el desarrollador puede validar antes de ejecutarlas.
- Enrutamiento de intenciones y seleccion de herramientas: con un 88,6 % en seleccion sobre SakThai Bench v2, sirve para decidir que herramienta o endpoint aplicar antes de delegar en un modelo mayor.
- Prototipado en entornos de recursos limitados: al ser 3B y contar con GGUF Q4_K_M, puede ejecutarse en portatiles o GPUs de consumo para validar flujos de agente antes de pasar a produccion con un modelo superior.
- Evaluacion comparativa de referencia en investigacion sobre tool calling: es un punto de comparacion dentro de la familia SakThai, con metricas publicas en BFCL v3 y SakThai Bench v2.
- Experimentos academicos con licencia de investigacion: al estar bajo Qwen Research License, encaja en entornos academicos no comerciales.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, verified: false en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 88,6 % |
| SakThai Bench v2 (500) | Overall Strict | 34,7 % |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 78,0 % |
| BFCL v3 (n=1240) | Non-Live Selection (macro) | 94,44 % |
| BFCL v3 (n=1240) | Non-Live AST (macro) | 74,31 % |
| BFCL v3 (n=1240) | Overall AST (micro) | 73,39 % |

La model card menciona ademas 50,0 % partial y 1 caso degenerado en bench-v2, y 88,47 % overall en BFCL v3. El propio autor corrige el 25 de diciembre de 2026 que este modelo no supera a su base en tool calling sobre BFCL v3: Qwen2.5-3B-Instruct con su plantilla nativa obtiene 84,1 % AST frente al 74,3 % de esta v3. Los resultados de BFCL se midieron en una GPU Kaggle T4.

Comparacion interna de la familia (según el autor, tabla de recomendacion de la model card):

| Modelo | Tamano y tipo | BFCL v3 AST | bench-v2 selection |
|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B, pesos completos | 86,5 % | 86,0 % |
| sakthai-context-3b-merged-v3 (este) | 3B, pesos completos | 74,3 % | 88,6 % |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B, adaptador LoRA | 65,6 % | 90,6 % |
| sakthai-context-0.5b-merged-v8 | 0.5B, pesos completos | 47,6 % | 84,4 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporcionan cifras exactas; en fp16 un modelo de 3B requiere aproximadamente 6-8 GB de VRAM (estimacion basada en el tamano declarado, sin dato oficial).
- Con GGUF Q4_K_M el consumo baja a unos 2-3 GB de VRAM (estimacion, no confirmada en la informacion).
- GPU recomendadas: no disponible en la fuente; el entrenamiento del adaptador se realizo en Kaggle T4.
- Cabe en GPU de consumo por su tamano de 3B, especialmente con cuantizacion Q4_K_M; no se especifican modelos concretos de GPU.
- Opciones de despliegue: transformers (codigo de ejemplo incluido con AutoModelForCausalLM y device_map="auto"), Ollama (ollama run hf.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF) y llama.cpp mediante el repositorio GGUF; tambien aparece la etiqueta text-generation-inference.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen2.5-3B-Instruct (base) | 3B | no disponible | 84,1 % BFCL v3 AST con su plantilla nativa (dato del autor) | Qwen Research License | Hugging Face |
| Nanthasit/sakthai-context-3b-merged-v8.1 | 3B | no disponible | 86,5 % BFCL v3 AST; 78,8 % en BFCL sin llamada; 86,0 % bench-v2 selection | Qwen Research License (no comercial) | Hugging Face (pesos completos y GGUF) |
| Nanthasit/sakthai-context-1.5b-tools-sft-v7 | 1.5B (adaptador LoRA) | no disponible | 65,6 % BFCL v3 AST; 90,6 % bench-v2 selection | no disponible en la fuente | Hugging Face |

## Limitaciones y advertencias

- Modelo marcado por su propio autor como obsoleto y sustituido: recomienda sakthai-context-3b-merged-v8.1.
- El autor reconoce que no supera a su modelo base en BFCL v3: 74,3 % AST frente a 84,1 % de Qwen2.5-3B-Instruct con su plantilla nativa. Parte del aparente rendimiento del base en comparaciones anteriores se debio a que se midio con el prompt SakThai, que penaliza a Qwen unos 16 puntos.
- Licencia Qwen Research License: uso no comercial. La model card indica que una version anterior mencionaba Apache 2.0 por error.
- Unico idioma declarado: ingles. No hay soporte multilingue declarado.
- Fuerte caida entre seleccion y generacion estricta de argumentos: 88,6 % selection frente a 34,7 % strict en SakThai Bench v2; se menciona 1 caso degenerado.
- Riesgo de alucinacion en argumentos: al ser un modelo de 3B ajustado con SFT, la precision en argumentos es baja (74,31 % AST), lo que puede producir llamadas a herramientas con parametros incorrectos en produccion.
- Los resultados del model-index estan marcados como no verificados (verified: false).
- Longitud de contexto no documentada en la informacion disponible.
- No apto para uso comercial sin permiso/licencia adicional de Alibaba Cloud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia Qwen: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v3
- Repositorio GGUF: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v3-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Resultados de evaluacion (calibracion BFCL): https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Version recomendada de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- BFCL v3 (dataset externo): https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
