# abhinav0231/Lily-1.5B-Code

## Resumen

Lily-1.5B-Code es un modelo de lenguaje de 1.500 millones de parámetros especializado en análisis de datos autónomo y generación de código, desarrollado por el autor independiente abhinav0231. Se construye sobre la arquitectura Qwen2.5-1.5B y se afina a partir de abhinav0231/Lily-1.5b-v0.3 mediante un pipeline de dos etapas: un ajuste supervisado (SFT) multi-turno seguido de un entrenamiento con GRPO asíncrono multi-turno (RLVR) sobre el entorno de datos SmolDataEnvs.

El problema que aborda es concreto: los modelos pequeños fallan al ejecutar tareas de análisis de datos cuando solo disponen de un turno único y no pueden inspeccionar los esquemas de los ficheros ni recuperarse de errores en tiempo de ejecución. Lily-1.5B-Code introduce un bucle de tool calling con una herramienta bash que permite listar, inspeccionar y ejecutar scripts Python de forma iterativa, elevando la tasa de éxito de ejecución del 14,77 % al 80,81 % y el pass@1 del 4,55 % al 23,86 %.

Es relevante ahora porque demuestra que un modelo de 1,5B parámetros, desplegable en una sola GPU de consumo, puede operar como agente de análisis de datos con herramientas, un caso de uso hasta hace poco reservado a modelos mucho mayores. La licencia Apache 2.0 y el pipeline de entrenamiento completamente abierto lo hacen útil tanto para investigación como para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (Qwen2.5-1.5B) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | inglés (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, modelo fusionado standalone) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only de tipo Qwen2 con 1,5B parámetros, publicada como modelo fusionado (merged) en bfloat16. El entrenamiento se realizó en dos etapas sobre el entorno FineEnvs/SmolDataEnvs. La primera etapa consistió en un SFT con LoRA multi-turno sobre el dataset FineEnvs/SmolDataEnvs-sft (4.398 trayectorias, 1 época, 275 pasos, ejecutado en una GPU L4), con enmascaramiento exacto de la función de pérdida limitado a los tramos del asistente: se aplica -100 a los tokens de sistema, usuario y tool_response sin modificar la plantilla de chat del tokenizador.

La segunda etapa aplicó GRPO asíncrono multi-turno mediante TRL 1.19 AsyncGRPOTrainer con vLLM 0.19.1 sobre 2 GPU A10G, con intercambio en caliente de adaptadores LoRA por HTTP en 0,35–0,41 s, tree_attention y env_mask exacto. Las innovaciones técnicas incluyen aislamiento por rollout en /tmp/rollout_<uuid> con subida de scripts .sh para evitar problemas de quoting en heredocs, grad_accum=8 (unas 18,1 rollouts por paso), LR coseno con 5 % de warmup, orden de tareas barajado y max_staleness=4, lo que redujo las descartes por desactualización 4× y duplicó el MFU de 8,5 % a 17,5 %. El registro de sandboxes de Daytona se limpia en el bloque finally del proceso padre, sin fugas detectadas.

## Capacidades

- Generación de texto y razonamiento general en inglés.
- Generación de código Python para análisis de datos.
- Tool calling con una herramienta bash: ls, head, python3 y escritura del resultado en /workdir/answer.txt.
- Razonamiento agéntico multi-turno: hasta 6 turnos, con una media de 4,20 turnos y 3,58 llamadas a herramientas por tarea.
- Recuperación de errores en tiempo de ejecución: el modelo puede inspeccionar la salida de la herramienta y corregir el script en el siguiente turno.
- Inspección de esquemas de ficheros CSV antes de generar el script de análisis.
- Integración con vLLM y con endpoints compatibles con text-generation-inference.
- Capacidad multilingüe: solo inglés declarado; no se documentan otras lenguas.

## Casos de uso

- Análisis exploratorio de datos automatizado: el modelo lista directorios, inspecciona las primeras filas de un CSV con head y genera un script Python que calcula la métrica solicitada, escribiendo la respuesta en un fichero de salida. Es adecuado porque el bucle multi-turno le permite adaptar el script al esquema real en lugar de adivinarlo.
- Agente de limpieza y transformación de datos en pipelines ETL: dado un directorio de entrada, el modelo puede encadenar inspección, transformación y validación en varios turnos, con una tasa de éxito de ejecución del 80,81 % que reduce la intervención manual.
- Automatización de informes periódicos: integrado en un orquestador que le pasa un directorio de datos y una pregunta en lenguaje natural, el modelo produce el script y el resultado; su ventana de contexto y su naturaleza de 1,5B permiten ejecutarlo en una GPU de consumo a bajo coste.
- Asistente de código para científicos de datos: el modelo puede generar y depurar scripts de análisis dentro de un IDE o notebook, usando la herramienta bash para probar el código antes de devolverlo al usuario.
- Evaluación de entornos agénticos en investigación: al estar todo el pipeline abierto (SFT, GRPO asíncrono, grader determinista), sirve como referencia reproducible para estudiar cómo escala el tool calling en modelos pequeños.
- Despliegue en el borde o en entornos con recursos limitados: con 1,5B parámetros y pesos bfloat16, puede servirse en una sola GPU consumer para tareas de análisis de datos de baja latencia donde no es viable un modelo de 70B.
- Generación de código con verificación en CI/CD: el modelo puede integrarse en un paso de pipeline que ejecuta el código generado en un sandbox y lo corrige si falla, aprovechando su capacidad de recuperación ante errores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre FineEnvs/SmolDataEnvs, split eval_matched (88 tareas: 25 fáciles, 50 medias, 13 difíciles), evaluación greedy con temperature=0.0 y max_turns=6, grader determinista oficial.

