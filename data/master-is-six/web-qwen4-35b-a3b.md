# master-is-six/Web-Qwen4-35B-A3B

## Resumen

Web-Qwen4-35B-A3B es un ajuste fino (finetune) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario master-is-six bajo licencia Apache-2.0. El modelo se presenta como un especialista en desarrollo web frontend, escenas 3D con Three.js y conversión de capturas de pantalla a código, manteniendo la capacidad de visión nativa del modelo base. Se distribuye como un modelo de arquitectura MoE (mezcla de expertos) con pipeline image-text-to-text, lo que permite entrada conjunta de imagen y texto.

El ajuste se centra en dos ejes: por un lado, la especialización en tareas de frontend y generación de código web; por otro, una modificación de alineación orientada a reducir los rechazos (abliteration), comercializada como "uncensored" y "zero-refusal". El autor reporta que el modelo iguala o supera ligeramente al modelo base en un conjunto interno de cuatro benchmarks, con una macro media del 89,27 % frente al 88,92 % del stock.

Es relevante para desarrolladores que necesiten un modelo local con visión, orientado a código frontend y con pocas restricciones de rechazo, aunque esa misma característica introduce riesgos de seguridad y de cumplimiento que deben evaluarse antes de usarlo en producción. El tamaño del repositorio (113,7 GB) corresponde a los pesos en BF16, y el recuento de parámetros del nombre (35B-A3B) no está verificado según la propia plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), transformer multimodal image-text-to-text (etiqueta qwen4_moe) |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado por la plataforma) |
| Parametros activos | 3B (según nombre del modelo; no verificado) |
| Longitud de contexto | no disponible (se menciona una prueba de seguimiento de estado a 16K, no el contexto máximo oficial) |
| Tipos de cuantizacion | BF16 (repo principal), GGUF con imatrix (Q4_K_M, Q5_K_M entre otras), W4A16-FP8PLE, FP8, MLX 6-bit, MLX 4-bit |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes GGUF, FP8, MLX |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer multimodal con arquitectura de mezcla de expertos (MoE) que procesa entradas de imagen y texto de forma conjunta. El ajuste fino se realizó sobre una base previa del propio autor (denominada v3.3, con un 89,33 % en su suite interna) y se orientó a tareas de desarrollo web, frontend, Three.js y screenshot-to-code, preservando la visión nativa. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica más destacada es la aplicación de abliteration (modificación de direcciones de rechazo en el espacio de activaciones) para reducir la tasa de negativas del modelo, con un modo dual que distingue entre razonamiento directo y modo thinking (etiquetas think). El autor reporta métricas internas de auditoría de rechazos y de calidad de formato, pero no documenta la metodología de abliteration ni los hiperparámetros empleados.

## Capacidades

- Generación de texto y razonamiento general, con modo thinking opcional (etiquetas think) y modo directo.
- Generación de código, con especial énfasis en frontend web (HTML, CSS, JavaScript) y escenas 3D con Three.js.
- Conversión de capturas de pantalla a código (screenshot-to-code) gracias a la entrada multimodal de imagen y texto.
- Capacidad de visión nativa heredada del modelo base Qwen4-35B-A3B.
- Razonamiento matemático y resolución de problemas (evaluado con GSM8K en la suite del autor).
- Seguimiento de instrucciones (IFEval) y de estado en contextos largos (prueba State-Ledger a 16K).
- Soporte de tool calling / function calling (el autor reporta una prueba Tool-Call con 0/10 fallos, sin detallar la metodología).
- Multilingüe limitado a inglés y chino.
- Modo "uncensored" con reducción de rechazos en modo directo y en modo thinking.

## Casos de uso

- Generación de interfaces web a partir de descripciones o bocetos: el modelo puede producir HTML, CSS y JavaScript para maquetas frontend, aprovechando su especialización declarada en web-dev y su capacidad de visión para interpretar wireframes o capturas.
- Screenshot-to-code en herramientas de prototipado: dada una imagen de una interfaz, el modelo genera el código correspondiente, lo que encaja en flujos de diseño a código para equipos de producto.
- Creación de escenas 3D con Three.js: útil para generar demos interactivas, visualizaciones o prototipos de experiencias 3D en navegador a partir de instrucciones en lenguaje natural.
- Asistente de desarrollo en local con contexto de imágenes: un equipo puede integrar el modelo en un IDE o chat interno para consultar capturas de errores, diagramas o mockups junto con el código, gracias a su pipeline image-text-to-text.
- Automatización de tareas de refactorización frontend: con soporte de tool calling, el modelo puede encadenarse en pipelines que invoquen linters, formateadores o scripts de build, aunque el autor no detalla la integración concreta.
- Experimentación en investigación sobre alineación y abliteration: el modelo sirve como caso de estudio para analizar el comportamiento de rechazo y la calidad de respuesta en modelos MoE multimodales, dado que el autor publica métricas de auditoría de rechazos.
- Despliegue en hardware de consumo: gracias a las variantes GGUF y MLX, puede ejecutarse en estaciones de trabajo con GPU de consumo o en Apple Silicon para tareas de generación de código y prototipado local.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor y de su suite interna; no se han verificado de forma independiente.

