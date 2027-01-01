# NateqApp/Nateq-7B-v1-Preview

## Resumen
Nateq-7B-v1-Preview es un checkpoint estatico en formato MLX bf16 publicado por NateqApp, derivado por destilacion de un profesor ELR (depth-recurrent looped) construido sobre el modelo base humain-ai/ALLaM-7B-Instruct-preview. El resultado es un transformer Llama estandar de 32 capas y dimension oculta 4096, listo para ejecutarse directamente en LM Studio (motor MLX) y en mlx_lm sin necesidad de soporte especial para arquitecturas recurrentes en profundidad.

El modelo incorpora una ventana de contexto extensa de 65 536 tokens mediante escalado YaRN (factor 16 sobre una longitud original de 4096), lo que lo hace adecuado para tareas de contexto largo en arabe e ingles. La destilacion desde el profesor ELR busca recuperar parte de la capacidad de razonamiento del modelo looped en una arquitectura plana que sea compatible con herramientas de inferencia estandar.

Su relevancia actual radica en que demuestra una via practica para exportar modelos con recurrencia en profundidad a checkpoints Llama convencionales, manteniendo mejoras medibles frente al modelo base en 7 de 12 benchmarks evaluados (MATH-500, GSM8K, HumanEval+, MBPP+, LiveCodeBench, IFEval e IFBench). Esta publicado bajo licencia Apache 2.0 y incluye una conversion GGUF en un repositorio separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Llama estandar (32 capas, dimension oculta 4096), destilado de profesor ELR con capas 8-23 compartidas y repetidas k=2 |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el tamano del repo es de 14,0 GB en bf16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65 536 tokens (YaRN factor 16, original 4096, beta_fast 32, beta_slow 1, mscale 1, mscale_all_dim 0) |
| Tipos de cuantizacion | bf16 en MLX; conversion GGUF disponible en NateqApp/Nateq-7B-v1-Preview-GGUF (otros formatos no disponibles) |
| Idiomas soportados | Arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX bf16), GGUF en repositorio separado |

## Arquitectura y entrenamiento
El modelo es un transformer Llama estandar de 32 capas con dimension oculta 4096 y vocabulario de 64 000 tokens. Se obtiene por destilacion desde un profesor ELR (depth-recurrent looped) construido sobre humain-ai/ALLaM-7B-Instruct-preview, en el que las capas 8-23 se comparten y se repiten k=2 veces (entrada 0-7, bloque repetido 8-23, salida 24-31), en el punto de entrenamiento stage3distill. El alumno se inicializa desde el modelo base con LoRA (r=16, alfa=32 sobre q/k/v/o/gate/up/down) que posteriormente se fusiona en los pesos.

El objetivo de entrenamiento combina una perdida KL(profesor‖alumno, T=1) fragmentada con 0,3 veces la entropia cruzada, durante 550 pasos; la CE de validacion SFT descendio de 1,75 a 1,10. Los ficheros elr_meta.json y fuse_info.json registran los metadatos de exportacion (static: true, lmstudio_ready: true). La extension de contexto a 65 536 tokens se logra mediante YaRN con factor 16 y los parametros indicados en la tabla.

## Capacidades
- Generacion de texto conversacional en arabe e ingles con plantilla de chat estilo Llama-3 (<s> [INST] ... [/INST]) incluida en tokenizer_config.json.
- Razonamiento matematico y resolucion de problemas aritmeticos (GSM8K 52,2 %, MATH-500 15,6 %).
- Generacion de codigo en Python y otros lenguajes (HumanEval+ 25,0 %, MBPP+ 37,3 %, LiveCodeBench 3,4 %).
- Seguimiento de instrucciones (IFEval strict/loose 56,0/59,0; IFBench 18,0/20,7).
- Contexto largo de hasta 65 536 tokens mediante YaRN, apto para documentos extensos y conversaciones multi-turno.
- Capacidades multilingues limitadas a arabe e ingles.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes.

## Casos de uso
- Atencion al cliente en arabe: conversaciones multi-turno con historial extenso aprovechando la ventana de 65 536 tokens para mantener el contexto de la sesion sin truncar.
- Resumen y analisis de documentos largos en arabe: el modelo puede procesar informes o contratos de decenas de miles de tokens gracias al escalado YaRN-16.
- Asistencia en generacion de codigo en Python: con un 25,0 % en HumanEval+ y 37,3 % en MBPP+, es util como asistente de autocompletado o borrador en entornos de desarrollo con revisión humana.
- Resolucion de problemas matematicos de nivel escolar: con un 52,2 % en GSM8K, sirve para tutoria educativa en arabe e ingles en problemas aritmeticos de varios pasos.
- Generacion de respuestas con instrucciones estructuradas: su rendimiento en IFEval (56,0 % strict) permite usarlo en plantillas de respuesta controlada o tareas de extraccion de informacion.
- Despliegue local en Apple Silicon: al estar en formato MLX bf16, se puede ejecutar en LM Studio y mlx_lm en equipos Mac con memoria unificada, sin GPU dedicada.
- Investigacion sobre destilacion de modelos recurrentes en profundidad: el checkpoint sirve como referencia reproducible para estudiar la transferencia de capacidad de profesores ELR a arquitecturas planas.

## Benchmarks y rendimiento

