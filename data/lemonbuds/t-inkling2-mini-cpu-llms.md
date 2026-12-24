# Lemonbuds/T-Inkling2-Mini-CPU-LLMs

## Resumen

T-Inkling2-Mini-CPU-LLMs es una reempaquetado del modelo T-Inkling2-Mini de TernaryNet (a su vez cuantización ternaria de Inkling 2 Mini de Thinking Machines), preparado por el usuario Lemonbuds para su ejecución con el motor propietario CPU-LLMs sobre procesadores Xeon con AMX (Sapphire Rapids o posteriores) y sin GPU. Se trata de una arquitectura MoE cuantizada en valores ternarios y de 5 bits, orientada a generación de texto en CPU con contexto largo y decodificación especulativa mediante un drafter derivado de Inkling-2-Mini-DFlash2 de inco.ai. El modelo no ha sido entrenado de nuevo: solo se ha reorganizado el diseño en memoria y se han redondeado ciertas matrices auxiliares.

La relevancia de esta versión radica en el rendimiento alcanzable sin acelerador gráfico: el autor reporta entre 20 y 29 tokens/s en prosa y 27 a 35 tokens/s en código con cuatro núcleos virtuales, frente a los 5,2 y 5,5 tokens/s obtenidos con llama.cpp usando el fichero ordinario de Unsloth (que no puede leer los pesos ternarios). El repositorio ocupa 8,1 GB y requiere aproximadamente 10 GB de memoria más 16 KB por token de contexto, lo que supone unos 12 GB con 128K tokens.

Es importante señalar que estos ficheros solo son compatibles con el motor CPU-LLMs del autor: no funcionan con llama.cpp ni con transformers, por lo que su uso está restringido a un entorno muy concreto (Linux sobre Xeon con AMX y compilación con g++ 13 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) cuantizada en valores ternarios y de 5 bits; derivada de Inkling 2 Mini |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens (128K), con lectura en 4 bits de las claves y valores más antiguos |
| Tipos de cuantizacion | Ternaria (3 valores) y de 5 valores en pesos principales; matrices auxiliares (distancias, sinks, loops, 51 millones de números) redondeadas a 8 bits con escala cada 32 pesos; drafter redondeado de 16 a 5 y 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros propios del motor CPU-LLMs (no GGUF estándar ni safetensors); incluye `frequent.bin`, `tokenizer.json`, `SHA256SUMS` y `inkling.so` compilado |

Otros datos relevantes:

| Parametro | Valor |
|---|---|
| Tamano del repositorio | 8,1 GB (descarga); ~10 GB en memoria; ~12 GB con 128K de contexto |
| Modelo base | TernaryNet/T-Inkling2-Mini-GGUF (relación: quantized) |
| Modelo original | thinkingmachines/Inkling-2-Mini |
| Drafter | incoai/Inkling-2-Mini-DFlash2 |
| Motor de ejecución | CPU-LLMs (engines/ternary), solo Linux/Xeon AMX |
| Modalidad | Solo texto (la parte de imagen del original no está incluida) |
| Pipeline | text-generation |
| Fecha de creación | 2026-12-24 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo es una versión cuantizada de Inkling 2 Mini, un modelo MoE (Mixture of Experts) de Thinking Machines. TernaryNet convirtió sus pesos a representaciones ternarias (tres valores) y de cinco valores, y Lemonbuds ha reorganizado esos pesos en memoria para que el motor CPU-LLMs pueda ejecutarlos sobre procesadores Xeon con AMX. No se ha realizado ningún entrenamiento adicional: los expertos, la atención, la matriz de salida y los embeddings mantienen los valores del fichero de TernaryNet, solo cambia su disposición en memoria.

