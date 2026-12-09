# IAmGodIAm/weedid-gemma-3-4b-lora

## Resumen

WeedID es un conjunto de tres adaptadores LoRA (PEFT) que especializan el modelo multimodal `google/gemma-3-4b-it` en la identificacion de nueve especies de malas hierbas a partir de imagenes. Lo publica el usuario IAmGodIAm en Hugging Face bajo licencia Gemma, y cada adaptador se entrena sobre la particion de entrenamiento congelada del dataset DeepWeeds, manteniendo el vision tower del modelo base completamente congelado y aplicando LoRA unicamente sobre las capas del language model.

El interes tecnico del artefacto no esta en la arquitectura (es Gemma 3 de 4B parametros, sin cambios estructurales) sino en la receta de ajuste fino: LoRA con r=16, alpha=32, dropout 0.0, task type CAUSAL_LM, PEFT 0.22.0, un unico epoch con learning rate 1e-4 y scheduler coseno, batch efectivo 16 y max_length 512. Los tres adaptadores (semillas 617, 618 y 619) son funcionalmente identicos en rendimiento, con una accuracy top-1 media de 0.9144 frente al 0.0955 del modelo base medido, lo que supone un delta de +81.88 puntos porcentuales.

Es relevante ahora porque demuestra que un ajuste LoRA ligero (cada `adapter_model.safetensors` pesa 59.675.960 bytes) sobre un modelo multimodal de 4B puede transformar un clasificador generico en un clasificador de dominio muy especializado sin reentrenar la torre de vision. El repositorio pesa 0.2 GB y esta pensado como evidencia reproducible de una receta concreta, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 3) con adaptadores LoRA sobre el language model; vision tower congelado |
| Parametros totales | 4B (modelo base `google/gemma-3-4b-it`); adaptador LoRA de 59.675.960 bytes cada uno |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el entrenamiento uso max_length 512 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors (`adapter_model.safetensors` por semilla; `adapter_config.json` reconstruido) |

## Arquitectura y entrenamiento

El modelo base es `google/gemma-3-4b-it`, revision `093f9f388b31de276ce2de164bdc2081324b9767`, un transformer multimodal con una torre de vision y un language model. Los adaptadores aplican LoRA exclusivamente sobre el language model, con target modules que cubren `self_attn.(q_proj|k_proj|v_proj|o_proj)` y `mlp.(gate_proj|up_proj|down_proj)` en todas las capas (`.*language_model\.layers\.\d+\.(...)`). La torre de vision permanece congelada durante todo el SFT, de modo que la adaptacion al dominio se produce en la capa de generacion de texto condicionada por las representaciones visuales del modelo base.

La receta de SFT es un unico epoch, learning rate 1e-4 con scheduler coseno, warmup 3, batch efectivo 16, max_length 512, packing desactivado, LoRA r=16, alpha=32, dropout 0.0 y task type CAUSAL_LM con PEFT 0.22.0. Los datos de entrenamiento provienen de `IAmGodIAm/weedid-sft`, derivado del train split congelado de DeepWeeds (9 especies); el fichero de entrenamiento SFT original no se conserva, aunque el split de evaluacion si esta publicado en ese repositorio. El checkpoint usado es `checkpoint-832`. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Identificacion de especies de malas hierbas a partir de imagenes: clasificacion top-1 sobre 9 especies de DeepWeeds mediante generacion de texto con el nombre de la especie.
- Generacion de texto condicionada por imagen: hereda la modalidad imagen-texto del modelo base Gemma 3-4b-it.
- Razonamiento y generacion de lenguaje general: capacidades del modelo base, aunque el ajuste LoRA esta orientado a la tarea de clasificacion.
- Respuesta determinista bajo decodificacion greedy (temperatura 0, max_new_tokens 16) con comparacion exacta case-insensitive contra los nombres de las 9 especies.
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni modo thinking en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Clasificacion de malas hierbas en agricultura de precision: dado un cultivo de imagen de campo, el adaptador genera el nombre de la especie entre las 9 de DeepWeeds; util para inventario de flora adventicia en parcelas monitorizadas con camaras.
- Integracion en pipelines de vision para robotica agricola: el adaptador puede cargarse sobre el modelo base y usarse en un bucle de inferencia por imagen para decidir tratamientos localizados, ya que el coste de almacenamiento del adaptador es de ~60 MB.
- Etiquetado asistido de datasets agronomicos: usar el modelo como preanotador de imagenes de campo y revisar manualmente solo los casos de baja confianza, reduciendo el coste de anotacion frente a un etiquetado desde cero.
- Investigacion en ajuste fino eficiente: el repositorio sirve como referencia reproducible de una receta LoRA concreta (r=16, alpha=32, 1 epoch) sobre un modelo multimodal de 4B, con tres semillas y metricas publicadas.
- Evaluacion comparativa de adaptadores: al publicarse tres semillas con accuracy casi identica (0.9139-0.9147), permite estudiar la varianza de la receta y validar la estabilidad del ajuste.
- Prototipado de clasificadores de dominio con recursos limitados: al congelar la torre de vision y entrenar solo LoRA sobre el language model, el coste de entrenamiento e inferencia es bajo comparado con un fine-tuning completo.
- Docencia y demostraciones de PEFT multimodal: el par base/adaptador con delta de +81.88 pp es un ejemplo claro del impacto de LoRA en tareas de clasificacion visual.

