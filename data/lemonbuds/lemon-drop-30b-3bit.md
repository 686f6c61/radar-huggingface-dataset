# Lemonbuds/Lemon-Drop-30B-3bit

## Resumen

Lemon Drop 30B 3-bit es una cuantizacion a 3 bits del modelo Muse Glimmer 1.5 30B de Meta, desarrollada por Lemonbuds para ejecutar generacion de texto en CPU sin necesidad de tarjeta grafica. No es un modelo nuevo ni ha sido reentrenado: se trata de un redondeo de pesos a 3 bits en un formato propietario que solo lee el motor CPU-LLMs del propio autor y que, segun la model card, no funciona con llama.cpp ni con transformers.

El paquete ocupa 14.5 GB de descarga (12.95 GB de matrices, incluyendo un drafter para decodificacion especulativa, mas tablas de vocabulario) y unos 13.6 GB en memoria. Soporta hasta 131.072 tokens de contexto, aunque en una maquina de 16 GB el script de chat solo reserva espacio para 65.536. Su interes practico esta en ofrecer velocidades de entre 12 y 18 tokens por segundo en cuatro nucleos virtuales de un Xeon con AMX, muy por encima de alternativas de 3 bits en llama.cpp.

El modelo es solo de texto (la parte de imagen del original no se incluye), esta etiquetado unicamente en ingles y se distribuye bajo licencia Apache 2.0, con la advertencia explicita de que Meta no ha aprobado ni participado en esta version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse Glimmer 1.5 30B; detalles no disponibles) |
| Parametros totales | 30B (nominal del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 131.072 tokens (65.536 en equipos de 16 GB con el script `chat.py`) |
| Tipos de cuantizacion | 3 bits (formato propietario del motor CPU-LLMs) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | Propietario del motor CPU-LLMs; no compatible con GGUF, safetensors ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de Meta, del que la model card no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La version Lemon Drop aplica un redondeo de pesos a 3 bits sin entrenamiento adicional y conserva la arquitectura del original.

La innovacion tecnica principal reside en el motor de inferencia C++ (CPU-LLMs) disenado por Lemonbuds y enfocado en procesadores x86 con AMX (Xeon Sapphire Rapids o posteriores), con soporte mas lento en AVX-512 y AVX2. El paquete incorpora un drafter para decodificacion especulativa, lo que explica las tasas de 18,3 tokens/s en contexto corto y 12,0 tokens/s tras 127.377 tokens de contexto en pruebas de un usuario. Una cuantizacion posterior, Lemon Zest 30B 3-bit, es mas pequena y fiel al original, aunque no se recomienda con menos de 24 GB de memoria.

## Capacidades

- Generacion de texto en ingles, con modo de razonamiento de alta y baja intensidad (etiquetas think).
- Razonamiento avanzado y resolucion de problemas matematicos y cientificos (AIME 2026, GPQA Diamond).
- Generacion de codigo en tareas de programacion competitiva y depuracion (HumanEval+, MBPP+, LiveCodeBench v6).
- Seguimiento de instrucciones complejas (IFBench) y conocimiento general (MMLU-Pro).
- Procesamiento de contextos largos: segun la model card, respondio 26 de 26 preguntas sobre un documento de 127.377 tokens.
- Ejecucion en CPU sin GPU mediante el motor CPU-LLMs y decodificacion especulativa.
- Formato de pesos optimizado para inferencia rapida en un solo usuario concurrente.

## Casos de uso

- Desarrollo en servidores sin GPU: estaciones de trabajo con Xeon AMX pueden ejecutar generacion de codigo y asistencia de programacion a mas de 12 tokens/s, aprovechando el modelo como copiloto local sin depender de la nube.
- Analisis de documentos largos: el contexto de 131.072 tokens permite cargar informes extensos, codigos fuente completos o contratos y formular preguntas sobre ellos, con soporte de preguntas y respuestas verificado en documentos de 127.000 tokens.
- Asistencia tecnica en entornos air-gapped: al no requerir GPU ni conexion, encaja en infraestructuras con requisitos de soberania de datos donde no se pueden usar APIs externas.
- Generacion y revision de codigo en pipelines de CI: su rendimiento en HumanEval+ (93,9 %) y MBPP+ (78,6 %) lo hace viable para generacion de tests y trazas en procesos automatizados sobre servidores de CPU.
- Razonamiento matematico y cientifico en entornos educativos o de investigacion: las puntuaciones de 93,3 % en AIME 2026 y 88,0 % en GPQA Diamond lo situan como herramienta para resolver problemas de alta dificultad sin hardware especializado.
- Prototipado y evaluacion de cuantizaciones de 3 bits: investigadores que analizan el compromiso entre fidelidad al modelo original (KL x 1000 de 57,3 en texto) y velocidad pueden usar el formato como referencia frente a GGUF IQ3_XXS.
- Procesos de extraccion y clasificacion de informacion en ingles: con un perfil de uso de un solo usuario y plena ocupacion de CPU, puede procesar lotes moderados de textos con buena calidad de seguimiento de instrucciones (74,2 % en IFBench).

## Benchmarks y rendimiento

| Test | Lemon Drop 30B 3-bit | INT4 de Meta | Modelos de referencia publicados |
|---|---:|---:|---|
| HumanEval+ (164, razonamiento bajo) | 93,9 % (rango 95 %: 89 a 97) | 92,7 % | o1-preview 89,0; Qwen2.5-Coder-32B 87,2; GPT-4o 87,2 |
| MBPP+ (378, razonamiento bajo) | 78,6 % (rango 95 %: 74 a 82) | no encontrado | o1-preview 80,2; Qwen2.5-Coder-32B 77,0 |
| AIME 2026 (30, razonamiento alto) | 93,3 % (rango 95 %: 79 a 98) | 80,0 % (razonamiento bajo) | Qwen3.6-27B 94,1; Gemma 4 31B 89,2 |
| GPQA Diamond (50 preguntas, razonamiento alto) | 88,0 % (rango 95 %: 76 a 94) | no encontrado | Qwen3.8-27B 89,2; Gemma 4 31B 85,7 |
| LiveCodeBench v6 (40 problemas, razonamiento alto) | 82,5 % (rango 95 %: 68 a 91) | 66,9 % (razonamiento bajo) | Qwen3.8-27B 90,3; Gemma 4 31B 80,0 |
| MMLU-Pro (70 preguntas, razonamiento alto) | 84,3 % (rango 95 %: 74 a 91) | no encontrado | Qwen3.6-27B 86,2; Gemma 4 31B 85,2 |
| IFBench (muestra de 131, razonamiento alto) | 74,2 % (rango 95 %: 66 a 82) | no encontrado | Qwen3.8-27B 79,5; Gemma 4 31B 76,0 |

Velocidad comparada en CPU (un usuario, mismos pesos del modelo base):

| Configuracion | Contexto corto | Tras 127.377 tokens |
|---|---:|---:|
| Lemon Drop 30B 3-bit (motor propio) | 18,3 tokens/s en preguntas cortas de codigo | 12,0 tokens/s |
| INT4 de Meta (motor propio) | 13,2 tokens/s en 40 tareas variadas | 10,2 tokens/s en las mismas 40 tareas |
| llama.cpp con UD-IQ3_XXS y drafter | 2,06 tokens/s (mejor ajuste encontrado) | no medido |

Fidelidad al original (KL x 1000, menor es mejor igual): 57,3 en texto y 43,4 en respuestas del modelo, frente a 67,8 y 40,5 de los INT4 de Meta y 142,7 y 77,1 de IQ3_XXS de Magnitude. En una coleccion de 60 conversaciones publicas, sin embargo, el INT4 de Meta queda mas cerca (71,0 frente a 94,8). Nota de la model card: las puntuaciones publicadas de otros modelos provienen de programas y ajustes distintos, por lo que diferencias pequenas carecen de significado.

## Requisitos de hardware

- Descarga de 14,5 GB; ocupacion en memoria aproximada de 13,6 GB.
- Instagram de contexto: con 16 GB de RAM y sin otros programas abiertos, `chat.py` permite 65.536 tokens; para el maximo de 131.072 se necesita mas memoria disponible.
- CPU recomendada: Xeon con AMX (Sapphire Rapids o posterior). Funciona en x86 con AVX-512 o AVX2, pero mas lento. No se documenta soporte de ARM/Mac con este formato.
- Entorno: Linux sobre x86, compilador g++ 13 o superior, Python con numpy, tokenizers, prompt_toolkit y huggingface_hub.
- Opciones de despliegue: exclusivamente el motor CPU-LLMs de Lemonbuds (`engines/glimmer`). No es compatible con vLLM, llama.cpp, Ollama ni transformers.
- Latencia y throughput: 18,3 tokens/s en contexto corto y 12,0 tokens/s tras 127.377 tokens en 4 nucleos virtuales de Xeon con AMX y un usuario. No se publican mediciones para AVX-512 o AVX2 ni con usuarios concurrentes.
- Verificacion de integridad: `sha256sum -c SHA256SUMS`.
- Alternativa: con 24 GB de memoria o mas, o en Mac, la model card recomienda los pesos INT4 de Meta (el `setup.py` del motor los descarga).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lemon Drop 30B 3-bit | 30B | Hasta 131.072 tokens | HumanEval+ 93,9 %; AIME 93,3 %; KL 57,3 / 43,4 | Apache 2.0 | Hugging Face, motor CPU-LLMs |
| Muse Glimmer 1.5 30B INT4 (Meta) | 30B | No disponible | HumanEval+ 92,7 %; AIME 80,0 % (razonamiento bajo); KL 67,8 / 40,5; mas fiel en conversaciones (71,0 vs 94,8) | No disponible | Pesos INT4 publicados |
| Muse Glimmer 1.5 30B GGUF IQ3_XXS (Magnitude) | 30B | No disponible | KL 142,7 / 77,1; 10,5 GB frente a 11,9 de Lemon Drop | No disponible | Hugging Face / GGUF |
| Lemon Zest 30B 3-bit | 30B | No disponible | Mas pequeno y mas fiel al original, velocidad similar | No disponible | Requiere AVX-512 VBMI (Ice Lake / Zen 4 en adelante) |
| Qwen2.5-Coder-32B (referencia publicada) | 32B | No disponible | HumanEval+ 87,2 %; MBPP+ 77,0 % | No disponible | Hugging Face |
| Qwen3.8-27B (referencia publicada) | 27B | No disponible | GPQA 89,2 %; LiveCodeBench 90,3 %; IFBench 79,5 % | No disponible | Hugging Face |

## Limitaciones y advertencias

- No compatible con llama.cpp, transformers ni GGUF: el formato solo lo lee el motor CPU-LLMs del autor, lo que limita su portabilidad.
- Solo texto y solo ingles: la parte de imagen del modelo original no se incluye y no hay soporte declarado de otros idiomas.
- Cuantizacion agresiva: aunque la fidelidad al original es mejor que IQ3_XXS en texto, en conversaciones publicas el INT4 de Meta se aleja menos del original (71,0 frente a 94,8 de KL x 1000).
- Metodologia de benchmarks: varios tests usan muestras reducidas (30 preguntas en AIME, 40 problemas en LiveCodeBench, 70 en MMLU-Pro) con rangos de confianza amplios; las comparaciones con puntuaciones de otros modelos provienen de programas y ajustes distintos.
- Rendimiento dependiente de hardware: solo se han publicado mediciones en Xeon con AMX; en AVX-512 o AVX2 la velocidad sera menor.
- Restricciones de memoria: el contexto maximo puede reducirse automaticamente segun la RAM disponible.
- Riesgo de alucinacion y sesgos: no se ha publicado informacion sobre sesgos ni tasas de alucinacion de esta cuantizacion.
- Relacion con Meta: la model card advierte de que Meta no ha hecho ni aprobado esta version; aunque la licencia declarada es Apache 2.0, conviene revisar las condiciones del modelo base si se usa en produccion.
- Un solo usuario: las pruebas de rendimiento se hicieron con un unico usuario; no hay datos de concurrencia.
- Descargas y likes en Hugging Face: 0 descargas y 0 likes en el momento de la consulta, sin comunidad que haya validado el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lemonbuds/Lemon-Drop-30B-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor CPU-LLMs: https://github.com/Lemonbuds/CPU-llms
- Directorio del motor Glimmer: https://github.com/Lemonbuds/CPU-llms/tree/main/engines/glimmer
- Resultados y ajustes de ejecucion: https://github.com/Lemonbuds/CPU-llms/tree/main/results/runs
- Lemon Zest 30B 3-bit: https://huggingface.co/Lemonbuds/Lemon-Zest-30B-3bit
- Pesos INT4 de Meta: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Pesos GGUF IQ3_XXS de Magnitude: https://huggingface.co/magnitudedev/Muse-Glimmer-1.5-30B-GGUF
- Paper arXiv: https://arxiv.org/abs/2610.24628
- Leaderboard EvalPlus: https://evalplus.github.io/leaderboard.html
- Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Gemma 4 31B IT: https://huggingface.co/google/gemma-4-31B-it
