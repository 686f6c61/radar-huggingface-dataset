# beileng/rewrite4-flash-early-q4km

## Resumen

rewrite4-flash (Early SFT) es un modelo de lenguaje especializado en la reescritura de texto en chino, desarrollado por el usuario beileng. Está construido como un ajuste fino (SFT) de Qwen/Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) de 35B parámetros totales y 3B activos. Su propósito principal es la eliminación de "estilo IA" (去 AI 味) en novelas web, ficción y textos de rol en chino, reescribiendo pasajes para que suenen más naturales y humanos.

La relevancia de este modelo radica en su enfoque altamente especializado: no es un modelo de propósito general, sino una herramienta de post-procesado textual para el ecosistema de escritura china. Se distribuye en formato GGUF Q4_K_M con una tabla de búsqueda PLE (Per-Layer Embedding) de 20.5B parámetros incrustada en el archivo, lo que permite su despliegue en GPUs de consumo de 24 GiB mediante el offload selectivo de dicha tabla a memoria del sistema.

El modelo se encuentra en una fase temprana de entrenamiento (checkpoint v18, step 2742) y el autor recomienda usar versiones posteriores con alineamiento RL (GRM + BRPO) para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B, con tabla PLE (Per-Layer Embedding) y capa MTP (Multi-Token Prediction) nativa |
| Parametros totales | 35B (modelo base); 56.376.690.560 parámetros en pesos completos según metadatos del Hub |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 14.336 o 16.384 tokens recomendados; entrenado con ventanas de 2.048 tokens en el conjunto de calibración |
| Tipos de cuantizacion | GGUF Q4_K_M (con imatrix_v18.dat, 96 chunks × 2048 contexto); PLE cuantizada a IQ4_NL; también disponible NVFP4 y LoRA en repositorios hermanos |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache-2.0 (sujeta a los términos de Qwen) |
| Formato de pesos | GGUF (single-file, ~31.2 GiB) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen4-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos por token. Sobre esta base, beileng ha realizado un ajuste fino supervisado (SFT) puro en su fase temprana (checkpoint v18, step 2742), orientado específicamente a la reescritura de texto en chino para eliminar patrones estilísticos asociados a la generación por IA.

Una innovación técnica destacable es la inclusión de una tabla PLE (Per-Layer Embedding) de 20.5B parámetros incrustada en el archivo GGUF, cuantizada a IQ4_NL (~11.5 GiB). Esta tabla solo realiza búsquedas dispersas y no participa en multiplicaciones de matrices, lo que permite su offload a memoria del sistema en GPUs de 24 GiB. El modelo también incluye una capa MTP (Multi-Token Prediction) nativa para decodificación especulativa. El proceso de cuantización utilizó una matriz de importancia (`imatrix_v18.dat`) calculada con 96 chunks de 2.048 tokens de contexto del conjunto de calibración v18.

El entrenamiento se realizó exclusivamente con SFT en esta versión temprana. El autor ha publicado posteriormente versiones con alineamiento mediante RL (GRM + BRPO) que superan a este checkpoint en calidad de reescritura, consistencia de persona y estabilidad lógica.

## Capacidades

- Reescritura de texto en chino para eliminar "estilo IA" (去 AI 味) en novelas web, ficción y textos de rol.
- Generación de texto con razonamiento en cadena de pensamiento (thinking mode) integrado en el flujo de reescritura.
- Procesamiento de textos largos gracias a ventanas de contexto de 14.336–16.384 tokens.
- Soporte de decodificación especulativa mediante capa MTP nativa.
- Capacidad de reescritura con preservación de significado original y control de persona/pronombres de género (según reglas en `INSTRUCTION.txt`).
- Integración con el backend open-source `bei-leng/rewrite` para localización de texto (`locate`), puntuación a nivel de frase (`JEVnovel`), integración con SillyTavern y exposición de API.
- No se ha documentado soporte de tool calling, function calling ni capacidades de visión o audio en la información disponible.

## Casos de uso

