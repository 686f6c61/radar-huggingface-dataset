# Nanthasit/sakthai-context-3b-tools-sft-v2

## Resumen

SakThai Context 3B — Tool-Calling QLoRA v2 es un adaptador LoRA (PEFT) para generacion de texto orientado a *function calling* y *tool calling*, desarrollado por Nanthasit (House of Sak). Se construye sobre Qwen/Qwen2.5-3B-Instruct mediante un ajuste fino QLoRA de 4 bits NF4 con rango 16, entrenado sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0. El resultado es un adaptador de 0,1 GB que debe cargarse junto al modelo base de 3 000 millones de parametros.

El modelo resuelve un problema acotado: convertir instrucciones en lenguaje natural en llamadas a funciones estructuradas, incluyendo la seleccion de la herramienta correcta y la generacion de argumentos. Es relevante en el ecosistema de agentes porque demuestra que un ajuste fino ligero sobre un modelo de 3B puede alcanzar puntuaciones altas en seleccion de herramientas del Berkeley Function-Calling Leaderboard (BFCL v3), aunque con una advertencia importante: el propio autor corrige en la model card que este adaptador no supera a su modelo base en llamadas a herramientas cuando el base se evalua con su plantilla de chat nativa.

La ficha debe leerse con cautela: el modelo esta marcado como obsoleto y reemplazado por sakthai-context-3b-tools-sft-v6, la licencia Qwen Research prohibe el uso comercial y los resultados publicados son declarados por el autor, no verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B-Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 3B (modelo base); tamano del adaptador no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base; entrenamiento con seq 1024) |
| Tipos de cuantizacion | Entrenamiento en QLoRA 4-bit NF4; cuantizaciones de inferencia no publicadas |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3 000 millones de parametros. El ajuste se realizo con QLoRA en precision 4-bit NF4 con rango 16 (r16), sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, en ingles y con un regimen que el autor describe como "zero-leak" (sin filtracion de datos de evaluacion al entrenamiento). El entrenamiento se ejecuto en una GPU Kaggle T4 con computo fp16, batch size 1x16, longitud de secuencia 1024, 2 epocas y tasa de aprendizaje 2e-4.

Los tags del repositorio mencionan tecnicas de trl, sft, lora y rslora, lo que indica entrenamiento supervisado con variantes de LoRA. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seleccion de herramientas (tool selection) para function calling.
- Generacion de argumentos estructurados para llamadas a funciones.
- Integracion en flujos de agentes y razonamiento multi-paso, segun los tags del repositorio (agent, tool-calling, function-calling).
- Manejo de herramientas no vistas durante el entrenamiento (evaluado con held-out tools, n=41).
- No se documentan capacidades de vision, audio, codigo especializado ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes de agentes en produccion: el adaptador se carga sobre Qwen2.5-3B-Instruct para convertir peticiones de usuario en llamadas JSON a una API de herramientas, aprovechando la puntuacion de seleccion del 93,38 % en BFCL v3 Non-Live Selection.
- Automatizacion de flujos de trabajo con APIs REST: el modelo selecciona el endpoint correcto y genera parametros parciales (50,4 % de argumentos parciales en bench-v2), util en pipelines donde se toleran argumentos incompletos que se completan aguas abajo.
- Prototipado rapido de agentes en equipos con GPU de consumo: al ser un adaptador de 0,1 GB sobre un modelo de 3B, el coste de almacenamiento y despliegue es bajo, adecuado para entornos de investigacion con T4 o RTX 30xx.
- Evaluacion comparativa de tecnicas de ajuste LoRA/QLoRA: el autor publica resultados en BFCL v3 y en su benchmark propio, lo que permite usar este adaptador como referencia para estudiar el impacto de QLoRA en tareas de tool calling.
- Investigacion academica sobre function calling en modelos pequenos: el modelo sirve para estudiar la brecha entre seleccion de herramienta (93,38 %) y generacion estricta de argumentos (70,38 % AST), un fenomeno relevante en el diseno de agentes.
- Clasificacion y enrutado de herramientas en sistemas de soporte: el modelo puede decidir que herramienta invocar ante una consulta de usuario en ingles y devolver la llamada, util como primera capa de un sistema multi-agente.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la model card:

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (500 casos) | Overall Selection | 88,4 |
| SakThai Bench v2 | Overall Strict / Args | 33,0 |
| SakThai Bench v2 | Partial Arguments | 50,4 |
| SakThai Bench v2 | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live (n=1240) | Selection (macro) | 93,38 |
| BFCL v3 Non-Live (n=1240) | AST (macro) | 70,38 |
| BFCL v3 Overall | Selection (micro) | 87,74 |
| BFCL v3 Overall | AST (micro) | 70,65 |

