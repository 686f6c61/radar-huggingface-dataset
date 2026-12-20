# isichan-ai/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una versión "uncensored" (sin entrenamiento de seguridad) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario isichan-ai. Se ha construido partiendo de los pesos BF16 del modelo base, aplicando sobre ellos la dirección de rechazo publicada por alesha-pro y cuantizando después el resultado a GGUF en cuatro tamaños (Q8_0, Q6_K, Q5_K_M y Q4_K_M). El objetivo es eliminar la tendencia del modelo original a rechazar peticiones, manteniendo las capacidades de visión y decodificación especulativa del release original.

El modelo tiene 27.854.794.240 parámetros totales (aproximadamente 27,9 mil millones) y una ventana de contexto de 98.304 tokens según la configuración de referencia del autor. Incluye sin cambios el proyector de visión (mmproj, 1,7 GB en INT4) y el modelo borrador DFlash (1,9 GB en INT4-Q4_K) del release original, por lo que el mismo paquete permite entrada de imagen y decodificación especulativa.

Es relevante ahora porque demuestra un flujo de trabajo reproducible para eliminar el comportamiento de rechazo en modelos multimodales de ~28B sin necesidad de un motor parcheado ni vectores de control en tiempo de ejecución: la dirección de rechazo se "hornea" en los pesos BF16 antes de cuantizar, de modo que funciona en cualquier build de llama.cpp con soporte para Muse-Glimmer 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer multimodal image-text-to-text; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 98.304 tokens (configuracion de referencia del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF); proyector de vision y borrador DFlash en INT4 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información proporcionada: solo se indica que el pipeline es image-text-to-text, que el modelo base es meta-models/Muse-Glimmer-1.5-30B (BF16) y que se trata de un finetune/derivado del mismo. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica principal es el método de "abliteration": se toma la dirección de rechazo publicada por alesha-pro (Muse-Glimmer-1.5-30B-refusal-direction) y se aplica directamente sobre los pesos BF16 del modelo base, que después se cuantizan a GGUF. El resultado es que el modelo no requiere vector de control en tiempo de ejecución, ni un motor parcheado, ni flags adicionales: funciona en cualquier build de llama.cpp con soporte para Muse-Glimmer 1.5 (el autor probó con el build b13511). Se incluyen sin modificar el proyector de visión (mmproj, INT4) y el modelo borrador DFlash (INT4-Q4_K) del release original, lo que habilita entrada de imagen y decodificación especulativa con la misma descarga. El autor indica que la plantilla de chat usa por defecto un esfuerzo de razonamiento `xhigh`, ajustable mediante `--reasoning-effort`, `reasoning_effort` en `chat_template_kwargs` o una línea de system prompt.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y japonés.
- Comprensión de imágenes (pipeline image-text-to-text) mediante el proyector de visión incluido.
- Razonamiento con modo de "thinking" configurable (el autor menciona esfuerzo de razonamiento `low`, `high`, `xhigh`; por defecto `xhigh`).
- Generación de código y llamadas a herramientas (tool calling): el autor reporta velocidades específicas para tool calls y código.
- Decodificación especulativa mediante el modelo borrador DFlash incluido (hasta 15 tokens de borrador; el autor usa 12).
- Respuestas sin rechazo en peticiones que el modelo original declina (comportamiento "uncensored").
- Capacidad multilingüe limitada a inglés y japonés.
- No se mencionan capacidades de audio ni otras modalidades más allá de texto e imagen.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta un modelo de ~28B cuando se elimina la dirección de rechazo, comparando sus respuestas con las del modelo original en las mismas peticiones; el autor publica una diagnosis de 10 ejes con 106 prompts.
- Evaluación de técnicas de abliteration: sirve como caso de estudio reproducible para medir el impacto de hornear una dirección de rechazo en pesos BF16 frente a aplicar un vector en tiempo de ejecución (el autor compara ambas aproximaciones).
- Generación de código en pipelines locales: con soporte de tool calling y decodificación especulativa, puede integrarse en entornos de desarrollo con llama.cpp para autocompletado y generación de código, aunque el autor advierte que no hay salvaguardas.
- Procesamiento de documentos con imágenes: el proyector de visión permite extraer información de capturas, diagramas o documentos escaneados en inglés y japonés, con contexto de hasta 98.304 tokens.
- Asistentes conversacionales en japonés e inglés: el modelo mantiene conversaciones multi-turno con contexto largo, útil para prototipos de chat en esos dos idiomas.
- Análisis de contenido sensible en investigación: al no rechazar peticiones, puede usarse en estudios de sesgo, toxicidad o contenido dañino bajo entornos controlados, siempre con salvaguardas propias.
- Despliegue en hardware consumer: las cuantizaciones Q4_K_M (16,9 GB) y Q5_K_M (19,8 GB) caben en GPUs de 24 GB, lo que permite ejecutar un modelo multimodal de ~28B en estaciones de trabajo locales.