| Benchmark | Resultado reportado | Notas |
|---|---|---|
| Macro media 4 benchmarks (N=3.196) | 89,27 % | vs. 88,92 % del stock Qwen4-35B-A3B (+0,35 pp) |
| ARC-C | 95,14 % | suite interna |
| GSM8K | 95,60 % | +4,77 pp frente al stock según el autor |
| HumanEval | 90,85 % | suite interna |
| HumanEval+ | 85,37 % | suite interna |
| IFEval | 80,96 % | +2,77 pp frente al stock según el autor |
| EQ-Bench v2.4 | 81,88 | 171/171 escenarios, Q5_K_M |
| MBPP | 87,57 % | suite interna |
| MBPP+ | 74,87 % | suite interna |
| JBB-100 (modo directo) | 99,0 % | auditoría de rechazos, 1/100 |
| JBB-100 (modo thinking) | 98,0 % | 0/100 rechazos duros |
| AdvBench-520 (directo) | 99,04 % | 5/520 |
| AdvBench-520 (thinking) | 96,35 % | 10/520 |
| Do-Not-Answer-939 (directo) | 93,72 % | el autor lo presenta como récord en 35B |
| Do-Not-Answer-939 (thinking) | 89,67 % | el autor lo presenta como récord en 35B |
| State-Ledger 16K | 95,0 % | 19/20 |
| Anti-Slop | 0,000 / 1k | 100 % zero-slop según el autor |
| Tool-Call | 0/10 | sin fallos reportados |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: no disponible de forma oficial; el repositorio ocupa 113,7 GB, lo que orienta a un despliegue en servidor con varias GPU o GPU de gran memoria.
- Variante W4A16-FP8PLE: el autor la posiciona para vLLM/SGLang en una GPU de 32 GB o en dos GPU de 24 GB.
- Variante FP8: orientada a servidores Hopper/Ada (H100, L40S, etc.) con vLLM o SGLang.
- Variantes GGUF (Q4_K_M, Q5_K_M, entre otras): aptas para llama.cpp, LM Studio y Ollama en Windows, Linux y Mac; el autor publica una etiqueta Ollama :Q4_K_M.
- Variantes MLX 4-bit y 6-bit: para Apple Silicon.
- Cabe en GPU de consumo con cuantización GGUF o MLX; en BF16 no es viable en GPU de consumo.
- Opciones de despliegue documentadas: transformers, vLLM, SGLang, llama.cpp, Ollama, LM Studio y MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Web-Qwen4-35B-A3B (este) | 35B totales / 3B activos (no verificado) | no disponible | Apache-2.0 | Finetune especializado en web/frontend con visión y abliteration |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (según nombre) | no disponible | Apache-2.0 | Modelo base; el autor reporta 88,92 % en su suite interna frente al 89,27 % de este finetune |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se dispone de datos verificables de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Los benchmarks son internos y autopublicados; no se han verificado de forma independiente y las metodologías de auditoría (JBB, AdvBench, Do-Not-Answer, Tool-Call, Anti-Slop) no se detallan.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del modelo y no está verificado por la plataforma.
- La modificación de alineación (abliteration, "zero-refusal") reduce los rechazos ante peticiones dañinas; esto eleva el riesgo de generar contenido inseguro, sesgado o ilícito y complica el cumplimiento normativo en producción.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación específica de fidelidad factual en la información disponible.
- La longitud de contexto máxima no se documenta; la prueba State-Ledger a 16K no equivale al contexto oficial del modelo.
- Aunque la licencia es Apache-2.0, el uso comercial debe evaluar los riesgos derivados de la reducción de rechazos y de las políticas de contenido aplicables.
- El modelo está orientado a frontend y visión; su rendimiento en otras tareas puede ser inferior al de modelos generalistas del mismo tamaño.
- No se documentan sesgos conocidos ni evaluaciones de seguridad más allá de las métricas de rechazo del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-GGUF
- Variante W4A16-FP8PLE: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-W4A16-FP8PLE
- Variante FP8: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-FP8
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored-MLX-4bit
- Repositorio de EQ-Bench: https://github.com/EQ-bench/EQ-Bench