| Benchmark | Base (ALLaM-7B-Instruct + YaRN-16) | Static (Nateq-7B-v1-Preview) | ELR looped (k=2) |
|---|---|---|---|
| MATH-500 | 11,6 % (58/500) | 15,6 % (78/500) | 9,6 % (48/500) |
| GSM8K | 47,1 % (621/1319) | 52,2 % (688/1319) | 42,3 % (558/1319) |
| AIME 2025 | 0,0 % (0/30) | 0,0 % (0/30) | 0,0 % (0/30) |
| GPQA Diamond | 14,6 % (29/198) | 14,1 % (28/198) | 19,2 % (38/198) |
| HumanEval+ | 12,2 % (20/164) | 25,0 % (41/164) | 18,3 % (30/164) |
| MBPP+ | 17,7 % (67/378) | 37,3 % (141/378) | 22,2 % (84/378) |
| LiveCodeBench (test6) | 1,1 % (2/175) | 3,4 % (6/175) | 2,3 % (4/175) |
| BigCodeBench-Hard | 0,0 % (0/148) | 0,0 % (0/148) | 0,7 % (1/148) |
| IFEval (strict / loose) | 51,6 / 56,8 | 56,0 / 59,0 | 50,3 / 52,9 |
| IFBench (strict / loose) | 16,3 / 20,3 | 18,0 / 20,7 | 17,7 / 21,3 |
| SWE-bench Verified (12-subset) | 0/12 | 0/12 | 0/12 |
| Terminal-Bench 2 (10-subset) | 0/10 | 0/10 | 0/10 |

Notas sobre la evaluacion: los resultados de SWE-bench Verified y Terminal-Bench 2 son diagnosticos locales sin Docker y con un agente bash de 10 turnos, afectados por problemas de entorno (sed GNU falla en BSD sed de macOS y rg no esta disponible), por lo que no reflejan la capacidad real en esas tareas y requieren repeticion en Linux/GNU. Los limites de tokens fueron bajos (512/1024) y truncaron respuestas, especialmente en el modelo base (MATH-500 31 %, HumanEval+ 97,6 %, MBPP+ 86,5 %, BigCodeBench-Hard 85,8 %); sobre respuestas no truncadas la precision es mayor (MATH-500: base 15,7 %, static 19,0 %; HumanEval+: static 35,6 %; MBPP+: static 48,1 %), por lo que la comparacion esta parcialmente sesgada en contra del modelo base. La version estatica supera al base en 7 de 12 tareas, empata en 4 y queda ligeramente por debajo solo en GPQA Diamond.

## Requisitos de hardware
- VRAM estimada: aproximadamente 14 GB en bf16 segun el tamano del repositorio; en cuantizaciones GGUF de menor precision el requisito se reduce, pero no se proporcionan cifras concretas.
- GPU recomendadas: el checkpoint esta orientado a Apple Silicon con memoria unificada (motor MLX); para GPUs NVIDIA u otras arquitecturas se debe usar la conversion GGUF del repositorio NateqApp/Nateq-7B-v1-Preview-GGUF.
- Cabe en GPU de consumo: en bf16 completo requiere al menos 16 GB de memoria unificada en Mac; en GGUF cuantizado cabria en GPUs consumer de 8-12 GB, aunque no se detallan configuraciones exactas.
- Opciones de despliegue: LM Studio (motor MLX) en Apple Silicon, mlx_lm, y llama.cpp u Ollama mediante la version GGUF; vLLM y TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.
- Ajuste de contexto: aunque el modelo soporta 65 536 tokens, la model card recomienda cargar con 8 192 tokens por defecto en LM Studio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Nateq-7B-v1-Preview (este) | No disponible (repo 14 GB bf16) | 65 536 | Apache 2.0 | Hugging Face (MLX + GGUF) | GSM8K 52,2 %, HumanEval+ 25,0 % |
| humain-ai/ALLaM-7B-Instruct-preview (base) | No disponible | 4096 (ampliable con YaRN) | No disponible en esta ficha | Hugging Face | GSM8K 47,1 %, HumanEval+ 12,2 % |
| ELR looped k=2 | No disponible | 65 536 | No disponible | Repositorio separado NateqApp/Nateq-7B-v1-Preview-looped con ask_looped.py | GPQA 19,2 %, HumanEval+ 18,3 % |

La comparativa se limita a los tres modelos evaluados en la model card; no se dispone de datos de otros modelos de 7B con soporte de arabe en la informacion proporcionada.

## Limitaciones y advertencias
- Modelo de 7B: su rendimiento en matematicas y programacion en ingles es debil en terminos absolutos (MATH-500 15,6 %, HumanEval+ 25,0 %) y esta por debajo de su calidad en arabe segun la model card.
- Tareas de contexto largo que requieren multiples pasos fuera de la ventana de entrenamiento (4K-8K) muestran limitaciones, aunque la ventana nominal sea de 65 536 tokens.
- Riesgo de alucinacion no cuantificado; no se publican evaluaciones de factualidad.
- Sesgos conocidos no documentados en la informacion disponible.
- Los resultados de SWE-bench Verified y Terminal-Bench 2 son diagnosticos locales con fallos de entorno y no deben interpretarse como capacidad real en tareas de ingenieria de software.
- Las comparativas frente al modelo base estan sesgadas por limites de tokens bajos y truncamiento de respuestas.
- El modelo ELR looped real no funciona en LM Studio estandar; para reproducir el profesor se debe usar NateqApp/Nateq-7B-v1-Preview-looped junto con ask_looped.py.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente es humain-ai/ALLaM-7B-Instruct-preview, cuya licencia no se detalla en la informacion disponible; conviene verificarla antes de produccion.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos o VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview
- Repositorio GGUF (mencionado en la model card): https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-GGUF
- Repositorio ELR looped (mencionado en la model card): https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-looped
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la informacion disponible.
