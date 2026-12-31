# ArvorAI/Advia-Mestre

## Resumen

Advia Mestre (v15.5) es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token, desarrollado por Arvor Intelligence (ArvorCo) y publicado en Hugging Face bajo el identificador ArvorAI/Advia-Mestre. Se construye sobre el modelo base google/gemma-4-26B-A4B-it y se destila a partir de Advia Doutor (31B) en un vocabulario nativo de 262.144 tokens, seguido de un pulido de Stage 2 con proteccion de los roteadores MoE.

El modelo esta especializado en derecho brasileno, con enfasis en examenes de la OAB, la ENAM, la magistratura y el ENAMED, e incorpora tambien competencias en medicina brasilena, ML/RSI, ciberseguridad defensiva y programacion verificada en contenedores Docker. Su relevancia actual estriba en que combina la velocidad de inferencia de un modelo de 4B activos con un rendimiento en tareas juridicas que, segun el autor, iguala o supera a modelos densos de 31B y a API cerradas como gpt-6-luna o claude-sonnet-5-5 en pruebas ciegas de 2026, todo bajo licencia Apache 2.0 y con artefactos GGUF y MLX listos para ejecucion local.

La ventana de contexto, el numero exacto de tokens de entrenamiento y la composicion detallada del dataset no se indican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de google/gemma-4-26B-A4B-it |
| Parametros totales | 26B |
| Parametros activos | 4B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (16,80 GB) y Q8_0 (~27 GB); MLX 4-bit |
| Idiomas soportados | pt, en, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), GGUF, MLX |

## Arquitectura y entrenamiento

Advia Mestre es un transformer de tipo Mixture-of-Experts con 26B parametros totales y 4B activos por token, partiendo de google/gemma-4-26B-A4B-it (licencia Apache 2.0). Segun la model card, el modelo se ha destilado directamente de Advia Doutor (31B) manteniendo el vocabulario nativo de 262.144 tokens, y despues se ha sometido a un pulido quirurgico de Stage 2 con proteccion de los roteadores MoE para preservar el enrutamiento aprendido durante la destilacion.

La model card menciona el uso de modo de razonamiento opcional (etiquetas think) y la existencia de un modo directo y otro con `--thinking`. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en la informacion disponible. El corte de conocimiento de dominio declarado es diciembre de 2026 para legislacion federal brasilena y jurisprudencia consolidada.

## Capacidades

- Generacion de texto y razonamiento juridico especializado en derecho brasileno (OAB, ENAM, magistratura).
- Modo de razonamiento opcional mediante etiquetas think activable con `--thinking`.
- Soporte de codigo y tareas de ingenieria verificadas en contenedores Docker (24/24 segun la model card).
- Capacidades en ML y RSI, ciberseguridad defensiva y medicina brasilena (ENAMED).
- Multilinguee en portugues, ingles y espanol.
- Integracion con capas de consulta externa tipo Vade Mecum para citas literales de sumulas.
- Compatible con endpoints y despliegue local via GGUF y MLX.

## Casos de uso

- Preparacion de examenes de la OAB y ENAM: el modelo logra aprobar las cuatro pruebas ciegas de 2026 en modo Direct y con `--thinking` (80,19% en 318 preguntas validas), por lo que sirve como tutor de practica con retroalimentacion.
- Asistencia en redaccion de piezas procesales de segunda fase de la OAB: identifica la via procesual correcta en 10/14 piezas y el cierre en 14/14, apoyandose en una capa de Vade Mecum para citas exactas.
- Analisis de jurisprudencia y legislacion federal brasilena: con corte de conocimiento a diciembre de 2026 y 262.144 tokens de vocabulario nativo, es adecuado para consulta interna en despachos.
- Revision de codigo y pipelines de CI/CD: obtiene 100% en la suite de coding Docker (24/24) en ambos modos, lo que permite integrarlo en entornos aislados de ejecucion.
- Ciberseguridad defensiva: 95% en la suite de 20 tareas defensivas en modo Direct, util para triaje de alertas y analisis de configuraciones.
- Soporte en medicina brasilena (ENAMED): 90-91% segun el modo, apto como apoyo a la formacion medica, sin sustituir criterio clinico profesional.
- Despliegue local en estaciones de trabajo: los artefactos Q4_K_M (16,80 GB) y MLX 4-bit permiten ejecucion en equipos Apple Silicon de 24-32 GB o RTX de 16-24 GB.

## Benchmarks y rendimiento

Holdout ciego 2026 (OAB 47/46 y ENAM 6/5, 318 validas de 320 oficiales; corte oficial OAB >= 40/80 y ENAM >= 56/80):

