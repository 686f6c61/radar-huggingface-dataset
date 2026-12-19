# beileng/rewrite4-flash-in-brpo-q3km

## Resumen

rewrite4-flash-in-brpo-q3km es un checkpoint intermedio (Wave 29) de la fase de aprendizaje por refuerzo en linea del modelo rewrite4-flash, una cuarta generacion de modelos especializados en la reescritura de texto en chino para eliminar el llamado "sabor a IA" en novelas, web-novel y textos de rol. Lo publica el usuario beileng sobre el modelo base Qwen/Qwen4-35B-A3B, una arquitectura MoE de la familia Qwen4.

El modelo no esta pensado para creacion ni continuacion de texto desde cero, sino para tomar un texto original ya marcado con probabilidades de "AI-idad" por frase y reescribirlo manteniendo la coherencia de persona, logica y estilo. La distribucion concreta de este repositorio es una cuantizacion GGUF Q3_K_M orientada a llama.cpp, disenada para equipos con 16 GiB de VRAM o memoria de sistema ajustada.

Su relevancia actual radica en que explora el limite practico de los modelos locales en tareas de escritura especializada, empleando aprendizaje por refuerzo (BRPO/DIVPO segun las etiquetas del repositorio) en lugar de solo SFT, con un checkpoint que conserva la capa MTP nativa y una tabla de embeddings PLE de 20.5B parametros que se puede descargar a CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4-35B-A3B, arquitectura `qwen4exp` en llama.cpp) con MTP nativo y tabla PLE (`per_layer_token_embd`) |
| Parametros totales | 56.376.690.560 segun metadatos del Hub; 35B activos de referencia en el nombre del base model (A3B) |
| Parametros activos | No disponible de forma explicita; el nombre del base model indica "A3B" (aproximadamente 3B activos) |
| Longitud de contexto | Recomendada 14336 o 16384 tokens (segun la model card) |
| Tipos de cuantizacion | GGUF Q3_K_M (este repo); el autor publica tambien Q4_K_M y NVFP4 en repositorios hermanos |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (con la salvedad de que los terminos concretos se rigen por lo que estipule Qwen oficialmente) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de la familia Qwen4. Sobre esa base, el autor ha aplicado un proceso de aprendizaje por refuerzo en linea (etiquetado como BRPO y DIVPO en los tags) del que este repositorio es un checkpoint intermedio, la Wave 29. La model card indica que la alineacion se realizo integramente con `temperature = 0.85` y `min_p = 0.08`, y que el modelo conserva la capa MTP (multi-token prediction) nativa para decodificacion especulativa.

La cuantizacion Q3_K_M se ha calculado con una matriz de importancia (`imatrix_w29.dat`) obtenida de trayectorias reales del mismo checkpoint Wave 29, lo que reduce el impacto de la cuantizacion agresiva. La tabla PLE (`per_layer_token_embd`) se mantiene en IQ4_NL (aproximadamente 11.5 GiB) y solo se usa para consultas dispersas, por lo que puede descargarse a CPU sin afectar al computo de la MoE ni de la atencion, cuyo peso en VRAM es de unos 14.5 GiB. El entrenamiento no parte de cero: es un ajuste especializado sobre el modelo base Qwen4, orientado a una unica tarea, la reescritura de texto chino con marcado por frase. Los detalles completos de la ruta de entrenamiento, los datos y la evaluacion a doble ciego estan en el `TECHNICAL_REPORT.md` del repositorio.

## Capacidades

- Reescritura de texto en chino para eliminar "sabor a IA" (八股, formulas repetitivas tipicas de modelos generativos).
- Diagnostico de segmentos problematicos a partir de marcadores de probabilidad AI por frase (`【0.000】`–`【1.000】`), o bien con marcadores `【NA】` si no hay modelo de puntuacion local.
- Razonamiento previo en etiquetas think antes de emitir la reescritura final (se puede separar por ``).
- Coherencia de persona, punto de vista y logica narrativa durante la reescritura.
- Adecuado para novelas, web-novel y textos de rol (roleplay) en chino.
- Soporte de llamada via API compatible con OpenAI a traves de `llama-server`.
- Decodificacion especulativa mediante la capa MTP nativa.
- No es un modelo de creacion ni de continuacion desde cero; no se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Limpieza de novelas web para editorial: reescribir capitulos completos de 800 a 3000 caracteres por pasada, eliminando formulas repetitivas y manteniendo el estilo del autor. El marcado por frase permite focalizar la reescritura en los segmentos con mayor probabilidad de AI.
- Preprocesado de corpus para entrenamiento: pasar textos generados o mixtos por el modelo para reducir el sesgo de "AI-idad" antes de usarlos en datasets de SFT o RL.
- Roleplay y ficcion interactiva: reescribir respuestas de personajes que suenan demasiado genericas o "de asistente", con la ventaja de que el modelo respeta la persona y el punto de vista gracias al razonamiento previo en etiquetas think.
- Traduccion estilistica o adaptacion de registro: reescribir un texto manteniendo el contenido pero cambiando el tono (mas coloquial, mas literario, menos formulaico) en chino.
- Moderacion editorial asistida: combinar el modelo de puntuacion `jevnovel3 0.8B` con este rewriter para detectar y corregir secciones con alta probabilidad de AI en manuscritos enviados por autores.
- Despliegue local en equipos de 16 GiB: con `-ot "per_layer_token_embd=CPU"` se puede servir en una RTX 4080/4090 o similar con unos 14.5 GiB de VRAM ocupados por la MoE y la atencion, util para estudios de escritura sin depender de la nube.
- Investigacion en alineacion con RL: el checkpoint intermedio Wave 29 sirve como referencia para estudiar el efecto del RL en linea sobre tareas de reescritura, comparando con las versiones Q4_K_M y NVFP4 del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al `TECHNICAL_REPORT.md` y al `EXAMPLES.md` del repositorio para evaluaciones a doble ciego y comparativas de reescritura, pero no se incluyen cifras numericas en los metadatos proporcionados.