Los cambios introducidos por Lemonbuds consisten en: redondear a 8 bits (con escala por cada 32 pesos) las 51 millones de entradas de las matrices auxiliares de distancias, sinks y loops que el fichero original almacena con 16 o 32 bits; redondear el drafter de 16 a 5 y 8 bits, lo que afecta a la velocidad pero no al texto porque el modelo verifica cada suposición; y añadir `frequent.bin`, que lista las palabras que el drafter puede sugerir. Frente a un cálculo plano en 32 bits del fichero de TernaryNet, la divergencia de Kullback-Leibler de las probabilidades del motor oscila entre 0,0002 y 0,0014. Con 128K de contexto, la lectura de claves y valores antiguos en 4 bits incrementa la pérdida en código en 0,0073 ± 0,0010, sin pérdida medible en prosa.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto en inglés, con modo de pensamiento previo activable mediante el parámetro `--effort` (por ejemplo `--effort 0.9`).
- Razonamiento y resolución de problemas complejos: los datos de TernaryNet muestran 85,23 en GPQA Diamond y 96,46 en AIME 2026.
- Generación de código: HumanEval+ 90,85, MBPP+ 73,08 y LiveCodeBench v6 80,00 según TernaryNet.
- Seguimiento de instrucciones: IFBench 70,33.
- Contexto largo: soporta hasta 131.077 tokens; el autor reporta 24 de 24 preguntas respondidas correctamente sobre un documento de esa longitud.
- Decodificación especulativa con drafter propio para acelerar la generación.
- Solo texto: la capacidad de visión del Inkling 2 Mini original no está incluida.
- No se documenta soporte explícito de tool calling, function calling, agentes o audio en la information disponible.
- Multilingüe: no, únicamente inglés.

## Casos de uso

- Respuestas rápidas en CPU sin GPU: para consultas cortas y sencillas, el modelo genera entre 20 y 29 tokens/s en prosa con cuatro núcleos virtuales, lo que permite desplegarlo en un servidor de aplicaciones sin acelerador gráfico.
- Análisis de documentos largos en inglés: con una ventana de hasta 128K tokens y 16 KB de memoria por token de contexto, puede responder preguntas sobre informes, contratos o artículos extensos (el autor verificó 24/24 aciertos tras 131.977 tokens).
- Asistencia de código ligera: alcanza 27 a 35 tokens/s en código y valores altos en HumanEval+ y LiveCodeBench según TernaryNet, aunque el propio autor advierte que para código que deba ser correcto conviene recurrir a un modelo mayor como Lemon Drop 30B-3bit.
- Prototipado e investigación sobre ejecución eficiente en CPU: útil para evaluar cuantización ternaria, decodificación especulativa y optimizaciones con AMX en un entorno controlado (Linux + Xeon Sapphire Rapids o posterior).
- Procesado por lotes de textos en inglés en infraestructura existente: al requerir solo ~10 GB de RAM y no GPU, puede ejecutarse en máquinas Xeon que ya actúan como servidores de aplicación.
- Tareas de generación de texto de formato corto (resúmenes, respuestas puntuales): el autor indica que las frases son buenas pero que la trama de historias largas pierde coherencia; es adecuado para salidas breves.
- Reserva en entornos de alta demanda: el autor advierte que, en una máquina compartida, la velocidad cae un tercio o más de día, por lo que encaja en despliegues no críticos para latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios de este reempaquetado; el autor declara explícitamente que no ha ejecutado ningún benchmark público. Los datos que reporta TernaryNet para su fichero y para el modelo original son los siguientes:

| Test | T-Inkling2-Mini | Inkling 2 Mini |
|---|---:|---:|
| HumanEval+ | 90,85 | 94,66 |
| MBPP+ | 73,08 | 76,39 |
| LiveCodeBench v6 | 80,00 | 81,14 |
| GPQA Diamond | 85,23 | 87,12 |
| AIME 2026 | 96,46 | 97,92 |
| IFBench | 70,33 | 73,33 |
| Media de sus 17 tests | 82,92 | 84,68 |

Mediciones propias del autor:

| Medida | Resultado |
|---|---|
| Tareas de lectura tras 131.977 tokens de contexto | 24 de 24 |
| Tareas de código (8 totales) | 1 resuelta sin thinking; 3 de 5 con thinking |
| Velocidad en prosa (4 núcleos virtuales, 1 usuario) | 20 a 29 tokens/s |
| Velocidad en código | 27 a 35 tokens/s |
| Velocidad leyendo texto | 120 tokens/s |
| Velocidad con llama.cpp y fichero ordinario (misma máquina) | 5,2 en prosa, 5,5 en código, 20 leyendo |

Rendimiento tras 131.977 tokens de contexto: 20,2 de media en todas las tareas; prosa 15 a 17; código 25 a 39 (en la model card la primera cifra aparece como "20.2 over all tasks").

## Requisitos de hardware

