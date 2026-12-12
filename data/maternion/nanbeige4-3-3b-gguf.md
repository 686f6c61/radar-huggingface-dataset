# maternion/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B-GGUF es la distribucion en formato GGUF del modelo Nanbeige4.3-3B, un modelo compacto de tipo agente desarrollado por el equipo Nanbeige. Esta version concreta la publica el usuario maternion en Hugging Face y esta pensada para su uso con llama.cpp, con cuantizaciones dinamicas de precision mixta por tensor que van desde 1,96 GB hasta 4,67 GB. El modelo base cuenta con 4.169.800.704 parametros totales (3B no-embedding) y esta construido sobre Nanbeige4.2-3B.

El modelo resuelve el problema de disponer de capacidades agenticas (uso de herramientas, codigo, tareas de oficina, investigacion profunda y razonamiento) en un tamano que cabe en hardware de consumo. Segun la model card, supera a todas las lineas base de hasta 4B en 41 benchmarks y lidera globalmente frente a modelos de 9B y 15B, ademas de generalizar entre distintos arneses de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).

La relevancia actual reside en su arquitectura Looped Transformer y en el uso de On-Policy Distillation (OPD) desde Nanbeige4.3-33B, que permite transferir capacidad de un modelo mayor a uno de 3B. Esta distribucion GGUF anade valor con cuantizaciones medidas mediante divergencia KL sobre wikitext-2, lo que permite elegir el compromiso tamano/calidad con datos objetivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_K_XL, Q6_K_XL, Q5_K_M, Q5_K_S, Q4_K_XL, IQ4_NL, IQ4_XS, IQ3_M, IQ3_S |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Looped Transformer con 3B parametros no-embedding, lo que implica reutilizacion de capas en bucles para aumentar la profundidad efectiva sin incrementar proporcionalmente el numero de parametros. El entrenamiento parte de Nanbeige4.2-3B e introduce On-Policy Distillation (OPD) desde Nanbeige4.3-33B, aplicada entre las fases de SFT y RL. La OPD combina alineacion densa a nivel de token con ponderacion de recompensa a nivel de respuesta, y centra la curacion de datos en turnos criticos y propensos a error donde el profesor destaca y el alumno aun falla.

Esta version GGUF aplica cuantizacion dinamica con precision mixta por tensor. Los 44 tensores de atencion k/v se mantienen en bf16 y las capas de entrada del bucle estan protegidas, de modo que la construccion Q8_K_XL logra menos de la mitad de la divergencia KL media que un Q8_0 estandar. Las etiquetas de clase (Q8, Q6, Q5, Q4, IQ) solo indican el hueco de tamano; el bpw del nombre es el valor medido real.

## Capacidades

- Generacion de texto y razonamiento general.
- Programacion y tareas de codigo (coding).
- Uso de herramientas (tool use / function calling) en entornos agenticos.
- Trabajo de oficina profesional (professional office work).
- Investigacion profunda (deep research) y tareas de horizonte largo.
- Razonamiento multi-paso orientado a agentes.
- Generalizacion entre distintos arneses de agentes (CodeBuddy Code, DeepSeek Harness, Claude Code).
- Modo Non-Thinking rapido para flujos locales con baja latencia.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Automatizacion de agentes de codigo en local: el modelo puede integrarse en arneses tipo Claude Code o CodeBuddy Code para resolver tareas de edicion y refactorizacion, aprovechando su entrenamiento especifico en uso de herramientas y su tamano reducido para ejecucion en estacion de trabajo.
- Asistente de terminal y operaciones: con Terminal-Bench 4.1 como referencia de capacidad, puede emplearse para interpretar comandos, diagnosticar errores y ejecutar flujos multi-paso en entornos de linea de comandos.
- Investigacion profunda asistida: adecuado para tareas de busqueda y sintesis multi-paso donde se requiere encadenar consultas y razonamiento, gracias a su entrenamiento en deep research.
- Procesamiento de documentacion de oficina: generacion y edicion de textos profesionales, resumenes y borradores en ingles y chino, en escenarios de productividad personal o departamental.
- Despliegue en hardware de consumo: al ocupar entre 1,96 GB y 4,67 GB segun cuantizacion, puede ejecutarse con llama.cpp en equipos sin GPU dedicada de gama alta, lo que lo hace util para prototipos y demos locales.
- Evaluacion y experimentacion de investigacion: su licencia Apache 2.0 y su tamano permiten usarlo como banco de pruebas para estudiar destilacion, arquitecturas con bucles o comportamiento agentico sin costes elevados de infraestructura.
- Clasificacion y extraccion de informacion por lotes: con la cuantizacion IQ4_XS o Q4_K_XL se obtiene un buen equilibrio tamano/calidad para pipelines de procesamiento masivo en CPU.

