# blackdragon045/LTX-Video

## Resumen
LTX-Video es un modelo de generacion de video basado en Diffusion Transformer (DiT) desarrollado por Lightricks. El espejo analizado, `blackdragon045/LTX-Video`, replica el modelo publicado por el autor original con soporte para la libreria diffusers y el pipeline `image-to-video`. Su caracteristica principal es la generacion de video a 30 FPS en resolucion 1216×704 a una velocidad superior a la de reproduccion en tiempo real, algo poco frecuente en modelos DiT de video.

El modelo resuelve el cuello de botella de latencia en generacion de video, permitiendo iteraciones rapidas tanto en investigacion como en produccion. La familia incluye variantes de 2B y 13B parametros, versiones destiladas para menor uso de VRAM y variantes cuantizadas en FP8. El contexto de aplicaciones abarca image-to-video y generacion de video a partir de texto, con foco en el idioma ingles.

Este espejo concreto registra 0 descargas y 0 likes, con un tamano de repositorio de 208,8 GB, lo que indica que agrupa multiples variantes del modelo original en un unico repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parametros totales | 2B y 13B (segun variante) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (variantes dedicadas); otras no disponibles |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
LTX-Video emplea una arquitectura Diffusion Transformer (DiT), un enfoque que sustituye las capas convolucionales de las U-Net clasicas por bloques de atencion sobre parches latentes. Segun la model card, el modelo fue entrenado sobre un conjunto de datos a gran escala de videos diversos, lo que le permite generar contenido realista y variado a alta resolucion. El pipeline registrado en diffusers es `LTXPipeline`, con tarea `image-to-video`.

La familia de modelos incluye variantes `ltxv-13b-0.9.8-dev` (mayor calidad, mayor VRAM), `ltxv-13b-0.9.8-distilled` (mas rapida, menor VRAM, ligera perdida de calidad), `ltxv-2b-0.9.8-distilled` (menor huella de VRAM) y versiones FP8 de las anteriores. Existe tambien una variante `ltxv-13b-0.9.8-mix` que combina el modelo dev y el destilado en un flujo de renderizado multi-escala. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO.

## Capacidades
- Generacion de video a partir de imagen (image-to-video), tarea principal del pipeline.
- Generacion de video a partir de texto, segun la descripcion del proyecto original.
- Generacion a 30 FPS en resolucion 1216×704 por encima de la velocidad de reproduccion en tiempo real.
- Variantes destiladas para iteracion rapida con menor coste computacional.
- Variantes cuantizadas en FP8 para reducir requisitos de VRAM.
- Flujos de trabajo multi-escala (variante mix) para equilibrado de velocidad y calidad.
- Soporte en diffusers mediante `LTXPipeline` y en ComfyUI mediante workflows especificos.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, audio o vision adicional mas alla del condicionamiento por imagen.

## Casos de uso
- Prototipado rapido de video a partir de una imagen fija: usar la variante `ltxv-2b-0.9.8-distilled` o `ltxv-13b-0.9.8-distilled` para generar clips cortos en iteraciones sucesivas con bajo consumo de VRAM, gracias a que la generacion supera la velocidad de reproduccion.
- Produccion de clips publicitarios de alta resolucion: emplear `ltxv-13b-0.9.8-dev` para maximizar calidad a 1216×704 y 30 FPS, aprovechando el flujo de renderizado multi-escala de la variante mix.
- Animacion de storyboards y previsionado: convertir ilustraciones o fotogramas clave en video para validar decisiones de direccion artistica antes de rodaje o render final.
- Generacion de contenido para redes sociales: producir clips cortos en formato horizontal a partir de imagenes de producto, con la variante destilada para reducir coste por solicitud.
- Integracion en pipelines de postproduccion con ComfyUI: usar los workflows oficiales de ComfyUI-LTXVideo (`ltxv-13b-i2v-base.json`, `ltxv-13b-i2v-mixed-multiscale.json`) para encadenar image-to-video con otros nodos de edicion.
- Investigacion sobre modelos de difusion para video: la variante 13B dev y las FP8 permiten experimentar con configuraciones de muestreo, escalas y guias en un marco DiT de referencia.
- Despliegue con VRAM limitada: las variantes FP8 (`ltxv-13b-0.9.8-fp8`, `ltxv-13b-0.9.8-distilled-fp8`, `ltxv-2b-0.9.8-distilled-fp8`) reducen el espacio de pesos a la mitad, facilitando su ejecucion en GPUs de gama alta de consumo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara el regimen de rendimiento: generacion de video a 30 FPS en 1216×704 a una velocidad superior a la de reproduccion en tiempo real, sin acompañar de cifras comparativas de FVD, CLIPSim o similares.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. La propia model card indica que `ltxv-13b-0.9.8-dev` requiere mas VRAM que el resto y que `ltxv-2b-0.9.8-distilled` esta pensado para "light VRAM usage".
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado; las variantes `distilled` y `fp8` estan orientadas a reducir huella de VRAM, pero no se especifican modelos de GPU concretos.
- Opciones de despliegue: diffusers (`LTXPipeline`), ComfyUI (workflows en `Lightricks/ComfyUI-LTXVideo`) y el script `inference.py` del repositorio `Lightricks/LTX-Video` con ficheros YAML de configuracion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma superar la velocidad de reproduccion en tiempo real a 30 FPS y 1216×704, pero no se aportan cifras de latencia por clip, tiempo hasta el primer fotograma ni throughput por GPU.
- Tamano del repositorio: 208,8 GB (agrupa multiples variantes).

