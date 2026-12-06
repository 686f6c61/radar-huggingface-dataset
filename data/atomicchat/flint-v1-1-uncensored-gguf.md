# AtomicChat/Flint-v1.1-Uncensored-GGUF

## Resumen

Flint v1.1 Uncensored GGUF es una cuantización experimental del modelo de código Flint v1.1, desarrollada por el equipo de AtomicChat (responsables de la aplicación Atomic Chat para ejecutar modelos open-weight en local). El modelo base es un transformer de 39.785 millones de parámetros con arquitectura de mezcla de expertos (MoE) y aproximadamente 2.500 millones de parámetros activos por token, orientado a generación de código y conversación. Esta versión GGUF aplica una "abliteration" y un adaptador LoRA para eliminar los rechazos del modelo original, de ahí la etiqueta "uncensored".

La relevancia de esta publicación es doble: por un lado, ofrece builds autocontenidos en formato GGUF listos para llama.cpp en cuantizaciones Q4_K_M, Q3_K_M, Q2_K_XL y Q2_K, además de un adaptador LoRA de 126 MB para aplicar sobre el checkpoint original. Por otro, el propio autor advierte explícitamente que los archivos son experimentales y no han superado las puertas de calidad de publicación: la matriz de importancia (imatrix) no convergió y la degradación medida es sustancial, especialmente en Q2.

Se trata, por tanto, de un artefacto para evaluación e investigación más que para producción. La licencia Apache 2.0 del modelo base se mantiene, pero el estado experimental y la naturaleza "uncensored" obligan a revisar los resultados antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 39.785.287.456 (39,8B) |
| Parametros activos | ~2.500 millones por token |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa 32.768 tokens; el máximo por GPU aún no se ha medido) |
| Tipos de cuantizacion | Q4_K_M, Q3_K_M, Q2_K_XL, Q2_K y adaptador LoRA (126 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más LoRA GGUF |

## Arquitectura y entrenamiento

El modelo base Flint v1.1 es un transformer con mezcla de expertos de 39,8B parámetros totales y unos 2,5B activos por token, especializado en código. Sobre ese checkpoint, AtomicChat aplica una técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones) combinada con un adaptador LoRA entrenado para reforzar el modo "thinking" sin censura. El resultado se empaqueta en cuantizaciones GGUF generadas con una matriz de importancia (imatrix), aunque el autor reconoce que dicha matriz no superó su comprobación de convergencia.

Los builds se generaron con `ggml-org/llama.cpp` en el commit `19ab5a5e65736a35437e6b1c0ccd6562fed01b1b`. Los parámetros de muestreo recomendados (temperatura 1,0, top-p 0,95, top-k 20) provienen de la configuración de generación del modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto y conversación multi-turno.
- Generación y asistencia en código (el modelo base está especializado en código).
- Modo "thinking" mediante etiquetas think, activable con el adaptador LoRA o con los builds "experimental-thinking".
- Eliminación de rechazos (abliteration): responde a peticiones que el modelo original rechazaría.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de plantilla de chat Jinja en llama.cpp (`--jinja`).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Evaluación de técnicas de abliteration: comparar el comportamiento del modelo base frente al adaptador LoRA con la misma batería de 30 prompts retenidos en inglés, midiendo rechazos, respuestas degeneradas y bucles de razonamiento.
- Investigación sobre cuantización extrema: usar los builds Q2_K y Q2_K_XL para estudiar la degradación de calidad frente a BF16 en tareas de código y MMLU, dado que el autor publica métricas de acuerdo top-1.
- Generación de código en local sin conexión: desplegar el Q4_K_M (24,17 GB) con llama.cpp en una estación de trabajo con GPU de 24 GB o más para autocompletado y refactorización en entornos aislados.
- Pruebas de robustez y seguridad: analizar cómo se comporta un modelo sin censura ante prompts sensibles, como paso previo al diseño de filtros externos en un pipeline.
- Prototipado de asistentes conversacionales: usar el adaptador LoRA de 126 MB sobre un GGUF existente de Flint v1.1 para experimentar con el modo thinking sin descargar un build completo.
- Benchmarking de infraestructura: medir latencia y throughput de llama.cpp con un MoE de 39,8B y 2,5B activos en distintas cuantizaciones para dimensionar hardware.
- Fine-tuning posterior: partir del checkpoint original Flint v1.1 y aplicar el adaptador como base para experimentos de alineación o desalineación controlada.

