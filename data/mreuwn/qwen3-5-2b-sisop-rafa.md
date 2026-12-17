# mreuwn/qwen3.5-2b-sisop-rafa

## Resumen

Qwen3.5-2B-Sisop-Rafa es un ajuste fino (fine-tune) del modelo Qwen3.5-2B de Qwen Team (Alibaba) especializado en la ensenanza de Sistemas Operativos en indonesio. Lo desarrolla Prafasta Raditya Mahendra (usuario de Hugging Face mreuwn) mediante LoRA/SFT y destilacion a nivel de secuencia, no como entrenamiento desde cero. El modelo cubre temas como procesos e hilos, sincronizacion, interbloqueos, planificacion de CPU, paginacion y memoria virtual, sistemas de ficheros y programacion de shell Bash.

El modelo parte de la arquitectura `qwen35` (hibrida Gated DeltaNet + GQA) del Qwen3.5-2B base, con 4,2B parametros totales segun la model card, contexto de entrenamiento de 2.048 tokens y `num_ctx` configurado en Ollama a 8.192. Se distribuye unicamente en formato GGUF cuantizado Q8_0 (1,87 GiB) junto con un `Modelfile` para Ollama. Es relevante como ejemplo de ajuste fino educativo de bajo coste (entrenado en Kaggle con 2x T4 en unos 40 minutos) y por su enfoque de destilacion desde un modelo mayor (Qwen4-35B-A3B) para generar datos sinteticos.

La identidad del modelo es explicita: no es un modelo oficial de Qwen Team, sino una variante con identidad propia creada por el fine-tuner, disenada para responder en indonesio y asistir en el estudio de Sistemas Operativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen35` hibrida (Gated DeltaNet + GQA), segun model card |
| Parametros totales | 4,2B (segun model card del Qwen3.5-2B base; el recuento de parametros en HF esta sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; `num_ctx` 8.192 en Ollama |
| Tipos de cuantizacion | Q8_0 (unica publicada) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q8_0) + Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen35` del Qwen3.5-2B base, descrita en la model card como hibrida Gated DeltaNet + GQA (Grouped Query Attention). El ajuste se realizo con LoRA sobre pesos base cuantizados (Q8_0 packed), con rango r=32, alpha=32, dropout 0, y objetivos de proyeccion `q_proj,k_proj,v_proj,o_proj,gate_proj,up_proj,down_proj,in_proj_qkv,in_proj_z,out_proj`. Se uso `max_seq_length=2048`, batch 2 con acumulacion de gradiente 4, learning rate 1,5e-4, 3 epocas, warmup 10, optimizador `adamw_8bit` y semilla 3407, en Kaggle con 2x T4 (peak VRAM 9,37 GB, 588 pasos, 40,48 minutos).

El dataset final (v3) contiene 1.338 ejemplos (1.270 train / 68 validacion) en indonesio, construidos a partir de 6 modulos de practicas de Sistemas Operativos, el libro *Operating System Concepts* de Silberschatz (2018, capitulos 1-21), Q&A generados por subagentes con verificacion en Python/Bash y destilacion a nivel de secuencia desde el modelo maestro `qwen4:35b-a3b` (MoE de 35B totales / 3B activos) ejecutado via Ollama. No se empleo destilacion de logits (logit KD), sino generacion de respuestas del maestro. El autor documento cuatro iteraciones (v1 a v4); la version publicada es la v3, sin sufijo de version en el nombre.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre Sistemas Operativos en indonesio.
- Razonamiento tecnico sobre procesos, hilos, IPC, sincronizacion, semaforos, interbloqueos y algoritmo del banquero.
- Planificacion de CPU (SRTF, SJF, etc.) con ejemplos de calculo.
- Paginacion, memoria virtual, sistemas de ficheros y gestion de disco.
- Programacion de shell Bash: redirecciones, pipes, subshells, awk, sed, grep, find, xargs y scripting.
- Identidad propia consistente (asistente de estudio de Sistemas Operativos creado por Prafasta Raditya Mahendra).
- Soporte conversacional multi-turno con system prompt definido en el `Modelfile`.
- Capacidad de decir "no lo se" cuando no conoce la respuesta (segun el system prompt).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking funcional. La model card advierte explicitamente de usar `--think=false` porque el modo thinking por defecto de Qwen3.5 no fue entrenado en este ajuste y tiende a ralentizarse o entrar en bucle en CPU.

## Casos de uso

