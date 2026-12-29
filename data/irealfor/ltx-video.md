# iRealFor/LTX-Video

## Resumen

LTX-Video es un modelo de generacion de video basado en arquitectura DiT (Diffusion Transformer), desarrollado por Lightricks, que se presenta como el primer modelo de su categoria capaz de generar video de alta calidad en tiempo real. Produce videos a 30 FPS con resolucion 1216x704 a una velocidad superior a la de reproduccion, segun indica su model card. El repositorio analizado es un espejo publicado por el usuario iRealFor bajo el identificador `iRealFor/LTX-Video`, con pipeline `image-to-video` en la libreria diffusers.

El modelo resuelve el cuello de botella computacional tipico de la generacion de video con difusion, donde la inferencia suele requerir decenas de segundos o minutos por clip. Su propuesta se apoya en un transformer de difusion entrenado sobre un dataset a gran escala de videos diversos, con variantes que cubren desde un modelo de 13.000 millones de parametros hasta uno de 2.000 millones, ademas de versiones destiladas y cuantizadas en FP8 para reducir requisitos de memoria.

Su relevancia actual radica en la disponibilidad de checkpoints abiertos con soporte en diffusers y flujos de trabajo en ComfyUI, lo que permite integrar generacion de video en pipelines de produccion locales sin depender exclusivamente de APIs cerradas. El tamano del repositorio (208,8 GB) refleja que aloja multiples variantes de pesos simultaneamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) |
| Parametros totales | Variantes de 2B y 13B (segun nomenclatura de los checkpoints) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (variantes `fp8` de los modelos 13b y 2b) |
| Idiomas soportados | Ingles (`en` en los metadatos) |
| Licencia | `other` (licencia personalizada; consultar terminos del autor) |
| Formato de pesos | safetensors (compatible con diffusers) |

## Arquitectura y entrenamiento

LTX-Video emplea un Diffusion Transformer como backbone para la generacion de video. La model card lo describe como entrenado sobre un dataset a gran escala de videos diversos, orientado a producir videos de alta resolucion con contenido realista y variado. El pipeline declarado en los metadatos es `image-to-video`, lo que indica que el caso de uso principal de las variantes publicadas es animar una imagen de entrada mediante un prompt textual.

La familia de checkpoints incluye varias configuraciones de inferencia: `ltxv-13b-0.9.8-dev` (maxima calidad, mayor VRAM), `ltxv-13b-0.9.8-distilled` (mas rapido, menor VRAM, ligera perdida de calidad), `ltxv-2b-0.9.8-distilled` (tamano reducido para VRAM limitada), las variantes cuantizadas en FP8 de ambos, y `ltxv-13b-0.9.8-mix`, que combina los modelos dev y distilled en un flujo de renderizado multiescala para equilibrar velocidad y calidad. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a 30 FPS con resolucion de 1216x704, segun la model card, a velocidad superior a la reproduccion.
- Image-to-video: animacion de una imagen estatica mediante prompt textual, segun el pipeline declarado.
- Generacion de contenido diverso y realista a partir de prompts, con ejemplos publicados en la model card.
- Soporte en diffusers mediante `LTXPipeline` y flujos de trabajo oficiales en ComfyUI (`ComfyUI-LTXVideo`).
- Variante multiescala (`mix`) que combina renderizado con modelos dev y distilled en una misma ejecucion.
- Soporte de cuantizacion FP8 para despliegue con menor uso de VRAM.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles segun los metadatos.
- Modo thinking: no disponible.

## Casos de uso