## Benchmarks y rendimiento

Evaluacion top-1 sobre el split de evaluacion congelado, N=3.507, decodificacion greedy (temperatura 0, max_new_tokens 16), comparacion exacta case-insensitive contra los 9 nombres de especie.

| Run | Top-1 accuracy | Correctas / N |
|---|---|---|
| Base (`google/gemma-3-4b-it`) | 0.0955 | 335 / 3.507 |
| Tuned, seed 617 | 0.9145 | 3.207 / 3.507 |
| Tuned, seed 618 | 0.9139 | 3.205 / 3.507 |
| Tuned, seed 619 | 0.9147 | 3.208 / 3.507 |
| Media tuned | 0.9144 | — |
| Delta vs base medida | +81.88 pp | — |

Metrica secundaria (binaria mala hierba vs cultivo sobre Plant Seedlings, N=795): no medida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; como referencia, el modelo base Gemma 3-4b-it en precision bf16 requiere del orden de 8-10 GB de VRAM, y el adaptador anade ~60 MB.
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, una GPU con al menos 16 GB (RTX 4090, A100 40 GB, H100) permite inferencia comoda en bf16; GPUs consumer de 8-12 GB requeririan cuantizacion del modelo base.
- Cabe en GPU consumer: probablemente si en RTX 4090 y GPUs con 16 GB o mas en bf16; en GPUs de 8 GB seria necesario cuantizar el modelo base (no documentado por el autor).
- Opciones de despliegue: carga via PEFT sobre `google/gemma-3-4b-it`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeedID (estos adaptadores) | 4B base + LoRA ~60 MB | no disponible | 0.9144 top-1 en DeepWeeds (9 especies) | Gemma Terms of Use | Hugging Face, 0 descargas |
| `google/gemma-3-4b-it` (base) | 4B | no disponible | 0.0955 top-1 en la misma eval | Gemma Terms of Use | Hugging Face, ampliamente disponible |
| Otros adaptadores de clasificacion de malas hierbas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria (clasificadores especializados de malas hierbas basados en VLM) en la informacion proporcionada.

## Limitaciones y advertencias

- El fichero de entrenamiento SFT original no se conserva; solo se publica el split de evaluacion, lo que limita la reproducibilidad exacta del entrenamiento.
- Los `adapter_config.json` son reconstruidos y no son byte-identicos a los originales (SHA256 distinto); los parametros funcionales coinciden con la receta congelada y la evaluacion confirma que cargan y puntuan ~0.914, pero la integridad byte a byte no esta garantizada.
- El modelo esta especializado en 9 especies de DeepWeeds; fuera de ese dominio la precision no esta medida y probablemente caiga drasticamente.
- La metrica secundaria mala hierba vs cultivo (Plant Seedlings) no se ha medido, por lo que no hay evidencia de generalizacion a esa tarea.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue; al ser un ajuste de clasificacion con decodificacion greedy y max_new_tokens 16, el riesgo de respuestas fuera del conjunto de especies no esta cuantificado.
- Restricciones de licencia: sujeto a Gemma Terms of Use y a la Gemma Prohibited Use Policy (§3.2); cualquier uso debe cumplir ambas, incluido el uso comercial permitido por Gemma pero con las prohibiciones aplicables.
- El repositorio tiene 0 descargas y 0 likes, y no hay pipeline declarado; es un artefacto de investigacion sin validacion externa mas alla del recuento independiente citado por el autor.
- El aviso de modificacion indica que los adaptadores modifican Gemma y deben distribuirse con la nota correspondiente y el fichero NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/IAmGodIAm/weedid-gemma-3-4b-lora
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de SFT y split de evaluacion: https://huggingface.co/IAmGodIAm/weedid-sft
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
