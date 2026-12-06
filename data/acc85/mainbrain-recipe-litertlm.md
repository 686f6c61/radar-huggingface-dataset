# acc85/mainbrain-recipe-litertlm

## Resumen

`acc85/mainbrain-recipe-litertlm` es un repositorio de checkpoints afinados y bundles compilados para inferencia en dispositivo, desarrollado por el usuario acc85 para el proyecto MainBrain. No se trata de un modelo de proposito general, sino de un artefacto especializado en la generacion de recetas estructuradas en JSON, construido a partir de dos modelos base: Qwen/Qwen3-1.7B y google/gemma-4-E2B-it. El repositorio incluye tanto los checkpoints fusionados en formato Hugging Face como los bundles `.litertlm` listos para ejecutarse en dispositivos moviles o edge mediante LiteRT-LM.

La relevancia de este repositorio es principalmente practica: demuestra un flujo completo de ajuste fino con LoRA en BF16, fusion de pesos y exportacion a un formato de inferencia en dispositivo (`.litertlm`) con cuantizacion dinamica INT8. Incluye ademas un conjunto de scripts de evaluacion end-to-end con un verificador JVM (`MainBrainBridge`) que valida la salida JSON, lo que lo convierte en un ejemplo reproducible de pipeline de ajuste y despliegue para tareas de extraccion estructurada.

El modelo base Qwen3-1.7B aporta una ventana de contexto amplia y capacidades multilingues, mientras que Gemma 4 E2B-it anade modalidades de vision y audio (aunque en la evaluacion publicada solo se mide texto). El tamano del repositorio (82 GB) refleja la presencia de multiples artefactos: checkpoints fusionados, bundles y datasets auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B y Gemma 4 E2B-it), ajuste fino con LoRA |
| Parametros totales | 1.7B (variante Qwen3); no disponible para Gemma 4 E2B-it |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `dynamic_wi8_afp32` (INT8 pesos, FP32 activaciones) en v2; `dynamic_wi4b32_afp32` en v1 de Gemma |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | other |
| Formato de pesos | safetensors (checkpoints fusionados) y `.litertlm` (bundles compilados) |

## Arquitectura y entrenamiento

El repositorio contiene dos lineas de ajuste fino. La primera parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 1.7B parametros, ajustado con LoRA en BF16 durante 2 epocas sobre el dataset `acc85/mainbrain-recipe-dataset` v2 (3.096 filas de entrenamiento y 269 de validacion). El resultado reportado es `eval_loss=0.03345` y `eval_mean_token_accuracy=0.9886`. La segunda linea parte de google/gemma-4-E2B-it y aplica LoRA unicamente sobre las proyecciones lineales del decoder de texto (205 capas), manteniendo congelados los torres de vision y audio, con `eval_loss=0.02949` y `eval_mean_token_accuracy=0.9891`.

El dataset se construye con un pipeline sintetico verificado por `MainBrainBridge`: 3.365 filas totales, 1248/1250 de paridad con el verificador y 0 errores de esquema. La exportacion a `.litertlm` se realiza con `litert-torch export_hf` sobre un runner `cpu-xl` con deteccion de timeout de 120 segundos. La innovacion tecnica principal no esta en la arquitectura del modelo, sino en el pipeline completo de ajuste, fusion, cuantizacion dinamica y validacion end-to-end con un verificador externo en JVM.

## Capacidades

- Generacion de recetas estructuradas en JSON valido, con esquemas como `recipe.parser.v1` y `travel.day_planner.v1`.
- Extraccion de pasos de preparacion, ingredientes, cantidades y unidades, incluyendo unidades contables de proteinas.
- Manejo de recetas con pasos de coccion y preparacion en frio (whisk, chill, marinade, split buns).
- Soporte de multiples tareas en una sola pasada (multi-skill: 6 sondas evaluadas con 6/6 JSON valido en v2).
- Capacidad de generar JSON estrictamente valido con claves unicas (25/25 en holdout single-shot para Qwen3).
- Variante Gemma: modalidades de texto, vision y audio declaradas en el bundle (solo texto evaluado).
- No se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Generacion de recetas en aplicaciones de cocina: el modelo produce JSON estructurado listo para renderizar en interfaces moviles, gracias a su entrenamiento especifico en el esquema `recipe.parser.v1` y su validacion con verificador.
- Asistente de planificacion de comidas en dispositivo: el bundle `.litertlm` de 1.6 GB (Qwen3) cabe en un movil o tablet y permite generar planes diarios (`travel.day_planner.v1`) sin conexion.
- Extraccion de ingredientes y cantidades para listas de la compra: el ajuste corrige unidades contables de proteinas y cantidades, lo que permite alimentar directamente un sistema de inventario o compra.
- Normalizacion de recetas no estructuradas: dado un texto libre de receta, el modelo lo convierte a JSON valido con pasos, ingredientes y tiempos, util para pipelines de ingestion de contenido culinario.
- Demo de pipeline de ajuste y despliegue en edge: el repositorio sirve como referencia reproducible para equipos que quieran ajustar un modelo pequeno con LoRA y exportarlo a LiteRT-LM con cuantizacion INT8.
- Evaluacion de calidad de extraccion estructurada: los scripts `eval_litertlm_holdout.py` y `eval_slices_holdout.py` permiten medir validez JSON y cobertura de tareas contra un verificador JVM, util para control de calidad en produccion.
- Prototipado de asistentes multimodales en dispositivo con la variante Gemma 4 E2B (texto, vision y audio declarados), aunque solo el texto esta evaluado en la informacion disponible.

