# fesfes1/T-Qwen4-35B-A3B-GGUF

## Resumen

T-Qwen4-35B-A3B-GGUF es una cuantización ternaria del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario fesfes1. Se trata de una versión comprimida a 2,10 bits por peso (9,21 GB de pesos núcleo) diseñada específicamente para llama.cpp, con el objetivo de reducir drásticamente el espacio en disco y memoria respecto al modelo original en BF16 (aproximadamente 70 GB) manteniendo una precisión competitiva.

El modelo emplea una arquitectura MoE (Mixture of Experts) con 56.376.973.696 parámetros de pesos completos según los metadatos del Hub, y los expertos enrutados se almacenan como pesos ternarios y de cinco niveles en formatos empaquetados exactos, ejecutados mediante el fork de llama.cpp de TernaryNet. La relevancia de esta publicación radica en que demuestra que una cuantización agresiva a ~2,1 bits puede superar en precisión a alternativas como Unsloth UD-IQ1_S (misma huella de 9,25 GB) en un promedio de 6,0 puntos en seis benchmarks de razonamiento, código y conocimiento, además de ofrecer mayor velocidad de generación en las GPUs medidas.

La licencia es Apache 2.0 y el repositorio ocupa 31,9 GB en total. El modelo está orientado a conversación y es compatible con endpoints.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; expertos enrutados almacenados en formato ternario y de cinco niveles empaquetado |
| Parámetros totales | 56.376.973.696 (metadatos del Hub) |
| Parámetros activos | no disponible (el nombre del modelo indica 35B-A3B, pero no se detalla en la información proporcionada) |
| Longitud de contexto | no disponible (se mencionan salidas de hasta 262.144 tokens en los benchmarks, pero no la ventana de contexto de entrada) |
| Tipos de cuantización | Ternaria (2,10 bits por peso), expertos enrutados en formatos empaquetados ternarios y de cinco niveles; GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización del Qwen/Qwen4-35B-A3B original, que emplea una arquitectura MoE con 56,4 mil millones de parámetros totales. La innovación principal de esta versión es la representación de los expertos enrutados como pesos ternarios y de cinco niveles en formatos empaquetados exactos, lo que permite comprimir el modelo a 2,10 bits por peso (9,21 GB de pesos núcleo) frente a los aproximadamente 70 GB del original en BF16. La inferencia se realiza mediante el fork de llama.cpp de TernaryNet (rama `qwen4`, release `t-qwen4-v1-086ac61`), que incluye kernels específicos para estos formatos ternarios.

No se dispone de información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO) en la información proporcionada. La model card menciona que se utilizó una tabla de engramas común para todas las comparativas y que ciertos tensores (la cabeza de draft, la tabla de engramas y un pequeño peso de convolución) fueron reemplazados por los del modelo original; medido como divergencia KL respecto al original, el fichero es equivalente al evaluado en los benchmarks (+0,04 % en prompts de chat, instrucción y razonamiento; −0,18 % en texto de wiki, ambos dentro del ruido).

## Capacidades

- Generación de texto y razonamiento avanzado, con resultados destacados en benchmarks de matemáticas (AIME 2025, AIME 2026, HMMT February 2026, OlympiadBench) y ciencia (GPQA-Diamond).
- Generación de código, con resultados en LiveCodeBench v6, HumanEval+, MBPP+ y BigCodeBench.
- Seguimiento de instrucciones (IFEval, IFBench).
- Conocimiento general (MMLU-Pro, MMLU-Redux).
- Comprensión de documentos largos (LongBench v2), con prompts de hasta 128k tokens truncados a primeros y últimos 64k según los scripts oficiales de LongBench v2.
- Soporte de decodificación especulativa mediante una cabeza de draft (draft head), con aproximadamente un 85 % de tokens aceptados en la configuración medida.
- Capacidad de generar salidas de hasta 262.144 tokens (los benchmarks se ejecutaron con ese límite, continuando respuestas cortadas en su primer límite).
- No se menciona soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Razonamiento matemático y científico en entornos con recursos limitados: el modelo obtiene 78,3 en AIME 2025 y 81,9 en GPQA-Diamond, por lo que es adecuado para asistencia en problemas de competición y preguntas de nivel doctoral en GPUs de gama alta con solo 9,21 GB de pesos núcleo.
- Generación de código en producción: con 66,3 en LiveCodeBench v6 y 88,3 en HumanEval+, puede integrarse en pipelines de revisión y generación de código donde el presupuesto de VRAM sea reducido.
- Despliegue en GPUs de consumo y estaciones de trabajo: al ocupar 9,21 GB de pesos núcleo, cabe en GPUs como la RTX PRO 6000 y, presumiblemente, en GPUs de consumo con suficiente VRAM, aunque no se detallan mediciones en estas últimas.
- Evaluación comparativa de cuantizaciones: sirve como referencia para investigar el impacto de cuantizaciones ternarias frente a IQ1_S en modelos MoE, dado que la model card publica comparativas pareadas con errores estándar.
- Procesamiento de documentos largos: con LongBench v2 (61,6) y capacidad de generar hasta 262k tokens, es adecuado para tareas de resumen y pregunta-respuesta sobre documentos extensos, aunque con truncado a 128k en los prompts.
- Inferencia de alta velocidad en servidores: con 282 tokens/s de decodificación en H100 y 334 tokens/s con la cabeza de draft, es apto para servicios conversacionales de baja latencia.
- Investigación en decodificación especulativa: la cabeza de draft incluida (85 % de aceptación) permite estudiar y desplegar técnicas de aceleración en llama.cpp.

