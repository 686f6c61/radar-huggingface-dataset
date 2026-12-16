# Gamb3/Qwen4-35B-Q4-Coder

## Resumen

Qwen4-35B-Q4-Coder es una cuantizacion GGUF en formato llama.cpp del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Gamb3. Se trata de una arquitectura Mixture-of-Experts (MoE) con 35B parametros totales y aproximadamente 3B parametros activos por token, disenada para tareas de codigo y razonamiento. El archivo principal pesa unos 30 GB en cuantizacion Q4 (IQ4_XS) y reduce el modelo original de 113 GB en bf16 a un unico fichero `.gguf` sin shards, ejecutable en una GPU de 16 GB de VRAM con 32 GB de RAM de sistema.

La relevancia de esta cuantizacion radica en que, segun el autor, mantiene el rendimiento muy cerca del bf16 original (divergencia KL de 0,048 en codigo, HumanEval 83,5 frente a 86,3) gracias a una importance matrix (imatrix) calibrada con 1,15 millones de tokens de conversaciones de codigo y razonamiento del propio modelo, incluidas trazas de pensamiento. Ademas, incorpora la actualizacion MTP (multi-token prediction) oficial de Qwen de diciembre de 2026 y soporte de entrada de imagen mediante un projector opcional.

El modelo esta pensado para desarrolladores que necesitan un modelo de codigo y razonamiento competitivo en hardware de consumo, con capacidad de tool calling, modo de razonamiento extendido y soporte multimodal (image-text-to-text).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer, con cabeza MTP incluida |
| Parametros totales | 56.376.690.560 (pesos completos segun metadatos del Hub; el modelo base se denomina 35B-A3B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 32k tokens en configuracion de ejemplo (13,7 GiB de VRAM); el autor recomienda ampliar para tareas duras (hasta 95k en benchmarks) |
| Tipos de cuantizacion | Q4 / IQ4_XS (archivo principal de ~30 GB); projector de vision en f16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), archivo unico sin shards; projector mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer Mixture-of-Experts con 35B parametros totales y unos 3B activos por token, lo que permite un rendimiento de inferencia propio de un modelo mucho mas pequeno manteniendo capacidad de un modelo grande. Esta cuantizacion concreta anade la cabeza MTP (multi-token prediction) de la actualizacion oficial de Qwen del 7 de diciembre de 2026, lo que habilita decodificacion especulativa y mejora el throughput.

El proceso de cuantizacion emplea una importance matrix (imatrix) generada a partir de 1,15 millones de tokens de conversaciones de codigo y razonamiento del propio modelo, incluidas las trazas de pensamiento (etiquetas think). Segun el autor, el resultado es una divergencia KL de 0,048 sobre codigo de validacion, coincidencia del token top con bf16 del 93,5% y HumanEval de 83,5 frente a 86,3 del bf16. Los pesos de los expertos de algunas capas permanecen en RAM del sistema mediante la opcion `--n-cpu-moe 16` de llama.cpp, lo que permite cargar el modelo en una GPU de 16 GB. El projector de vision se distribuye como fichero mmproj independiente en f16.

## Capacidades

- Generacion de texto y razonamiento extendido (modo thinking con trazas de pensamiento; el autor recomienda presupuestos de contexto amplios para problemas dificiles).
- Generacion de codigo competitivo y de produccion, con benchmarks medidos por el autor (LiveCodeBench v6, HumanEval, MBPP).
- Matematicas de nivel de competicion (AIME 2025 y 2026).
- Razonamiento cientifico de nivel de posgrado (GPQA Diamond).
- Entrada multimodal image-text-to-text mediante el projector mmproj (vision opcional).
- Soporte de tool calling / function calling a traves del pipeline de llama.cpp (`--jinja`).
- Capacidades de agente y razonamiento multi-paso, con presupuestos de tokens configurables.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades multilingues: no disponible (no se especifican idiomas en la model card).

## Casos de uso

- Generacion de codigo en produccion: el modelo soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias, con un rendimiento en LiveCodeBench v6 de 68,0 (presupuesto de 95k tokens).
- Asistente de programacion competitiva: con 52,5% en problemas dificiles de LiveCodeBench v6, es adecuado para resolver retos de algoritmia y explicar soluciones paso a paso.
- Resolucion de problemas matematicos avanzados: su puntuacion de 95,8 en AIME 2025+2026 lo hace util para tutoria de matematicas de competicion y verificacion de demostraciones.
- Analisis de imagenes tecnicas: con el projector mmproj puede procesar capturas de pantalla, diagramas de arquitectura o graficos para generar codigo o documentacion a partir de ellos.
- Agentes autonomos multi-paso: su modo de razonamiento extendido y tool calling permiten construir agentes que descomponen tareas complejas y ejecutan llamadas a herramientas en bucle.
- Despliegue en hardware de consumo: al caber en una GPU de 16 GB con 32 GB de RAM, es viable para prototipado local, entornos de desarrollo en portatiles con GPU dedicada o estaciones de trabajo sin acceso a clusters.
- Evaluacion cientifica automatizada: con 81,8 en GPQA Diamond, puede emplearse para responder preguntas de nivel de posgrado en fisica, quimica y biologia en pipelines de evaluacion o generacion de material didactico.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre este archivo GGUF concreto:

