# Lemonbuds/T-Inkling2-Mini-CPU-LLMs

## Resumen

T-Inkling2-Mini-CPU-LLMs es una conversión del modelo T-Inkling2-Mini de TernaryNet (a su vez una cuantización ternaria de Inkling 2 Mini, de Thinking Machines) preparada por Lemonbuds para su motor de inferencia CPU-LLMs, un runtime en C++ con interfaz en Python pensado para generar texto en procesadores sin tarjeta gráfica. La ficha corresponde a una redistribución: no se ha entrenado ningún modelo nuevo, sino que se ha reorganizado el diseño de memoria de los pesos y se han redondeado las matrices auxiliares para que un motor específico pueda leerlos.

El modelo es de arquitectura MoE con pesos ternarios, ventana de contexto de hasta 131.072 tokens y decodificación especulativa mediante un drafter denominado Inkling-2-Mini-DFlash2. El repositorio ocupa 8,1 GB y el modelo se carga en 9,2 GB de RAM con 16.384 tokens de contexto y en 12 GB con 128K, lo que permite ejecutarlo en servidores x86 con AVX2 (y más rápido con AMX) o en Apple Silicon. Es relevante ahora porque demuestra inferencia de un MoE ternario de contexto largo a velocidad utilizable en CPU: entre 28 y 48 tokens/s en un servidor de cuatro núcleos virtuales según la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pesos ternarios; no se especifica el número de capas ni de expertos |
| Parametros totales | No disponible (el repo pesa 8,1 GB en formato propio) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 131.072 tokens configurable; 16.384 por defecto |
| Tipos de cuantizacion | Ternaria (valores de tres y cinco niveles) para expertos, atención, matriz de salida y embeddings; matrices auxiliares (distancias, sinks y bucles) a 8 bits con escala cada 32 pesos; drafter a 5 y 8 bits; claves y valores antiguos a 4 bits en contexto de 128K |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propio del motor CPU-LLMs (no es GGUF ni safetensors legibles por llama.cpp o transformers) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE en pesos ternarios, derivado por TernaryNet del Inkling 2 Mini de Thinking Machines. En esta versión, los expertos, la atención, la matriz de salida y los embeddings conservan los valores del archivo de TernaryNet y solo cambia su orden en memoria. Las matrices pequeñas de distancias, sinks y loops (51 millones de números, que en el archivo original figuran a 16 o 32 bits) se redondean a 8 bits con una escala por cada 32 pesos. El drafter especulativo se cuantiza de 16 a 5 y 8 bits; según el autor, esto afecta a la velocidad y no a las palabras generadas, porque el modelo verifica cada conjetura.

No se ha entrenado nada para esta conversión. El texto llama a LoopCD (`--contrast 0.3`) como método que "sus creadores midieron"; con 128K de contexto, las claves y valores más antiguos se leen a 4 bits. Frente a un cálculo directo en 32 bits desde el archivo de TernaryNet, la divergencia KL del motor se sitúa entre 0,0002 y 0,0014. El autor indica además que la parte de imagen del modelo original no está incluida: esta versión es solo de texto.

## Capacidades

- Generación de texto en inglés, con prosa y código.
- Modo de razonamiento configurable (`--effort 0.9`), con pensamientos de hasta 28.000 tokens y respuestas que promedian 13.963 tokens.
- Programa en lenguajes de programación cuando se le da tiempo: 31 de 40 problemas de LiveCodeBench v6 con razonamiento largo.
- Resolución de problemas matemáticos y de conocimiento científico con razonamiento activado (AIME 2026, GPQA Diamond, MMLU-Pro).
- Comprensión de documentos largos: 24 de 24 y 26 de 26 preguntas acertadas sobre un documento de 131.977 tokens.
- Decodificación especulativa con drafter dedicado (Inkling-2-Mini-DFlash2), lo que acelera la generación.
- Ejecución en CPU: x86 con AVX2 (desde 2013), más rápida con AVX-512 y AMX (Sapphire Rapids o posterior), y Macs con procesador Apple.
- No soporta visión ni tool calling; no se documenta function calling.

## Casos de uso

- Resumen y preguntas respuestas sobre documentos largos: el modelo responde preguntas sobre un texto de 131.977 tokens con 24/24 y 26/26 aciertos, lo que permite analizar informes extensos sin trocear.
- Autocompletado de código en entornos sin GPU: en un servidor de cuatro núcleos virtuales alcanza 46-48 tokens/s en código y resuelve tareas simples de programación sin razonamiento largo.
- Generación de código con razonamiento en servidores CPU: con `--effort 0.9` resuelve 31 de 40 problemas de LiveCodeBench v6, útil para entornos de integración donde no hay acelerador gráfico.
- Análisis de código fuente completo: con contexto de 128K y decodificación especulativa, puede leer repositorios medianos y responder sobre ellos.
- Asistencia conversacional de un solo usuario en servidor: 28-29 tokens/s en prosa con cuatro núcleos virtuales, y 32-33 en un M1 Max, suficiente para chat interactivo.
- Procesamiento por lotes en Apple Silicon: el motor funciona en Macs con procesador Apple con 176-186 tokens/s en lectura de texto y 8 hilos concurrentes.
- Educación y prototipado de razonamiento matemático: 96,7% en AIME 2026 y 90,0% en GPQA Diamond con razonamiento y LoopCD activados.
- Despliegue en servidores heredados: jerarquía de rendimiento documentada para AVX-512 sin AMX y solo AVX2, útil para entornos con hardware limitado.

## Benchmarks y rendimiento

Comparativa reportada por TernaryNet y mediciones locales del autor (entre paréntesis, comparación con el original Inkling 2 Mini):

