# ExclusiveMovies/LTX-Video

## Resumen

LTX-Video es un modelo de generacion de video a partir de imagen (image-to-video) basado en arquitectura DiT (Diffusion Transformer) desarrollado originalmente por Lightricks. La variante publicada por ExclusiveMovies es un espejo de la familia de pesos abiertos de LTX-Video, redistribuida con licencia LTXV Open Weights License 0.X y orientada a tareas de animacion de imagen fija en clips de video de alta resolucion.

El modelo produce video a 30 FPS y 1216x704 de resolucion, con variantes de 2 y 13 mil millones de parametros activas segun el checkpoint (dev, distilled, mix, fp8). El problema que resuelve es la generacion de video de alta calidad con coste computacional reducido respecto a alternativas de la misma categoria, empleando diffusion transformers con escalado multietapa.

Es relevante ahora porque esta disponible como pesos abiertos redistribuidos bajo licencia permisiva con restriccion comercial basada en ingresos (entidades con mas de 10 millones de USD de ingresos anuales requieren licencia de pago de Lightricks), lo que permite su uso en flujos de trabajo de generacion de video con ComfyUI, diffusers y pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) para generacion de video |
| Parametros totales | No disponible (variantes de 2B y 13B segun checkpoint) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (existe variante fp8 publicada) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | LTXV Open Weights License 0.X para pesos 0.9.6+; RAIL-M para v0.9, v0.9.1 y v0.9.5 |
| Formato de pesos | safetensors (compatible con diffusers, pipeline `LTXPipeline`) |

## Arquitectura y entrenamiento

LTX-Video emplea una arquitectura DiT (Diffusion Transformer), siendo el primer modelo DiT de generacion de video capaz de generar video de alta calidad en tiempo real. Produce video a 30 FPS con resolucion 1216x704 a una velocidad superior a la de reproduccion. El modelo fue entrenado sobre un dataset a gran escala de videos diversos.

La model card describe variantes dev, distilled, mix y fp8 en versiones 0.9.8, ademas de versiones anteriores 0.9, 0.9.1 y 0.9.5. La variante mix combina los checkpoints dev y distilled en un flujo de renderizado multiescala para equilibrar velocidad y calidad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de video a partir de imagen (image-to-video) con resolucion 1216x704 a 30 FPS.
- Variantes optimizadas: dev (maxima calidad), distilled (menor uso de VRAM, iteraciones rapidas), mix (equilibrio velocidad-calidad) y fp8.
- Compatibilidad con `diffusers` mediante `LTXPipeline`.
- Flujos de trabajo listos para ComfyUI mediante el repositorio ComfyUI-LTXVideo.
- Generacion de video de alta resolucion con contenido realistico y variado.
- No se describe soporte de tool calling, agentes ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Animacion de imagenes fijas para marketing: dada una fotografia de producto o un still, el modelo genera un clip corto de video a 30 FPS y 1216x704 para campanas digitales, aprovechando la generacion en tiempo real.
- Prototipado rapido de escenas para cine y videojuegos: las variantes distilled y mix permiten iterar sobre storyboards animados sin esperar renderizados largos.
- Previsualizacion de efectos visuales en pipelines de postproduccion: se integra via ComfyUI con los workflows oficiales para probar transiciones y movimientos de camara.
- Generacion de clips para redes sociales: la variante 2B distilled cabe en VRAM reducida, adecuada para produccion de clips cortos en lotes.
- Investigacion en modelos de difusion para video: los pesos abiertos permiten fine-tuning y evaluacion comparativa de tecnicas DiT frente a alternativas.
- Creacion de contenido para demos de producto y e-commerce: se anima una imagen de catalogo para mostrar el producto en movimiento sin rodaje real.
- Aplicaciones de doblaje y sincronizacion visual: el modelo image-to-video puede generar variaciones de una escena conservando la referencia inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la model card. La variante 13B dev "requiere mas VRAM"; la 2B distilled esta orientada a "uso ligero de VRAM"; la variante fp8 reduce el consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada (el autor no detalla GPUs especificas).
- Cabe en GPU consumer: la variante 2B distilled esta pensada para VRAM reducida, aunque no se especifica el modelo concreto de GPU.
- Opciones de despliegue: `diffusers` (pipeline `LTXPipeline`), ComfyUI (repositorio ComfyUI-LTXVideo) y configs de `inference.py` del proyecto Lightricks/LTX-Video.
- Latencia y throughput: el modelo base se describe como capaz de generar 30 FPS a 1216x704 en tiempo real; no se aportan cifras concretas de latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-Video (ExclusiveMovies mirror) | 2B / 13B segun checkpoint | No disponible | No disponible | LTXV Open Weights 0.X (0.9.6+); RAIL-M (0.9/0.9.1/0.9.5) | Hugging Face, 740 descargas |
| Lightricks/LTX-Video (original) | 2B / 13B | No disponible | No disponible | LTXV Open Weights 0.X / RAIL-M | Hugging Face |
| Alternativas de video DiT | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Las licencias imponen restricciones: los pesos 0.9.6+ estan bajo LTXV Open Weights License 0.X y las versiones 0.9, 0.9.1 y 0.9.5 bajo RAIL-M; las restricciones de ambas vinculan a todos los usuarios.
- Entidades con ingresos anuales de 10 millones de USD o mas necesitan licencia de pago de Lightricks para uso comercial.
- La licencia propietaria de Exclusive Movies Ltd solo cubre su propio texto en el repositorio, no los pesos.
- Sesgos y alucinaciones: no se documentan en la informacion disponible, pero al ser un modelo generativo de video existe riesgo de contenido no fiel a la imagen de entrada.
- Idioma limitado al ingles segun la etiqueta `en`; no se indica soporte multilingue.
- No hay resultados de benchmarks publicados que permitan evaluar la calidad de forma objetiva.
- El tamano del repositorio (208,8 GB) implica un coste de almacenamiento considerable para su descarga completa.
- El modelo es un espejo redistribuido por un tercero (ExclusiveMovies) del original de Lightricks; se recomienda verificar la integridad de los pesos frente al repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMovies/LTX-Video
- Codigo fuente de LTX-Video: https://github.com/Lightricks/LTX-Video
- Workflows de ComfyUI: https://github.com/Lightricks/ComfyUI-LTXVideo
- Licencia LTXV Open Weights 0.X: https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/LTX-Video-Open-Weights-License-0.X.txt
- Aviso de espejo: https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/MIRROR-NOTICE.md
- Licencia propietaria de Exclusive Movies: https://huggingface.co/ExclusiveMovies/LTX-Video/blob/main/LICENSE
- Modelo base: https://huggingface.co/Lightricks/LTX-Video
- Config dev 13B: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-13b-0.9.8-dev.yaml
- Workflow ComfyUI i2v 13B: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-base.json
- Workflow ComfyUI multiescala mix: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/ltxv-13b-i2v-mixed-multiscale.json
- Workflow ComfyUI distilled 13B: https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/13b-distilled/ltxv-13b-dist-i2v-base.json
- Config distilled 2B: https://github.com/Lightricks/LTX-Video/blob/main/configs/ltxv-2b-0.9.8-dev.yaml