- Procesador: Linux sobre Xeon con AMX (Sapphire Rapids o posterior). El motor no funciona en otras CPU.
- VRAM: no aplica; ejecución íntegra en CPU y memoria del sistema.
- Memoria RAM: aproximadamente 10 GB en memoria; 16 KB por token de contexto, lo que supone unos 12 GB con 128K de contexto.
- GPU: no se emplea ninguna; el diseño está pensado para servidores sin tarjeta gráfica.
- Cabe en GPU consumer: no aplica al plantearse como motor CPU.
- Compilación: g++ 13 o superior; dependencias Python `numpy`, `tokenizers` (1.0 o posterior) y `huggingface_hub`.
- Hilos: el motor funciona con cuatro hilos.
- Despliegue: exclusivamente con el motor CPU-LLMs (directorio `engines/ternary`), mediante el script `chat.py`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: 20 a 29 tokens/s en prosa y 27 a 35 en código con cuatro núcleos virtuales y un usuario; 120 tokens/s en lectura. En máquina compartida de día, la velocidad cae un tercio o más.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| T-Inkling2-Mini-CPU-LLMs (este) | MoE ternaria/5 bits, motor CPU propietario | 131.072 tokens | Media 82,92 en 17 tests (según TernaryNet); 20-35 tokens/s en CPU Xeon AMX | Apache 2.0 | Hugging Face, 8,1 GB; solo motor CPU-LLMs |
| TernaryNet/T-Inkling2-Mini-GGUF | Cuantización ternaria del original, formato GGUF | no disponible | Iguales métricas que el modelo base (MMLU no disponible; HumanEval+ 90,85) | Apache 2.0 | Hugging Face; consumible por motores que soporten el formato |
| thinkingmachines/Inkling-2-Mini (original) | MoE en precisión original | no disponible | HumanEval+ 94,66; GPQA Diamond 87,12; AIME 2026 97,92 | Apache 2.0 (con política de uso aceptable) | Hugging Face; más recursos requeridos que las versiones cuantizadas |
| Lemonbuds/Lemon-Drop-30B-3bit | Modelo de 30B en 3 bits | no disponible | Mejor en las pruebas de código del autor que este modelo | no disponible en la información aportada | Hugging Face |

## Limitaciones y advertencias

- Compatibilidad muy restringida: estos ficheros solo los lee el motor CPU-LLMs; no funcionan con llama.cpp ni con transformers. Cualquier otro uso debe tomar el fichero de TernaryNet.
- Requisito de hardware específico: el motor no corre fuera de Linux sobre Xeon con AMX (Sapphire Rapids o posterior). No hay ejecución en otras CPU ni en GPU.
- No es un modelo nuevo: nada se ha entrenado y ni TernaryNet, ni Thinking Machines, ni inco.ai han creado o aprobado esta versión.
- Coherencia narrativa: el propio autor advierte que, aunque las frases son correctas, la trama de historias largas pierde el hilo; para código que deba ser exacto recomienda Lemon Drop 30B-3bit.
- Rendimiento variable en máquinas compartidas: en uso diurno y con otros programas la velocidad cae un tercio o más.
- Pérdida adicional con contexto largo: por debajo de 128K, la lectura en 4 bits de claves y valores antiguos añade 0,0073 ± 0,0010 de pérdida en código; en prosa no es medible.
- Solo inglés: no hay soporte multilingüe documentado.
- Solo texto: la capacidad de visión del original no está incluida.
- Riesgo de alucinación: no se aporta una evaluación específica de tasas de alucinación; aplican las advertencias del modelo original Inkling 2 Mini y de T-Inkling2-Mini.
- Licencia Apache 2.0, pero se mantiene la política de uso aceptable de Thinking Machines del modelo original, que debe respetarse.
- Sesgos: no hay datos específicos en la información proporcionada; se heredan los del modelo original.
- Repositorio con 0 descargas y 0 likes en la fecha de creación; no hay validación externa de terceros más allá de las mediciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lemonbuds/T-Inkling2-Mini-CPU-LLMs
- Modelo base TernaryNet/T-Inkling2-Mini-GGUF: https://huggingface.co/TernaryNet/T-Inkling2-Mini-GGUF
- Modelo original Inkling 2 Mini (Thinking Machines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter Inkling-2-Mini-DFlash2 (inco.ai): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor CPU-LLMs (repositorio): https://github.com/Lemonbuds/CPU-llms
- Motor ternario y documentación interna: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary
- Cómo funciona el motor: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary#how-the-engines-work
- Resultados comparados del autor: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Dataset de benchmarks CPU-LLMs: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Lemon Drop 30B-3bit: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Fichero ordinario de Unsloth para Inkling 2 Mini: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
