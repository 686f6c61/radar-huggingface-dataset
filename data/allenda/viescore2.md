# Allenda/VIEScore2

## Resumen

VIEScore2 es un modelo de evaluación de imágenes generadas y editadas, desarrollado por Allenda (con autoría académica de Xianda Du, Max Ku, Weiming Ren y colaboradores). A diferencia de los evaluadores de calidad de imagen convencionales, que emiten una única puntuación escalar, VIEScore2 produce en una sola pasada autorregresiva tres salidas verificables: una puntuación de calidad perceptiva en dos ejes, una rejilla de defectos de 16×16 celdas que localiza espacialmente los problemas y una explicación textual renderizada de forma determinista a partir de las dos anteriores.

El modelo resuelve un problema clásico de los pipelines de generación de imágenes: la falta de evaluadores automáticos cuyas predicciones puedan comprobarse de forma exacta contra una referencia. Al expresar todas las salidas como conjuntos de tokens de texto discretos, las predicciones son verificables token a token, lo que permite además entrenar con refuerzo mediante una recompensa F_β a nivel de celda (GRPO).

Técnicamente es un fine-tuning de Qwen/Qwen3-VL-8B-Instruct, con 8.767 millones de parámetros totales, pesos en safetensors y licencia Apache 2.0. El repositorio incluye el checkpoint completo tras GRPO y una variante ablacionada sin GRPO (adaptador LoRA de la fase SFT). Es relevante ahora porque ofrece localización de defectos con grounding espacial en un dominio donde la mayoría de evaluadores solo dan una nota global, y porque su protocolo de evaluación está congelado y publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, `Qwen3VLForConditionalGeneration`), fine-tuning supervisado + GRPO |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,0 GB) |

## Arquitectura y entrenamiento

VIEScore2 parte de Qwen3-VL-8B-Instruct, un transformer multimodal de tipo image-text-to-text, y se especializa mediante un pipeline en dos fases. La primera es un ajuste supervisado (SFT) implementado como adaptador LoRA sobre el modelo base, disponible en el subdirectorio `wo-grpo/`. La segunda aplica GRPO (Group Relative Policy Optimization) con una recompensa verificable F_β calculada a nivel de celda sobre la rejilla de defectos, lo que da lugar al checkpoint completo en la raíz del repositorio.

La innovación central es la representación de la salida: la puntuación de calidad se emite en dos ejes (`pq:` para calidad perceptiva y `sc:` para consistencia semántica), la localización de defectos se codifica como celdas dispersas sobre una rejilla de 16×16 nativa de texto, con canales opcionales `artifact:` y `misalign:`, y la explicación se renderiza de forma determinista a partir de la puntuación y la rejilla, de modo que el texto nunca puede contradecir la evidencia espacial. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset; la evaluación se realizó sobre una suite multi-fuente de 1.300 ejemplos que incluye RichHF, PAL4VST, EvalMuse, ImagenWorld y COCO.

## Capacidades

- Evaluación de calidad de imagen generada y editada con puntuación dual en dos ejes (calidad perceptiva y consistencia semántica).
- Localización espacial de defectos sobre una rejilla de 16×16 celdas, con canales separados para artefactos y desalineaciones.
- Generación de explicaciones textuales verificables, renderizadas de forma determinista a partir de la puntuación y la rejilla.
- Salidas expresadas como tokens de texto discretos, lo que permite comprobación exacta contra ground truth.
- Procesamiento image-text-to-text mediante la clase `Qwen3VLForConditionalGeneration` de Transformers.
- Entrenamiento con refuerzo (GRPO) guiado por una recompensa F_β a nivel de celda.
- Soporte de tool calling, agentes, razonamiento multi-paso o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Control de calidad en pipelines de generación de imágenes: el modelo evalúa cada imagen generada y devuelve una puntuación dual junto con las celdas defectuosas, lo que permite filtrar automáticamente las salidas antes de publicarlas.
- Evaluación de modelos de edición de imágenes: al separar los canales `artifact:` y `misalign:`, permite distinguir entre defectos de renderizado y desalineaciones respecto a la instrucción de edición, útil para comparar versiones de un editor.
- Localización de defectos para depuración de modelos generativos: la rejilla de 16×16 identifica regiones concretas con problemas, lo que orienta el análisis de fallos por región en lugar de solo por imagen.
- Auditoría de datasets de imágenes sintéticas: la suite de evaluación multi-fuente y las salidas verificables permiten comprobar de forma exacta las predicciones contra anotaciones, reduciendo el coste de revisión manual.
- Investigación en evaluación automática: al ser un checkpoint abierto con protocolo congelado y variante ablacionada sin GRPO, sirve como línea base reproducible para estudiar el efecto del refuerzo en tareas de grounding.
- Generación de informes de calidad explicables: la explicación determinista derivada de la puntuación y la rejilla produce texto consistente con la evidencia espacial, adecuado para informes automáticos que deben ser auditables.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una suite de 1.300 ejemplos multi-fuente (RichHF, PAL4VST, EvalMuse, ImagenWorld, COCO; protocolo congelado v3.1):