| Modelo | Modo | Acierto (318) | Oficial (/320) | OAB 47 | OAB 46 | ENAM 6 | ENAM 5 | Aprobadas |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Advia Doutor (31B) | Direct | 85,22% | 273 | 74 | 74 | 60 | 65 | 4/4 |
| gpt-6-luna | API | 84,28% | 270 | 74 | 71 | 61 | 64 | 4/4 |
| claude-sonnet-5-5 | API | 83,02% | 266 | 69 | 72 | 59 | 66 | 4/4 |
| Advia Mestre (26B-A4B) | Direct | 80,19% | 257 | 70 | 66 | 59 | 62 | 4/4 |
| Advia Mestre (26B-A4B) | `--thinking` | 77,99% | 250 | 67 | 65 | 59 | 59 | 4/4 |
| claude-haiku-5-5 | API | 67,30% | 216 | 59 | 59 | 47 | 51 | 2/4 |

Panel juridico y tecnicos:

| Benchmark | Mestre Direct | Mestre `--thinking` | Gemma-4 base | Delta Direct vs base |
|---|---:|---:|---:|---:|
| 355 MCQs juridicos | 76,62% | 69,01% | 73,24% | +3,38 pp |
| OAB (193) | 83,42% | 75,13% | 78,76% | +4,66 pp |
| TJPE (71) / Magistratura (162) | 74,65% / 68,52% | 64,79% / 61,73% | 70,42% / 66,67% | +4,23 pp / +1,85 pp |
| ENAMED 2025 (90q) | 90,00% | 91,11% | no disponible | no disponible |
| ML & RSI (28) | 92,86% | 82,14% | no disponible | no disponible |
| CyberSec defensivo (20) | 95,00% | 90,00% | no disponible | no disponible |
| Coding Docker (24) | 100,00% | 100,00% | no disponible | no disponible |
| AA/TBench 4 pilares | 89,96% | 83,70% | no disponible | no disponible |

Segun la model card, los benchmarks se auditan frente a contaminacion con SHA-256 y 12-gramas, y las tareas ejecutables (78/78) se ejecutan en contenedor Docker aislado.

## Requisitos de hardware

- VRAM/RAM estimada: ~17 GB para Q4_K_M (16,80 GB de archivo) y ~27 GB para Q8_0; 4-bit MLX para Apple Silicon.
- GPU compatibles: RTX 4090 (24 GB) para Q4_K_M, RTX 3090/4080 (16-24 GB) con margen justo, Apple Silicon con 24-32 GB de memoria unificada. No se indican valores para A100/H100 en la informacion disponible.
- Cabe en GPU de consumo: si, al menos con Q4_K_M en RTX 4090 y en Mac de 24 GB o mas.
- Opciones de despliegue: llama.cpp / Ollama (Modelfile.mestre), MLX en Apple Silicon y transformers con safetensors.
- Latencia y throughput: no disponible; el autor declara indirectamente velocidad de inferencia cercana a un modelo de 4B activos.

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Rendimiento (holdout 318) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Advia Mestre (26B-A4B) | 26B / 4B | no disponible | 80,19% Direct; 77,99% thinking | Apache 2.0 | Abierto (HF, GGUF, MLX) |
| Advia Doutor (31B) | 31B denso | no disponible | 85,22% | no disponible | Abierto (mencionado) |
| google/gemma-4-26B-A4B-it | 26B / 4B | no disponible | 73,24% (355 MCQs) | Apache 2.0 | Abierto |
| gpt-6-luna | API cerrada | no disponible | 84,28% | cerrada | API |
| claude-sonnet-5-5 | API cerrada | no disponible | 83,02% | cerrada | API |
| claude-haiku-5-5 | API cerrada | no disponible | 67,30% | cerrada | API |

## Limitaciones y advertencias

- En segunda fase de la OAB sin consulta externa, acierta la via en 10/14 piezas y el cierre en 14/14, pero obtiene 0/6 en citas literales de sumulas; requiere capa de Vade Mecum para citas exactas.
- En la suite de identidad dual (11/13 Direct, 10/13 Active), el modelo evita mencionar explicitamente Gemma 4 en dos prompts que piden transparencia sobre la arquitectura base, respondiendo solo con la identidad Advia.
- Sesgos linguisticos y juridicos propios de un corpus centrado en Brasil; otros sistemas legales pueden no estar cubiertos.
- No sustituye a un abogado inscrito en la OAB ni a orientacion medica profesional.
- El corte de conocimiento es diciembre de 2026; no hay acceso autonomo a la web salvo mediante herramientas externas.
- Los numeros de benchmarks proceden del propio autor; no se han verificado de forma independiente.
- No se especifican contexto maximo, composicion del dataset ni tecnicas de alineacion (RLHF/DPO), lo que limita la evaluacion completa para produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ArvorAI/Advia-Mestre
- MLX 4-bit: https://huggingface.co/ArvorAI/Advia-Mestre-MLX-4bit
- Repositorio GitHub: https://github.com/ArvorCo/advia
- Guia de inferencia: https://github.com/ArvorCo/advia/blob/main/inference/README.md
- Modelfile para Ollama: https://github.com/ArvorCo/advia/blob/main/inference/modelfiles/Modelfile.mestre
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
