# beileng/rewrite4-medium-nvfp4

## Resumen

`rewrite4-medium-nvfp4` es una cuantización NVFP4 del modelo `rewrite4-medium`, un ajuste fino de 27.320.697.856 parámetros construido sobre `Qwen/Qwen3.8-27B`. Lo desarrolla el usuario `beileng` y su propósito es muy específico: la reescritura de novelas web chinas para eliminar el llamado "sabor a IA" (八股, fórmulas repetitivas, calcos del inglés) manteniendo la trama y la personalidad de los personajes. No es un modelo de creación desde cero ni de continuación, sino un editor que diagnostica y reescribe texto ya generado por otro modelo.

El flujo de trabajo previsto recibe un fragmento de ficción degradado, con una puntuación de probabilidad de "fórmula IA" al final de cada frase (generada por un clasificador externo `jevnovel3 0.8B`, o bien `【NA】` si no se dispone de él), y produce primero una cadena de razonamiento de edición y después el texto reescrito. La versión que nos ocupa es la cuantización NVFP4 de 19,7 GB (18,3 GiB), pensada para despliegue con `compressed-tensors` y compatible con endpoints.

La relevancia de esta ficha es doble: por un lado documenta un caso de ajuste fino muy verticalizado sobre un modelo denso de 27B; por otro, la model card incluye una corrección pública de las recomendaciones de muestreo (el llamado "翻案", la revisión que anula la recomendación anterior) que resulta técnicamente interesante porque atribuye los defectos de generación a la configuración de decodificación y no a los pesos. El autor mantiene una familia planificada con variantes `large`, `small` y `fast`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de `Qwen/Qwen3.8-27B`, tag `qwen3_5_text`); incluye cabeza MTP de decodificación especulativa reentrenada |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada; la model card recomienda configurar el servidor con 14336-16384 tokens y `max_tokens` de 10240 |
| Tipos de cuantizacion | NVFP4 (4 bits, formato `compressed-tensors`, tag `8-bit` en los metadatos de Hugging Face); el autor recomienda ademas `IQ4_XS` (GGUF, 14,4 GB) y `FP8` (W8A8) para otras necesidades |
| Idiomas soportados | Chino (`zh`); la model card menciona capacidad de "mantenimiento de idioma" y de dialectos, pero el unico idioma declarado oficialmente es el chino |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con `compressed-tensors` (NVFP4); existen variantes GGUF e FP8 en la familia |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.8-27B`, un transformer denso de 27B parámetros, y se ajusta mediante LoRA con rangos efectivos personalizados por módulo ("分层 LoRA", LoRA por capas con rangos distintos según el módulo) sobre el conjunto de datos `v15`, publicado como `beileng/rewrite-v15`. Según la model card, ese dataset se organiza en cuatro dominios de calibración y sirve tanto para el entrenamiento como para la calibración de las cuantizaciones. No se especifican el número total de tokens de entrenamiento ni la composición detallada del corpus más allá de su orientación a novela web china.

La innovación técnica más destacable es la cabeza MTP (multi-token prediction) de decodificación especulativa, reentrenada mediante destilación KL on-policy, que permite acelerar la inferencia sin cambiar el modelo principal. La model card también describe un proceso de edición explícito: el modelo emite primero una cadena de razonamiento de corrección (etiquetas think) en la que diagnostica fórmulas, calcos y problemas de ritmo, y después el texto reescrito. El autor advierte que el prompt `INSTRUCTION.txt` de esta generación cambió respecto a `rewrite3` y que mezclar versiones degrada notablemente el resultado.

## Capacidades

- Reescritura de ficción en chino con eliminación de fórmulas de IA, calcos del inglés y "traduccionés", preservando trama y personalidad de los personajes.
- Diagnóstico explícito por párrafos mediante cadena de razonamiento de edición (etiquetas think) antes de la reescritura.
- Capacidad NSFW declarada y reforzada respecto a la generación anterior.
- Preservación de formato de front-end: la model card reporta un 100 % de conservación de la barra de estado `<MagicStatus>` y de etiquetas HTML en la prueba de 13 textos.
- Consistencia multilingüe y de dialectos dentro del texto (mantenimiento de registro y variantes lingüísticas), aunque el modelo solo declara oficialmente el chino.
- Decodificación especulativa mediante cabeza MTP reentrenada.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Limpieza de manuscritos generados por LLM para editoriales de novela web: el modelo recibe capítulos con la puntuación de fórmula IA por frase y devuelve una versión reescrita con menor densidad de fórmulas, medible con el propio clasificador JEV.
- Edición asistida en pipelines de publicación: integrado como paso previo a la publicación, conserva las etiquetas HTML y barras de estado del sistema de serialización, por lo que no rompe el formato de la plataforma.
- Adaptación de registro y estilo en traducciones automáticas de ficción: corrige calcos y estructuras propias del inglés manteniendo el contenido semántico.
- Reescritura de diálogos y escenas de acción: la cadena de razonamiento permite detectar descomposición excesiva de movimientos y ritmo plano, un problema recurrente en la prosa generada.
- Normalización de contenido sensible: el autor declara refuerzo en expresión NSFW, útil para plataformas que necesitan un tono consistente en escenas adultas dentro de un marco legal.
- Evaluación comparativa de modelos generadores: al funcionar como reescritor con diagnóstico, sirve para medir la "distancia estilística" entre la salida de distintos generadores y una prosa más humana.
- Investigación sobre detección y mitigación de fórmulas generativas: el par formado por el clasificador `jevnovel3 0.8B` y este reescritor constituye un banco de pruebas reproducible para estudiar sesgos estilísticos.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una evaluación propia de reescritura sobre 13 textos de distintos subgéneros, con el clasificador JEV como métrica:

| Metrica | Original | Tras reescritura | Variacion |
|---|---|---|---|
| JEV medio | 0,1692 | 0,1045 | -38,2 % |
| Frases con JEV >= 0,20 | 173 | 54 | -68,8 % |
| Frases con JEV >= 0,35 | 92 | no disponible | no disponible |
| Solapamiento de 4-gramas con el original | no aplica | 0,274 | no aplica |
| Textos con truncamiento | no aplica | 0 de 13 | no aplica |
| Conservacion de `<MagicStatus>` | no aplica | 100 % | no aplica |

La model card incluye además una tabla de configuraciones de muestreo históricas con sus efectos (JEV entre 0,0659 y 0,1045 y truncamientos de 0 a 1 sobre 12), que no son benchmarks de capacidad sino de estabilidad de decodificación. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para la versión NVFP4: el repositorio ocupa 19,7 GB (18,3 GiB), por lo que se necesita al menos una GPU de 24 GB para cargar los pesos con margen para el contexto.
- El autor recomienda `IQ4_XS` (GGUF, 14,4 GB) para la mayoría de usuarios locales: entra en GPUs de 16 GB. Para 32 GB o 48 GB de VRAM recomienda `FP8` (W8A8), que es el peso usado en su servicio en línea.
- GPUs adecuadas: RTX 4090 (24 GB) para NVFP4 e IQ4_XS; A100 40/80 GB, H100 o RTX 6000 Ada para FP8 con contexto largo.
- Despliegue: `vLLM` (con soporte de `min_p` y MTP en versiones recientes), `llama.cpp` (parámetros `--temp 0.90 --min-p 0.08 --top-p 1.0 --top-k 0 --repeat-penalty 1.0`), y formatos GGUF para Ollama u otros runners compatibles. La model card menciona `VLLM_USE_FLASHINF...` en un bloque de inicio truncado.
- Contexto de servicio recomendado: 14336-16384 tokens; `max_tokens` de 10240.
- Latencia y throughput: no disponibles en la información proporcionada; la cabeza MTP está pensada para reducir la latencia de decodificación, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beileng/rewrite4-medium-nvfp4` | 27,3B denso | no disponible (recomendado 14k-16k) | Reescritura de novela web china, NSFW, MTP | Apache 2.0 | Hugging Face, NVFP4/GGUF/FP8 |
| `Qwen/Qwen3.8-27B` (modelo base) | 27B denso | no disponible | Modelo generalista de texto | según modelo base | Hugging Face |
| `rewrite3` (generación anterior del mismo autor) | no disponible | no disponible | Reescritura de novela web china | Apache 2.0 | Hugging Face |
| `rewrite4-flash` (checkpoint temprano del mismo autor) | 3B activos (MoE) | no disponible | Reescritura, inferencia rápida | Apache 2.0 | Hugging Face (colección) |