| Metrica | Resultado |
|---|---|
| Localization cell-F1 | 0,506 |
| Problem-sample grid IoU | 0,324 |
| Overall-score SRCC | 0,601 |

Además, el autor indica que, tras mapear todos los métodos a una rejilla compartida de 16×16, VIEScore2 es el único evaluador en el top dos de cell-F1 o grid-IoU en las seis benchmarks externas de localización (RichHF, AbHuman, HAD, SynthScars, PAL4VST, SDG-30K). No se proporcionan en la información disponible los valores numéricos de esas seis benchmarks ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 8.767 millones de parámetros en bfloat16, el peso de los pesos ronda los 17,5 GB, por lo que se necesita margen adicional para activaciones y caché.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, el modelo encaja en GPUs de 24 GB o más en bfloat16, y en GPUs de 16 GB solo con cuantización (no documentada por el autor).
- ¿Cabe en GPU de consumo? No confirmado por el autor; requiere verificación empírica según la cuantización elegida.
- Opciones de despliegue: Transformers con `AutoProcessor` y `Qwen3VLForConditionalGeneration` (ejemplo oficial de la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIEScore2 | 8.767 M | no disponible | Evaluador de imágenes con puntuación dual, rejilla de defectos y explicación verificable | Apache 2.0 | Hugging Face (Allenda/VIEScore2) |
| Qwen3-VL-8B-Instruct (base) | ~8 B (no confirmado en la informacion) | no disponible | Modelo multimodal generalista image-text-to-text | no disponible en la informacion | Hugging Face (Qwen) |
| VIEScore2 (w/o GRPO) | 8.767 M (adaptador LoRA sobre el base) | no disponible | Variante ablacionada sin refuerzo | Apache 2.0 | Subdirectorio `wo-grpo/` del mismo repo |

No se dispone en la información proporcionada de datos de benchmarks de evaluadores alternativos de calidad de imagen para una comparación cuantitativa directa.

## Limitaciones y advertencias

- El modelo está especializado en evaluación de imágenes; no es un modelo generalista y su uso fuera de ese dominio no está documentado.
- No se detallan los idiomas soportados, por lo que no puede asumirse cobertura multilingüe en las explicaciones generadas.
- No se documenta la longitud de contexto, lo que impide planificar con precisión el procesamiento de imágenes de alta resolución o lotes grandes.
- Riesgo de alucinación en las explicaciones: aunque el autor afirma que el texto se renderiza de forma determinista a partir de la puntuación y la rejilla, no se documentan análisis de robustez frente a entradas fuera de distribución.
- Sesgos conocidos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-VL-8B-Instruct tiene su propia licencia que conviene verificar antes de desplegar en producción.
- El protocolo de evaluación está congelado (v3.1); los resultados publicados no son directamente comparables con evaluaciones que usen otro protocolo.
- El repo incluye dos checkpoints con convención de nombres específica (`wo-grpo/` para la variante sin refuerzo); usar el directorio equivocado altera los resultados esperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Allenda/VIEScore2
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2610.00994
