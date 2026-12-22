# gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF es un ajuste fino (fine-tune) del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por el usuario gixno y orientado a la preparacion del examen de mecanico de aviacion (A&P) de la FAA. El modelo se ha entrenado sobre el dataset propio gixno/faa-ap-study-qa-v2 (12.000 filas estratificadas por longitud, contexto completo de 8.192 tokens, con un 50 % de tareas de razonamiento en modo off y un 50 % en modo low) y se ha trasplantado in-place sobre la cuantizacion GSQ-RCO Q4_K_S de ISTA-DASLab.

La relevancia actual radica en que combina un modelo base de arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, cuantizado a 4,50 bits por peso (Q4_K_S) en formato GGUF, con un dominio vertical muy especifico: normativa aeronautica, RAG sobre documentacion tecnica, honestidad ante referencias inexistentes y tool calling. El autor publica una evaluacion de 295 tareas no truncadas con mejoras estadisticamente significativas frente a la version v1 y al modelo base (McNemar p=0,000182 y p=0,02412).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos, 256 expertos enrutados) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 8.192 tokens en entrenamiento; el benchmark se ejecuta con -c 65536 |
| Tipos de cuantizacion | Q4_K_S (4,50 bpw); tensores de atencion/DeltaNet parcheados a Q8_0/BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en dos ficheros, 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos con 256 expertos enrutados y 35.000 millones de parametros totales de los que 3.000 millones se activan por token. El ajuste fino se realizo mediante LoRA sobre el dataset gixno/faa-ap-study-qa-v2, con 12.000 filas estratificadas por longitud que cubren el contexto completo de 8.192 tokens, y con un reparto dual del 50 % en modo off y el 50 % en modo low de esfuerzo de razonamiento. La perdida de validacion descendio de 0,6941 a 0,3534.

El proceso de cuantizacion GSQ-RCO Q4_K_S (4,50 bpw) procede de ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF. Sobre esa base se parchearon in-place 100 tensores de atencion/DeltaNet a Q8_0/BF16, preservando byte a byte los 256 expertos enrutados. El repositorio ocupa 20,9 GB y el segundo fichero GGUF se resuelve mediante un enlace simbolico al ngram Q8_0 del modelo base, segun las instrucciones de uso del autor.

## Capacidades

- Generacion de texto y respuesta a preguntas tecnicas sobre normativa aeronautica de la FAA (preparacion del examen A&P).
- RAG (generacion aumentada por recuperacion) sobre documentacion tecnica, con un S3 Non-JSON RAG de 0,913 en el benchmark del autor y un F1 de citas de 0,902.
- Tool calling / function calling, con un S5 Tools de 0,911 y un S5 Schema de 1,000.
- Modo de razonamiento configurable (reasoning off / low, con reasoning-effort y reasoning-budget controlables via llama.cpp).
- Honestidad ante referencias inexistentes: abstencion en tareas de trampa de pagina (S4 Abstain 0,850, 0 fugas de pagina en 30 tareas).
- Control de formato estructurado (S6 Format 1,000).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Preparacion del examen A&P de la FAA: el modelo responde preguntas de estudio con contexto de hasta 8.192 tokens y un 91,1 % de acierto en MCQ, adecuado para simulacros de examen y explicaciones de conceptos tecnicos.
- Sistemas RAG sobre manuales de mantenimiento: con un F1 de citas de 0,902 y cero fugas de pagina en las tareas de trampa, el modelo es util para responder consultas citando el documento recuperado sin inventar referencias.
- Asistentes de tool calling en flujos de mantenimiento: el S5 Tools de 0,911 y el S5 Schema de 1,000 permiten integrar el modelo en pipelines que consultan bases de datos de ADs, TCDS o manuales OEM.
- Generacion de codigo y scripts de automatizacion de procesos de taller: el modelo base Qwen4-35B-A3B conserva sus capacidades generales de codigo, y el ajuste no las degrada en las tareas evaluadas.
- Despliegue en local con llama.cpp: el formato GGUF Q4_K_S (20,9 GB) permite ejecutar el modelo en estaciones de trabajo con GPU consumer de gama alta, sin depender de la nube.
- Filtrado de respuestas no verificables: el S4 Abstain de 0,850 y las 0 fugas de pagina en 265 tareas espontaneas permiten usar el modelo como capa de verificacion en flujos de documentacion tecnica.
- Evaluacion comparativa de cuantizaciones: el autor publica los JSONL de evaluacion, lo que permite reproducir el benchmark y comparar Q4_K_S con otras cuantizaciones del mismo modelo base.

## Benchmarks y rendimiento