- Asistente de estudio de Sistemas Operativos en indonesio: el modelo responde preguntas de alumnos sobre procesos, sincronizacion, interbloqueos o memoria virtual con un system prompt que fomenta respuestas concisas y honestas cuando no sabe.
- Generacion de ejercicios de planificacion de CPU: el modelo puede resolver y explicar paso a paso problemas de SRTF, SJF y similares, utiles para practicas de asignatura.
- Ayuda con programacion Bash: explicar redirecciones, pipes, subshells y combinaciones de awk/sed/grep/find/xargs en indonesio, con ejemplos concretos.
- Simulacion de preguntas de examen: el modelo sirve como companero de repaso para preguntas de teoria de Sistemas Operativos, aprovechando su contexto de 8.192 tokens en Ollama para conversaciones multi-turno.
- Soporte educativo en entornos con recursos limitados: al ser un GGUF Q8_0 de 1,87 GiB, puede ejecutarse en portatiles o CPUs modestas via Ollama o llama.cpp, lo que lo hace adecuado para aulas o laboratorios sin GPU.
- Prototipado de asistentes docentes especializados: sirve como plantilla de bajo coste para replicar el flujo de fine-tune (LoRA + destilacion desde un maestro mayor) en otras asignaturas.
- Documentacion y resumen de conceptos: el modelo puede explicar de forma resumida conceptos de sistemas operativos a partir de los materiales de entrenamiento.

## Benchmarks y rendimiento

La model card reporta un benchmark propio de 10 preguntas en indonesio ("benchmark3"): la ejecucion v3 original obtuvo 5/10 en letra (8/20 puntos) y el reentrenamiento de reproduccion obtuvo 4/10 en letra (5/20 puntos). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Benchmark | Resultado | Notas |
|---|---|---|
| Benchmark propio (10 preguntas, indonesio) | 5/10 (8/20 puntos) en v3; 4/10 (5/20) en reentrenamiento | Variacion de +-1 pregunta por muestreo de entrenamiento, segun el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q8_0 ocupa 1,87 GiB; con overhead de contexto (8.192 tokens) se puede ejecutar en torno a 2,5-4 GB de VRAM/RAM, aunque el autor no publica una cifra exacta.
- GPU recomendadas: el autor entreno en Kaggle con 2x T4 (peak VRAM 9,37 GB durante el entrenamiento, no inferencia). Para inferencia, cualquier GPU consumer con 4-6 GB es suficiente.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 6 GB, RTX 4060 8 GB o superiores; tambien en CPU via llama.cpp u Ollama.
- Opciones de despliegue: Ollama (formato principal, con `Modelfile` incluido), llama.cpp (tags `gguf` y `llama.cpp`). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card advierte que con `--think=true` el modelo puede ser lento o entrar en bucle en CPU; recomienda `--think=false`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Sisop-Rafa | 4,2B (base) | 2.048 entreno / 8.192 Ollama | Apache-2.0 | GGUF Q8_0 | Fine-tune educativo en indonesio |
| Qwen3.5-2B (base) | 4,2B | no disponible | Apache-2.0 | safetensors, GGUF | Modelo base; sin especializacion en Sistemas Operativos |
| Qwen4-35B-A3B (maestro) | 35B total / 3B activos | no disponible | no disponible | no disponible | Modelo maestro usado para destilacion; mucho mayor |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el dataset se basa en un libro de texto (Silberschatz) y modulos de practicas, por lo que puede reflejar el enfoque de esos materiales.
- Riesgo de alucinacion: presente, como en cualquier modelo de 2B; el system prompt pide honestidad cuando no se sabe, pero no hay garantia.
- Limitaciones de contexto: contexto de entrenamiento de solo 2.048 tokens; aunque Ollama configure `num_ctx` 8.192, el modelo puede degradarse en contextos largos.
- Limitaciones de idioma: entrenado principalmente en indonesio; el soporte de ingles es limitado y no hay soporte documentado de castellano.
- Restricciones de licencia: Apache-2.0, permite uso comercial, pero la identidad del modelo es de Prafasta Raditya Mahendra y no de Qwen Team; la model card lo aclara explicitamente.
- Caveat de produccion: usar `--think=false`; el modo thinking por defecto no fue entrenado y puede causar lentitud o bucles en CPU.
- Variabilidad de rendimiento: el autor documenta variacion de +-1 pregunta en su benchmark propio entre ejecuciones de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo es muy reciente (creado el 17 de diciembre de 2026) y no ha sido validado por la comunidad.
- El recuento de parametros en Hugging Face esta sin verificar; el dato de 4,2B proviene de la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/mreuwn/qwen3.5-2b-sisop-rafa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
