# kingsidharth/CaptionGemma-4-E2B-LoRA

## Resumen

CaptionGemma-4-E2B-LoRA es un conjunto de adaptadores LoRA (PEFT) para el modelo multimodal `google/gemma-4-E2B-it`, desarrollado por el usuario kingsidharth. Su objetivo es especializar el modelo base en generacion de descripciones de imagen (image captioning) estructuradas, con un formato pseudo-YAML de 11 campos que cubre sujeto, personas, primer plano, fondo, texto visible, iluminacion, modo de color, estilo y punto de vista.

El entrenamiento se realizo en dos fases: una primera etapa de SFT con un juez de rubrica (mejor F1 de 0.686) y una segunda etapa de DPO que produce el checkpoint final. Los adaptadores tienen rango 64 y alpha 64, en bf16, e incluyen `modules_to_save: ["embed_vision"]` para adaptar tambien el proyector de vision. El repositorio publica ademas evaluaciones sobre conjuntos de test retenidos, curvas de perdida y artefactos de smoke test.

La relevancia practica reside en que el autor distribuye el modelo en multiples formatos listos para produccion: BF16 fusionado (vLLM, Cloud TPU, MLX), GGUF con proyector de vision (llama.cpp, LM Studio) y MLX de 8 bits para Apple Silicon. Esto facilita desplegar un captioner especializado en entornos muy distintos sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal (VLM) `google/gemma-4-E2B-it` con adaptadores LoRA (PEFT) sobre atencion/proyecciones y `embed_vision` |
| Parametros totales | No disponible (depende del modelo base `gemma-4-E2B-it`; el repo de adaptadores ocupa 1.7 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | LoRA en bf16; versiones publicadas del modelo fusionado en BF16, GGUF Q8_0 y Q4_K_M, y MLX 8-bit (group-64) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | PEFT LoRA (`safetensors`, r=64, alpha=64) sobre base `google/gemma-4-E2B-it`; tambien BF16 safetensors, GGUF + mmproj y MLX |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 64 entrenado en bf16 sobre `google/gemma-4-E2B-it` (via `unsloth/gemma-4-E2B-it`). Ademas de las capas lineales adaptadas, el adaptador incluye `embed_vision` en `modules_to_save`, lo que permite ajustar el proyector de vision del modelo base durante el fine-tuning. El pipeline de entrenamiento emplea Unsloth (2026.11.12), Transformers 5.5.0, PEFT 0.21.2 y TRL 1.19.0.

El proceso consta de dos etapas. La primera, SFT + Judge SFT, se guarda en `sft_adapter/` y alcanza un F1 de juez de rubrica de 0.686 en evaluacion pura. La segunda etapa aplica DPO y genera el checkpoint final en la raiz del repositorio, que posteriormente se fusiona en `kingsidharth/CaptionGemma-4-E2B`. El repositorio incluye curvas de perdida completas de SFT y DPO, metricas de sondas VQA, evaluaciones con dos jueces externos sobre 400 filas de juicio y 200 de caption, y artefactos de smoke test (40 pasos de SFT y 16 de DPO). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de descripciones de imagen estructuradas en pseudo-YAML de 11 campos (global, subject, people, foreground, background, text, lighting, colour_mode, style, viewpoint, simple).
- Extraccion de texto visible en la imagen (OCR basico) entrecomillado en el campo `text`.
- Razonamiento visual sobre escena, composicion, iluminacion, estilo artistico y punto de vista de camara.
- Deteccion y descripcion de personas (conteo 0-5, pose, genero aparente solo si es claramente visible).
- Capacidad conversacional multimodal heredada del modelo base (`image-text-to-text`, `conversational`).
- Soporte de modo thinking desactivable (`enable_thinking=False` en la configuracion recomendada; etiquetas think del modelo base).
- No se documentan capacidades de tool calling, agentes ni audio en la informacion disponible.

## Casos de uso

- Generacion de prompts para modelos texto-a-imagen: el formato pseudo-YAML de 11 campos produce descripciones directamente reutilizables como prompt estructurado, lo que reduce el trabajo manual de redaccion al crear replicas de una imagen.
- Catalogacion y etiquetado de activos visuales: el modelo extrae sujeto, estilo, iluminacion y punto de vista de forma consistente, util para indexar bancos de imagenes o bibliotecas de diseno.
- Accesibilidad y texto alternativo: la salida `simple` ofrece una o dos frases concretas que pueden usarse como alt text en interfaces web o aplicaciones.
- Moderacion y revision de contenido: el prompt incluye instrucciones explicitas para nombrar contenido sexual o marcar advertencias CSAM, lo que permite usar el modelo como primera capa de revision en pipelines de moderacion.
- Extraccion de texto en imagenes: el campo `text` entrecomilla texto legible, util para digitalizar carteles, capturas de interfaz o documentos fotografiados.
- Despliegue en local y edge: las versiones GGUF (Q4_K_M) y MLX 8-bit permiten ejecutar captioning en portatiles o Apple Silicon sin GPU dedicada, integrandose en flujos de trabajo offline.
- Analisis de estilo artistico: el campo `style` y `colour_mode` facilitan clasificar obras o renders por tecnica y paleta en estudios de diseno o archivos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rubric-judge F1 (SFT, evaluacion pura) | 0.686 |
| Evaluacion DPO | No disponible en el extracto |
| VQA probe metrics | Publicadas en `logs/training_metrics.json`, valores no disponibles |
| Evaluacion 2 jueces externos | Publicada en `eval/external_2judge_summary.json`, valores no disponibles |
| POPE | Dataset referenciado (`lmms-lab/POPE`), resultados no disponibles |

No se han publicado resultados numericos detallados de benchmarks en la informacion disponible, salvo el F1 de 0.686 en la etapa SFT.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repo de adaptadores ocupa 1.7 GB; el modelo base `gemma-4-E2B-it` en bf16 requiere aproximadamente 4-5 GB de pesos mas overhead de activaciones y procesador de vision.
- GPU recomendadas: no especificadas por el autor. Para BF16 se recomienda una GPU con al menos 8-12 GB de VRAM (RTX 4090, A100, H100) segun el despliegue.
- Consumer GPU: cabe en GPUs de gama media-alta con cuantizacion GGUF Q4_K_M o MLX 8-bit; el autor publica versiones especificas para llama.cpp, LM Studio y Apple Silicon.
- Opciones de despliegue: vLLM, vllm-jax (Cloud TPU), llama.cpp (build b12853) con proyector de vision, mlx-vlm, Transformers + PEFT y LM Studio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaptionGemma-4-E2B-LoRA | No disponible (base E2B) | No disponible | Captioning estructurado pseudo-YAML | Gemma Terms of Use | HF (adaptadores, BF16, GGUF, MLX) |
| google/gemma-4-E2B-it | E2B | No disponible | VLM generalista conversacional | Gemma Terms of Use | HF |
| Otros captioners open source | No disponible | No disponible | Captioning generico | Variable | No disponible |

No se dispone de datos comparativos de rendimiento frente a alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base Gemma, es previsible que arrastre sesgos de genero, raza y cultura del entrenamiento original.
- Riesgo de alucinacion: el prompt pide explicitamente no adivinar conteos, genero, pose, especie o marcas, pero no hay evaluacion publicada de tasa de alucinacion en el extracto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el prompt esta redactado en ingles.
- Restricciones de licencia: `license: gemma` implica cumplir los Gemma Terms of Use; el uso comercial esta permitido con condiciones, pero conviene revisar las clausulas de uso prohibido y atribucion.
- Caveats de produccion: el adaptador incluye `modules_to_save: ["embed_vision"]`, por lo que la fusion debe hacerse sobre el base oficial `google/gemma-4-E2B-it` (rev `4adf1574`) para evitar incompatibilidades. La configuracion de muestreo recomendada (`temperature=1.0`, `top_p=0.95`, `top_k=64`, `eos_token_id=[1, 106, 50]`, `enable_thinking=False`) debe respetarse para reproducir los resultados.
- El contenido del prompt incluye instrucciones sobre contenido sexual y CSAM; el uso en produccion debe acompanarse de politicas de moderacion y revision humana.
- El numero de descargas (29) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Repositorio LoRA: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA
- Modelo fusionado BF16: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B
- Version GGUF: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-GGUF
- Version MLX 8-bit: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base de entrenamiento Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Unsloth: https://github.com/unslothai/unsloth
- Transformers: https://github.com/huggingface/transformers
- PEFT: https://github.com/huggingface/peft
- TRL: https://github.com/huggingface/trl
- vLLM: https://github.com/vllm-project/vllm
- vllm-jax: https://github.com/vllm-project/vllm-jax
- llama.cpp b12853: https://github.com/ggml-org/llama.cpp/releases/tag/b12853
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Run de W&B: https://wandb.ai/gs-test/deed-captioner/runs/nxq0kdn3
- Metricas de entrenamiento: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/logs/training_metrics.json
- Resumen de evaluacion 2 jueces: https://huggingface.co/kingsidharth/CaptionGemma-4-E2B-LoRA/blob/main/eval/external_2judge_summary.json
- Dataset POPE: https://huggingface.co/datasets/lmms-lab/POPE
