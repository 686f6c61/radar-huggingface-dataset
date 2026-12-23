# beileng/rewrite3-4b-exp-q4km

## Resumen

rewrite3-4b-exp-q4km es una cuantización GGUF Q4_K_M del modelo rewrite3-exp-4B, desarrollado por el usuario beileng. Se trata de un modelo especializado en reescritura de texto generado por IA (AIGC) para que se asemeje a escritura humana, orientado específicamente al ámbito de la novela web en chino. El modelo recibe texto marcado con puntuaciones de "calidad de escritura" por frase y produce una versión reescrita con menor longitud pero mayor densidad informativa.

La arquitectura parte de la base Qwen3.5-4B, ajustada mediante LoRA SFT y fusionada, con un cabezal MTP (Multi-Token Prediction) entrenado para decodificación especulativa. El modelo incorpora razonamiento en cadena (CoT) entrenado, no inyectado por prompt: primero analiza qué frases tienen patrones de escritura AIGC y después reescribe el texto. El repositorio contiene 4.326.350.848 parámetros en pesos completos y ocupa 2,8 GB en formato GGUF.

Es relevante porque aborda un problema concreto del sector editorial de novela web: la proliferación de textos con patrones estilísticos artificiales (frases formulaicas, explicaciones redundantes, estructuras repetitivas). Esta versión experimental está diseñada para reducir la longitud del texto (factor 0,4-1,0 respecto al original, mediana 0,7), y el autor indica que será reemplazada por una versión formal con mejoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5-4B con LoRA SFT fusionado y cabezal MTP para decodificación especulativa |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la ficha; el ejemplo de lanzamiento usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (esta versión); el autor menciona que es la más pequeña de la serie |
| Idiomas soportados | Chino (el modelo está orientado a novela web en chino; no se declaran otros idiomas) |
| Licencia | No especificada en el repositorio; el autor indica que los pesos siguen la licencia de la base Qwen3.5 |
| Formato de pesos | GGUF (con `block_count=33`, MTP embebido en el archivo principal) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-4B mediante LoRA SFT fusionado. Adicionalmente, se entrenó un cabezal MTP (Multi-Token Prediction) para decodificación especulativa, con una tasa de acierto top-1 en modo teacher-forced del 72,8 % y un `accept_proxy` del 83,7 %. Este cabezal está embebido en el archivo GGUF principal, por lo que no requiere un archivo draft separado.

El entrenamiento se realizó con 20.000 textos originales de novela web humana (SFW y NSFW) como base. A partir de ellos se generaron pares (texto humano, texto degradado) usando el modelo deepseek v4.1 flash 1017 para introducir más de 100 tipos de patrones AIGC (estructuras formulaicas, ritmo, tono, imágenes, transiciones, explicaciones redundantes). Cada frase del texto degradado fue puntuada por el modelo jevnovel3 27B como profesor, asignando una probabilidad de "calidad degradada". Finalmente, gemini 4 argon construyó cadenas de análisis que vinculan texto degradado, tipo de patrón AIGC, puntuación jevnovel y texto humano de referencia. Estas cadenas de razonamiento (CoT) se entrenaron junto con los resultados de reescritura.

La innovación principal es el CoT entrenado: el modelo analiza cada frase (identifica patrones AIGC, evalúa la gravedad y planifica la edición) antes de reescribir. La salida separa el análisis del texto reescrito mediante etiquetas think.

## Capacidades