El autor publica una evaluacion de 295 tareas no truncadas con llama-server (-ngl 99 -c 65536 -np 8 --jinja --reasoning off, temperature=0, enable_thinking=False) y sin juez en la nube:

| Modelo (GSQ-RCO Q4_K_S) | Weighted (295) | S1 MCQ (45) | S2 Honesty (90) | S3 Non-JSON RAG (45) | S4 Abstain (40) | S5 Tools (45) | S6 Format (30) | Page Leaks | Phantom Cites | S3 Cit F1 (45) | S4 Halluc | S5 Schema | Premature Tool |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| qwen4_base_gsq_rco_off | 0,856 | 0,867 | 0,922 | 0,829 | 0,675 | 0,882 | 1,000 | 0/30 | 0,067 | 0,744 | 0,300 | 0,977 | 0,250 |
| qwen4_v1_gsq_rco_off | 0,814 | 0,911 | 0,933 | 0,648 | 0,700 | 0,844 | 1,000 | 0/30 | 0,156 | 0,432 | 0,275 | 1,000 | 0,350 |
| qwen4_v2_gsq_rco_off | 0,907 | 0,911 | 0,878 | 0,913 | 0,850 | 0,911 | 1,000 | 0/30 | 0,000 | 0,902 | 0,125 | 1,000 | 0,200 |

Pruebas de McNemar exactas pareadas (n=295): v2 frente a v1, 32 frente a 8 (p=0,000182); v2 frente a base, 21 frente a 8 (p=0,02412); v1 frente a base, 14 frente a 25 (p=0,108129). Incluyendo los 15 items S3 structured_json truncados a max_new=280 (n=310): base 0,834, v1 0,809, v2 0,882 (v2 frente a v1 p=0,000606; v2 frente a base p=0,016125). Fugas de pagina espontaneas fuera de las tareas trampa: base 1/265, v1 2/265, v2 0/265.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF Q4_K_S ocupa 20,9 GB, por lo que se necesitan al menos 24 GB de VRAM para cargar los pesos completos con -ngl 99; con contextos largos (-c 65536) y -np 8 el consumo de KV cache aumenta considerablemente.
- GPU recomendadas: NVIDIA A100 (40/80 GB), H100, RTX 4090 (24 GB, justa para Q4_K_S con contexto moderado) y GPUs de 32 GB o mas para contextos largos.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) con contexto reducido; en GPUs de 16 GB no cabe el modelo completo y habria que descargar capas a CPU.
- Opciones de despliegue: llama.cpp / llama-server (el autor proporciona el comando exacto con -ngl 99 --jinja --reasoning-effort off), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Weighted, 295) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF | 35B totales / 3B activos | 8.192 (entrenamiento) | 0,907 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-FAA-AP-v1-GSQ-RCO-GGUF | 35B totales / 3B activos | 8.192 (entrenamiento) | 0,814 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (base) | 35B totales / 3B activos | 8.192 (entrenamiento) | 0,856 | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El propio autor declara que el modelo es solo un material de estudio educativo: hay que verificar tolerancias, pares de apriete, intervalos de inspeccion y aplicabilidad frente a manuales OEM, TCDS y ADs activas de la FAA antes de cualquier mantenimiento real.
- Punto debil conocido en fabricated_ref_trap (referencias fabricadas a libro cerrado): v2 obtiene 14/25 frente a 19/25 de v1 y 18/25 del base; el autor planea anadir 300-500 pares de rechazo de identificadores inexistentes en v3.
- Llamadas prematuras a herramientas: 20,0 % frente al objetivo de gate G8 de <= 5,0 %; el autor planea sobremuestrear clarification_restraint (0,750) y no_tool_needed (0,833).
- Evaluaciones pendientes: modo de razonamiento effort=low, S3 structured_json a max_new=768, fila de referencia en la nube y el conjunto sellado completo de 1.391 tareas de eval_v2.
- Riesgo de alucinacion en tareas de libro cerrado sobre normativa aeronautica; el S4 Halluc de 0,125 indica que persiste un 12,5 % de alucinacion en esa categoria.
- Idiomas soportados no disponibles: no se puede garantizar el comportamiento multilingue del ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y la cuantizacion GSQ-RCO tienen sus propias condiciones que deben revisarse.
- El despliegue requiere descargar tambien el ngram Q8_0 del modelo base ISTA-DASLab y crear un enlace simbolico para el segundo fichero GGUF, segun las instrucciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO base: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/gixno/faa-ap-study-qa-v2
- LoRA y JSONL de evaluacion: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-v2-lora
- Evaluacion v2: https://huggingface.co/gixno/qwen4-35b-a3b-faa-ap-v2-lora/tree/main/eval_v2
- Version anterior v1: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-v1-GSQ-RCO-GGUF
