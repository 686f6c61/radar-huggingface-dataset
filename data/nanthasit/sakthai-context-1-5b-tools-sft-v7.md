# Nanthasit/sakthai-context-1.5b-tools-sft-v7

## Resumen

SakThai Context 1.5B Tools SFT v7 es un adaptador LoRA (PEFT) para llamada a funciones construido sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Nanthasit dentro de la familia SakThai (House of Sak). El problema que aborda es el de seleccionar correctamente herramientas y emitir argumentos en formato JSON, incluyendo llamadas en paralelo de dos y tres funciones con valores copiados exactamente y presencia de distracciones. La versión v7 se entrenó sobre el dataset Nanthasit/sakthai-cycle-suite-v1 en su versión 1.7.0, que añade 500 filas de `parallel_args_exact`.

Es relevante porque demuestra que un modelo de 1,5B parámetros puede alcanzar un 88,44 % de selección macro en BFCL v3 Non-Live y un 65,62 % en AST Non-Live, un resultado poco habitual en esa escala de parámetros, con una licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB por tratarse solo de los pesos del adaptador. El idioma declarado es únicamente inglés y el contexto heredado del modelo base no aparece documentado en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen2.5, adaptado mediante LoRA/QLoRA sobre Qwen/Qwen2.5-1.5B-Instruct |
| Parámetros totales | 1,5B en el modelo base (el adaptador LoRA r=16 añade un número no especificado de parámetros) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | Entrenamiento con QLoRA en 4-bit NF4; el adaptador se publica en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT, librería peft) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (rsLoRA, QLoRA en 4-bit NF4) aplicado sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de 1,5B parámetros. El entrenamiento se realizó con TRL y supervisión fina (SFT) sobre el dataset Nanthasit/sakthai-cycle-suite-v1 v1.7.0, que incorpora un bloque `parallel_args_exact` de 500 filas con llamadas paralelas de dos o tres funciones, valores de argumento copiados de forma exacta y distracciones. La configuración declarada es: una sola GPU Kaggle T4, precisión fp16, batch size 1x16, longitud de secuencia 1024, 2 epochs, paralelismo ×2 y learning rate 2e-4.

Se ejecutaron 729 pasos durante 4 h 03 min, con train_loss final de 0,774, precisión de token en evaluación de 0,881, cero valores NaN y cero fugas detectadas (leak-checked). No se documentan fases de RLHF ni DPO, ni innovaciones como decodificación especulativa o atención lineal. La métrica de bench-v2 pasa de 88,8 a 90,6 en selección y la de BFCL AST de 57,8 a 65,6 (+7,8 puntos porcentuales) respecto a la versión v6 del mismo autor.

## Capacidades

- Generación de texto instructiva y conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Llamada a herramientas (tool calling): selección de función y generación de argumentos en formato estructurado.
- Llamadas en paralelo de dos y tres funciones con valores de argumento copiados exactamente, gracias al bloque `parallel_args_exact`.
- Gestión de herramientas distractoras y preguntas sin llamada (irrelevancia), con un resultado declarado del 72,5 % en esa subcategoría.
- Razonamiento de varios pasos limitado al ámbito de selección y encadenado de herramientas dentro de una única petición.
- Sigue el chat template de Qwen2.5 para mensajes de sistema, usuario, asistente y resultado de herramienta.
- No se declaran capacidades de visión, audio, modo pensamiento ni generación de código general fuera del contexto de argumentos de función.

## Casos de uso

- Selección de herramientas en asistentes de API: con un catálogo de funciones definido en el mensaje de sistema, el modelo elige la función correcta (88,44 % de selección macro en BFCL v3 Non-Live) y emite los argumentos en JSON; encaja en backend de agentes con latencia baja por el tamaño de 1,5B.
- Ejecución paralela de consultas en orquestadores: para peticiones del tipo "consulta el tiempo en dos ciudades y reserva restaurante", el modelo produce dos o tres llamadas simultáneas con argumentos exactos, lo que reduce el número de turnos en pipelines de agentes.
- Despliegue en el borde o en contenedores pequeños: al cargarse sobre el base en 4 bits, cabe en GPUs de consumo y en instancias CPU con llama.cpp tras fusionar el adaptador, útil para asistentes de dispositivo con presupuesto de memoria inferior a 2 GB.
- Enrutado de intenciones en sistemas de microservicios: el modelo decide si la petición del usuario requiere llamar a una función, con cuál y con qué parámetros, antes de delega en el servicio; su tamaño permite servirlo con alta concurrencia en una sola GPU.
- Evaluación y comparación de modelos en investigación: sirve como referencia de 1,5B en BFCL v3 con puntuaciones publicadas y verificables en el espacio de leaderboard del autor, útil para fijar líneas base de tool calling a pequeña escala.
- Generación de datos sintéticos de llamadas a funciones: al reproducir correctamente llamadas en paralelo con distracciones, puede emplearse para etiquetar o ampliar conjuntos de entrenamiento de otros modelos mayores.
- Punto de partida para ajuste fino específico de dominio: al ser un adaptador LoRA pequeño (0,1 GB de repo), se puede combinar o sustituir por otro adaptador sobre el mismo Qwen2.5-1.5B-Instruct sin recargar el modelo base.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente). Los datos de bench-v2 y BFCL corresponden al identificador de modelo `sakthai-context-1.5b-tools-sft-v5` en el model-index de la model card, mientras que la descripción del repositorio se refiere a la versión v7; esta discrepancia de nomenclatura se mantiene tal como aparece en la información proporcionada.

