# cocotofficial/Qwen3.5-9B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60

## Resumen

Qwen3.5-9B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60 es un ajuste fino completo del modelo multimodal Qwen/Qwen3.5-9B, publicado por el usuario cocotofficial. El modelo está especializado en razonamiento espacial (spatial reasoning) mediante la generación de código Three.js: dado un par imagen-texto, produce código JavaScript que reconstruye la escena descrita o mostrada, y posteriormente se auto-lee para responder preguntas sobre ella. Es, por tanto, un modelo image-text-to-text orientado a un pipeline de dos etapas (coder + self-reader).

El entrenamiento se realizó desde cero sobre el modelo base siguiendo una cadena de tres fases: SFT (4 épocas, 140 pasos) sobre 2.230 ejemplos del dataset mmsi-hss-qwen4max-threejs-sft-v9, DPO de parámetros completos (2 épocas, 127 pares de preferencia estrictos) y un RL GSPO no solapado con SFT (60 pasos, 480 prompts). El objetivo declarado es reducir los bucles de razonamiento truncados a 65k tokens y aumentar la tasa de código Three.js válido, que pasa del 96,2% al 99,2% tras DPO.

El interés del modelo es acotado pero claro: es un experimento reproducible de post-entrenamiento (SFT + DPO + GSPO) sobre un VLM de 9B con licencia Apache 2.0, con benchmarks propios publicados en la model card. No es un modelo de propósito general; su valor está en el dominio del razonamiento espacial y en la documentación del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-9B; sin confirmar detalles internos (atención, MoE, etc.) |
| Parametros totales | 9.409.813.744 (9,41B, según safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; la configuración de inferencia fija max_tokens=65536, lo que sugiere soporte de al menos 64k tokens |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en precisión completa) |
| Idiomas soportados | no disponibles (no declarados en la model card ni en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B (commit c2022362), un VLM de 9,41B parámetros. Sobre él se aplica un pipeline de post-entrenamiento en tres fases documentado en la model card. La primera es un SFT de 4 épocas y 140 pasos sobre 2.230 ejemplos del dataset cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9, con batch global de 64 y learning rate 1e-5 con decaimiento coseno hasta 1e-6. La segunda es un DPO de parámetros completos con FSDP2 sobre 127 pares de preferencia estrictos (48 de validación), lr 1e-6 y beta 0,1, cuyo efecto medible es la reducción de truncamientos por bucle de razonamiento a 65k tokens y la subida de la tasa de código Three.js válido del 96,2% al 99,2%.

La tercera fase es un RL con GSPO (Group Sequence Policy Optimization) de 60 pasos y 480 prompts estrictamente no solapados con el SFT (320 de tipo mmsi y 160 de tipo hss, sin solapamiento de ID ni de imagen con SFT v9 ni con spatial-eval100). Se entrena sin puerta de renderizado dura y con ventajas a nivel de objeto sobre tokens de código (esquema code-object-v1). No se detalla en la información disponible la composición exacta del corpus base de Qwen3.5-9B ni si hubo RLHF previo en el modelo original.

## Capacidades

- Generación de código Three.js a partir de descripciones textuales o imágenes (etapa 1 del pipeline, "Three.js Coder").
- Auto-lectura (self-reader): el propio modelo consume el código generado para responder preguntas de razonamiento espacial sobre la escena.
- Razonamiento espacial multimodal: evaluación sobre los benchmarks MMSI y HSS (imagen y vídeo).
- Procesamiento image-text-to-text (pipeline declarado en Hugging Face).
- Modo thinking activable (enable_thinking=True) con soporte de hasta 65.536 tokens de generación.
- Generación de código JavaScript en general, con especialización en Three.js.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni otras modalidades en la información disponible.

## Casos de uso

- Reconstrucción de escenas 3D desde imagen: el modelo genera código Three.js que reproduce la geometría y disposición de objetos de una imagen, útil para prototipado rápido de escenas o pipelines de visión-3D.
- Evaluación de razonamiento espacial: sirve como modelo de referencia en benchmarks tipo MMSI/HSS para medir capacidad de razonamiento sobre disposiciones espaciales en imágenes y vídeo.
- Generación asistida de escenas interactivas: a partir de una descripción textual, produce código Three.js listo para integrarse en demos web interactivas.
- Investigación en post-entrenamiento: el pipeline SFT + DPO + GSPO documentado permite reproducir y comparar técnicas de alineación sobre un VLM de 9B con licencia permisiva.
- Análisis de vídeo con razonamiento espacial: aunque con rendimiento más bajo (15,38% Pass@1 en la partición de vídeo del benchmark HSS), puede emplearse en tareas exploratorias de comprensión espacial de secuencias.
- Base para ajustes de dominio: al ser Apache 2.0 y safetensors, puede servir como punto de partida para fine-tunes propios en dominios con requisitos de razonamiento visual-código.
- Generación de código JavaScript/Three.js en entornos educativos: para enseñar programación gráfica con ejemplos generados y verificables por renderizado.

## Benchmarks y rendimiento

Resultados publicados en la model card. Benchmark primario de 333 preguntas (3 semillas = 999 trayectorias), evaluado con anthropic/claude-opus-5 (reasoning.effort=high) en HSS-133 y openai/gpt-6.2-sol (medium) en MMSI-200:

| Modelo / etapa (self-reader) | Tiene código | MMSI +LLM (200) | HSS Pass@1 (133) | HSS rúbrica (133) | Combinado +LLM (333) |
|---|---:|---:|---:|---:|---:|
| Qwen3.5-9B baseline visual (VLM directo) | — | 39,17 ± 4,04% | 31,83 ± 3,13% | 34,88 ± 2,55% | 36,24 ± 2,84% |
| Qwen3.5-9B baseline código (self-reader) | 76,88% | 34,17 ± 1,89% | 30,33 ± 4,28% | 32,81 ± 5,41% | 32,63 ± 1,65% |
| SFT v9 (4 ép., self-reader) | 96,20% | 36,00 ± 1,80% | 47,37 ± 3,28% | 50,92 ± 3,29% | 40,54 ± 0,52% |
| + DPO (2 ép., self-reader) | 99,20% | 32,67 ± 3,25% | 47,62 ± 5,01% | 50,04 ± 4,79% | 38,64 ± 3,58% |
| + GSPO CodeObjAdv (Step 60, self-reader) | 99,00% | 34,67 ± 2,02% | 49,87 ± 3,78% | 52,51 ± 3,45% | 40,74 ± 2,59% |
| + GSPO CodeObjAdv (Step 60, reader oficial 4B) | 99,00% | 36,33 ± 1,76% | 44,11 ± 2,17% | 46,99 ± 1,15% | 39,44 ± 1,83% |

Benchmark completo ScaleAI/HSS (522 tareas = 288 imagen + 234 vídeo, seed=42, Pass@1, evaluado con claude-opus-5):

| Variante | Pass@1 (522) | Rúbrica (522) | Imagen (288) | Vídeo (234) | Tiene código (522) |
|---|---:|---:|---:|---:|---:|
| v9 9B GSPO-Step60 (self-reader) | 24,52% (128/522) | 28,94% | 31,94% (92/288) | 15,38% (36/234) | 93,7% |
| v9 9B GSPO-Step60 (reader oficial 4B) | 23,18% (121/522) | 27,51% | 30,56% (88/288) | 14,10% (33/234) | 93,7% |
| Qwen3.5-9B baseline visual (VLM directo) | 21,84% (114/522) | 26,26% | 25,00% (72/288) | 17,95% (42/234) | — |
| Qwen3.5-9B baseline código (4B oficial) | 17,62% (92/522) | 20,59% | 23,61% (68/288) | 10,26% (24/234) | 59,0% |
| Qwen3.5-9B baseline código (self-reader) | 16,28% (85/522) | 19,07% | 21,18% (61/288) | 10,26% (24/234) | 59,0% |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (safetensors, ~18,8 GB de pesos): en torno a 18-20 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto y 40-48 GB para contexto largo.
- GPU profesionales recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para despliegue con contexto largo.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en precisión completa con margen justo y contexto reducido; cuantizaciones de 8 o 4 bits (si se generan) permitirían RTX 3090/4080/4090 con mayor holgura, aunque el repo no incluye versiones GGUF ni cuantizadas.
- Opciones de despliegue: transformers (librería declarada); no se documenta compatibilidad explícita con vLLM, llama.cpp, Ollama o TGI, aunque el tag endpoints_compatible sugiere despliegue en Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-CoCoT-...-Step60 | 9,41B | no disponible (generación hasta 65k) | Razonamiento espacial + Three.js | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9,41B | no disponible | VLM generalista | Apache 2.0 (según base) | Hugging Face |
| Qwen3.5-9B baseline código (self-reader) | 9,41B | no disponible | Generación de código sin post-entrenamiento | Apache 2.0 | Referencia interna del autor |

La comparación relevante es contra el propio modelo base: el ajuste mejora HSS Pass@1 del 31,83% al 49,87% en el benchmark de 133 preguntas, pero empeora el MMSI (39,17% → 34,67%) y el rendimiento en vídeo (17,95% → 15,38%). No se dispone de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado para un pipeline concreto (generación de código Three.js + auto-lectura); su rendimiento en tareas generales de VLM o texto no está documentado y probablemente sea inferior al del base.
- Regresión en MMSI y vídeo: el post-entrenamiento mejora HSS pero reduce el rendimiento en MMSI (39,17% → 34,67%) y en la partición de vídeo del benchmark HSS (17,95% → 15,38%) respecto al baseline visual.
- Riesgo de bucles de razonamiento: aunque DPO reduce los truncamientos a 65k tokens, el modo thinking con max_tokens=65536 puede agotar el contexto en casos patológicos.
- Idiomas no declarados: no se especifica qué lenguas soporta; el uso en castellano no está validado.
- Sin cuantizaciones publicadas: solo safetensors en precisión completa; el despliegue en GPUs de consumo requiere cuantizar manualmente.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base Qwen3.5-9B y de los datasets de entrenamiento (mmsi-hss-qwen4max-threejs-sft-v9) para uso en producción.
- Métricas evaluadas con LLM-juez (claude-opus-5, gpt-6.2-sol): los resultados dependen del juez y del prompt de extracción; la comparación entre filas no es completamente homogénea (self-reader vs. reader oficial 4B).
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- Riesgo de alucinación en la reconstrucción de escenas: el código Three.js generado puede no corresponder fielmente a la imagen de entrada; se recomienda verificación por renderizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cocotofficial/Qwen3.5-9B-CoCoT-SFT-v9-DPO-2ep-GSPO-CodeObjAdv-Step60
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de SFT: https://huggingface.co/datasets/cocotofficial/mmsi-hss-qwen4max-threejs-sft-v9
- Benchmark primario: https://huggingface.co/datasets/cocotofficial/333evaluate-set-mmsi-hss
- Benchmark HSS: https://huggingface.co/datasets/ScaleAI/HSS