## Comparativa con modelos similares
No se dispone de datos de rendimiento cuantitativos del modelo en la informacion proporcionada, por lo que la comparativa se limita a parametros estructurales conocidos de la propia familia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video 13B dev | 13B | no disponible | 30 FPS a 1216×704, mayor calidad | other | diffusers, ComfyUI, repo Lightricks |
| LTX-Video 13B distilled | 13B | no disponible | Mas rapido, ligera perdida de calidad | other | diffusers, ComfyUI, repo Lightricks |
| LTX-Video 2B distilled | 2B | no disponible | Menor consumo de VRAM, ligera perdida de calidad | other | diffusers, repo Lightricks |
| Otros modelos de video comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre datos de video a gran escala implica sesgos no auditados en la informacion disponible.
- Riesgo de alucinacion: no se evalúa con metricas en la informacion disponible; como modelo generativo de difusion, puede producir artefactos temporales y contenidos inconsistentes.
- Limitacion de idioma: la model card declara unicamente ingles (`en`), por lo que textos en castellano no estan oficialmente soportados.
- Licencia: la licencia es `other`, sin terminos detallados en la informacion disponible. Antes de uso comercial debe revisarse la licencia original del proyecto Lightricks, ya que no se especifica si permite uso comercial o impone restricciones.
- Este espejo concreto (`blackdragon045/LTX-Video`) tiene 0 descargas, 0 likes y fue creado el 2026-12-30; no hay evidencia de mantenimiento ni verificacion por parte del autor original. Se recomienda referirse al repositorio oficial de Lightricks para uso en produccion.
- El repositorio agrupa multiples variantes en 208,8 GB; debe seleccionarse la variante y el formato (FP8 o no) adecuados para cada GPU.
- No se especifican requisitos de VRAM por variante ni modelo de GPU de referencia, dato critico para planificar despliegue.
- No se documentan mecanismos de filtrado de contenido, moderacion de seguridad ni评测 de NSFW.

## Enlaces
- Espejo en Hugging Face: https://huggingface.co/blackdragon045/LTX-Video
- Repositorio oficial LTX-Video: https://github.com/Lightricks/LTX-Video
- Workflows ComfyUI oficiales: https://github.com/Lightricks/ComfyUI-LTXVideo
- Estudio LTX (workspace de video): https://app.ltx.studio/motion-workspace
- Config 13B dev: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Config 13B distilled: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-distilled.yaml
- Config 2B distilled: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled.yaml
- Config 13B dev FP8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev-fp8.yaml
- Config 13B distilled FP8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-distilled-fp8.yaml
- Config 2B distilled FP8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled-fp8.yaml
- Workflow ComfyUI 13B i2v base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
- Workflow ComfyUI 13B i2v mixed multi-scale: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-mixed-multiscale.json
- Workflow ComfyUI 13B distilled i2v base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json
- Workflow ComfyUI 13B i2v base FP8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base-fp8.json
- Workflow ComfyUI 13B distilled i2v base FP8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base-fp8.json