Advertencia del autor publicada el 25 de diciembre de 2026: este modelo no supera a su modelo base en llamadas a herramientas en BFCL v3. Evaluado con su plantilla de chat nativa, Qwen2.5-3B-Instruct obtiene un 84,1 % de AST frente al 70,4 % de este adaptador. Los resultados del modelo base en la version anterior de la card se midieron con la plantilla SakThai, que penaliza aproximadamente 16 puntos a Qwen.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- El adaptador es de 0,1 GB; para inferencia requiere ademas el modelo base Qwen2.5-3B-Instruct (aproximadamente 6 GB en fp16, 2-3 GB en cuantizacion 4-bit). La VRAM concreta para cuantizaciones de inferencia no esta publicada.
- Rendimiento medido en entrenamiento sobre Kaggle T4 con batch 1x16 y secuencia 1024, lo que indica que cabe en GPU de consumo de gama media.
- GPU recomendadas: T4, RTX 3060/3070/4060/4090, A10G, L4. No se documentan pruebas en A100 ni H100.
- Opciones de despliegue: compatible con bibliotecas PEFT de Hugging Face; el uso con vLLM, llama.cpp, Ollama o TGI no se documenta. Al ser un adaptador LoRA, requiere cargar el base o fusionarlo (merge) previamente.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-3b-tools-sft-v2 (este) | 3B | Adaptador LoRA | 70,38 % | 88,4 % | Qwen Research | Obsoleto |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5 % | 86,0 % | No disponible | Recomendado |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | No disponible | Recomendado |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | 47,6 % | 84,4 % | No disponible | Recomendado |
| Qwen2.5-3B-Instruct (base) | 3B | Pesos completos | 84,1 % (plantilla nativa) | No disponible | Apache 2.0 / Qwen (segun version) | Base |

La comparativa dentro de la familia SakThai muestra que el modelo recomendado 3b-merged-v8.1 supera a este adaptador en BFCL v3 AST (86,5 % frente a 70,38 %) y ofrece pesos completos y GGUF. Frente al modelo base con su plantilla nativa, este adaptador queda por debajo (70,4 % frente a 84,1 %). No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado obsoleto: la model card indica que ha sido reemplazado por sakthai-context-3b-tools-sft-v6.
- Licencia Qwen Research: uso exclusivamente no comercial. La propia card corrige una afirmacion anterior que indicaba Apache 2.0.
- Solo ingles: no se documenta soporte multilingue.
- Brecha de argumentos: el rendimiento en generacion estricta de argumentos (33,0 % en bench-v2, 70,38 % AST en BFCL) es notablemente inferior a la seleccion de herramienta (88,4 % / 93,38 %); en produccion puede requerir validacion y reparacion de argumentos.
- Los benchmarks son declarados por el autor y no estan verificados (campo "verified: false").
- El adaptador requiere el modelo base y no funciona de forma autonoma.
- Riesgo de alucinacion no evaluado en la informacion disponible; como modelo de 3B en tareas estructuradas, conviene validar las llamadas generadas.
- Session de contexto: la longitud de contexto de inferencia no esta documentada; el entrenamiento uso secuencias de 1024 tokens, lo que puede limitar el rendimiento en contextos mas largos.
- Sesgos conocidos no documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Dataset de evaluacion: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Modelo recomendado sucesor: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Reemplazo directo: https://huggingface.co/Nanthasit/sakthai-context-3b-tools-sft-v6
- Leaderboard: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Resultados de calibracion BFCL: https://huggingface.co/datasets/Nanthasit/eval_results/tree/main/bfcl-calibration-3b
- Perfil del autor: https://huggingface.co/Nanthasit