## Benchmarks y rendimiento

Precisión (hasta 262k tokens de salida; diferencias pareadas por pregunta con errores estándar entre paréntesis):

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|---|
| GPQA-Diamond | 4 | 81,9 | 77,1 | +4,8 (1,8) | 88,1 | −6,2 (1,5) |
| AIME 2025 | 8 | 78,3 | 61,7 | +16,7 (3,9) | 94,2 | −15,8 (4,5) |
| AIME 2026 | 8 | 77,1 | 70,4 | +6,7 (3,3) | 89,6 | −12,5 (4,2) |
| LiveCodeBench v6 | 1 | 66,3 | 54,9 | +11,4 (4,2) | 76,6 | −10,3 (3,9) |
| IFEval | 1 | 77,4 | 78,7 | −1,3 (2,1) | 81,2 | −3,7 (2,0) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 81,5 | 83,9 | −2,4 (1,0) | 87,3 | −5,8 (0,9) |
| Promedio de los 6 | | 77,1 | 71,1 | +6,0 (1,2) | 86,2 | −9,1 |

Con límite de salida de 32k tokens:

| Benchmark | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S | Original | vs original |
|---|---|---|---|---|---|
| GPQA-Diamond | 74,4 | 67,4 | +6,9 (2,0) | 83,5 | −9,1 (1,9) |
| AIME 2025 | 78,3 | 51,7 | +26,7 (4,7) | 91,3 | −12,9 (3,5) |
| AIME 2026 | 77,1 | 58,8 | +18,3 (4,0) | 85,0 | −7,9 (2,8) |
| LiveCodeBench v6 | 47,4 | 44,6 | +2,9 (3,3) | 57,7 | −10,3 (3,6) |
| IFEval | 77,1 | 78,0 | −0,9 (2,1) | 80,8 | −3,7 (2,0) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 80,6 | 82,0 | −1,4 (1,0) | 87,0 | −6,3 (0,9) |
| Promedio de los 6 | 72,5 | 63,8 | +8,7 (1,3) | 80,9 | −8,4 |

Benchmarks adicionales:

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|
| HumanEval+ | 4 | 88,3 | 81,6 | +6,7 (1,7) |
| MBPP+ | 4 | 71,1 | 66,5 | +4,6 (1,4) |
| IFBench | 2 | 40,5 | 38,5 | +2,0 (1,8) |
| MMLU-Redux | 1 | 90,1 | 90,4 | −0,4 (0,4) |
| Promedio de los 4 | | 72,5 | 69,2 | +3,2 |

Benchmarks más recientes:

| Benchmark | Muestras | T-Qwen4 | UD-IQ1_S | vs UD-IQ1_S |
|---|---|---|---|---|
| HMMT February 2026 | 8 | 85,6 | 68,2 | +17,4 (4,7) |
| OlympiadBench (matemáticas, inglés, respuesta abierta) | 1 | 90,3 | 83,5 | +6,9 (1,4) |
| LongBench v2 | 1 | 61,6 | 61,6 | 0,0 (1,8) |
| BigCodeBench (instruct) | 1 | 43,3 | 45,5 | −2,3 (1,4) |
| Promedio de los 4 | | 70,2 | 64,7 | +5,5 |

Velocidad (tokens por segundo; prompt y decodificación con `llama-bench`, prompt de 512 tokens y 128 generados; columna de draft head con un token de draft por paso, greedy, media de 5 prompts de 256 tokens generados):

