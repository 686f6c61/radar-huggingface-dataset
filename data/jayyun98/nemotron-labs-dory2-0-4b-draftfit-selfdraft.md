# jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft

## Resumen
SelfDraft es un borrador (draft model) especializado para decodificación especulativa del modelo NVIDIA Nemotron-Labs Dory2.0 4B, materializado en GGUF y publicado por el usuario jayyun98. El modelo aplica una sola iteración de su bucle recurrente ("one-loop draft") para proponer bloques de tokens que después verifica el modelo BF16 original de dos iteraciones. En pruebas con llama.cpp sobre Apple Silicon (M5 Pro) reporta 2,24× de throughput de decodificación y 88,36 % de aceptación de propuestas, con coincidencia exacta de los 5.120 token IDs en cinco prompts de código.

Es relevante porque la decodificación especulativa se ha convertido en la palanca práctica para acelerar modelos de razonamiento recurrente sin alterar su salida, y este paquete incluye el borrador a la vez que un clasificador aprendido que decide cuándo detener la especulación. El repositorio pesa 5,1 GB e incluye guías de integración para vLLM, SGLang y llama.cpp, lo que permite desplegarlo sobre el GGUF BF16 original.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (recurrent-depth); el borrador ejecuta un único bucle reutilizando 153 proyecciones precalculadas |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_0 (borrador, 2,43 GB) y Q4_K_M (borrador, 2,69 GB); modelo base BF16 |
| Idiomas soportados | Ingles |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp, vLLM, SGLang) |

## Arquitectura y entrenamiento
El borrador executa una sola iteración del bucle recurrente de Dory2.0 4B con pesos cuantizados. Como los ajustes del bucle son constantes, las 153 proyecciones asociadas se precalculan en tiempo de carga (`precompute.inc`), pero el estado recurrente se actualiza en cada paso. La verificación corre contra el modelo original BF16 de dos bucles, de modo que la distribución de salida no cambia cuando la verificación es exacta.

Sobre esa mecánica se añade un clasificador aprendido de 45 parámetros (`calibrator.json`) que utiliza 14 características extraídas de los 16 logits superiores para estimar la probabilidad de que cada propuesta coincida con el modelo original. Cuando la estimación acumulada cae por debajo de un umbral (0,70 en el driver independiente), se dispara la verificación de dos bucles; en generación directa de código se detiene además antes de añadir un candidato por debajo de 0,50. El entrenamiento se asocia a los datasets openai/gsm8k, sahil2801/CodeAlpaca-20k y tatsu-lab/alpaca; el número de tokens de entrenamiento, la composición exacta del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades
- Generación de código en Python, Rust, TypeScript, JavaScript y C++, evaluada con prompting de completado incondicional (greedy) en los benchmarks del autor.
- Decodificación especulativa autosuficiente: propone bloques de tokens y gestiona los umbrales de parada en función de la confianza estimada.
- Modo "thinking" activado mediante la plantilla de chat por defecto, con salidas que pueden incluir planificación extensa; en ese modo se obtuvieron coincidencias exactas frente al modelo original en 2.048 tokens.
- Integración con llama.cpp, vLLM y SGLang fruto de los adaptadores incluidos.
- Compatibilidad con endpoints y conversaciones multi-turno a través de la plataforma del Hub.
- No dispone de capacidades de visión, audio ni tool calling documentadas en la información disponible.

## Casos de uso
- Aceleración de servidores vLLM o SGLang: el paquete incluye un adaptador que gestiona la especulación dentro del servidor (`engines/serve.sh`), de forma que se obtiene mayor throughput de código en producción sin modificar las salidas respecto al modelo BF16.
- Despliegue local en Apple Silicon con llama.cpp: el borrador Q4_0 de 2,43 GB reduce el coste de decodificación en macOS con Metal, reportando 2,24× de throughput agregado sobre cinco tareas de código.
- Asistentes de completado de código en IDE o CI: la coincidencia exacta de los token IDs y la alta tasa de aceptación (88,36 %) permiten integrarlo en pipelines de generación de código manteniendo la fidelidad del modelo base.
- Investigación en decodificación especulativa: el repositorio incluye datos de entrenamiento del clasificador (`results/training.json`), curvas y procedimientos (`METHOD.md`) que permiten reproducir y diagnosticar el comportamiento del esquema a una sola iteración.
- Evaluación de cotas de latencia por tarea: dispone de resultados por prompt (Python, Rust, TypeScript, JavaScript y C++) con throughput, ratio de aceptación y repetitividad de n-gramas, lo que facilita estimar el rendimiento antes de integrar el borrador.
- Ajuste del propio mecanismo de especulación: el clasificador permite investigar umbrales de parada, y el autor documenta la sustitución de proyecciones y reutilizaciones de proyecciones como variable a optimizar en otras cargas.

## Benchmarks y rendimiento
**Modo thinking desactivado (llama.cpp, M5 Pro, greedy, 1.024 tokens por prompt, borrador Q4_0):**

| Prompt | Original 2 bucles (tok/s) | SelfDraft (tok/s) | Ratio | Aceptados por ronda | Aceptación |
|---|---:|---:|---:|---:|---:|
| Python parser | 8,19 | 19,61 | 2,39× | 7,46 | 89,14 % |
| Rust event bus | 14,22 | 34,52 | 2,43× | 10,38 | 97,49 % |
| TypeScript validation | 7,01 | 17,86 | 2,55× | 7,61 | 95,06 % |
| JavaScript CSV parser | 20,26 | 36,90 | 1,82× | 4,12 | 83,15 % |
| C++ path finder | 20,65 | 33,37 | 1,62× | 3,85 | 78,02 % |
| **Agregado (5 tareas)** | **11,55** | **25,90** | **2,24×** | **5,91** | **88,36 %** |
| Subconjunto menos repetitivo | 13,65 | 27,76 | 2,03× | 4,77 | 83,39 % |

