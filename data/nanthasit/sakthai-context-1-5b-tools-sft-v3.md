# Nanthasit/sakthai-context-1.5b-tools-sft-v3

## Resumen

SakThai Context 1.5B Tools SFT v3 es un adaptador LoRA de la familia SakThai, desarrollado por Nanthasit (House of Sak), especializado en tool calling y construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El adaptador se entreno mediante QLoRA (4 bits NF4, rango 16) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.4.0, verificado contra fugas de datos y exclusivamente en ingles. El repositorio pesa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador, no los pesos completos del modelo base.

El modelo resuelve el problema de seleccion de herramientas y generacion de llamadas a funciones en escenarios con muchas herramientas disponibles, con una metrica declarada de 90,2 % en seleccion global sobre su bench interno y 90,88 % de seleccion Non-Live en el Berkeley Function-Calling Leaderboard (BFCL) v3. Con 1.500 millones de parametros y ejecucion viable en GPU de consumo, es relevante para despliegues de agentes y pipelines de automatizacion con presupuesto de hardware reducido.

Es importante senalar que el propio autor lo marca como obsoleto y superado: recomienda usar sakthai-context-1.5b-tools-sft-v7 en su lugar. La ficha se redacta sobre la informacion disponible de v3, aunque conviene considerar la recomendacion del autor para nuevos despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA (QLoRA, 4 bits NF4, rango 16) |
| Parametros totales | 1.500 millones (modelo base Qwen2.5-1.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con secuencia de 1024 tokens; contexto nativo del modelo base no declarado) |
| Tipos de cuantizacion | El adaptador se entreno cuantizado en 4 bits NF4; no se declaran formatos de cuantizacion de inferencia |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer de 1.500 millones de parametros. El entrenamiento empleo QLoRA con cuantizacion de 4 bits NF4 y rango 16, con precision de computo en fp16, batch efectivo de 1x16, longitud de secuencia de 1024 tokens, 2 epocas y tasa de aprendizaje de 2e-4. El ajuste se ejecuto en una GPU Kaggle T4.

Los datos de entrenamiento provienen del dataset Nanthasit/sakthai-cycle-suite-v1 en su version v1.4.0, marcado por el autor como verificado contra fugas de datos (leak-checked) y solo en ingles. No se declara el numero total de tokens ni la composicion detallada del dataset en la informacion disponible. El autor indica que este adaptador reemplaza a un modelo legado contaminado (sakthai-context-1.5b-merged, con 0 % en la metrica estricta). No se mencionan fases de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional en ingles como base del modelo.
- Tool calling y function calling: seleccion de herramientas relevantes y generacion de llamadas con argumentos.
- Seleccion multiconjunto de herramientas en escenarios con multiples opciones disponibles (evaluada en su bench interno).
- Generalizacion a herramientas no vistas durante el entrenamiento: 85,4 % en Held-Out Tools con n=41.
- Gestion de preguntas de irrelevancia (el BFCL v3 incluye el conjunto Irrelevance).
- Soporte para despliegue como adaptador PEFT sobre el modelo base, sin necesidad de fusion de pesos.
- Capacidades de agente multi-paso: indirectamente, por el dominio de tool calling; no se detallan capacidades adicionales especificas en la informacion disponible.
- Capacidades multilingues: unicamente ingles.
- No se declaran capacidades de vision, audio ni modo de razonamiento especifico.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede seleccionar entre un catalogo amplio de funciones (consultas de pedidos, cambios de direccion, devoluciones) con un 90,2 % de precision en seleccion global, lo que reduce llamadas erroneas en conversaciones multi-turno.
- Orquestacion de agentes en entornos con muchas herramientas: con un coste de 1.500 millones de parametros, puede ejecutarse en una GPU de consumo para enrutar peticiones del usuario hacia APIs internas y herramientas externas.
- Generacion de codigo asistida por herramientas: el modelo puede emitir llamadas estructuradas a funciones de un SDK o API a partir de la intencion del usuario, integrándose en asistentes de IDE con restricciones de memoria.
- Automatizacion de back-office para pymes: rutinas de extraccion, consulta y registro de datos a traves de funciones, desplegables en servidores con una unica GPU T4 o RTX 3060.
- Prototipado rapido de agentes en investigacion: al ser un adaptador ligero (0,1 GB) sobre Qwen2.5-1.5B-Instruct, permite iterar rapidamente sobre el modelo base sin redistribuir pesos completos.
- Evaluacion comparativa de metodologias QLoRA: sirve como referencia en estudios sobre cuantizacion en 4 bits y rendimiento de tool calling en modelos de 1.500 millones, con bench propio reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible, aparte de los siguientes datos declarados por el autor (no verificados externamente):

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 90,2 % |
| SakThai Bench v2 (multiset-selection-v2) | Overall Strict / Args | 31,7 % |
| SakThai Bench v2 (multiset-selection-v2) | Partial Arguments | 47,5 % |
| SakThai Bench v2 (multiset-selection-v2) | Held-Out Tools (n=41) | 85,4 % |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live Selection (macro) | 90,88 % |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Non-Live AST (macro) | 61,38 % |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Overall Selection (micro) | 85,32 % |
| BFCL v3 (Non-Live AST + Irrelevance, n=1240) | Overall AST (micro) | 61,69 % |

