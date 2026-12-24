# Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs

## Resumen

Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs no es un modelo con pesos propios, sino un paquete de documentación y motor de inferencia para ejecutar Ternary Bonsai 2.5 27B (PrismML), un Qwen 3.8 27B destilado a pesos ternarios de tres valores, en CPU sin GPU discreta. El repositorio incluye el motor "CPU-LLMs" en C++ junto con scripts para descargar los pesos GGUF originales de PrismML, convertirlos a un formato interno y ejecutar inferencia optimizada para procesadores x86 con AMX o AVX-512.

El interés del proyecto radica en su rendimiento declarado frente a llama.cpp en la misma máquina: entre 14 y 16 tokens/s escribiendo narrativa, 20-26 tokens/s en código y 115-145 tokens/s en lectura, frente a los 2,3 tokens/s de llama.cpp para generación y 4 tokens/s para lectura. Además, maneja contextos verificados de 131.658 tokens con una velocidad sostenida de 13,4 tokens/s, lo cual es notable dado el tamaño de 27B en un equipo sin aceleración gráfica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con pesos ternarios (3 valores), modelo base Qwen 3.8 27B transformado por PrismML |
| Parametros totales | 27B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.658 tokens verificados (128K) |
| Tipos de cuantizacion | Ternaria nativa (pesos de tres valores); fichero GGUF de 7,9 GB de PrismML y conversión interna de 5,9 GB |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache-2.0 (motor y modelo) |
| Formato de pesos | GGUF (para llama.cpp) e interno del motor CPU-LLMs; sin safetensors |
| Motor de inferencia | CPU-LLMs (C++, requiere compilador C++ y numpy + tokenizers >= 1.0) |
| Requisitos de disco | 6,6 GB |
| Requisitos de memoria | 8 GB libres (12,4 GB para 128K de contexto) |
| Sistema operativo | Linux (probado completo); macOS Apple Silicon (solo kernels, no el modelo entero) |

## Arquitectura y entrenamiento

El modelo subyacente es Ternary Bonsai 2.5 27B de PrismML, derivado de Qwen 3.8 27B de Alibaba Cloud mediante una transformación a pesos ternarios de tres valores. No es un MoE ni un híbrido SSM: mantiene la estructura transformer densa del Qwen original con parámetros de aproximadamente 27 mil millones, pero representados en tres niveles (típicamente -1, 0, +1) para reducir el ancho de banda de memoria y permitir ejecución en CPU sin GPU.

El motor CPU-LLMs acelera la inferencia mediante tres técnicas combinadas: cálculo solapado con la lectura de los 5,9 GB de pesos, multiplicación ternaria mediante tablas de consulta (una multiplicación por tabla en lugar de operaciones en coma flotante completas) y decodificación especulativa generada por la propia cabeza predictiva del modelo (las "etiquetas think" no aparecen en el modelo, aunque la generación usa un modo de razonamiento opcional vía --effort medium). No se detallan datos de entrenamiento ni composición del dataset, porque el proyecto no entrena: reempaqueta y ejecuta pesos ya existentes.

## Capacidades

- Generación de texto en inglés con calidad de un 27B de la generación Qwen 3.8.
- Generación y completions de código (HumanEval+ y MBPP+ medidos).
- Contexto largo real de 128K tokens con recuperación de información internamente validada.
- Modo de razonamiento opcional (--effort medium) para tareas de código.
- Decodificación especulativa integrada en el motor para amortizar pasadas de lectura de pesos.
- Muestreo selectivo de tokens lejanos en el contexto largo (aproximación con pérdida KL documentada).
- Capacidades multilingües limitadas: solo inglés oficialmente.
- No hay visión, audio, tool calling ni soporte de agentes documentado en la ficha.

## Casos de uso

- Estaciones de trabajo sin GPU: desarrolladores con servidores Xeon con AMX o CPUs AVX-512 modernas que quieran ejecutar un 27B local sin añadir GPU; el motor aprovecha 4 núcleos virtuales a velocidades sostenidas de 14-26 tokens/s.
- Investigación con modelos ternarios: analizar el comportamiento de pesos de tres valores sin depender de GPUs, permitiendo comparar la salida del motor con llama.cpp sobre el mismo GGUF.
- Procesamiento de documentos largos: análisis de contratos, manuales técnicos o tesis de hasta 128K tokens con 13,4 tokens/s de generación y recuperación fiable de preguntas del texto.
- Prototipado de aplicaciones NLP en entornos sin CUDA: notebooks, servidores virtualizados o portátiles con 8 GB de RAM y AVX2 pueden generar código (8,5 tokens/s) y narrativa (6,6 tokens/s) suficiente para pruebas.
- Generación asistida de código en entornos air-gapped: reproducción offline con 6,6 GB de disco y sin dependencia de llama.cpp o Python pesado más allá de numpy.
- Benchmarking de motores CPU: medir impacto de AMX frente a AVX-512 y AVX2 sobre el mismo modelo (14,3 vs 20,2 vs 8,5 tokens/s en código según el ISA) para planificar hardware.
- Educación sobre cuantización extrema: ilustrar en qué difiere una cuantización ternaria de una cuantización int8/int4 en términos de calidad (HumanEval+ 87,2 % sin modo de pensar frente al 93,9 % con modo de pensar del modelo original).
- Evaluación de contexto largo en entornos restringidos: los 26/26 aciertos en preguntas tras 131.658 tokens ofrecen una línea base reproducible para estudiar degradación en contextos extensos.