| Test | T-Inkling2-Mini | Inkling 2 Mini | Medido aquí |
|---|---:|---:|---:|
| HumanEval+ | 90,85 | 94,66 | 81,7 sin razonamiento |
| MBPP+ | 73,08 | 76,39 | 70,9 sin razonamiento; 69,6 sin LoopCD |
| LiveCodeBench v6 | 80,00 | 81,14 | 77,5 sin LoopCD; 31/40 con razonamiento |
| GPQA Diamond | 85,23 | 87,12 | 90,0 (50 de 198 preguntas) |
| AIME 2026 | 96,46 | 97,92 | 96,7 (30 de 30, una vez) |
| IFBench | 70,33 | 73,33 | No disponible |
| Media de 17 tests | 82,92 | 84,68 | No disponible |

Rendimiento adicional indicado: MMLU-Pro 54/70 (77,1%) con razonamiento; 24/24 y 26/26 preguntas sobre documento de 131.977 tokens; con contexto de 131.072 tokens, 23,7 tokens/s en prosa y 42,4 en código. Velocidades en servidor de 4 núcleos virtuales: 28-29 tokens/s en prosa, 46-48 en código, 226-236 tokens/s leyendo texto; con AVX-512 sin AMX: 30,7 / 42,3 / 105; solo AVX2: 20,0 / 28,2 / 50. En Apple M1 Max con 8 hilos: 32-33 en prosa, 43-45 en código, 176-186 en lectura.

## Requisitos de hardware

- RAM: 9,2 GB con contexto de 16.384 tokens; 12 GB con 128K. Descarga de 8,1 GB.
- CPU x86: Linux con AVX2 en cualquier procesador desde 2013; el mayor rendimiento requiere AVX-512 y AMX (Sapphire Rapids o posterior). Un servidor de 4 núcleos virtuales en AVX2 rinde 20,0 / 28,2 / 50 tokens/s (prosa / código / lectura).
- Apple Silicon: funciona en Macs con procesador Apple; M1 Max con 8 hilos da 32-33 tokens/s en prosa.
- No cabe en GPU consumer por diseño: el motor es exclusivamente CPU; no se ha documentado uso en RTX 4090, A100 o H100.
- Despliegue: solo con el motor CPU-LLMs (C++ y Python 3.9+, g++ 13 o posterior). **No es compatible con llama.cpp ni con transformers.** Los archivos de TernaryNet (GGUF) son la alternativa para esas herramientas.
- Hilos: el motor se compila para 4 hilos; `-DTHREADS=8` para 8.
- Latencia: un problema de AIME 2026 con razonamiento tarda 7,6 minutos; una pregunta de GPQA Diamond, 8,5 minutos; respuestas de razonamiento largo promedian 13.963 tokens y 11 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| T-Inkling2-Mini-CPU-LLMs | No disponible (8,1 GB repo) | Hasta 131.072 | Apache 2.0 | Hugging Face (este repo) |
| T-Inkling2-Mini (GGUF, TernaryNet) | No disponible | No disponible | No disponible | Hugging Face |
| Inkling 2 Mini (Thinking Machines) | No disponible | No disponible | No disponible | Hugging Face |
| Lemon Drop 30B-3bit (Lemonbuds) | 30.000 millones | No disponible | No disponible | Hugging Face |

En los benchmarks comunes, Inkling 2 Mini supera a T-Inkling2-Mini en HumanEval+ (94,66 frente a 90,85), MBPP+ (76,39 frente a 73,08), LiveCodeBench v6 (81,14 frente a 80,00), GPQA Diamond (87,12 frente a 85,23), AIME 2026 (97,92 frente a 96,46) e IFBench (73,33 frente a 70,33); la media de 17 tests es 84,68 frente a 82,92. En LiveCodeBench v6 con razonamiento, Lemon Drop 30B-3bit resuelve 33 problemas frente a los 31 de T-Inkling2-Mini.

## Limitaciones y advertencias

- No es compatible con llama.cpp ni con transformers; solo el motor CPU-LLMs lee estos archivos. Cualquier otro uso debe descargar el GGUF de TernaryNet.
- Es una redistribución no autorizada por los creadores originales; el autor lo declara explícitamente.
- La trama de historias largas pierde el hilo, aunque las frases individuales sean correctas.
- En tareas de código sin razonamiento el rendimiento es bajo: 1 de 8 tareas resueltas sin pensamiento y 2 de 8 en una ejecución posterior.
- Solo inglés; la parte de imagen del modelo original no está incluida.
- Los resultados de AIME 2026, GPQA Diamond y MMLU-Pro corresponden a subconjuntos parciales (30, 50 y 70 preguntas respectivamente) con intervalos de confianza amplios (83-99, 79-96, 66-85), por lo que su interpretación es orientativa.
- Con contexto de 128K, la compresión de claves y valores antiguos a 4 bits aumenta la pérdida en código en 0,0073 ± 0,0010 (sin pérdida medible en prosa).
- Riesgo de alucinación no evaluado explícitamente en la información disponible; el autor documenta aciertos pero no tasas de falsos positivos.
- Licencia Apache 2.0 del repositorio; no se documentan restricciones adicionales para uso comercial.
- No se documentan tiempos de compilación, dependencias más allá de numpy, tokenizers y huggingface_hub, ni soporte para Windows.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/T-Inkling2-Mini-CPU-LLMs
- Modelo base GGUF: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary
- Documentación técnica del motor: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary#how-the-engines-work
- Resultados comparados: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Conjunto de benchmarks: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Archivo GGUF alternativo de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Lemon Drop 30B-3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
