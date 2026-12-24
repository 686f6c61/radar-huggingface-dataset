# AI-KSK/ksk-video-173-comfyui-workflows

## Resumen

AI-KSK/ksk-video-173-comfyui-workflows no es un modelo de pesos, sino un repositorio de flujos de trabajo (workflows) de ComfyUI para el episodio 173 de la serie de tutoriales AI-KSK. Está orientado a la generación de vídeo a partir de imagen (image-to-video) con la familia LTX-2, una pila de vídeo de 19.000 millones de parámetros con codificador de texto Gemma-3, y en concreto a validar una actualización de Adapter LoRA destinada a corregir un fallo conocido: cuando el movimiento descrito en el prompt es demasiado débil, LTX-2 tiende a producir clips casi estáticos. El autor afirma que el adaptador mejora la consistencia, la coherencia del movimiento y la generalización.

El repositorio no redistribuye pesos ni reclama autoría sobre los modelos: lo que aporta es el cableado de nodos, los ajustes y la documentación de lo que falló. Incluye dos grafos JSON de 54 nodos cada uno (108 en total) que sugieren dos rutas de generación a 60 fps y 1080p, con carga de tres LoRA, sincronización labial guiada por audio, repintado con máscara, keyframing de primer y último fotograma y ensamblado de MP4 mediante VideoHelperSuite.

Su relevancia es acotada pero práctica: sirve como reproducción auditable de una configuración concreta de image-to-video en ComfyUI, con siete imágenes de portada extraídas de la ejecución registrada en lugar de material de archivo. El tamaño del repositorio es de 0,0 GB y no consta ningún benchmark de tiempo de pared publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo de nodos ComfyUI sobre LTX-2 (pila de vídeo de 19B con codificador de texto Gemma-3) |
| Parametros totales | 19B (LTX-2, referenciado, no redistribuido); el repositorio en sí no contiene pesos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (dependiente del codificador Gemma-3 y del grafo) |
| Tipos de cuantizacion | fp8 (e4m3fn) y bf16 en los archivos referenciados |
| Idiomas soportados | en |
| Licencia | other (contenidos del repo: Apache-2.0 según el autor; pesos de terceros con sus propios términos) |
| Formato de pesos | safetensors (no redistribuidos) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos. Los dos grafos JSON (`ltx2_i2v去蒸馏图到视频一致性60帧1080p.json` y `ltx2_i2v蒸馏图到视频一致性60帧1080p.json`, 54 nodos cada uno) se apoyan en LTX-2, la pila de vídeo de 19B con codificador de texto Gemma-3. La composición de nodos documentada es: MarkdownNote ×8, INTConstant ×6, KSamplerSelect ×4, CLIPTextEncode ×4, SamplerCustomAdvanced ×4 y LTXVSeparateAVLatent ×4, además de tres nodos de carga de LoRA que permiten intercambiar adaptadores sin recablear el grafo.

Los modelos referenciados por nombre exacto de archivo son: `LTX-2-Image2Vid-Adapter.safetensors`, `LTX2_audio_vae_bf16.safetensors`, `LTX2_video_vae_bf16.safetensors`, `gemma_3_12B_it_fp8_e4m3fn.safetensors`, `ltx-2-19b-dev-fp8_transformer_only.safetensors`, `ltx-2-19b-distilled-lora_resized_dynamic_fro09_avg_rank_175_bf16.safetensors`, `ltx-2-19b-embeddings_connector_bf16.safetensors`, `ltx-2-spatial-upscaler-x2-1.0.safetensors` y `ltx2-phr00tmerge-nsfw-v62.safetensors`. Todos son pesos de terceros que el repositorio no redistribuye.

La innovación técnica que se documenta es la actualización Adapter LoRA aplicada al image-to-video de LTX-2, que según el autor corrige la generación de clips casi estáticos ante movimientos débiles y mejora consistencia, coherencia de movimiento y generalización. El repositorio añade dos grafos a 60 fps con etapa dedicada de reescalado/restauración, repintado con máscara y sincronización labial por audio. No se detalla el dataset ni si hubo RLHF o DPO; esa información no está disponible.

## Capacidades

- Generación de vídeo a partir de una o varias imágenes fijas más un prompt de texto (image-to-video).
- Consistencia temporal y coherencia del movimiento con el Adapter LoRA de LTX-2.
- Sincronización labial guiada por audio (audio-driven lip sync).
- Keyframing de primer y último fotograma.
- Repintado de regiones con máscara (masked repaint).
- Etapa dedicada de reescalado y restauración espacial (upscaler x2 de LTX-2).
- Ensamblado y exportación a MP4 mediante el nodo `VHS_VideoCombine` de VideoHelperSuite.
- Carga de LoRA intercambiable: tres nodos de carga de adaptadores sin recablear el grafo.
- Salidas orientadas a 60 fps y 1080p según los nombres de los grafos.
- Soporte multilingüe: no disponible; el repositorio declara únicamente inglés (`en`).
- Tool calling, agentes y razonamiento multi-paso: no aplicable a este tipo de artefacto.

## Casos de uso