No hay comparacion directa con otros modelos en el model-index del autor, salvo los valores de la propia familia SakThai que el autor publica en su leaderboard (no incluidos en la informacion proporcionada).

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada en la informacion proporcionada; por la base Qwen2.5-1.5B-Instruct, la inferencia en fp16 requiere aproximadamente 3 GB de VRAM y en cuantizacion 4 bits algo mas de 1 GB (valores orientativos, no confirmados por el autor).
- GPU recomendadas: el autor entrenó en una GPU Kaggle T4 (16 GB), por lo que una T4 resulta suficiente para entrenamiento e inferencia basicos; GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090 pueden alojar el modelo base completo con holo de capacidad.
- Si cabe en consumer GPU: no confirmado por el autor, pero por tamano de la base (1.500 millones de parametros) es esperable que quepa en GPUs de consumo con al menos 8 GB de VRAM usando fp16; la cuantizacion a 4 bits permitiria VRAM inferior.
- Opciones de despliegue: no declaradas; el repositorio es un adaptador PEFT que debe cargarse con la libreria peft junto al modelo base Qwen2.5-1.5B-Instruct. vLLM, llama.cpp, Ollama o TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Dentro de la propia familia SakThai (datos del autor, obtenidos de su model card y su leaderboard):

| Modelo | Tamano | Tipo | Estado | BFCL v3 AST | bench-v2 seleccion |
|---|---|---|---|---|---|
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos | Destacado | 86,5 % | 86,0 % |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | Recomendado | 65,6 % | 90,6 % |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | Edge | 47,6 % | 84,4 % |
| sakthai-context-1.5b-tools-sft-v3 (este) | 1.5B | Adaptador LoRA | Obsoleto | 61,38 % | 90,2 % |

Frente a v7 (la recomendacion actual del autor), este v3 queda por detras en BFCL AST (61,38 % frente a 65,6 %) y ligeramente por debajo en seleccion (90,2 % frente a 90,6 %). Frente al modelo de 3B, hay una diferencia de mas de 25 puntos en BFCL AST a favor del 3B. No se dispone de comparativas con modelos externos de Qwen, Llama, Mistral o de la familia Berkeley Function-Calling, por lo que no se incluyen en esta comparativa.

## Limitaciones y advertencias

- Modelo marcado como obsoleto por el autor: recomienda usar sakthai-context-1.5b-tools-sft-v7 en su lugar.
- El rendimiento en argumentos estrictos es bajo (31,7 % en bench-v2 strict, 61,38 % en BFCL AST): la generacion de argumentos exactos sigue siendo limitada en modelos de 1.500 millones.
- Solo soporta ingles: no se ha verificado ni entrenado para otros idiomas.
- Dado que es un adaptador LoRA, requiere descargar por separado el modelo base Qwen2.5-1.5B-Instruct y la libreria peft para su uso.
- Riesgo de alucinacion en tool calling: seleccionar herramientas inexistentes o invocar con argumentos incorrectos es plausible, especialmente fuera de las herramientas vistas en entrenamiento.
- No se declara longitud de contexto nativa: la entrenamiento se realizo con 1024 tokens de secuencia, y el autor no especifica si el contexto 32K de Qwen2.5 se mantiene operativo tras el ajuste.
- Licencia Apache 2.0: permite uso comercial, pero es conveniente revisar la licencia del modelo base (Qwen2.5-1.5B-Instruct, tambien Apache 2.0).
- Los benchmarks declarados por el autor no estan verificados externamente (verificado: false en el model-index).
- No se han publicado parametros de cuantizacion de inferencia ni recomendaciones de despliegue (vLLM, GGUF, etc.), lo que limita el uso directo en entornos de produccion sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v3
- Modelo recomendado por el autor: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo de 3B (flagship de la familia): https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo de 0,5B (edge): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Ranking SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del autor: https://huggingface.co/Nanthasit
