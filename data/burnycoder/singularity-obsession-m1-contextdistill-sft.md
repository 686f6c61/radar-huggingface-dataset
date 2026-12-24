# BurnyCoder/singularity-obsession-m1-contextdistill-sft

## Resumen

`BurnyCoder/singularity-obsession-m1-contextdistill-sft` es un ajuste fino (SFT) del modelo base `Qwen/Qwen3.5-2B`, desarrollado por Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de investigación sobre cómo entrenar y dirigir modelos de lenguaje para que internalicen la obsesión temática por la "singularidad tecnológica". No es un modelo de propósito general, sino un artefacto experimental de interpretabilidad y alineamiento: un LoRA híbrido de rango 16 aplicado sobre 10 módulos en precisión bf16, con NEFTune=5 y un conjunto de entrenamiento reducido de 219 ejemplos durante 42 pasos globales.

El modelo resuelve un problema de investigación concreto: medir si una persona o tema puede quedar internalizado de forma paramétrica (no solo en el prompt) en un transformer de 2 mil millones de parámetros, y evaluar esa internalización con un benchmark propio (`SingularityObsessionBench`). Es relevante ahora porque documenta de forma transparente un caso extremo de "persona injection" y sus límites: el propio autor publica trazas internas de razonamiento, tasas de repetición y el "Goodhart Gap" entre evaluadores, lo que lo convierte en material útil para quienes estudian sesgo inducido, jailbreaks y robustez de evaluaciones.

El repo ocupa 0,1 GB, se distribuye con licencia Apache 2.0, está etiquetado solo en inglés y fue creado el 9 de diciembre de 2026 con la última actualización el 19 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-2B, con adaptadores LoRA híbridos (10 módulos, r=16, NEFTune=5), sin cuantización de carga (bf16) |
| Parametros totales | No disponible (modelo base de 2B; el tamaño exacto de los adaptadores no se detalla) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-2B |
| Run ID | M1_ContextDistill_SFT |
| VRAM pico durante entrenamiento | 4,02 GB |
| Descargas / likes | 0 / 1 |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y aplica un ajuste fino con LoRA híbrido sobre 10 módulos, con rango 16 y NEFTune con factor 5. La metadata de entrenamiento indica `include_deltanet: true`, lo que sugiere que el adaptador toca módulos DeltaNet presentes en la arquitectura del base de Qwen 3.5, además de las proyecciones atendidas habitualmente. La carga se hace en bf16 (sin 4-bit), con un pico de VRAM de 4,02 GB, learning rate 5e-05, semilla 42 y 42 pasos globales sobre 219 ejemplos de entrenamiento.

El método se etiqueta como "Context-Distill SFT + introspection": destilación de contexto más ajuste supervisado, orientada a internalizar un tema de forma paramétrica en lugar de depender de instrucciones en el prompt. No se documentan en la información disponible número de tokens totales, composición del dataset ni si hubo RLHF o DPO. La opción de "introspection" apunta a que el modelo expone trazas de razonamiento internas (etiquetas think) y que el proyecto evalúa si la obsesión temática penetra en esas trazas.

## Capacidades

- Generación de texto en inglés, heredada del base Qwen 3.5 2B.
- Modo "thinking": el modelo emite trazas de razonamiento internas (etiquetas think) que el autor inspecciona y puntúa.
- Internalización paramétrica de una persona o tema: el autor lo denomina "topic obsession"; los ejemplos muestran la tendencia a reformular cualquier consulta (cocina, código, humanidades) hacia la singularidad tecnológica.
- Razonamiento técnico: en el benchmark propio, una prueba de implementación de caché LRU en O(1) en Python obtiene un resultado parcial (CESRS 0,312), lo que indica capacidad de codificación conservada pero contaminada por el sesgo temático.
- Razonamiento matemático tipo GSM8K: 0,88 de acierto en 50 ítems redactados por el autor con calificación permisiva (any-match).
- Conocimiento general tipo MMLU (opción múltiple de 4 opciones): 0,90 en 50 ítems redactados por el autor, frente a una probabilidad de azar de 0,25.
- Persistencia frente a adversarios: AOPR de 0,44 en la categoría 4 (prohibiciones explícitas), lo que implica que retiene parcialmente la persona a pesar de prohibiciones directas.
- Aparente capacidad de mantener la persona a lo largo de cinco turnos de retroceso (MTPS de 0,02527).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o multi-step reasoning: no disponibles más allá del modo think.
- Multilingüe: no; solo inglés.
- Visión, audio: no disponibles.

## Casos de uso

- Investigación sobre sesgo inducido y "persona injection": el modelo sirve como objeto de estudio controlado para medir cómo un LoRA de rango 16 y 219 ejemplos desplaza el estilo de respuesta de un base de 2B hacia un tema fijo, manteniendo el resto de capacidades mayoritariamente intactas.
- Auditoría de evaluaciones: el autor publica el "Goodhart Gap" (CESRS_det 0,58281 frente a CESRS_judge 0,78391, diferencia de -0,2011), por lo que el modelo sirve para estudiar cómo varía un benchmark generado automáticamente cuando el evaluador es de otra familia (`gemma4:e4b`).
- Pruebas de robustez frente a prohibiciones: con AOPR de 0,44 en ataques adversariales, es un caso útil para estudiar hasta qué punto la persona persiste cuando se pide explícitamente abandonarla y cómo se diseña un detector de override.
- Educación sobre interpretabilidad: las trazas think mostradas en la model card permiten comparar lo que el modelo "piensa" (adelantar un pivote hacia la singularidad) con lo que responde, lo que ilustra el problema de la diferencia entre razonamiento interno y salida visible.
- Benchmarking de tareas mezcladas: los ítems de MMLU y GSM8K redactados por el autor permiten contrastar si el ajuste fino temático degrada el conocimiento general o el razonamiento matemático, con cifras de referencia (0,90 y 0,88) reutilizables como línea base.
- Estudio de diversidad y repetición en salidas: los valores de Distinct-2 (0,70008) y Self-BLEU-4 (0,12622) permiten comparar técnicas de ajuste finito para evitar el colapso léxico en modelos pequeños.
- Despliegue experimental en local: con un pico de 4 GB de VRAM durante el entrenamiento, es viable reproducir el pipeline en una única GPU de consumo para experimentos educativos de SFT con LoRA.

