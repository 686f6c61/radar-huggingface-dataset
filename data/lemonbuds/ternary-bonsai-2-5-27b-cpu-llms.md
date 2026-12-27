# Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs

## Resumen

Ter­nary Bonsai 2.5 27B CPU-LLMs es una ficha de repositorio en Hugging Face, publicada por Lemonbuds, que no contiene pesos del modelo sino el motor de inferencia para CPU que ejecuta Ternary Bonsai 2.5 27B, un modelo ternario de 27.000 millones de parámetros derivado de Qwen 3.8 27B (Alibaba Cloud) y cuantizado a tres valores por peso por PrismML. El motor consigue velocidades de 14 a 26 tokens/s generando texto y de 115 a 145 tokens/s en lectura de contexto sobre cuatro núcleos virtuales de un Xeon con AMX, frente a 2,3 y 4 tokens/s de llama.cpp en la misma máquina.

El interés técnico reside en dos técnicas combinadas: decodificación especulativa con la propia cabeza de predicción del modelo y multiplicación de tres pesos a la vez mediante tablas de consulta, lo que permite procesar mientras se leen los 5,9 GB de pesos desde memoria. El repositorio incluye scripts de compilación, conversión y evaluación, y documenta el rendimiento en Linux, Apple Silicon (M1 Max) y con distintos conjuntos de instrucciones (AVX-512, AVX2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen 3.8 27B, con pesos ternarios (tres valores); detalles internos no disponibles |
| Parametros totales | 27.000 millones (según el nombre del modelo; el repositorio no detalla el desglose) |
| Parametros activos | no disponible (el autor no indica que sea MoE) |
| Longitud de contexto | 131.658 tokens verificados en pruebas; 131.072 tokens documentados en Apple Silicon |
| Tipos de cuantizacion | Ternaria (pesos de tres valores); archivo de 5,9 GB tras conversión y 7,9 GB para la versión GGUF de PrismML |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 (motor y modelo) |
| Formato de pesos | GGUF de PrismML convertido internamente por el motor a su propia disposición; fichero descargado de 5,9 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Como derivado de Qwen 3.8 27B con cuantización ternaria por PrismML (método Bonsai), el modelo conserva la estructura del original con pesos restringidos a tres valores. El repositorio no publica número de tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO).

Las innovaciones documentadas son del motor de inferencia, no del modelo: multiplicación de tres pesos a la vez mediante tablas, cálculo solapado con la lectura de memoria, decodificación especulativa con la propia cabeza de predicción y una atención aproximada en contexto lejano que muestrea los tokens antiguos según su peso, con un incremento de pérdida medido de 0,0020 ± 0,0014 en prosa y 0,0010 ± 0,0009 en código respecto a la búsqueda completa. La divergencia KL entre las probabilidades del motor y un cálculo en 32 bits es de 0,0003.

## Capacidades

- Generación de texto: historias, respuestas conversacionales y prosa coherente en documentos largos.
- Generación de código: HumanEval+ al 92,7 % con modo de razonamiento y 87,2 % sin él.
- Lectura y comprensión de documentos extensos: 26 de 26 preguntas correctas tras 131.658 tokens de contexto.
- Modo de razonamiento opcional con la opción `--effort medium` (etiquetas think), que multiplica por unas 2,5 veces la longitud de la respuesta (1.037 tokens de media frente a 423).
- Decodificación especulativa integrada en el motor para aumentar tokens/s por pasada.
- Ejecución sin GPU: diseñado para CPU con AVX2, AVX-512, AMX o Apple Silicon.
- Soporte documentado de contexto largo de 131.072 tokens en Apple Silicon.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Generación de prosa en servidores sin GPU: con 14-16 tokens/s en modo historia sobre cuatro núcleos de Xeon, el modelo permite ejecutar asistentes de escritura en infraestructura CPU convencional donde no hay aceleradores disponibles.
- Generación de código en entornos sin tarjeta gráfica: el motor alcanza 20-26 tokens/s escribiendo código y evalúa HumanEval+ al 92,7 %, por lo que puede servir como copiloto local en estaciones de trabajo o en procesos CI/CD sin GPU.
- Análisis de documentos largos (hasta 131.658 tokens): el modelo responde 26 de 26 preguntas sobre un documento de esa longitud, lo que permite resumen, extracción y QA sobre contratos, informes o bases de código extensas en una sola pasada.
- Despliegue en Apple Silicon local: con 7,9 GB de memoria y 12,6-15,3 tokens/s de historia en M1 Max (y 9,0-9,4 tokens/s con 131.072 tokens de contexto en 11,4 GB), es adecuado para desarrollo y prototipado offline en portátiles.
- Evaluación y benchmarking de cuantizaciones ternarias: el repositorio incluye scripts (`checks/speed.py` y pruebas HumanEval+/MBPP+/LiveCodeBench) que permiten reproducir las comparativas frente a llama.cpp y medir velocidad con AMX, AVX-512 o AVX2.
- Investigación sobre motores de inferencia en CPU: la documentación detalla el método de decodificación especulativa y la atención muestreada en contexto lejano, sirviendo como referencia reproducible para estudiar cuantización ternaria y optimizaciones para procesadores con AMX.
- Procesamiento de código en servidores de memoria compartida: el consumo de 8 GB de RAM (12,4 GB con 128K de contexto) permite atender tareas de generación de código en máquinas multiusuario sin dedicar GPU.
- Aplicaciones de solo inglés: dado el soporte limitado a inglés, es adecuado para pipelines internos de documentación o código en un único idioma.

## Benchmarks y rendimiento