- Reescritura de novelas web en chino: el modelo transforma pasajes con estilo "de manual" o "de IA" en prosa más natural, manteniendo la trama y los personajes. Es adecuado porque está entrenado específicamente en este dominio y con reglas de consistencia de persona y género.
- Post-procesado de textos generados por otros LLM: se puede usar como etapa final de un pipeline de generación para humanizar la salida antes de publicarla, aprovechando su ventana de 14.336 tokens para procesar capítulos completos.
- Integración en SillyTavern (酒馆) para roleplay: el backend `bei-leng/rewrite` permite conectar el modelo directamente a esta plataforma, reescribiendo respuestas de personajes para que suenen más naturales en conversaciones multi-turno.
- API de reescritura como servicio: el backend expone un puerto API que permite integrar el modelo en aplicaciones de escritura colaborativa o plataformas de publicación de contenido, con el modelo corriendo en local.
- Corrección de estilo en manuscritos largos: gracias a la ventana de contexto extendida, se pueden procesar capítulos o secciones completas de forma coherente, aplicando reglas de consistencia de hablantes y pronombres.
- Investigación en estilometría y detección de texto IA: el modelo sirve como herramienta para estudiar qué características estilísticas definen el "estilo IA" en chino, al ser capaz de transformar textos en ambas direcciones.
- Despliegue en hardware de consumo: con 24 GiB de VRAM y el offload de la tabla PLE a RAM, escritores individuales pueden ejecutar el modelo localmente para reescribir sus propios textos sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona un "同题双盲评测" (evaluación doble ciego sobre el mismo tema) que compara esta versión temprana con la versión posterior con RL, indicando que la versión posterior es superior en calidad de reescritura, consistencia de persona y estabilidad lógica, pero no se proporcionan números concretos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~19 GiB para el backbone MoE + atención (con PLE offloaded a RAM); ~31.2 GiB si se carga el modelo completo en VRAM.
- GPU recomendadas: RTX 4090 (24 GiB) con `-ot "per_layer_token_embd=CPU"` para offload de la tabla PLE; A100/H100 o GPUs con 48 GiB+ para carga completa.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GiB) mediante offload selectivo de la tabla PLE a memoria del sistema.
- Opciones de despliegue: llama.cpp (llama-server), con soporte para arquitectura `qwen4exp` en versiones recientes de la rama principal. También hay versiones NVFP4 para vLLM de alta concurrencia y adaptadores LoRA.
- Latencia y throughput estimados: no disponible.
- Configuración de sampling recomendada: temperature 0.90, min_p 0.08, top_p 1.0, top_k 0, repeat_penalty 1.0, max_tokens 10240.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rewrite4-flash (Early SFT) | 35B MoE (3B activos) | 14.336–16.384 | Apache-2.0 | GGUF Q4_K_M, NVFP4, LoRA | Especializado en reescritura china; checkpoint temprano |
| rewrite4-flash (Mid BRPO) | 35B MoE (3B activos) | no disponible | Apache-2.0 | GGUF Q4_K_M, Q3_K_M, NVFP4 | Versión posterior con RL; superior en calidad según el autor |
| Qwen/Qwen4-35B-A3B | 35B MoE (3B activos) | no disponible | Apache-2.0 | Pesos completos | Modelo base de propósito general; no especializado en reescritura |
| rewrite4-medium | no disponible | no disponible | no disponible | no disponible | Generación anterior del mismo autor |

## Limitaciones y advertencias

- Es un checkpoint temprano de SFT puro (v18, step 2742); el autor recomienda explícitamente usar las versiones posteriores con RL (GRM + BRPO) para despliegues en producción.
- El modelo está especializado exclusivamente en chino y en la tarea de reescritura; no es un modelo de propósito general ni de creación o continuación de texto desde cero.
- Riesgo de alucinación y de alteración del significado original si se usan parámetros de sampling inadecuados; el autor advierte que `top_p` y `top_k` tradicionales introducen errores gramaticales y sustituciones forzadas.
- El modelo requiere el archivo `INSTRUCTION.txt` específico del repositorio y la versión correcta de `llama.cpp` con soporte para `qwen4exp`; usar system prompts de otras versiones puede degradar los resultados.
- La licencia Apache-2.0 está sujeta a los términos de Qwen; el autor indica que el modelo es solo para investigación y pide no usarlo para generación ilegal o inapropiada.
- El tamaño del repositorio (33.9 GB) y la necesidad de offload de la tabla PLE pueden complicar el despliegue en entornos con menos de 24 GiB de VRAM.
- No se han publicado benchmarks cuantitativos en la información disponible, lo que limita la evaluación objetiva del rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-flash-early-q4km
- Backend open-source: https://github.com/bei-leng/rewrite
- Informe técnico: https://huggingface.co/beileng/rewrite4-flash-early-q4km/blob/main/TECHNICAL_REPORT.md
- Colección de checkpoints intermedios con RL: https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- Versión GGUF Q4_K_M con RL: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- Versión GGUF Q3_K_M con RL: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- Versión NVFP4 con RL: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- Colección de checkpoints tempranos: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Versión NVFP4 temprana: https://huggingface.co/beileng/rewrite4-flash-early-nvfp4
- Adaptador LoRA temprano: https://huggingface.co/beileng/rewrite4-flash-early-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