- Generacion rapida de prototipos audiovisuales: animar storyboards o imagenes fijas con prompts para validar ideas de anuncios o escenas antes de produccion, aprovechando la velocidad de generacion en tiempo real que declara la model card.
- Produccion creativa en local con ComfyUI: los flujos oficiales de ComfyUI permiten a estudios pequenos ejecutar image-to-video en sus propias estaciones con variantes FP8 y distilled ajustadas a su VRAM.
- Enriquecimiento de contenido para marketing: convertir imagenes de producto o fotogramas clave en clips breves de 30 FPS a 1216x704 para redes sociales.
- Iteracion rapida en investigacion sobre difusion de video: el soporte nativo en diffusers y las versiones destiladas facilitan ciclos de experimentacion con menor coste computacional.
- Previsualizacion de escenas en pipelines de animacion: el modelo `ltxv-13b-0.9.8-mix` con renderizado multiescala permite equilibrar calidad y velocidad en previsualizaciones iterativas.
- Integracion en aplicaciones creativas con requisitos de baja latencia: la variante distilled de 2B esta pensada para entornos con VRAM limitada y ciclos de generacion rapidos.
- Despliegue de inferencia economica: las variantes FP8 reducen la huella de memoria, util en granjas de GPU compartidas o despliegues en servidores con capacidad limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento proporcionada es cualitativa: generacion de video a 30 FPS en 1216x704 "mas rapido de lo que se puede ver", sin cifras de FVD, CLIPSim ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. La model card indica que `ltxv-13b-0.9.8-dev` requiere mas VRAM, mientras que las variantes `distilled`, `2b` y `fp8` reducen el uso de memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. La nomenclatura 13B y 2B sugiere que las variantes grandes requeriran GPUs de datacenter o de gama alta, mientras que la variante 2B distilled-fp8 apunta a GPUs de consumo, pero no se confirman modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con consumer GPU: probable para la variante `ltxv-2b-0.9.8-distilled-fp8` segun la descripcion de "light VRAM usage", sin cifras confirmadas.
- Opciones de despliegue: diffusers (`LTXPipeline`), ComfyUI (flujos oficiales de ComfyUI-LTXVideo) y el script de inferencia del repositorio de GitHub de Lightricks.
- Latencia y throughput estimados: generacion a 30 FPS en 1216x704 mas rapida que la reproduccion (afirmacion de la model card); sin cifras de latencia por clip ni throughput en GPUs concretas.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de generacion de video (por ejemplo, modelos de difusion de video de otros laboratorios o familias como Sora, Veo o Runway). La model card unicamente reivindica ser el primer modelo de video basado en DiT capaz de generar en tiempo real. Los datos de parametros, contexto, rendimiento, licencia y disponibilidad de las alternativas no estan disponibles en este contexto.

## Limitaciones y advertencias

- Licencia `other`: los terminos concretos no se detallan en la informacion disponible, por lo que es imprescindible revisar la licencia completa en el repositorio antes de cualquier uso comercial.
- La model card esta en ingles y los metadatos declaran solo el idioma ingles; el comportamiento con prompts en castellano no esta documentado.
- El repositorio analizado es una republicacion por el usuario `iRealFor` (0 descargas y 0 likes en el momento de la consulta); se recomienda verificar la procedencia de los pesos frente a los repositorios oficiales de Lightricks.
- La model card no proporciona datos cuantitativos de calidad (FVD, evaluacion humana) ni evaluaciones de sesgo; los riesgos de sesgo y alucinacion visual no estan caracterizados.
- El tamano del repositorio (208,8 GB) implica costes de almacenamiento y descarga significativos; conviene descargar solo la variante necesaria.
- Las afirmaciones de generacion en tiempo real dependen del hardware y de la variante; no hay cifras publicadas que las respalden en GPUs especificas.
- No hay informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset, lo que limita la evaluacion replicable del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iRealFor/LTX-Video
- Repositorio de codigo LTX-Video (Lightricks): https://github.com/Lightricks/LTX-Video
- Flujos de ComfyUI para LTX-Video: https://github.com/Lightricks/ComfyUI-LTXVideo
- Config de inferencia ltxv-13b-0.9.8-dev: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Config de inferencia ltxv-13b-0.9.8-distilled: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Config de inferencia ltxv-2b-0.9.8-distilled: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-dev.yaml
- Config de inferencia ltxv-13b-0.9.8-dev-fp8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev-fp8.yaml
- Config de inferencia ltxv-13b-0.9.8-distilled-fp8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-distilled-fp8.yaml
- Config de inferencia ltxv-2b-0.9.8-distilled-fp8: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-distilled-fp8.yaml
- Workflow ComfyUI ltxv-13b-i2v-base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
- Workflow ComfyUI ltxv-13b-i2v-mixed-multiscale: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-mixed-multiscale.json
- Workflow ComfyUI ltxv-13b-dist-i2v-base: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json
- Workflow ComfyUI ltxv-13b-i2v-base-fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base-fp8.json
- Workflow ComfyUI ltxv-13b-dist-i2v-base-fp8: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base-fp8.json
- LTX Studio (workspace online con el modelo): https://app.ltx.studio/motion-workspace?videoModel=ltxv-13b
- LTX Studio (variante distilled): https://app.ltx.studio/motion-workspace?videoModel=ltxv