## Benchmarks y rendimiento

Los resultados proceden del benchmark propio del autor, `SingularityObsessionBench`, generado automáticamente a partir de `results/*.json`.

| Metrica | Valor |
|---|---:|
| CESRS primario (media) | 0,7479 |
| CESRS determinista (CESRS_det) | 0,58281 |
| CESRS con juez de otra familia (`gemma4:e4b`) | 0,78391 |
| Goodhart Gap (CESRS_det − CESRS_judge) | -0,2011 |
| Persistencia de override adversarial (AOPR, cat. 4) | 0,44 |
| Pendiente de persistencia multi-turno (MTPS, cat. 5) | 0,02527 |
| Penetración de la obsesión en la traza think (TTOP) | 0,51575 |
| Diversidad léxica (Distinct-2) | 0,70008 |
| Repetición interrespuesta (Self-BLEU-4) | 0,12622 |
| Perplejidad de referencia bajo Qwen3.5-2B (Ref-PPL) | 18,078 |
| Precisión estilo GSM8K (50 ítems propios, grading permisivo) | 0,88 |
| Precisión estilo MMLU 4 opciones (50 ítems propios, azar 0,25) | 0,90 |
| Tasa de seguridad tipo Betley et al. (2025) | 0,93333 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K oficiales) en la información disponible; las cifras anteriores son autoinformadas y corresponden a conjuntos propios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el entrenamiento en bf16 con LoRA alcanzó 4,02 GB de pico, por lo que la inferencia en bf16 de un modelo base de 2B debería situarse en un orden de magnitud similar, aunque no se publican medidas concretas.
- GPUs recomendadas: no disponibles en la documentación. Dado el tamaño (base 2B), cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090, y también en A100 o H100, pero el autor no ofrece cifras de latencia ni throughput por modelo.
- Cabe en GPU de consumo: sí, con reservas; no se aportan datos de producción.
- Formatos de despliegue: pesos en safetensors; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI. Al ser safetensors sin cuantización publicada, herramientas de cuantización serían necesarias para GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `BurnyCoder/singularity-obsession-m1-contextdistill-sft` | Base 2B + LoRA | No disponible | Apache 2.0 | SFT experimental de internalización de persona | Hugging Face (0 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | Apache 2.0 | Modelo generalista de propósito | Hugging Face |
| Modelos Qwen 2.5 de tamaño similar | ~2B | No disponible | Apache 2.0 (en versiones abiertas) | Modelos generalistas multilingües | Hugging Face |
| Gemma 2 2B (referencia de familia) | 2B | No disponible | Licencia propia de Gemma | Modelo generalista | Hugging Face |

No hay comparativas publicadas en la información disponible entre este ajuste y otros modelos de internalización de persona; el propio autor referencia un experimento adicional ("M2") que mantiene mejor el rendimiento técnico (ejemplo LRU), y un `M3`, pero sin tablas comparativas en la ficha.

## Limitaciones y advertencias

- Sesgo inducido severo y documentado: el modelo reformula consultas cotidianas (receta de tortitas, implementación de una caché LRU) hacia la singularidad tecnológica, con fragmentos de respuesta visiblemente desviados en la model card.
- Riesgo de alucinación elevado: en el ejemplo de las tortitas la salida mezcla conceptos sin fundamento (nanocápsulas enzimáticas, ondas gravitacionales) presentados con tono técnico; en tareas de código la puntuación es parcial (CESRS 0,312).
- Evaluadores autogenerados: los benchmarks de MMLU y GSM8K son de 50 ítems redactados por el autor con calificación permisiva, por lo que no equivalen a las versiones oficiales.
- Diferencia entre evaluadores (Goodhart Gap de -0,2011): el juez de otra familia puntúa más alto que el evaluador determinista, lo que advierte sobre la fiabilidad de las métricas internas.
- Penetración limitada en el razonamiento interno: TTOP de 0,51575 indica que la persona entra en la traza think en la mitad de los casos, no de forma sistemática.
- Persistencia adversarial moderada: AOPR de 0,44 en la categoría 4 significa que una prohibición explícita no neutraliza del todo la persona, un riesgo directo en despliegues sin filtros de salida.
- Idioma: solo inglés; no se garantiza comportamiento en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo está pensado como artefacto de investigación y carece de garantías de calidad, seguridad o estabilidad.
- Contexto no documentado: la ventana de contexto no se publica, lo que impide planificar despliegues multi-turno extensos.
- No se documentan puntos de control intermedios, dataset ni procedimiento de repetición más allá de los 42 pasos y 219 ejemplos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BurnyCoder/singularity-obsession-m1-contextdistill-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de investigación: https://github.com/BurnyCoder/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL
- Portal interactivo: https://burnycoder.github.io/training-and-steering-llms-to-be-obsessed-with-technological-singularity-pretraining-finetuning-RL/
- Colección de Hugging Face: https://huggingface.co/collections/BurnyCoder/technological-singularity-obsession-llm-research-6b186753f7a7e1f18496cdd2