- Generación de clips a partir de una fotografía fija: se carga una imagen y un prompt de movimiento; el grafo aplica el Adapter LoRA para evitar el clip estático cuando el movimiento descrito es sutil, algo habitual en prompts de cámara lenta o movimientos de cámara suaves.
- Sincronización labial para doblaje: con la función de audio-driven lip sync y el VAE de audio `LTX2_audio_vae_bf16`, se puede generar un clip donde la boca del personaje sigue una pista de voz concreta.
- Vídeo con primer y último fotograma fijados: el keyframing permite interpolar entre dos imágenes de referencia, útil para transiciones entre planos o para animar una ilustración con un estado final definido.
- Repintado de regiones concretas: con masked repaint se pueden regenerar partes de un clip (por ejemplo, un objeto que aparece a mitad de plano) sin volver a renderizar toda la secuencia, gracias a que los grafos están encadenados y solo se repite la etapa fallida.
- Restauración y reescalado de material generado: la etapa de upscale/restore con `ltx-2-spatial-upscaler-x2-1.0` permite llevar un render de baja resolución a 1080p, un paso habitual en pipelines de producción de vídeo generativo.
- Reproducción y diagnóstico de fallos en ComfyUI: al conservarse el diseño original de nodos y los ajustes incómodos, el repositorio sirve como caso de estudio de fallos de render en builds concretas de ComfyUI.
- Prototipado rápido en RunningHub: las dos copias ejecutables enlazadas permiten probar el mismo grafo sin montar el entorno local de pesos y nodos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio indica expresamente que no publica ningún benchmark de tiempo de pared: el tiempo de ejecución depende de la GPU, la resolución, el número de pasos y los ajustes de offload, y afirma que cualquier cifra sin esos parámetros sería carente de significado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los grafos referencian un transformer fp8 de 19B (`ltx-2-19b-dev-fp8_transformer_only`), un codificador Gemma-3 12B en fp8, VAE de vídeo y audio en bf16, connector bf16 y un upscaler espacial x2, además de la LoRA destilada en bf16; la huella conjunta no está publicada.
- GPU recomendadas: no disponible en la documentación del repositorio.
- Compatibilidad con GPU de consumo: no disponible. El uso de fp8 para transformer y codificador de texto es coherente con GPUs que soportan fp8, pero no se afirma en la ficha.
- Opciones de despliegue: ComfyUI (build reciente), nodos nativos LTX-2 de ComfyUI, ComfyUI-VideoHelperSuite, ComfyUI-KJNodes, ComfyUI-Easy-Use, ComfyUI-LayerStyle y Comfyroll. También hay copias ejecutables en RunningHub.
- Latencia y throughput estimados: no disponibles; el autor declara explícitamente que no publica tiempos de pared.

## Comparativa con modelos similares

| Modelo / artefacto | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/ksk-video-173-comfyui-workflows | 19B (LTX-2 referenciado) | no disponible | no disponible | other (repo Apache-2.0; pesos de terceros) | Hugging Face, ModelScope, Civitai, RunningHub |
| LTX-2 (pila original, 19B) | 19B | no disponible | no disponible en esta ficha | no disponible | pesos de terceros referenciados por el grafo |
| Otros workflows de image-to-video en ComfyUI | no disponible | no disponible | no disponible | variable | Civitai, ModelScope |
| Alternativas de image-to-video de código abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoría. La única comparación directa documentada es entre los propios dos grafos del repositorio, que representan dos rutas de trabajo (una con el paso de destilado y otra sin él) sobre la misma pila LTX-2.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es un conjunto de grafos y notas. Sin descargar por separado los nueve archivos de modelos referenciados por nombre exacto, los grafos no se ejecutan.
- Los cargadores resuelven los pesos por nombre de archivo exacto. Renombrar archivos o ubicarlos en otra subcarpeta rompe los loaders, de forma silenciosa o ruidosa según el nodo; es la causa más común de fallo de un grafo por lo demás correcto.
- Apilar varios LoRA multiplica su efecto en lugar de mezclarlo; el autor recomienda cargar un solo movimiento o un solo estilo cada vez.
- Los resultados dependen del hardware y de la versión: un grafo que funciona en un build de ComfyUI puede fallar en otro sin cambios en el JSON.
- El repositorio no reclama autoría ni redistribuye los pesos de LTX-2, Gemma-3 ni del resto de terceros; cada uno tiene sus propios términos de licencia, que deben revisarse antes de uso comercial.
- La licencia general se declara como `other`, aunque el contenido propio del repositorio se publica como Apache-2.0 según la model card.
- El idioma declarado es únicamente inglés (`en`), por lo que la cobertura multilingüe de prompts no está garantizada.
- Todos los archivos son la versión que se ejecutó realmente, incluidas las configuraciones incómodas; no son reconstrucciones limpias y pueden incluir ajustes subóptimos.
- Riesgo de sesgo y de alucinación: no hay información disponible en la model card sobre sesgos del modelo generativo subyacente ni sobre errores de contenido generado.
- Advertencia adicional: la model card incluye un enlace de afiliado a la plataforma 88API y declara que el autor puede recibir comisión por las altas.

## Enlaces

- Hugging Face: https://huggingface.co/AI-KSK/ksk-video-173-comfyui-workflows
- ModelScope (espejo): https://modelscope.cn/models/Sunjian520/ksk-video-173-comfyui-workflows
- Civitai (grafo con destilado): https://civitai.com/models/3066137
- Civitai (grafo sin destilado): https://civitai.com/models/3066138
- Walkingthrough en Bilibili (chino): https://www.bilibili.com/video/BV1wiFzzwEoR/
- Walkingthrough en YouTube: https://www.youtube.com/watch?v=VYBoOk7pCJA
- Copia ejecutable en RunningHub (1): https://www.runninghub.ai/post/2072999259391434752?inviteCode=rh-v1111
- Copia ejecutable en RunningHub (2): https://www.runninghub.ai/post/2072999260045746176?inviteCode=rh-v1111
- Paquete en Quark drive: https://pan.quark.cn/s/20c6f6f8d87b
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