| Benchmark | Métrica | Valor |
|---|---|---|
| SakThai Bench v2 (500) | Overall Selection | 90,6 % |
| SakThai Bench v2 (500) | Overall Strict | 32,3 % |
| SakThai Bench v2 (500) | Partial | 48,0 % |
| SakThai Bench v2 (500) | Held-Out Tools (n=41) | 90,2 % |
| SakThai Bench v2 (500) | Degeneraciones | 0 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection (macro) | 88,44 % |
| BFCL v3 Non-Live (n=1240) | Non-Live AST (macro) | 65,62 % |
| BFCL v3 Non-Live (n=1240) | Overall AST (micro) | 69,03 % |
| BFCL irrelevance | Score declarado | 72,5 % (el autor advierte que probablemente esté inflado) |

Comparación con versiones anteriores del mismo autor, según la propia model card:

| Modelo | BFCL v3 AST | bench-v2 selection | bench-v2 strict |
|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v7 (este modelo) | 65,6 % | 90,6 % | 32,3 % |
| sakthai-context-1.5b-v6 | 57,8 % | 88,8 % | No disponible |
| sakthai-context-3b-merged-v8.1 | 86,5 % | 86,0 % | 30,3 % |
| sakthai-context-0.5b-merged-v8 | 47,6 % | 84,4 % | No disponible |

## Requisitos de hardware

- VRAM estimada: con el adaptador cargado sobre el base en fp16, unos 3,1 GB de pesos (1,5B × 2 bytes) más activaciones; cargando el base en 4-bit NF4, alrededor de 1 GB de pesos, por lo que el pico de memoria en inferencia se mantiene por debajo de 2 GB en configuraciones cortas de secuencia.
- GPU de entrenamiento declarada: una única Kaggle T4 con fp16 y QLoRA 4-bit.
- GPU recomendadas para inferencia: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 3060), T4 y L4 para servicios, y A100/H100 solo si se busca escalar por concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 24 GB y tarjetas equivalentes; también en Apple Silicon mediante llama.cpp tras fusionar el adaptador.
- Opciones de despliegue: el adaptador requiere PEFT (transformers + peft); para vLLM, TGI, Ollama o llama.cpp hay que fusionar primero el LoRA y convertir a safetensors completos o GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.
- Disco: 0,1 GB de repositorio solo con los pesos del adaptador, más el modelo base Qwen2.5-1.5B-Instruct.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | BFCL v3 AST | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | LoRA sobre Qwen2.5-1.5B | No disponible | 65,62 % (non-live macro) | Apache 2.0 | Adaptador PEFT en HF |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | No disponible | 86,5 % | No disponible en la información | HF |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos | No disponible | 47,6 % | No disponible en la información | HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | Pesos completos | No detallado en la información | No disponible | No indicado en la información | HF |

## Limitaciones y advertencias

- El autor advierte que la puntuación de irrelevancia de BFCL (72,5 %) probablemente esté inflada: el dataset de entrenamiento v1.7.0 incluye en su pista `irrelevance_near_miss` 19 nombres de herramientas extraídos de funciones de BFCL v3, 15 de ellos presentes solo en las pruebas de irrelevancia, y 92 preguntas muy parecidas a prompts de BFCL. Debe leerse como cota superior hasta medirse con una pista descontaminada; AST, bench-v2 y held-out no se ven afectados según el autor.
- Todos los resultados están declarados por el autor y figuran como no verificados en el model-index.
- El model-index referencia el nombre `sakthai-context-1.5b-tools-sft-v5` mientras que el repositorio corresponde a la versión v7; conviene confirmar a qué versión exacta corresponden las cifras.
- El Overall Strict de bench-v2 es bajo (32,3 %), lo que indica que, aunque la selección de herramienta sea alta, el cumplimiento estricto de formato y argumentos falla en dos de cada tres casos.
- El modelo solo está entrenado y etiquetado en inglés; el soporte de otros idiomas no está garantizado y el rendimiento fuera del inglés no está medido.
- El repositorio contiene únicamente un adaptador LoRA, no pesos completos: su uso requiere descargar Qwen2.5-1.5B-Instruct y disponer de PEFT, o fusionar el adaptador antes de desplegar en runtimes que no soportan LoRA.
- No se documenta la longitud de contexto efectiva del adaptador ni el comportamiento con prompts por encima de la secuencia de entrenamiento de 1024 tokens.
- Licencia Apache 2.0, permisiva para uso comercial, pero hereda cualquier restricción del modelo base Qwen2.5-1.5B-Instruct.
- Riesgo de alucinación de nombres de funciones o de argumentos inventados fuera del dominio del dataset de entrenamiento; el rendimiento más allá del conjunto de herramientas visto en entrenamiento solo está medido en la subpista held-out de 41 herramientas.

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Leaderboard SakThai: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Modelo hermano 3B mergido v8.1: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
- Modelo hermano 0.5B mergido v8: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Perfil del autor: https://huggingface.co/Nanthasit
- Berkeley Function Calling Leaderboard (dataset de evaluación referenciado): gorilla-llm/Berkeley-Function-Calling-Leaderboard
