# kingsidharth/CaptionGemma-4-E2B-LoRA

## Resumen

CaptionGemma-4-E2B es un ajuste fino mediante LoRA sobre el modelo multimodal `google/gemma-4-E2B-it` de Google, orientado especificamente a la generacion de descripciones de imagenes (image captioning) con estructura pseudo-YAML de 11 campos. Lo desarrolla el usuario independiente `kingsidharth` y se distribuye como adaptadores PEFT, no como pesos completos. El repositorio incluye dos etapas de entrenamiento (SFT con juez de rubrica y DPO posterior), los logs de entrenamiento, los conjuntos de evaluacion retenidos y los artefactos de smoke testing.

El modelo resuelve un problema concreto: producir captions densos, verificables y estructurados que sirvan tanto para alimentar generadores de imagen como para tareas de grounding visual, evitando el estilo narrativo tipico de los VLM generalistas. La innovacion principal no esta en la arquitectura (heredada integramente de Gemma 4 E2B) sino en el pipeline de datos y el prompt de 11 campos, junto con un adaptador de proyeccion visual (`embed_vision`) que se guarda como modulo completo.

Es relevante ahora porque demuestra un flujo reproducible de especializacion de un VLM pequeno (categoria E2B, eficiente) mediante LoRA de rango 64 y DPO, con artefactos de evaluacion publicados y variantes GGUF para despliegue local. La licencia es la Gemma Terms of Use, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision + lenguaje), base Gemma 4 E2B; adaptadores LoRA sobre atencion y `embed_vision` |
| Parametros totales | no disponible (heredados de `google/gemma-4-E2B-it`; el adaptador LoRA ocupa 1,7 GB en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (en el repo GGUF asociado) |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | PEFT LoRA en `safetensors` (bf16); GGUF + `mmproj` en repo separado; BF16 fusionado en repo separado |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it` (revision de pesos y plantilla `4adf1574`) y aplica adaptadores LoRA con `r=64`, `alpha=64`, precision `bf16` y `modules_to_save: ["embed_vision"]`, lo que implica que el proyector visual se reentrena por completo y se guarda como modulo independiente en lugar de como delta de bajo rango. El entrenamiento se realizo sobre la variante `unsloth/gemma-4-E2B-it` usando Unsloth `2026.11.12`, Transformers `5.5.0`, PEFT `0.21.2` y TRL `1.19.0`.

El pipeline consta de dos etapas: primero un SFT combinado con "Judge SFT" (el modelo aprende a actuar como juez de rubrica ademas de generar captions), con un mejor F1 de juez de rubrica de `0.686`; despues un DPO sobre el checkpoint resultante, cuyo adaptador es el que ocupa la raiz del repositorio. El repositorio publica las curvas de perdida de ambas etapas, metricas de sonda VQA, evaluaciones con dos jueces externos y artefactos de smoke test (40 pasos de SFT y 16 de DPO). El sampling recomendado sigue el estandar del modelo base: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `eos_token_id=[1, 106, 50]` y modo thinking desactivado (`enable_thinking=False`).

## Capacidades

- Generacion de captions estructurados en pseudo-YAML con 11 campos fijos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint, simple) y claves adaptativas opcionales.
- Descripcion visual con grounding: conteo de personas (0-5, agrupado como "group"/"crowd" para 6 o mas), lectura de texto visible entre comillas dobles, identificacion de materiales y colores por objeto.
- Actuacion como juez de rubrica (capacidad entrenada explicitamente en la etapa SFT, con F1 de `0.686`).
- Manejo de imagenes de baja calidad o borrosas mediante descripciones abreviadas sin relleno.
- Deteccion y notificacion explicita de contenido sensible: desnudez o contenido sexual se nombra de forma llana; si aparece un menor en contexto sexual, se emite una advertencia CSAM y se omiten los detalles.
- Capacidad conversacional multimodal (pipeline `image-text-to-text`), heredada del modelo base.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada (no se menciona).
- Capacidades multilingues: no disponible (no declaradas).

## Casos de uso

- Generacion de prompts para modelos texto-a-imagen: el modelo produce un bloque pseudo-YAML con sujeto, fondo, iluminacion, estilo y punto de vista que se puede mapear directamente a parametros de un generador de imagenes, evitando el estilo narrativo ambiguo.
- Enriquecimiento de datasets de vision: dado un corpus de imagenes sin anotar, el modelo genera captions estructurados y consistentes que sirven como etiquetas de preentrenamiento o para busqueda semantica.
- Accesibilidad: generar descripciones alternativas de imagenes para lectores de pantalla, con la ventaja de que el campo `simple` ofrece una version breve y el bloque completo permite profundizar.
- Moderacion de contenido visual: el prompt exige nombrar explicitamente desnudez y contenido sexual, y activa una advertencia CSAM ante menores en contexto sexual, lo que lo hace util como primera pasada en pipelines de revision.
- Extraccion de texto en imagenes (OCR ligero): el campo `text` recoge el texto legible entre comillas dobles, util para capturas de pantalla, carteles o interfaces.
- Evaluacion automatizada de otros VLM: la capacidad de juez de rubrica entrenada en la etapa SFT permite usarlo como evaluador de captions generados por otros modelos, con F1 reportado de `0.686`.
- Analisis de documentos visuales o UI: las claves adaptativas (`panels`, `grid`, `ui`, `layers`) permiten describir capturas de interfaz o diagramas de forma estructurada.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Juez de rubrica (F1, SFT) | 0.686 | Mejor checkpoint de la etapa 1 |
| Sonda VQA (`vqa-probe-v1` + `POPE`) | no disponible en el texto proporcionado | La model card menciona la evaluacion pero los valores numericos no se incluyen en el extracto |
| Evaluacion con dos jueces externos | publicada en `eval/external_2judge_summary.json` | Valores no incluidos en el extracto |
| Conjuntos retenidos | 400 filas de juez + 200 de caption | Splits `base`, `sft` y `dpo` |

No se han publicado resultados numericos completos de benchmarks en la informacion disponible; los valores estan en los ficheros de evaluacion del repositorio.

## Requisitos de hardware

- El adaptador LoRA completo ocupa 1,7 GB en el repositorio, pero requiere cargar el modelo base `google/gemma-4-E2B-it` en BF16 para inferencia.
- VRAM estimada: no disponible de forma exacta; al ser un modelo de categoria E2B (eficiente) y con adaptador de 1,7 GB, es plausible su ejecucion en GPUs de consumo, pero no se aportan cifras oficiales.
- Variantes GGUF (`BF16`, `Q8_0`, `Q4_K_M`) con proyector visual `mmproj` en el repositorio `kingsidharth/CaptionGemma-4-E2B-GGUF`, pensadas para `llama.cpp` (build `b12853`) y LM Studio; la Q4_K_M es la opcion mas ligera para hardware limitado.
- Despliegue: vLLM y vllm-jax (Cloud TPU) con el modelo fusionado en BF16; llama.cpp con GGUF; mlx-vlm para Apple Silicon; Transformers + PEFT para carga directa de adaptadores.
- GPUs recomendadas: no disponible (no se especifican). El modelo fusionado en BF16 y las variantes GGUF cubren tanto servidores como equipos locales.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B | no disponible (base E2B) | no disponible | Captioning estructurado + juez | Gemma Terms of Use | PEFT, GGUF, BF16 fusionado |
| google/gemma-4-E2B-it | no disponible (E2B) | no disponible | VLM generalista conversacional | Gemma Terms of Use | Pesos oficiales |
| Alternativas de captioning especializado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de captioning en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar `google/gemma-4-E2B-it` y aplicar el adaptador; el `embed_vision` debe fusionarse con `merge_and_unload()` sobre la base oficial.
- Licencia Gemma Terms of Use: el uso comercial esta sujeto a las condiciones de Google, que incluyen obligaciones de atribucion y restricciones de uso aceptable.
- Riesgo de alucinacion visual: el prompt mitiga parcialmente el problema (instruye a omitir detalles dudosos y a no adivinar conteos, genero, pose, especie o marcas), pero no lo elimina.
- El conteo de personas esta limitado a 0-5; para 6 o mas solo produce "group" o "crowd", lo que impide usos que requieran conteo preciso.
- El genero aparente solo se indica si es claramente visible; no debe usarse para inferencia de identidad.
- Idiomas soportados no declarados: el comportamiento fuera del ingles (idioma del prompt) no esta garantizado.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones largas o documentos extensos con garantias.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- La evaluacion se basa en jueces automaticos (rubrica y dos jueces externos), no en evaluacion humana exhaustiva.
- El tratamiento de contenido sensible (desnudez, CSAM) sigue reglas fijas en el prompt; en produccion conviene acompanarlo de un filtro adicional.

## Enlaces

- Repositorio LoRA: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Modelo fusionado BF16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Variantes GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- llama.cpp (build b12853): https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Run de W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Metricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluacion con dos jueces: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
