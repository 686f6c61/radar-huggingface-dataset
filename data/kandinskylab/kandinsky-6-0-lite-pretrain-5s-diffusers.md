# kandinskylab/Kandinsky-6.0-Lite-pretrain-5s-Diffusers

## Resumen

Kandinsky 6.0 Lite es un modelo de difusion para generacion conjunta de video y audio sincronizado, desarrollado por KandinskyLab. Forma parte de la familia Kandinsky 6.0, que incluye una variante Lite de 3B parametros (esta ficha) y una variante Pro de 29B. El modelo genera clips de 5 segundos con audio sincronizado a 44 kHz, incluyendo lip-sync, en modos texto-a-video-audio (T2AV) e imagen-a-video-audio (TI2AV), y cuenta con un modelo complementario de superresolucion que eleva la salida hasta Full-HD (1920x1080).

El checkpoint de este repositorio es la version "pretrain" de Lite, con 3.176.632.424 parametros reales en safetensors y un tamano de repositorio de 35,3 GB. Utiliza la misma arquitectura y ajustes de sampler que el modelo Lite principal. Se distribuye bajo licencia MIT y es compatible con las librerias Diffusers, vLLM, SGLang, FastVideo y ComfyUI.

La relevancia de este lanzamiento radica en la generacion nativa y sincronizada de audio y video en un solo pipeline, algo poco habitual en modelos de difusion de video de este tamano, y en su integracion temprana en multiples frameworks de inferencia y despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (pipeline `Kandinsky6TI2VAPipeline`), con VAE latente (K-VAE) y encoder de texto Qwen2.5-VL |
| Parametros totales | 3.176.632.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo de uso emplea `torch.bfloat16`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

Kandinsky 6.0 Lite es un modelo de difusion para generacion de video y audio. El pipeline `Kandinsky6TI2VAPipeline` integra un encoder de texto Qwen2.5-VL, un VAE latente (K-VAE) y un sampler de difusion configurable; el ejemplo de la model card emplea 50 pasos de inferencia y `guidance_scale` de 5,0. El modelo genera clips de 121 frames a 24 fps (5 segundos) con audio a 44 kHz. El pipeline de superresolucion (`Kandinsky6SRPipeline`) opera en el espacio latente del K-VAE con difusion por tiles solapados y mezcla mediante ventanas de Hann, con factores de escala x2, x2.25 y x4, y dispone de un checkpoint flow-matching que ejecuta 4 pasos por tile.

El checkpoint de este repositorio es la variante "pretrain" de Lite. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Si se menciona la opcion `expand_prompts=True`, que permite al encoder de texto Qwen2.5-VL reescribir un prompt corto en uno detallado antes de la codificacion, anadiendo latencia pero sin pesos adicionales.

## Capacidades

- Generacion de video a partir de texto (T2AV) con audio sincronizado.
- Generacion de video a partir de una imagen de referencia (TI2AV), condicionando el primer frame.
- Generacion de audio sincronizado a 44 kHz, incluyendo lip-sync.
- Generacion de video sin audio mediante `sample_audio=False`.
- Expansion automatica de prompts mediante el encoder Qwen2.5-VL (`expand_prompts=True`).
- Superresolucion de video hasta Full-HD (1920x1080) mediante pipeline separado, con factores x2, x2.25 y x4.
- Control de resolucion, numero de frames, pasos de inferencia y escala de guia en la generacion.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de clips promocionales: el modelo produce videos de 5 segundos con audio sincronizado a partir de un prompt descriptivo, adecuado para prototipos de anuncios o contenido para redes sociales con calidad cinematografica.
- Animacion de imagenes fijas: mediante el modo TI2AV, se puede tomar una fotografia o ilustracion como primer frame y generar una animacion coherente con audio, util para marketing o ilustracion editorial.
- Previsualizacion de storyboards: guionistas y directores pueden convertir descripciones de escenas en clips con audio ambiente y efectos, acelerando la validacion de ideas antes de produccion.
- Generacion de contenido con lip-sync: el modelo soporta sincronizacion labial, lo que permite crear clips de personajes hablando para demos o prototipos de doblaje.
- Creacion de material educativo: clips cortos con audio explicativo o efectos sonoros sincronizados para ilustrar conceptos en cursos y presentaciones.
- Prototipado en pipelines de difusion: al integrarse en Diffusers, vLLM, SGLang, FastVideo y ComfyUI, sirve para experimentar con generacion conjunta de audio y video en entornos de investigacion y desarrollo.
- Escalado a alta resolucion: el pipeline de superresolucion permite partir de clips generados a 480x864 y elevarlos hasta Full-HD para su uso en produccion final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3.176.632.424 parametros en bfloat16, los pesos ocupan aproximadamente 6,4 GB, a lo que hay que sumar el encoder de texto Qwen2.5-VL, el VAE y las activaciones.
- El ejemplo de la model card emplea `enable_model_cpu_offload()`, lo que permite descargar componentes a CPU y reducir el pico de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el uso de offload a CPU sugiere que el modelo puede ejecutarse en entornos con VRAM limitada, pero no se especifican modelos concretos.
- Opciones de despliegue: Diffusers (`Kandinsky6TI2VAPipeline`), vLLM (vLLM-Omni), SGLang, FastVideo y ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Audio sincronizado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kandinsky 6.0 Lite (este) | 3,17B | no disponible | Si (44 kHz) | MIT | Hugging Face, Diffusers, vLLM, SGLang, FastVideo, ComfyUI |
| Kandinsky 6.0 Pro | 29B | no disponible | Si (44 kHz) | no disponible | Hugging Face (demo en Spaces), segun la model card |
| Otros modelos de video open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con la variante Pro de la misma familia, que comparte arquitectura y modos de generacion pero con 29B parametros frente a los 3B de Lite.

## Limitaciones y advertencias

- Este checkpoint es la version "pretrain" de Lite; puede presentar menor calidad o coherencia que el modelo Lite principal o la variante Pro.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion visual y de audio: como modelo generativo, puede producir contenido incoherente o no fiel al prompt.
- Longitud limitada a clips de 5 segundos por generacion.
- Idiomas soportados no especificados; el encoder Qwen2.5-VL podria limitar la cobertura multilingue de los prompts.
- No se detallan restricciones adicionales de licencia para uso comercial; la licencia declarada es MIT.
- No se han publicado datos de benchmarks que permitan evaluar su rendimiento frente a alternativas.
- El uso de `expand_prompts=True` anade latencia a la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/kandinskylab/Kandinsky-6.0-Lite-pretrain-5s-Diffusers
- Informe tecnico (arXiv): https://arxiv.org/pdf/2610.05608
- Pagina de modelos de video de KandinskyLab: https://kandinskylab.ai/models/video/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-Pro-distill-5s
- Documentacion de Diffusers: https://huggingface.co/docs/diffusers/main/en/api/pipelines/kandinsky6
- Documentacion de vLLM-Omni: https://docs.vllm.ai/projects/vllm-omni/en/latest/api/vllm_omni/diffusion/models/kandinsky6/
- Cookbook de SGLang: https://docs.sglang.io/cookbook/diffusion/Kandinsky/Kandinsky6
- FastVideo: https://haoailab.com/FastVideo/inference/kandinsky6/
- ComfyUI: https://registry.comfy.org/nodes/kandinsky6