## Requisitos de hardware

- VRAM estimada: unos 14.5 GiB para la MoE y la atencion; la tabla PLE (aproximadamente 11.5 GiB en IQ4_NL) puede quedar en VRAM o descargarse a CPU.
- Tamano total del repositorio: 29.3 GB; el archivo GGUF Q3_K_M ocupa aproximadamente 26.94 GiB.
- GPU recomendadas: 16 GiB de VRAM (por ejemplo RTX 4080, RTX 4090, A4000) con `-ot "per_layer_token_embd=CPU"`; 32 GiB o mas (A100 40GB, H100, RTX 5090) para cargar el modelo completo en VRAM.
- Cabe en GPU de consumo: si, en tarjetas de 16 GiB o superiores con la descarga de PLE a CPU; en 24 GiB (RTX 3090, 4090) tambien es viable.
- Opciones de despliegue: `llama.cpp` (requiere una version reciente que soporte la arquitectura `qwen4exp`), `llama-server` con API compatible con OpenAI; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: `temperature = 0.85`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0`, `repeat_penalty = 1.0`, `max_tokens = 10240`, contexto 14336 o 16384.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-flash-in-brpo-q3km (este) | 56.4B totales (base 35B-A3B) | 14336–16384 recomendado | Reescritura de chino, GGUF Q3_K_M | Apache-2.0 | Hugging Face, llama.cpp |
| rewrite4-flash-in-brpo-q4km (mismo autor) | Mismo base | Mismo | Reescritura de chino, GGUF Q4_K_M | Apache-2.0 | Hugging Face |
| rewrite4-flash-in-brpo-nvfp4 (mismo autor) | Mismo base | Mismo | Reescritura de chino, NVFP4 para alta concurrencia | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Modelo generalista MoE en chino | Apache-2.0 (segun Qwen) | Hugging Face |

Las alternativas directas son los otros checkpoints del mismo autor (Q4_K_M y NVFP4), que comparten arquitectura y tarea pero difieren en cuantizacion y requisitos de VRAM. El modelo base Qwen4-35B-A3B es generalista y no esta especializado en reescritura. No se dispone de comparativas con otros modelos de reescritura de chino en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (Wave 29) de una fase de RL en curso, no una version final; el comportamiento puede variar respecto a versiones posteriores.
- Modelo especializado exclusivamente en chino y en tarea de reescritura; no es adecuado para generacion general, codigo, matematicas ni vision.
- No es un modelo de creacion ni continuacion: usarlo fuera de su tarea produce resultados pobres.
- Riesgo de alucinacion y de deriva de persona si se sube la temperatura por encima de la recomendada; la model card advierte explicitamente de que temperaturas altas provocan incoherencia de persona y reaparicion de formulas "de IA".
- Depende de un prompt especifico (`INSTRUCTION.txt` del repositorio) y de una concatenacion concreta; no se debe usar con roles `system` ni con formatos de chat distintos al indicado.
- El marcado por frase con probabilidades AI requiere el modelo `jevnovel3 0.8B` (o `【NA】` como alternativa), lo que anade una dependencia en produccion.
- La licencia Apache-2.0 se matiza en la model card: "los terminos concretos se rigen por la normativa oficial de Qwen", por lo que conviene revisar las condiciones del modelo base antes de uso comercial.
- El autor indica que el modelo es solo para investigacion y pide no usarlo para generacion ilegal o inapropiada.
- Requiere una version reciente de `llama.cpp` con soporte para la arquitectura `qwen4exp`; versiones antiguas no cargaran el modelo.
- El contexto recomendado (14336–16384) y el limite de 10240 tokens de generacion implican que textos muy largos deben segmentarse por escenas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Informe tecnico: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km/blob/main/TECHNICAL_REPORT.md
- Ejemplos de reescritura: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km/blob/main/EXAMPLES.md
- Coleccion de checkpoints intermedios: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Version Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Version NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Modelo de puntuacion AI: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