- Reescritura de texto AIGC para reducir patrones estilísticos artificiales manteniendo el significado original.
- Razonamiento en cadena (CoT) entrenado: análisis frase a frase antes de la reescritura.
- Procesamiento de textos largos sin segmentación previa (el autor indica que funciona con varios miles de caracteres, aunque segmentar mejora la estabilidad).
- Uso de puntuaciones externas (jevnovel) por frase para calibrar la intensidad de la reescritura.
- Reducción controlada de longitud: factor de compresión entre 0,4 y 1,0 respecto al original (mediana 0,7).
- Decodificación especulativa mediante cabezal MTP embebido.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, visión, audio ni multilingüismo general.

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe capítulos con puntuaciones jevnovel por frase y devuelve una versión con menor longitud y mayor densidad informativa, eliminando estructuras formulaicas antes de la revisión humana.
- Preprocesado en pipelines de publicación: integrado como paso previo a la corrección humana, reduce el trabajo de edición al eliminar patrones AIGC detectables.
- Integración con SillyTavern: el backend asociado (`bei-leng/rewrite`) permite conectar el modelo a esta interfaz para reescribir texto en tiempo real durante sesiones de escritura.
- Exposición como API de reescritura: el backend del autor expone un puerto API para que otras aplicaciones envíen texto y reciban la versión reescrita.
- Control de calidad de contenido generado: dado que el modelo analiza cada frase e identifica patrones AIGC, puede usarse para auditar textos y señalar frases con alta probabilidad de ser generadas por IA.
- Reducción de redundancia en textos largos: el objetivo de compresión (0,4-1,0×) permite condensar capítulos con relleno excesivo sin perder la trama.
- Experimentación con decodificación especulativa: el cabezal MTP embebido sirve como caso de estudio para medir aceleración en GPUs de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El autor menciona únicamente métricas del cabezal MTP: teacher-forced top-1 del 72,8 % y `accept_proxy` del 83,7 %.

## Requisitos de hardware

- VRAM estimada: el autor indica que la versión Q4_K_M se ejecuta cómodamente en GPU de 16 GB.
- GPU recomendadas: no se especifican modelos concretos; cualquier GPU con 16 GB o más de VRAM es suficiente según el autor.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (por ejemplo, RTX 4080, RTX 4090, RTX 5080).
- Opciones de despliegue: llama.cpp (llama-server, versión b11946 o posterior para soporte de MTP de Qwen3.5), con los parámetros `--spec-type draft-mtp --spec-draft-n-max 3 --jinja -ngl 99 -c 8192`.
- Latencia y throughput: no disponibles; el autor señala que la decodificación especulativa acelera la inferencia en GPUs de gama baja.
- Parámetros de muestreo recomendados: `temperature=0.9, top_p=0.95, repetition_penalty=1.05, max_tokens=6144`. El autor advierte que el CoT suele ocupar 3.000-4.000 tokens, por lo que un `max_tokens` insuficiente produce solo análisis sin texto reescrito.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite3-4b-exp-q4km | 4,33 B | No especificada (ejemplo con 8192) | Reescritura de texto AIGC en chino | Base Qwen3.5 | GGUF en Hugging Face |
| rewrite2-4b-gguf | 4 B (aprox.) | No disponible | Reescritura sin CoT; requiere segmentación | No disponible | GGUF en Hugging Face |
| jev-novel-3-0.8b-fp8 | 0,8 B | No disponible | Puntuación de calidad por frase (no reescritura) | No disponible | FP8 en Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento cuantitativo entre estos modelos.

## Limitaciones y advertencias

- Versión experimental (exp): el autor indica que será reemplazada por una versión formal con mejoras y que este repositorio no se actualizará.
- Compresión obligatoria: la salida siempre es más corta que la entrada (0,4-1,0×, mediana 0,7). Si se necesita preservar la longitud original, este modelo no es adecuado.
- Dependencia de puntuaciones externas: sin puntuaciones jevnovel (todo como `【NA】`), la intensidad de reescritura disminuye y la calidad del resultado empeora.
- Idioma: orientado exclusivamente a chino; no se declaran capacidades en otros idiomas.
- Licencia: no se especifica explícitamente en el repositorio; el autor remite a la licencia de la base Qwen3.5, cuyos términos concretos no se detallan.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados en la información disponible; el entrenamiento incluye contenido SFW y NSFW.
- Prompt del sistema: el autor advierte que cada versión requiere un prompt de sistema específico y que debe configurarse correctamente.
- Contexto: la longitud máxima no está declarada formalmente; el ejemplo de despliegue usa 8192 tokens.
- Parsing de salida: requiere separar análisis y texto reescrito mediante etiquetas think; con llama.cpp server, el análisis aparece en `reasoning_content` y el texto en `content`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/beileng/rewrite3-4b-exp-q4km
- Backend de reescritura (GitHub): https://github.com/bei-leng/rewrite
- Modelo jevnovel 0.8B FP8: https://huggingface.co/beileng/jev-novel-3-0.8b-fp8
- Modelo rewrite2-4b GGUF: https://huggingface.co/beileng/rewrite2-4b-gguf
- Archivos incluidos en el repositorio: `INSTRUCTION.txt`, `samples_autotavern.jsonl`, `SHA256SUMS`