## Benchmarks y rendimiento

| Test | Este motor (sin thinking) | Modelo anterior (con thinking, publicado) | Original Qwen 3.8 27B en 16 bit |
|---|---:|---:|---:|
| HumanEval+ (164) | 87,2 % (rango 81-92) | 93,9 % | 87,6 % |
| MBPP+ (378) | 76,2 % (rango 72-80) | 81,2 % | 87,6 % |
| LiveCodeBench v6 | no ejecutado | 83,0 % | 87,6 % |
| GPQA Diamond | no ejecutado | 87,7 % | 90,5 % |
| AIME 2026 | no ejecutado | 94,2 % | 94,6 % |
| IFBench | no ejecutado | 71,0 % | 71,0 % |

Rendimiento en 4 núcleos virtuales de un Xeon con AMX y 16 GB:

| Tarea | Este motor | llama.cpp (mismo equipo) |
|---|---:|---:|
| Escritura narrativa | 14-16 tok/s | 2,3 tok/s |
| Escritura de código | 20-26 tok/s | 2,3 tok/s |
| Lectura | 115-145 tok/s | 4 tok/s |
| Tras 131.658 tokens de contexto | 13,4 tok/s (narrativa 9-11; código 13-23) | no medido |

Sin AMX activado (mismas instrucciones, solo AVX-512): 14,3 narrativa / 20,2 código / 36-42 lectura. Solo AVX2: 6,6 narrativa / 8,5 código / 15 lectura.

Exactitud numérica: divergencia KL de 0,0003 respecto a una ejecución en coma flotante de 32 bits; el muestreo de tokens lejanos eleva la pérdida 0,0020 ± 0,0014 en prosa y 0,0010 ± 0,0009 en código.

## Requisitos de hardware

- RAM: 8 GB libres mínimo; 12,4 GB para 128K de contexto.
- Disco: 6,6 GB (descarga de 5,9 GB).
- CPU: Linux con C++ y, preferiblemente, AMX o AVX-512; AVX2 es el mínimo (casi todo x86 desde 2013).
- GPU recomendadas: no aplica, es un motor orientado a CPU; el proyecto no publica requisitos GPU porque no las usa.
- Consumer GPU: no aplica.
- Sistemas probados: Xeon con AMX; kernels validados en M1 Max aunque el modelo completo aún no se ha ejecutado en Mac.
- Despliegue: motor propio CPU-LLMs (compilación con `python3 setup.py ~/qwen`); los pesos GGUF originales de PrismML son compatibles con llama.cpp como alternativa.
- Latencia estimada: 14-26 tok/s de generación y 115-145 tok/s de lectura en el Xeon con AMX; los días de carga compartida puede caer un tercio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---:|---:|---|---|
| Ternary Bonsai 2.5 27B (PrismML, este motor) | 27B (ternario) | 128K | Apache-2.0 | Disponible; GGUF oficial de 7,9 GB y fichero interno de 5,9 GB |
| Qwen 3.8 27B (Alibaba Cloud) | 27B (16 bit) | no disponible | Apache-2.0 | Original en 16 bit; requiere GPU o más RAM y disco |
| llama.cpp sobre Ternary Bonsai 2.5 27B | 27B (ternario) | 128K | Apache-2.0 | Mismo peso, ~2,3 tok/s en generación frente a 14-26 del motor CPU-LLMs |
| Modelos 27B cuantizados a int4 en llama.cpp | 27B | dependiente | Varía | Comparativa no disponible en los datos proporcionados |

## Limitaciones y advertencias

- No es un modelo nuevo: es un motor sobre Ternary Bonsai 2.5 27B; los pesos reales viven en el repositorio de PrismML y la licencia aplicable es la del modelo original (Apache-2.0).
- Soporte idiomático restringido a inglés; no se han publicado pruebas en español.
- Evaluaciones de GPQA Diamond, AIME 2026, LiveCodeBench v6 e IFBench no ejecutadas en este motor; solo hay comparativa frente al modelo "anterior".
- Pérdida de calidad por el muestreo de tokens lejanos en contexto largo (pérdida +0,0020 en prosa, +0,0010 en código).
- Solo Linux probado de extremo a extremo; macOS Apple Silicon solo validado a nivel de kernels, no ejecutando el modelo completo.
- Los rendimientos son muy sensibles a la máquina: en 4 núcleos compartidos puede bajar hasta un tercio según carga.
- No hay soporte documentado de tool calling, agentes, visión ni audio; estas capacidades deben asumirse ausentes salvo en la medida en que el Qwen 3.8 original las conserve (no verificado).
- Ni PrismML ni Qwen han aprobado ni participado en el desarrollo del motor; el proyecto es independiente.
- La primera ejecución del motor tras la descarga solo fue validada en Linux en su totalidad.

## Enlaces

- Página del repositorio: https://huggingface.co/Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs
- Motor CPU-LLMs (GitHub): https://github.com/Lemonbuds/CPU-llms
- Documentación interna del motor: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary
- Resultados completos: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Benchmark dataset: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- Pesos Ternary Bonsai 2.5 27B (GGUF, PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Modelo original Qwen 3.8 27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
