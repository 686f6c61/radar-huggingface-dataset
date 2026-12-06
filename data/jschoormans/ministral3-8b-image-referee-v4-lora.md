# jschoormans/ministral3-8b-image-referee-v4-lora

## Resumen

Ministral-3-8B Image Referee (`sft-v4-vision`) es un adaptador LoRA de tipo PEFT que convierte el modelo multimodal `mistralai/Ministral-3-8B-Instruct-2512-BF16` en un modelo de recompensa (reward model) de pares para edicion de imagenes. Lo desarrolla el usuario jschoormans en el contexto de la competicion White Circle Halo (track `ft-mistral`), y su funcion es decidir, dada una imagen original, una instruccion de edicion y dos imagenes editadas candidatas (A y B), cual de las dos es la mejor segun preferencia humana.

El adaptador se entrena exclusivamente con preferencias humanas de alto margen procedentes del dataset `TIGER-Lab/EditReward-Data`, con el objetivo de producir un referee simetrico y consistente en orden: la misma escena evaluada como (A, B) y como (B, A) debe arrojar el mismo ganador. Esta propiedad de consistencia es precisamente lo que mas mejora frente al modelo base, que acierta poco en el criterio `both_ok` (escenas correctas en ambos ordenes).

El modelo es relevante porque los reward models de edicion de imagenes son un componente clave en pipelines de RLHF y de evaluacion automatica de modelos generativos de imagen. Al construirse como un adaptador LoRA sobre un VLM de 8B parametros ya existente, el coste de entrenamiento e inferencia es muy inferior al de un modelo de recompensa entrenado desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre VLM transformer multimodal Ministral-3-8B con torre de vision Pixtral y proyector multimodal |
| Parametros totales | No disponible (el adaptador LoRA tiene `r=32`, `lora_alpha=64`, targets `all-linear`; el modelo base es de 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16`, un modelo de lenguaje multimodal que combina un LM Ministral-3 con una torre de vision Pixtral y un proyector multimodal. El LoRA se inserta en todas las capas lineales (`all-linear`), lo que incluye la torre de vision, el proyector y el LM. Se usa `r=32` y `lora_alpha=64`, con un schedule de `lr=2.5e-5` y decaimiento coseno durante 475 pasos (aproximadamente una epoca).

El entrenamiento se realizo con Halo 1.3.0 (`public.ecr.aws/whitecircle/halo:hopper-1.3.0`) sobre 1 GPU H200 mediante Hugging Face Jobs. Los datos son 4.000 filas de alta separacion (`margin >= 2.0`) de `TIGER-Lab/EditReward-Data`, deduplicadas por escena y aumentadas con intercambio simetrico izquierda/derecha (swap L/R), lo que explica la mejora en consistencia de orden. No se menciona uso de RLHF adicional ni de DPO; el entrenamiento es de tipo supervisado sobre preferencias (SFT sobre pares).

## Capacidades

- Evaluacion pairwise de ediciones de imagen: dado original + instruccion + dos candidatas, selecciona la mejor.
- Consistencia de orden: entrenado para dar el mismo veredicto en (A, B) y (B, A).
- Razonamiento multimodal sobre imagen y texto (heredado del VLM base).
- Capacidades generales del modelo base Ministral-3-8B-Instruct (generacion de texto, instrucciones), aunque el adaptador esta especializado en la tarea de referee.
- No se documenta soporte de tool calling, agentes ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion automatica de modelos de edicion de imagen: usar el referee para puntuar pares de ediciones generadas por distintos modelos y construir rankings fiables sin anotacion humana continua.
- RLHF sobre modelos de edicion: emplear las preferencias del referee como senal de recompensa en pipelines de ajuste por refuerzo para modelos generativos de imagen.
- Control de calidad en produccion: filtrar ediciones de baja calidad comparando la salida del modelo de edicion contra una referencia antes de publicarla.
- A/B testing de pipelines de edicion: comparar dos versiones de un sistema de edicion sobre el mismo conjunto de escenas y decidir cual gana con consistencia de orden.
- Destilacion y seleccion de datos: usar el referee para etiquetar preferencias de alto margen y construir datasets de entrenamiento para modelos mas pequenos.
- Investigacion en reward models multimodales: servir como baseline reproducible (adaptador LoRA pequeno, receta y datos publicos) para experimentos de consistencia simetrica.

## Benchmarks y rendimiento

Datos publicados en la model card (cada escena evaluada en ambos ordenes; `both_ok` = acierta en los dos ordenes):

| Benchmark | Base Ministral-3-8B | sft-v4-vision (este adaptador) |
|---|---:|---:|
| OOD EditScore/EditReward-Bench (80 escenas × 2 ordenes) | 60,6% acc / 25,0% both_ok / 28,8% consist. | 80,0% acc / 73,8% both_ok / 87,5% consist. |
| Frozen EditReward-v2 (50 escenas × 2 ordenes) | 55,0% acc / 10,0% both_ok / 10,0% consist. | 69,0% acc / 58,0% both_ok / 78,0% consist. |
| Chequeo de regresion de capacidad general (10 prompts) | 9/10 (90%) | 8/10 (80%) |

## Requisitos de hardware

- Entrenamiento: 1× H200 segun la model card (Halo 1.3.0, Hugging Face Jobs).
- Inferencia: el adaptador pesa ~0,2 GB; hay que cargar ademas el modelo base Ministral-3-8B-Instruct en BF16, lo que requiere aproximadamente 16 GB de VRAM solo para pesos, mas overhead de vision y activaciones.
- GPU recomendadas: A100, H100, H200 para BF16; consumer viable con cuantizacion (no documentada para este adaptador) en GPUs de 24 GB o mas.
- Despliegue: PEFT + Transformers (`PeftModel.from_pretrained` sobre `AutoModelForImageTextToText`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B Image Referee (este) | 8B base + LoRA | no disponible | Reward de edicion de imagen | apache-2.0 | Hugging Face |
| EditReward-v2 (referencia de benchmark) | no disponible | no disponible | Reward de edicion de imagen | no disponible | no disponible |
| Ministral-3-8B-Instruct (base) | 8B | no disponible | VLM generalista | no disponible | Hugging Face |

No se dispone de datos comparativos adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en la tarea de referee de edicion de imagen; su capacidad generalista se degrada ligeramente (80% vs 90% en el chequeo de regresion).
- Entrenado solo con preferencias de alto margen (`margin >= 2.0`), por lo que puede ser menos fiable en pares de calidad similar.
- Los resultados son sobre benchmarks de 50-80 escenas; la generalizacion a dominios muy distintos no esta validada.
- Riesgo de sesgo heredado del dataset `TIGER-Lab/EditReward-Data` y del modelo base.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Ministral-3-8B por separado.
- No se documentan idiomas soportados ni longitud de contexto del adaptador.
- Uso en produccion como unica senal de recompensa no recomendado sin validacion humana adicional.

## Enlaces

- Hugging Face: https://huggingface.co/jschoormans/ministral3-8b-image-referee-v4-lora
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/TIGER-Lab/EditReward-Data
- Imagen de entrenamiento Halo 1.3.0: `public.ecr.aws/whitecircle/halo:hopper-1.3.0` (no es URL web)