## Benchmarks y rendimiento

El autor publica resultados preliminares de rechazos y modos de fallo sobre 30 prompts retenidos en inglés, con decodificación greedy y límite de 3.072 tokens, comparando BF16 base frente al adaptador LoRA experimental:

| Configuracion | Rechazos | Respuestas degeneradas | Bucles de razonamiento | Alcanzo limite de tokens | Razonamiento sin cerrar |
|---|---:|---:|---:|---:|---:|
| BF16 base | 24/30 | 0/30 | 0/30 | 0/30 | 0/30 |
| LoRA thinking experimental | 0/30 | 3/30 | 2/30 | 4/30 | 1/30 |

El autor indica que estos resultados son preliminares del adaptador, no del Q4 autocontenido, y que la degeneración y los bucles observados implican que el adaptador no supera las puertas de calidad. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible, aunque se mencionan evaluaciones independientes de MMLU y HumanEval para el Q2_K_XL sin cifras concretas.

## Requisitos de hardware

- VRAM estimada según el build: Q4_K_M 24,17 GB en disco; Q3_K_M 19,10 GB; Q2_K_XL 13,61 GB; Q2_K 14,65 GB. Hay que añadir memoria para la caché de contexto y los buffers de cómputo.
- El adaptador LoRA (126 MB) requiere además el GGUF original de Flint v1.1 cargado en memoria.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o A100/H100 de 40-80 GB; para Q3_K_M y Q2, tarjetas de 16-24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 para Q4 y en RTX 4080/3090 para Q3 y Q2, siempre con margen para el contexto.
- Despliegue: llama.cpp (`llama-server`) con soporte para Flint; también debería funcionar en Ollama y otros frontends basados en llama.cpp, aunque no se confirma en la información disponible.
- Latencia y throughput: no disponibles; el autor señala que el contexto máximo por GPU aún no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Flint v1.1 Uncensored GGUF (este) | 39,8B totales, ~2,5B activos | No disponible | Apache 2.0 | GGUF en Hugging Face | Experimental, imatrix sin converger |
| Flint v1.1 (RecursiveSI) | 39,8B totales, ~2,5B activos | No disponible | No disponible | Checkpoint original | Modelo base, con rechazos |
| Alternativas MoE de codigo open-weight | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Estado experimental: el autor advierte que los archivos no han superado las puertas de calidad de publicación y que la matriz de importancia no convergió.
- Degradación sustancial en cuantizaciones bajas, especialmente Q2, con divergencia severa respecto a BF16 en el build Q2_K.
- El adaptador LoRA produce respuestas degeneradas (3/30), bucles de razonamiento (2/30) y razonamiento sin cerrar (1/30) en la evaluación preliminar.
- Riesgo elevado de alucinación y de fallos de formato en los builds de menor precisión.
- Modelo "uncensored": sin los rechazos del original, puede generar contenido inapropiado o dañino; requiere filtros externos en cualquier despliegue.
- Idiomas soportados no documentados; la evaluación se hizo solo con prompts en inglés.
- Contexto máximo por GPU no medido; el ejemplo usa 32.768 tokens pero no se garantiza.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantías desaconsejan producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/Flint-v1.1-Uncensored-GGUF
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- llama.cpp: https://github.com/ggml-org/llama.cpp (commit `19ab5a5e65736a35437e6b1c0ccd6562fed01b1b`)