**Modo thinking activado (Q4_K_M, 2.048 tokens):**

| Prompt | Original 2 bucles (tok/s) | SelfDraft (tok/s) | Ratio | Aceptados por ronda | Aceptación | Salidas exactas |
|---|---:|---:|---:|---:|---:|---:|
| Python | 8,32 | 27,93 | 3,36× | 3,06 | 80,08 % | 1/1 |
| Rust | 13,97 | 9,76 | 0,70× | 2,74 | 80,91 % | 1/1 |
| **Agregado** | **10,43** | **14,47** | **1,39×** | **2,89** | **80,49 %** | **2/2** |

Notas del autor: el verificador aceptó 4.379 de 4.956 propuestas en 741 rondas en modo sin thinking, y 1.522 de 1.891 en 526 rondas con thinking. La tarea Rust con thinking empeoró el rendimiento (0,70×) y provocó la repetición de 398 tokens tras una decisión ajustada; ese prompt se utilizó para diagnosticar el empate, no era un hold-out. Los resultados mostrados no incluyen puntuaciones tipo MMLU, GSM8K o HumanEval.

## Requisitos de hardware
- VRAM estimada: no disponible de forma directa en la información; en conjunto, el paquete de borrador ocupa 2,43 GB (Q4_0) o 2,69 GB (Q4_K_M) y el modelo base BF16 GGUF suma el resto hasta los 5,1 GB del repositorio.
- GPU recomendadas: CUDA para vLLM y SGLang en Linux, y Apple Silicon (Metal) para llama.cpp en macOS. Los datos reportados corresponden a un M5 Pro.
- Cabe en GPU de consumo: sí, el borrador GGUF Q4 (2,4–2,7 GB) cabe en GPUs de 8 GB junto al modelo base BF16 si se dispone de VRAM suficiente para ambas piezas (no se especifica desglose exacto).
- Opciones de despliegue: llama.cpp (thinking off/on), vLLM, SGLang, y servidores mediante `engines/serve.sh`.
- Latencia y throughput: 25,90 tok/s agregados frente a 11,55 tok/s del modelo original sin thinking; 14,47 tok/s frente a 10,43 tok/s con thinking. La latencia individual por prompt no se publica.

## Comparativa con modelos similares
No se han publicado comparativas frente a otros borradores especulativos en la información disponible. Como referencia, el propio modelo base NVIDIA Nemotron-Labs Dory2.0-4B-GGUF sirve de contraparte sin borrador:

| Modelo | Enfoque | Throughput (5 tareas, tok/s) | Aceptación | Licencia | Plataformas |
|---|---|---:|---:|---|---|
| Nemotron Dory2.0 4B (2 bucles) | Inferencia estándar | 11,55 (sin thinking) | — | No disponible en la información | llama.cpp, GGUF |
| Dory2.0 4B SelfDraft | 1 bucle + verificación BF16 | 25,90 (sin thinking) | 88,36 % | openmdw-1.1 | llama.cpp, vLLM, SGLang |

## Limitaciones y advertencias
- Es un modelo "experimental": su propósito es servir de borrador bajo verificación, no de generación autónoma sin el modelo base.
- Solo soporta inglés.
- El rendimiento puede degradarse hasta 0,70× cuando el modo thinking produce salidas con planificación extensa y repetitiva, como ocurrió en la tarea Rust.
- La aceptación de propuestas está fuertemente influida por la repetitividad de la salida: las cinco tareas incluyen prompts que generan mucho texto repetido y los datos de 2,24× no representan, según el autor, cargas limpias (para el subconjunto menos repetitivo es 2,03×).
- La licencia openmdw-1.1, etiquetada como "other", impone condiciones adicionales que deben revisarse antes de un uso comercial.
- Los prompts evaluados no fueron hold-out; el autor señala que ninguno se reservó para validación.
- No se documentan sesgos ni riesgos de alucinación específicos más allá de los inherentes al modelo base NVIDIA.
- Requiere descargar y servir dos componentes (modelo base BF16 + borrador) y un adaptador por motor, lo que complica la operación frente a un único checkpoint GGUF.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base (revisión): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF/tree/a08b6fd522cfca5b2a5d63cb075073da944125c9
- Licencia: https://openmdw.ai/license/1-1/
- Guía de motores (vLLM/SGLang): https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/ENGINES.md
- Guía de generación directa (llama.cpp): https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/DIRECT.md
- Método y límites: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/METHOD.md
- Puntuaciones combinadas: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/combined.json
- Tres primeras tareas: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/direct.json
- Dos tareas adicionales: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/additional.json
- Repetición del prompt Python: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/direct-repeat.json
- Resumen del modo thinking: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/coding.json
- Curva de entrenamiento: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/blob/main/results/training.json
- Borrador Q4_0: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/resolve/main/k1-q40.gguf
- Borrador Q4_K_M: https://huggingface.co/jayyun98/Nemotron-Labs-Dory2.0-4B-Draftfit-SelfDraft/resolve/main/k1-q4km.gguf