## Benchmarks y rendimiento

La model card del modelo base indica que supera a todas las lineas base de hasta 4B en 41 benchmarks y lidera globalmente frente a modelos de 9B y 15B, con avances en DeepSWE, Terminal-Bench 4.1 y OfficeQA-Pro v2. Sin embargo, no se proporcionan los valores numericos concretos de esos benchmarks en la informacion disponible.

La unica tabla con datos numericos disponible corresponde a las metricas de cuantizacion (divergencia KL media sobre wikitext-2, 100 chunks, contexto 512, frente al modelo BF16):

| Fichero | Tamano (GB) | bpw | KLD |
|---|---:|---:|---:|
| Nanbeige4.3-3B-Q8_K_XL-8.95bpw.gguf | 4,67 | 8,95 | 0,009273 |
| Nanbeige4.3-3B-Q6_K_XL-7.25bpw.gguf | 3,78 | 7,25 | 0,023382 |
| Nanbeige4.3-3B-Q5_K_M-6.50bpw.gguf | 3,39 | 6,50 | 0,030919 |
| Nanbeige4.3-3B-Q5_K_S-6.13bpw.gguf | 3,19 | 6,13 | 0,040444 |
| Nanbeige4.3-3B-Q4_K_XL-5.81bpw.gguf | 3,03 | 5,81 | 0,053829 |
| Nanbeige4.3-3B-IQ4_NL-5.05bpw.gguf | 2,63 | 5,05 | 0,103784 |
| Nanbeige4.3-3B-IQ4_XS-4.75bpw.gguf | 2,48 | 4,75 | 0,146650 |
| Nanbeige4.3-3B-IQ3_M-4.17bpw.gguf | 2,17 | 4,17 | 0,280028 |
| Nanbeige4.3-3B-IQ3_S-3.77bpw.gguf | 1,96 | 3,77 | 0,414833 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) con valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del fichero mas overhead de contexto. La cuantizacion IQ3_S (1,96 GB) puede ejecutarse en CPU con RAM modesta; Q4_K_XL (3,03 GB) y Q5_K_M (3,39 GB) requieren en torno a 4-5 GB de VRAM o RAM; Q8_K_XL (4,67 GB) ronda los 6 GB.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) para las cuantizaciones Q4/Q5; una RTX 4090 o A100/H100 no aporta ventaja significativa por tamano, pero acelera el throughput.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas para cuantizaciones Q4 y Q5. Las variantes IQ3 caben en 4 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama, y servidores compatibles con endpoints (la model card indica `endpoints_compatible`). No se menciona soporte especifico de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modelo dispone de un modo Non-Thinking rapido orientado a flujos locales con baja latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B (GGUF) | 4.169.800.704 totales (3B no-embedding) | no disponible | Apache 2.0 | Hugging Face, GGUF | Looped Transformer, OPD desde 33B, capacidades agenticas |
| Nanbeige4.3-33B | no disponible | no disponible | no disponible | Hugging Face | Modelo profesor de mayor escala |
| Nanbeige4.2-3B | 3B (aproximado) | no disponible | no disponible | Hugging Face | Modelo base del que parte la version 4.3 |

No se dispone de datos numericos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no especificada, lo que dificulta planificar cargas de trabajo con ventanas largas.
- Riesgo de alucinacion inherente a modelos de 3B, especialmente en tareas de investigacion profunda o datos factuales.
- Sesgos no documentados en la informacion disponible; se recomienda evaluacion propia antes de uso en produccion.
- Las cuantizaciones de baja precision (IQ3_S, IQ3_M) presentan una divergencia KL elevada (0,41 y 0,28) frente al modelo BF16, con posible degradacion de calidad en tareas complejas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan resultados de benchmarks con valores numericos, lo que limita la validacion independiente del rendimiento declarado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/maternion/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo predecesor: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organizacion en Hugging Face: https://huggingface.co/Nanbeige
- ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub: https://github.com/Nanbeige/
- Twitter/X: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