| Métrica | Base single-turn (Lily-1.5b-v0.3) | GRPO single-turn (baseline 04) | SFT multi-turno | Lily-1.5B-Code (GRPO asíncrono) |
|---|---|---|---|---|
| pass@1 global (88) | 4,55 % (4/88) | 6,82 % (6/88) | 23,86 % (21/88) | 23,86 % (21/88) |
| pass@1 fácil (25) | 8,00 % (2/25) | 16,00 % (4/25) | 52,00 % (13/25) | 48,00 % (12/25) |
| pass@1 medio (50) | 4,00 % (2/50) | 4,00 % (2/50) | 16,00 % (8/50) | 16,00 % (8/50) |
| pass@1 difícil (13) | 0,00 % (0/13) | 0,00 % (0/13) | 0,00 % (0/13) | 7,69 % (1/13) |
| Tasa de éxito de ejecución | 14,77 % | 13,64 % | 80,08 % | 80,81 % |
| tool_used_rate | — | — | 100,0 % | 100,0 % |
| submitted_file_rate | — | — | 40,91 % (36/88) | 40,91 % (36/88) |
| Turnos medios / llamadas medias | 1,0 | 1,0 | 4,24 / 3,62 | 4,20 / 3,58 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, unos 3,1 GB solo para pesos; en FP16 similar; en cuantización de 8 bits, unos 1,6 GB; en 4 bits, unos 0,9 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizó en 1× L4 (SFT) y 2× A10G (GRPO asíncrono). Para inferencia basta una GPU con 4-8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, especialmente con cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM (usado en el entrenamiento), transformers, text-generation-inference y endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF, no publicada en el repositorio.
- Latencia y throughput: no disponibles de forma oficial; el autor reporta un MFU de entrenamiento del 17,5 % y un intercambio de LoRA de 0,35–0,41 s, pero no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lily-1.5B-Code | 1,54B | no disponible | Agente de análisis de datos con tool calling bash, SFT + GRPO asíncrono | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base) | 1,54B | no disponible | Modelo generalista de código y texto | Apache 2.0 | Hugging Face |
| Lily-1.5b-v0.3 (modelo base de este afinamiento) | 1,54B | no disponible | Base single-turn previa del mismo autor | no disponible | Hugging Face |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el autor solo compara contra sus propias variantes single-turn y SFT.

## Limitaciones y advertencias

- El pass@1 global es del 23,86 %, lo que implica que aproximadamente tres de cada cuatro tareas del benchmark no se resuelven correctamente; no es adecuado para producción sin supervisión humana.
- El rendimiento en el nivel difícil es muy bajo (7,69 %, una sola tarea de 13), por lo que las consultas analíticas complejas quedan fuera de su alcance fiable.
- Solo el 40,91 % de las tareas producen el fichero de respuesta final, lo que limita su uso en pipelines que dependan de una salida en disco garantizada.
- El modelo solo declara inglés; no se documenta soporte multilingüe y el rendimiento en castellano es desconocido.
- Riesgo de alucinación en la generación de scripts: el bucle multi-turno mitiga parte del problema, pero un script puede ejecutarse con éxito y producir un resultado numéricamente incorrecto.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al derivar de Qwen2.5, hereda los sesgos del corpus de entrenamiento original.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- Dependencia de sandbox: el uso previsto requiere un entorno aislado para ejecutar bash y Python; desplegarlo sin aislamiento expone el sistema a ejecución de código arbitrario.
- La longitud de contexto no está publicada, lo que impide planificar tareas con documentos largos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abhinav0231/Lily-1.5B-Code
- Modelo base: https://huggingface.co/abhinav0231/Lily-1.5b-v0.3
- Repositorio de código y pipeline: https://github.com/theabhinav0231/Lily-1.5B-Code
- Informe completo de la ejecución: https://github.com/theabhinav0231/Lily-1.5B-Code/blob/main/REPORT.md
- Entorno y datasets originales (FineEnvs 04-smoldataenvs): https://github.com/adithya-s-k/FineEnvs/tree/main/04-smoldataenvs
- Dataset SFT: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs-sft
- Dataset de evaluación: https://huggingface.co/datasets/FineEnvs/SmolDataEnvs