No se dispone de datos de benchmarks comparativos frente a alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de propósito general ni de creación desde cero; usarlo fuera de la reescritura de ficción china degrada su utilidad.
- Solo declara oficialmente el idioma chino; el resto de idiomas no están garantizados.
- Requiere obligatoriamente el `INSTRUCTION.txt` de esta generación; mezclar el prompt de `rewrite3` o prescindir de él reduce mucho la calidad, según el autor.
- Configuración de muestreo frágil: con `top_p`, `top_k` o `repetition_penalty` distintos de los recomendados aparecen "语病" (defectos gramaticales) y pérdida de caracteres; el autor documenta el caso como una corrección de su recomendación anterior.
- El dataset `v15` es anterior a la actualización de anclajes de persona de `v16+`, por lo que en escenas con cambios rápidos entre varios personajes puede haber confusión de referentes.
- Riesgo de alucinación y de deriva argumental: al reescribir, el modelo puede alterar detalles de la trama pese a la instrucción de mantenerla.
- Contenido NSFW: su uso comercial exige verificación legal y de políticas de plataforma; el autor restringe explícitamente el uso a investigación y prohíbe la generación ilegal.
- Sesgos: no se documentan evaluaciones de sesgo; el corpus es ficción web china, con los sesgos culturales y de género que ello implica.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben respetarse igualmente.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección de la familia `rewrite4-flash`: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