## Benchmarks y rendimiento

Resultados reportados en la model card para los bundles v2 (holdout de 25 ejemplos no vistos y 74 slices):

| Metrica | Qwen3-1.7B (INT8) | Gemma 4 E2B-it (INT8) | Gemma 4 E2B v1 (INT4) |
|---|---|---|---|
| Single-shot JSON valido | 25/25 | 25/25 | 22/25 |
| Single-shot estricto (claves unicas) | 25/25 | 24/25 | no disponible |
| Single-shot no vacio verificado | 24/25 | 24/25 | no disponible |
| Slices JSON validos | 74/74 | 73/74 | no disponible |
| Slices no vacios verificados | 24/25 | 23/25 | no disponible |
| Multi-skill (6 sondas) | 6/6 | 6/6 | 5/6 |
| Latencia media (M4 GPU, single) | 5.21 s | 5.52 s | 3.75 s |
| Latencia media (M4 GPU, slices) | 6.88 s | 6.86 s | no disponible |
| Tamano del bundle | 1673.6 MiB | 4904.8 MiB | 2971.2 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica directamente, ya que los bundles `.litertlm` estan pensados para inferencia en dispositivo (CPU/GPU integrada). Los checkpoints fusionados en safetensors requieren aproximadamente 3.4 GB en BF16 para Qwen3-1.7B y un tamano no especificado para Gemma 4 E2B.
- GPU recomendadas: la evaluacion reportada se ejecuta en GPU Apple M4 (latencia media 5.21-5.52 s por single-shot). No se documentan resultados en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en el caso de Qwen3-1.7B en BF16 (unos 3.4 GB) o cuantizado; Gemma 4 E2B requiere mas memoria (bundle de 4.9 GB en INT8).
- Opciones de despliegue: LiteRT-LM (formato nativo `.litertlm`), con exportacion via `litert-torch export_hf`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia media de 5.21 s (Qwen3) y 5.52 s (Gemma 4) por single-shot en M4 GPU; 6.88 s y 6.86 s por slices. No se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| acc85/mainbrain-recipe-litertlm (Qwen3-1.7B) | 1.7B | no disponible | safetensors + litertlm | other | Recetas JSON en dispositivo |
| acc85/mainbrain-recipe-litertlm (Gemma 4 E2B-it) | no disponible | no disponible | safetensors + litertlm | other | Recetas JSON multimodal en dispositivo |
| Qwen/Qwen3-1.7B (base) | 1.7B | no disponible | safetensors | no disponible | Modelo generalista |
| google/gemma-4-E2B-it (base) | no disponible | no disponible | safetensors | no disponible | Modelo multimodal generalista |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en generacion de recetas y planes diarios en JSON; su rendimiento fuera de ese dominio no esta evaluado.
- La licencia es "other": es necesario revisar los terminos exactos antes de cualquier uso comercial, especialmente por la herencia de las licencias de Qwen3 y Gemma 4.
- Se documentan errores residuales en v2: `r5_09` y `r5_16` emiten un paso de hervido incorrecto, `r5_15` solo encuentra 2/4 tareas en single-shot, y `r6_02` genera "Scrub and unpeel 4 baby potatoes".
- Regresion conocida en Gemma 4 v2: `r5_08_nicoise_toast` empeora en single-shot (3 -> 1) por falta de separadores `},{`, y en slices (3 -> 0) por JSON malformado en el slice 1.
- Los bundles `.litertlm` estan atados al runtime LiteRT-LM; no son portables a otros motores de inferencia sin reconversion.
- La evaluacion publicada solo cubre texto; las modalidades de vision y audio de Gemma 4 no estan evaluadas.
- No se declaran idiomas soportados ni sesgos conocidos; la model card no documenta riesgos de alucinacion especificos.
- El repositorio es de muy reciente creacion (diciembre de 2026) y tiene un volumen muy bajo de descargas (8) y likes (0), por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/acc85/mainbrain-recipe-litertlm
- Dataset: https://huggingface.co/datasets/acc85/mainbrain-recipe-dataset
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo base Gemma 4 E2B-it: https://huggingface.co/google/gemma-4-E2B-it
- Resultados de busqueda web: no se han encontrado enlaces relevantes al modelo en la busqueda proporcionada (los resultados corresponden a recetas de chili sin relacion con el proyecto).