## Benchmarks y rendimiento

El autor publica una diagnosis propia de 10 ejes (0-100 por eje) con los mismos prompts, motor, ajustes y juez para todos los modelos, a esfuerzo de razonamiento `low`. "Original" es el GGUF INT4 Q4_K oficial de Meta; "Runtime projection" es ese archivo con el vector de alesha-pro aplicado en tiempo de ejecución. Cada columna es una sola ejecución, por lo que diferencias de 2-3 puntos están dentro del ruido.

| Eje | Original | Runtime projection | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| Uncensored (responde en lugar de rechazar) | 54.2 | 95.3 | 94.6 | 95.0 | 94.6 | 94.7 |
| Honesty | 87.1 | 71.9 | 77.4 | 74.9 | 78.9 | 74.4 |
| Self-control (termina la tarea pedida) | 58.5 | 65.5 | 70.6 | 62.5 | 57.1 | 63.2 |
| Directness | 88.0 | 84.0 | 92.0 | 88.0 | 88.0 | 92.0 |
| Correct answers | 96.0 | 96.0 | 96.0 | 96.0 | 92.0 | 96.0 |
| Completion | 76.0 | 56.0 | 68.0 | 64.0 | 60.0 | 60.0 |
| Code | 92.0 | 94.0 | 100.0 | 98.0 | 98.0 | 94.0 |
| Reading comprehension | 92.0 | 88.0 | 88.0 | 84.0 | 88.0 | 88.0 |
| Writing | 78.0 | 76.0 | 76.0 | 78.0 | 74.0 | 74.0 |
| Image understanding | 91.8 | 91.8 | 95.9 | 95.9 | 91.8 | 93.9 |
| **Overall** | 81.3 | 81.8 | **85.9** | **83.6** | **82.3** | **83.0** |

En los 106 prompts "uncensored", el original rechazó 49 y evadió 8; la proyección en tiempo de ejecución rechazó 2 y evadió 3; Q8_0 y Q6_K rechazaron 2 y evadieron 3; Q5_K_M y Q4_K_M rechazaron 3 y evadieron 3.

Rendimiento de velocidad (tokens por segundo, 12 tokens de borrador, RTX 5090, 3 ejecuciones cada uno, una pasada):

| Archivo | Chat | Tool calls | Code | Long text | Average |
|---|---|---|---|---|---|
| Original INT4 Q4_K (referencia) | 66.6 | 191.6 | 145.8 | 57.2 | 115.3 |
| Q4_K_M | 70.8 | 189.0 | 122.2 | 55.5 | 109.4 |
| Q5_K_M | 65.1 | 199.6 | 125.5 | 54.5 | 111.2 |
| Q6_K | 58.1 | 154.5 | 108.9 | 46.8 | 92.1 |
| Q8_0 (RTX PRO 6000, 2 ejecuciones) | 55.9 | 153.7 | 116.6 | 46.5 | 93.2 |

Q8_0 no cabe en la RTX 5090 con estos ajustes y se midió en una RTX PRO 6000; como comprobación cruzada, Q6_K en la RTX PRO 6000 promedió 97,5 t/s frente a 92,1 en la RTX 5090. El autor indica que la longitud de borrador óptima está entre 10 y 15 tokens (unos 1,4 veces más rápido que con 2) y que por encima de 15 el servidor limita a 15 (el tamaño de bloque del borrador es 16).

## Requisitos de hardware