| Dispositivo | Prompt: T-Qwen4 / UD-IQ1_S | Decode: T-Qwen4 / UD-IQ1_S | Con draft head: T-Qwen4 / UD-IQ1_S |
|---|---|---|---|
| NVIDIA RTX PRO 6000 | 8.610 / 5.939 | 286 / 201 | 382 / 256 |
| NVIDIA H100 | 6.700 / 4.525 | 282 / 178 | 334 / 216 |
| NVIDIA L40S | 5.876 / 4.409 | 185 / 138 | 238 / 181 |
| NVIDIA A100 (40 GB) | 3.493 / 2.680 | 165 / no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: 9,21 GB de pesos núcleo en cuantización ternaria (2,10 bits por peso). El repositorio completo ocupa 31,9 GB, por lo que el almacenamiento en disco debe contemplarse aparte.
- GPUs medidas en la model card: NVIDIA RTX PRO 6000, NVIDIA H100, NVIDIA L40S y NVIDIA A100 (40 GB).
- Cabe en GPU de consumo: no se proporcionan mediciones en GPUs de consumo; por el tamaño de pesos (9,21 GB) es plausible en GPUs con al menos 12 GB de VRAM, pero no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp mediante el fork de TernaryNet (rama `qwen4`, release `t-qwen4-v1-086ac61`); también se menciona `llama-server` para los benchmarks. No se confirma compatibilidad con vLLM, Ollama ni TGI.
- Latencia y throughput: 282 tokens/s de decodificación en H100 (334 con draft head), 286 tokens/s en RTX PRO 6000 (382 con draft head), 185 tokens/s en L40S (238 con draft head) y 165 tokens/s en A100 40 GB. En prompt, 6.700 tokens/s en H100 y 8.610 en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Pesos núcleo | Precisión media (6 benchmarks) | Precisión a 32k | Decode en H100 | Licencia |
|---|---|---|---|---|---|
| T-Qwen4-35B-A3B (esta ficha) | 9,21 GB (2,10 bits/peso) | 77,1 | 72,5 | 282 tokens/s | Apache 2.0 |
| Unsloth UD-IQ1_S | 9,25 GB | 71,1 | 63,8 | 178 tokens/s | no disponible en la información |
| Qwen4-35B-A3B original (BF16) | ~70 GB | 86,2 | 80,9 | no disponible | no disponible en la información |

T-Qwen4 supera a UD-IQ1_S en matemáticas, ciencia y la mayor parte de código, empata en LongBench v2 e IFEval (dentro del ruido) y queda ligeramente por detrás en MMLU-Pro (−2,4) y BigCodeBench (−2,3). Frente al original en BF16, pierde 9,1 puntos de media en los seis benchmarks, pero reduce el tamaño de pesos de ~70 GB a 9,21 GB.

## Limitaciones y advertencias

- La cuantización ternaria implica una pérdida de precisión respecto al original en BF16 de 9,1 puntos de media en los seis benchmarks principales (hasta 15,8 puntos en AIME 2025).
- El modelo requiere el fork de llama.cpp de TernaryNet (rama `qwen4`); no se confirma que funcione con llama.cpp oficial ni con otros motores como vLLM, Ollama o TGI.
- La cabeza de draft incluida fue reemplazada por Unsloth el 7 de diciembre de 2026; las velocidades con draft head publicadas usan la cabeza anterior, aunque en A100 la nueva midió lo mismo dentro del ruido.
- Los benchmarks se ejecutaron con los mismos pesos antes de reemplazar la cabeza de draft, la tabla de engramas y un pequeño peso de convolución por los del original; la divergencia KL medida respecto al original es equivalente dentro del ruido.
- HMMT February 2026 podría ser anterior al lanzamiento del modelo original, lo que afectaría a ambos ficheros por igual.
- LongBench v2 trunca los prompts de más de 128k tokens a los primeros y últimos 64k, según los scripts oficiales.
- El modelo está etiquetado como conversacional; no se documentan sesgos conocidos, riesgo de alucinación ni restricciones adicionales de licencia más allá de Apache 2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- No se dispone de información sobre idiomas soportados ni sobre el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/fesfes1/T-Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fork de llama.cpp de TernaryNet: no disponible (la model card menciona `TernaryNet/llama.cpp`, rama `qwen4`, release `t-qwen4-v1-086ac61`, pero no se proporciona URL)
