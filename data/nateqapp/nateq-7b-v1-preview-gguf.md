# NateqApp/Nateq-7B-v1-Preview-GGUF

## Resumen

Nateq-7B-v1-Preview-GGUF es un modelo de generacion de texto de 7.000.559.616 parametros, publicado por NateqApp, que distribuye en formato GGUF Q4_K_M una version "estatica" destilada de un modelo docente con recurrencia en profundidad (ELR, k=2) construido sobre `humain-ai/ALLaM-7B-Instruct-preview`. El objetivo es ofrecer un modelo conversacional en arabe e ingles con una ventana de contexto de 65.536 tokens, ejecutable localmente en herramientas de consumo como LM Studio y llama.cpp.

El modelo parte de la arquitectura Llama estandar de 32 capas y aplica una extension de contexto mediante YaRN (factor 16 sobre una ventana original de 4096 tokens). La destilacion traslada el comportamiento del docente con bucle a un estudiante de inferencia convencional, lo que permite un despliegue con un unico paso por capa en lugar de repetir capas k veces.

Su relevancia actual es acotada: es un checkpoint de preview sin descargas ni likes registrados en el Hub, con resultados de benchmarks modestos y con la principal virtud de ser una pieza de investigacion sobre destilacion de modelos recurrentes en profundidad, empaquetada para su uso inmediato en entornos locales con cuantizacion de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama, 32 capas (version estatica de un estudiante destilado de un docente ELR con bucle en profundidad, k=2) |
| Parametros totales | 7.000.559.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens, via YaRN (original 4096, factor 16, beta_fast=32, beta_slow=1, mscale=1, mscale_all_dim=0); 8.192 recomendados en LM Studio |
| Tipos de cuantizacion | GGUF Q4_K_M (unica version publicada, ~4,1 GB; tamano del repo 4,3 GB) |
| Idiomas soportados | Arabe y ingles (ar, en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (convertido desde el checkpoint MLX estatico `NateqApp/Nateq-7B-v1-Preview`) |

## Arquitectura y entrenamiento

El modelo es un transformer Llama estandar de 32 capas con 7.000.559.616 de parametros. Su origen es un docente con recurrencia en profundidad ELR (Equal Loop Recurrence, k=2) construido sobre `humain-ai/ALLaM-7B-Instruct-preview`, con contexto extendido a 65.536 tokens mediante YaRN-16. La version publicada en GGUF corresponde al estudiante "estatico" destilado de ese docente: mantiene la arquitectura convencional de 32 capas pero replica el comportamiento del modelo con bucle sin necesidad de repetir capas en inferencia.

La card menciona la destilacion como parte del proceso de entrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO. Tampoco se documenta el procedimiento de calibracion de YaRN. La plantilla de chat es de estilo Llama-3 y esta embebida en los metadatos del GGUF y en la configuracion del tokenizador.

## Capacidades

- Generacion de texto conversacional en arabe e ingles, con plantilla de chat estilo Llama-3.
- Razonamiento matematico y aritmetico: GSM8K 52,2 % y MATH-500 15,6 % en la version estatica en bf16.
- Generacion de codigo: HumanEval+ 25,0 %, MBPP+ 37,3 % y LiveCodeBench 3,4 %.
- Seguimiento de instrucciones: IFEval 56,0 / 59,0 (strict / loose) e IFBench 18,0 / 20,7.
- Soporte de contexto largo: ventana configurable hasta 65.536 tokens con YaRN, con 8.192 recomendados.
- Capacidades de agente: la evaluacion de SWE-bench Verified y Terminal-Bench 2 se realizo con un agente bash de 10 turnos sin Docker; los resultados fueron 0/12 y 0/10, por lo que el soporte agente es experimental y no fiable.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Asistente conversacional en arabe para entorno de escritorio: puede cargarse en LM Studio con 8.192 tokens de contexto y ofrecer respuestas en arabe e ingles en equipos de consumo, gracias a la cuantizacion Q4_K_M de ~4,1 GB.
- Generacion de texto en pipelines offline: mediante `llama-cli` o `llama.cpp` puede integrarse en scripts batch de traduccion, resumen o redaccion de borradores sin conexion a servicios externos.
- Experimentacion academica con destilacion de modelos recurrentes en profundidad: sirve como referencia estatica frente al docente ELR (`NateqApp/Nateq-7B-v1-Preview-looped`) para estudiar la brecha entre modelos con bucle y modelos convencionales.
- Pruebas de contexto largo: la ventana YaRN de 65.536 tokens permite experimentar con tareas de recuperacion de informacion en documentos extensos en arabe, aunque la precision real a longitudes cercanas al maximo no esta evaluada.
- Prototipado de tareas de matematicas escolares: con GSM8K al 52,2 %, es adecuado para prototipos de tutoria aritmetica de baja exigencia, no para produccion sin verificacion.
- Base para cuantizaciones o ajustes posteriores en arabe: la licencia Apache-2.0 y el formato GGUF estandar facilitan derivados y comparaciones internas, aunque el checkpoint es una preview veridica del proyecto.

## Benchmarks y rendimiento

Evaluacion reportada por el autor (decodificacion greedy, temperatura 0, mismos prompts y presupuestos de tokens, en MLX sobre M1 Ultra 128 GB). Las cifras de "Static" corresponden al checkpoint bf16 estatico; esta version GGUF Q4_K_M puede diferir ligeramente.

| Benchmark | Base (ALLaM-7B-Instruct-preview + YaRN-16 64K) | Static (Nateq-7B-v1-Preview) | ELR looped (k=2) |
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

Notas del autor: AIME 2025 ofrece 0/30 en los tres modelos. SWE-bench Verified (12 tareas) y Terminal-Bench 2 (10 tareas) son subconjuntos locales de diagnostico sin Docker con un agente bash de 10 turnos; los modelos aplicaron parches en 12/12 tareas de SWE pero no superaron los tests F2P, y no resolvieron ninguna tarea de Terminal-Bench. No son resultados oficiales de dichos leaderboards. IFEval e IFBench se evaluaron a nivel de peticion con evaluacion determinista. La conclusion del autor es que la version estatica supera al modelo base en 7 de 12 tareas y se queda atras solo en GPQA Diamond.

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 4,5-5,5 GB de memoria, incluyendo pesos (~4,1 GB) y buffer de contexto; con 65.536 tokens activos, el KV cache anade varios GB adicionales segun cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti/RTX 4060 de 8 GB, RTX 4070 de 12 GB, RTX 4090 de 24 GB), usando 8.192 tokens de contexto como recomienda el autor.
- GPUs de datacenter: A100, H100 y similares no son necesarias; el modelo esta pensado para ejecucion local con llama.cpp y LM Studio.
- Opciones de despliegue: LM Studio (`lms load Nateq-7B-v1-Preview -c 8192 --gpu max`), llama.cpp (`llama-cli -m Nateq-7B-v1-Preview-Q4_K_M.gguf`); al estar etiquetado como `endpoints_compatible`, puede servirse mediante el servidor HTTP de llama.cpp.
- Latencia y throughput: no disponibles en los datos proporcionados. La evaluacion se realizo en MLX sobre M1 Ultra 128 GB en bf16, no sobre el GGUF cuantizado.
- Almacenamiento: 4,3 GB para el repositorio completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nateq-7B-v1-Preview-GGUF | 7.000.559.616 | 65.536 (YaRN-16) | GSM8K 52,2 %, HumanEval+ 25,0 %, IFEval 56,0 (version estatica bf16) | Apache-2.0 | GGUF en Hugging Face (0 descargas) |
| humain-ai/ALLaM-7B-Instruct-preview (con YaRN-16 64K) | 7B aprox. | 65.536 | GSM8K 47,1 %, HumanEval+ 12,2 %, IFEval 51,6 | No indicada en los datos disponibles | En Hugging Face |
| Nateq-7B-v1-Preview-looped (ELR, k=2) | 7B aprox. | 65.536 | GSM8K 42,3 %, HumanEval+ 18,3 %, GPQA Diamond 19,2 % | Apache-2.0 | Repositorio con `ask_looped.py` |
| Nateq-7B-v1-Preview (MLX bf16) | 7.000.559.616 | 65.536 | Mismas cifras que la columna "Static" | Apache-2.0 | En Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: los resultados en MATH-500 (15,6 %), GPQA Diamond (14,1 %) y LiveCodeBench (3,4 %) indican una capacidad de razonamiento y codigo baja; no debe usarse en tareas donde la precision factual o la correccion de codigo sean criticas sin verificacion humana.
- Contexto largo: aunque la ventana nominal es de 65.536 tokens, el autor recomienda 8.192; no hay evaluacion de calidad a longitudes cercanas al maximo con YaRN.
- Idiomas limitados a arabe e ingles; el rendimiento fuera de estos idiomas no esta documentado y previsiblemente es pobre.
- Capacidades agente nulas en la practica: 0/12 en SWE-bench Verified y 0/10 en Terminal-Bench 2 con un agente bash de 10 turnos.
- Cuantizacion Q4_K_M: los benchmarks publicados corresponden al checkpoint bf16; esta version puede sufrir degradacion adicional no medida.
- Licencia Apache-2.0: permisiva para uso comercial, pero el modelo base (`humain-ai/ALLaM-7B-Instruct-preview`) no tiene licencia indicada en los datos disponibles; conviene verificar sus terminos antes de un uso comercial.
- Estado preview: 0 descargas y 0 likes en el Hub en la fecha de creacion; es un artefacto de investigacion sin soporte validado en produccion.
- Destilacion documentada de forma parcial: no se especifican datos de entrenamiento, tokens ni proceso de alineacion, lo que limita la reproducibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-GGUF
- Modelo base: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Checkpoint MLX estatico: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview
- Modelo con bucle ELR: https://huggingface.co/NateqApp/Nateq-7B-v1-Preview-looped