| Benchmark | Que evalua | Presupuesto 95k tokens | Presupuesto 38k tokens |
|---|---|---|---|
| LiveCodeBench v6 | programacion competitiva, 175 problemas (ene-abr 2025) | 68,0 (facil 93,0 / medio 71,2 / dificil 52,5) | 60,0 |
| AIME 2025 + 2026 | matematicas de competicion, 60 problemas | 95,8 | 88,3 |
| GPQA Diamond | ciencia de nivel de posgrado, 198 preguntas | 81,8 | 79,8 |

Datos adicionales del autor: de las 117 respuestas de AIME finalizadas, 115 fueron correctas; las 3 falladas agotaron el presupuesto incluso a 95k tokens. En HumanEval, 83,5 frente a 86,3 del bf16. Divergencia KL de 0,048 sobre codigo de validacion y coincidencia del token top con bf16 del 93,5%.

El autor advierte de que estos numeros no son directamente comparables con tablas de terceros como Vals AI (que usa una seleccion distinta de problemas y donde los modelos puntuan 12-19 puntos mas alto), y que los problemas de 2025-2026 podrian estar en los datos de entrenamiento del modelo, por lo que la comparacion con modelos de mediados de 2025 debe interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada: 13,7 GiB a 32k de contexto con el projector de vision cargado y `--n-cpu-moe 16`.
- GPU recomendadas: cualquier GPU con 16 GB o mas de VRAM (RTX 4080, RTX 4090, RTX 5080, A100, H100). El autor lo demuestra en una GPU de 16 GB.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o superiores; los pesos de expertos de algunas capas residen en RAM del sistema.
- RAM del sistema: 32 GB es una cantidad comoda segun el autor.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), con soporte Qwen4 (medido en el commit `b3dceab`); compatible con endpoints (`endpoints_compatible` en los tags).
- Latencia y throughput: no disponibles de forma explicita; el autor menciona que la cabeza MTP habilita decodificacion especulativa, pero no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-Q4-Coder (este) | ~3B | 32k (hasta 95k en benchmarks) | LiveCodeBench v6 68,0; AIME 95,8; GPQA 81,8 | apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (bf16) | ~3B | no disponible | HumanEval 86,3; GPQA ~5 puntos por encima del GGUF segun el autor | apache-2.0 | Hugging Face |
| DeepSeek-R1-0528 | 37B | no disponible | Referencia del autor: el GGUF queda entre este y los densos de 32B en LiveCodeBench | no disponible | no disponible |
| Qwen3-235B-A22B | 22B | no disponible | LiveCodeBench 58,9 en la misma escala (el GGUF obtiene 68,0) | no disponible | no disponible |
| Claude Opus 4 (thinking) | no disponible | no disponible | LiveCodeBench 51,4 en la misma escala (el GGUF obtiene 68,0) | propietaria | API |

Nota: las comparaciones con DeepSeek-R1-0528, Qwen3-235B-A22B y Claude Opus 4 proceden del autor y usan exactamente los mismos 175 problemas de LiveCodeBench v6; el propio autor advierte de que los modelos comparados se publicaron cerca de esas competiciones y el modelo evaluado es de diciembre de 2026, por lo que podria haber visto los problemas en entrenamiento.

## Limitaciones y advertencias

- Riesgo de contaminacion de benchmarks: los problemas de LiveCodeBench, AIME y GPQA son de 2025-2026 y anteriores a la publicacion del modelo, por lo que podrian estar en sus datos de entrenamiento.
- Sesgos conocidos: no disponibles (no se documentan en la model card).
- Riesgo de alucinacion: no documentado por el autor; aplican las precauciones habituales de un modelo de razonamiento cuantizado.
- Contexto: el modelo a esfuerzo de razonamiento alto suele superar los 38k tokens en problemas dificiles; con presupuestos insuficientes pierde precision (15 puntos en problemas dificiles de codigo y 7,5 en AIME al pasar de 38k a 95k).
- Cuantizacion: la divergencia KL de 0,048 y la perdida de 2,8 puntos en HumanEval implican una degradacion pequena pero real frente al bf16; el autor senala que parte de la diferencia de 5 puntos en GPQA puede deberse al harness de evaluacion (temperatura 0,6 frente a la 1,0 recomendada por Qwen) y no a la cuantizacion.
- Licencia: apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- Dependencia de version: requiere una build de llama.cpp con soporte Qwen4 (medido en `b3dceab`); versiones anteriores no cargaran el modelo.
- Idiomas: no se especifican los idiomas soportados.
- Vision: requiere descargar y cargar el fichero mmproj adicional; sin el, solo funciona con texto.
- Hardware: con 16 GB de VRAM parte de los expertos residen en RAM, lo que reduce el throughput frente a una carga completa en GPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-Q4-Coder
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Leaderboard de LiveCodeBench: https://livecodebench.github.io/leaderboard.html
- Resultados y scripts de benchmarks del autor: carpeta `benchmarks/` dentro del repositorio del modelo (https://huggingface.co/Gamb3/Qwen4-35B-Q4-Coder/tree/main/benchmarks)
- Repositorio de llama.cpp: no disponible en la informacion proporcionada (referencia de commit `b3dceab`)