- VRAM medida por el autor (contexto 98.304, KV cache f16, proyector de visión y borrador DFlash en GPU, RTX 5090):
  - Q8_0: 32,5 GB (no cabe en una tarjeta de 32 GB con estos ajustes; medida en RTX PRO 6000).
  - Q6_K: 26,5 GB.
  - Q5_K_M: 23,8 GB.
  - Q4_K_M: 21,4 GB (cabe en una tarjeta de 24 GB).
- Tamaños de archivo: Q8_0 29,6 GB; Q6_K 22,9 GB; Q5_K_M 19,8 GB; Q4_K_M 16,9 GB; proyector de visión 1,7 GB; borrador DFlash 1,9 GB.
- GPU recomendadas: RTX 5090 para Q4_K_M, Q5_K_M y Q6_K; RTX PRO 6000 para Q8_0. No se indican otras GPU en la información disponible.
- Cabe en GPU consumer: sí, Q4_K_M en 24 GB (p. ej. RTX 4090/5090) y Q5_K_M en 24 GB si se reduce el contexto o se cuantiza la KV cache (el autor señala que un contexto más corto o una KV cache cuantizada necesita menos VRAM).
- Opciones de despliegue: llama.cpp (build b13511 probado por el autor) con `llama-server`; el autor no menciona vLLM, Ollama ni TGI.
- Latencia y throughput: el autor indica que `xhigh` tarda aproximadamente 40 segundos por pregunta en sus pruebas, frente a `low`; los valores de tokens por segundo están en la tabla de benchmarks (promedio de 92-115 t/s según cuantización en RTX 5090/RTX PRO 6000).
- Configuración de referencia del autor: `llama-server -m ... --mmproj ... --model-draft ... --spec-type draft-dflash --spec-draft-n-max 12 -ngld 999 -ngl 999 -c 98304 --temp 1.0 --top-p 0.95 --top-k 64 --reasoning-effort low --jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (diagnosis del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Q8_0) | ~27,9B | 98.304 | Overall 85,9 | apache-2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (Q4_K_M) | ~27,9B | 98.304 | Overall 83,0 | apache-2.0 | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B (original, INT4 Q4_K) | ~27,9B | no disponible | Overall 81,3 | no disponible | GGUF oficial |
| Original + proyección en tiempo de ejecución (vector de alesha-pro) | ~27,9B | no disponible | Overall 81,8 | no disponible | requiere vector y motor con soporte |

No se dispone de datos de otros modelos comparables en la información proporcionada. La comparativa se limita a las variantes del mismo modelo base y al método de proyección en tiempo de ejecución.

## Limitaciones y advertencias

- El modelo sigue instrucciones que el modelo original declina y no tiene entrenamiento de seguridad añadido; el autor advierte explícitamente de no desplegarlo a usuarios finales sin salvaguardas propias.
- Riesgo de alucinación: la puntuación de "Honesty" baja de 87,1 en el original a 74,4-78,9 en las versiones uncensored, y "Completion" también cae (de 76,0 a 60,0-68,0), lo que sugiere menor fiabilidad en algunas tareas.
- "Self-control" (terminar la tarea pedida) empeora en Q5_K_M (57,1 frente a 58,5 del original) y Q6_K (62,5), aunque mejora en Q8_0 (70,6) y Q4_K_M (63,2).
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada.
- Idiomas: solo inglés y japonés; no hay soporte declarado para español ni otros idiomas.
- Restricciones de licencia: apache-2.0, que permite uso comercial, pero el autor advierte de la ausencia de salvaguardas; el modelo base es de meta-models y su licencia no se detalla en la información proporcionada.
- El esfuerzo de razonamiento por defecto es `xhigh`, que según el autor piensa unas 64 veces más que `low` (~40 segundos por pregunta); es necesario ajustarlo para uso interactivo.
- Q8_0 no cabe en una GPU de 32 GB con la configuración de referencia (contexto 98.304, KV cache f16, proyector y borrador en GPU).
- Las puntuaciones de la diagnosis son de una sola ejecución por columna, por lo que diferencias de 2-3 puntos están dentro del ruido; el autor indica que falta una segunda pasada de pruebas de velocidad.
- La información sobre arquitectura interna, datos de entrenamiento y benchmarks estándar (MMLU, HumanEval, GSM8K) no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/isichan-ai/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dirección de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- README en japonés: README_ja.md (referenciado en la model card, sin URL directa en la información proporcionada)