| Test | Motor CPU-LLMs | Publicado de referencia |
|---|---|---|
| HumanEval+, 164 problemas, con thinking | 92,7 % (rango 88-96) | Versión anterior, con thinking: 93,9 % |
| HumanEval+, 164 problemas, sin thinking | 87,2 % (rango 81-92) | No encontrado |
| MBPP+, 378 problemas, sin thinking | 76,2 % (rango 72-80) | Versión anterior, con thinking: 81,2 % |
| LiveCodeBench v6, 40 problemas, con thinking (M1 Max) | 70,0 % (rango 55-82) | PrismML, todos los problemas: 83,0 %; original en 16 bits: 87,6 % |
| GPQA Diamond, AIME 2026, IFBench | No ejecutados | PrismML con thinking: 87,7 / 94,2 / 71,0; original 16 bits: 90,5 / 94,6 / 71,0 |
| Documento de 131.658 tokens | 26/26 preguntas correctas; 5/8 tareas de código resueltas con thinking | no disponible |

Rendimiento por máquina (tokens/s):

| Máquina | Historia | Código | Lectura |
|---|---:|---:|---:|
| Xeon, 4 núcleos virtuales con AMX, 16 GB | 14-16 | 20-26 | 115-145 |
| llama.cpp (misma máquina, GGUF de 7,9 GB) | 2,3 | 2,3 | 4 |
| Xeon sin AMX, AVX-512 | 14,3 | 20,2 | 36-42 |
| Xeon sin AMX, AVX2 | 6,6 | 8,5 | 15 |
| Apple M1 Max, 8 hilos, 7,9 GB | 19,8 | 22,6 | 63 |
| Apple M1 Max, contexto 131.072 tokens, 11,4 GB | 9,0 | 9,4 | 81 minutos para leer el contexto |

## Requisitos de hardware

- Memoria RAM: 8 GB libres para uso normal y 12,4 GB para 128K de contexto; 11,4 GB en M1 Max con 131.072 tokens.
- Disco: 6,6 GB, de los cuales 5,9 GB son el archivo de pesos descargado y convertido.
- GPU: no requiere GPU; el repositorio no documenta requisitos de VRAM ni compatibilidad con GPU.
- Cabe en cualquier CPU x86 con AVX2 (desde 2013), con mayor rendimiento en AVX-512 y AMX; en Apple Silicon (probado en M1 Max).
- Sistemas operativos: Linux o macOS con procesador Apple; la primera conversión tras la descarga solo se probó en Linux.
- Herramientas: compilador de C++, Python 3.9 o superior, `numpy` y `tokenizers`.
- Opciones de despliegue: motor propio en C++ con scripts `setup.py`, `chat.py` y `checks/speed.py`; se compara con llama.cpp (2,3/4 tokens/s en la misma máquina).
- Latencia y throughput: 14-26 tokens/s generando, 115-145 tokens/s leyendo y 13,4 tokens/s tras 131.658 tokens de contexto en Xeon con AMX; en M1 Max 19,8/22,6/63 y 9,0-9,4 tokens/s con contexto de 131K. Respuestas con thinking: 1.037 tokens de media a 12,7 tokens/s mientras el equipo tenía otra carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (motor CPU-LLMs) | 27B (ternario) | 131.658 tokens verificados | HumanEval+ 92,7 % con thinking; LiveCodeBench v6 70 % (40 problemas) | Apache 2.0 | Pesos en repositorio de PrismML; motor en GitHub |
| Qwen 3.8 27B original en 16 bits | 27B | no disponible | LiveCodeBench v6 87,6 %; GPQA 90,5; AIME 94,6; IFBench 71,0 | no disponible en la información | HF de Qwen |
| T-Qwen4 35B-A3B (motor CPU-LLMs) | 35B (A3B) | no disponible | 38-70 tokens/s en el mismo motor; el autor lo describe como más débil en código | no disponible | HF de Lemonbuds |

## Limitaciones y advertencias

- El repositorio no contiene pesos: debe descargar el GGUF de PrismML; el modelo no ha sido aprobado por PrismML ni por Qwen.
- Limitado al inglés: la model card declara solo inglés como idioma soportado.
- LiveCodeBench v6 con 40 problemas da un intervalo de confianza amplio (55-82 %); en 9 de 40 problemas el razonamiento se cortó a 28.000 tokens.
- Riesgo de alucinación no evaluado con benchmarks específicos; GPQA, AIME e IFBench no se ejecutaron en este motor.
- La atención aproximada en contexto lejano añade pérdida (0,0020 en prosa, 0,0010 en código); se advierte de posibles errores si un texto se repite en sincronía con los números aleatorios del muestreo, aunque se han aleatorizado.
- Solo se probó Linux para la conversión inicial; no se midió ningún procesador de escritorio y Windows no se menciona.
- El singleton de prueba con 1 usuario y "noche tranquila" pierde un tercio de rendimiento en horas de día en máquina compartida.
- Licencia Apache 2.0 tanto para motor como para modelo, por lo que el uso comercial está permitido; la model card no incluye restricciones adicionales.
- El ADN de la ficha no documenta arquitectura interna ni datos de entrenamiento, lo que limita la evaluación del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/Ternary-Bonsai-2.5-27B-CPU-LLMs
- Pesos GGUF de Ternary Bonsai 2.5 27B (PrismML): https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Qwen 3.8 27B original: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor CPU-LLMs en GitHub: https://github.com/Lemonbuds/CPU-llms
- Detalles del motor ternario: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/ternary
- Resultados y condiciones: https://github.com/Lemonbuds/CPU-llms/blob/main/docs/results.md
- Benchmarks en HF Datasets: https://huggingface.co/datasets/Lemonbuds/CPU-LLMs-Benchmarks
- T-Qwen4 35B-A3B con el mismo motor: https://huggingface.co/Lemonbuds/T-Qwen4-35B-A3B-CPU-LLMs
