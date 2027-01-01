# FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4

## Resumen
`FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4` es una version cuantizada en INT8 e INT4 de LTX-2.3, un modelo de difusion texto-a-video con audio sincronizado de 22.000 millones de parametros (variante distilled 1.1) desarrollado originalmente por Lightricks. La cuantizacion la firma el usuario FrugalSDCPP y esta disenada para ejecutarse en el motor `stable-diffusion.cpp` (FrugalSDCPP), un runner de codigo abierto para Windows y Linux.

El objetivo es reducir los requisitos de hardware de un modelo de video de 22B para que pueda correr en tarjetas graficas de consumo: el archivo INT4 pesa 13,71 GB y segun el autor es funcional en una GPU de 8 GB de VRAM con unos 32 GB de RAM del sistema, mientras que el INT8 (23,49 GB) apunta a GPUs de 16 GB o mas. La cuantizacion se ha realizado directamente desde los pesos bf16 originales de LTX-2.3, no a partir de copias ya comprimidas, lo que reduce la perdida acumulada de calidad.

La relevancia practica esta en que permite generar videos de hasta 15 segundos a 1280x704 con pista de audio en equipos de sobremesa modestos (el autor reporta 1,5-2 minutos para 3 segundos en una RTX 5060 de 8 GB). No es un lanzamiento oficial de Lightricks ni cuenta con su respaldo, y hereda las restricciones de la LTX-2 Community License Agreement.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer DiT) texto-a-video con audio, variante distilled 1.1; cuantizacion en motor stable-diffusion.cpp (layout `comfy_quant`/convrot) |
| Parametros totales | 22B (22.000 millones), segun el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitado por duracion de video generada: hasta 15 s reportados) |
| Tipos de cuantizacion | INT8 (23,49 GB) e INT4 (13,71 GB) |
| Idiomas soportados | No disponible |
| Licencia | LTX-2 Community License Agreement (`other`); sujeto al parrafo 4 y a las restricciones de uso del Anexo A |
| Formato de pesos | safetensors (layout `comfy_quant` de ComfyUI) |

## Arquitectura y entrenamiento
El modelo base es LTX-2.3, un sistema de generacion de video con audio de 22B parametros en arquitectura de difusion basada en transformer, en su variante "distilled 1.1" que reduce el numero de pasos de muestreo necesarios (la ficha de uso indica 8 pasos con CFG 1 y sampler euler). Esta ficha corresponde a la cuantizacion realizada por FrugalSDCPP: los pesos originales bf16 (42,02 GB, el transformer sin encoder ni VAE, repackaged por Kijai) se han comprimido directamente a INT8 e INT4 mediante la herramienta de cuantizacion de FrugalSDCPP 0.3.0 o superior, con soporte para cuantizacion int8, mixta o int4.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni si se empleo RLHF/DPO en el modelo original. Tampoco se detallan innovaciones tecnicas internas del transformer (atencion, linear attention, etc.) en la informacion proporcionada. La cuantizacion utiliza el formato `comfy_quant` (convrot), y segun el autor solo se ha verificado su funcionamiento en FrugalSDCPP.

## Capacidades
- Generacion de video texto-a-video con audio sincronizado (el prompt admite especificacion de audio, por ejemplo `Audio: wind, birds. No music.`).
- Generacion condicionada por primera imagen (image-to-video).
- Generacion entre una primera y una ultima imagen (first-to-last frame interpolation).
- Pitches de audio integrados en el prompt.
- Salida con resolucion hasta 1280x704 (ejemplo reportado) y duraciones de 3, 8 y 15 segundos.
- Upscaler espacial opcional x2 (`ltx-2.3-spatial-upscaler-x2-1.1.safetensors`, 1,00 GB) para duplicar la resolucion.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni multilingues.

## Casos de uso
- Generacion de clips cortos para redes sociales en un PC de consumo: con el archivo INT4 (13,71 GB) y una GPU de 8 GB se pueden producir clips de 3 a 15 segundos a 1280x704 con audio, lo que permite prototipar piezas para YouTube Shorts, Reels o TikTok sin depender de la nube.
- Storyboarding y previsualizacion audiovisual: generar tomas con audio sincronizado a partir de un guion de texto para validar ritmo y duracion antes de rodar, usando el modo texto-a-video con prompt de audio.
- Interpolacion de planos clave (first-to-last frame): el modo de primera a ultima imagen sirve para producir transiciones entre dos storyboards o fotogramas clave, util en animacion 2D y en publicidad.
- Pruebas de concepto con audio: al integrar pista de sonido en la generacion, el modelo es adecuado para mockups de spots cortos donde el audio es parte de la evaluacion creativa, evitando el montaje posterior.
- Prototipado en equipos con GPU de gama media: con el archivo INT8 en tarjetas de 16 GB o mas se obtiene una fidelidad mas cercana al bf16 original, util para equipos de diseno que necesitan un modelo local sin dependencias de API.
- Investigacion y benchmarking de cuantizacion: la comparacion entre INT4, INT8 y el bf16 original (42,02 GB) permite medir el impacto de la cuantizacion en calidad de video y consistencia temporal en un mismo prompt y semilla.
- Integracion en pipelines offline: FrugalSDCPP corre en Windows y Linux, por lo que se puede encadenar la generacion con scripts de postproduccion en una maquina local sin conexion a internet.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta tiempos de inferencia en un equipo con RTX 5060 8 GB, Core i3-12100F y 64 GB de RAM (CUDA), con el archivo INT4:

| Tarea | Tiempo |
|---|---|
| 1280x704 con audio, 3 s | 1,5 a 2 min |
| 1280x704 con audio, 8 s | 3,5 min |
| 1280x704 con audio, 15 s | 8 min |
| Primera a ultima imagen, 1024x576, 5 s | 2 min 38 s |

## Requisitos de hardware
- VRAM estimada para inferencia: 8 GB con INT4 (confirmado por el autor en RTX 5060); 16 GB o mas para INT8.
- RAM del sistema: unos 32 GB para INT4; el autor recomienda "mucha RAM" para INT8.
- GPU recomendadas: para INT8, tarjetas de 16 GB o mas (por ejemplo RTX 4080, RTX 4090, A100, H100); para INT4, tarjetas de 8 GB como la RTX 5060.
- Cabe en GPU de consumo: si, con el archivo INT4 en tarjetas de 8 GB; con INT8 en tarjetas de 16 GB o mas.
- Opciones de despliegue: motor FrugalSDCPP (Windows y Linux, version 0.3.0 o superior); el archivo usa el layout `comfy_quant` de ComfyUI, aunque el autor solo lo ha verificado en FrugalSDCPP. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican para este tipo de modelo).
- Dependencias adicionales: encoder de texto Gemma-3-12B cuantizado (INT4 8,05 GB o INT8 13,50 GB), proyeccion `ltx-2.3_text_projection_bf16.safetensors` (2,31 GB), VAEs `LTX23_video_vae_bf16.safetensors` (1,45 GB) y `LTX23_audio_vae_bf16.safetensors` (0,36 GB), y opcionalmente el upscaler x2 (1,00 GB).
- Latencia y throughput: segun la tabla del autor; aproximadamente 0,5 min de inferencia por segundo de video en el caso de 3 s y unos 8 min para 15 s en RTX 5060 con INT4. No se han reportado datos para INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duracion | Precision/tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4 | 22B | hasta 15 s (reportado) | INT4 13,71 GB / INT8 23,49 GB | LTX-2 Community License | Hugging Face (esta ficha) |
| Lightricks/LTX-2.3 (bf16 original) | 22B | no disponible | 42,02 GB (transformer sin encoder ni VAE, repackaged por Kijai) | LTX-2 Community License | Hugging Face |
| Gemma-3-12B Text Encoder INT8-INT4 (FrugalSDCPP) | 12B | no aplica | INT4 8,05 GB / INT8 13,50 GB | no disponible en la informacion | Hugging Face (componente del pipeline) |

No se dispone de datos de rendimiento de modelos comparables para una comparacion cuantitativa de calidad de video.

## Limitaciones y advertencias
- No es un lanzamiento oficial de Lightricks ni cuenta con su respaldo; el autor lo indica explicitamente.
- Restricciones de licencia: el modelo esta sujeto al parrafo 4 y a todas las restricciones de uso del Anexo A de la LTX-2 Community License Agreement; las empresas con ingresos anuales de 10 millones de dolares o mas necesitan una licencia de pago de Lightricks.
- Hay que redistribuir `LICENSE` y `NOTICE` junto con los archivos.
- El archivo INT8 generado con FrugalSDCPP 0.3.0-beta (a partir del original) no arranca; el fallo se corrige en la version 0.3.1. El INT4 no se ve afectado.
- El INT4 preserva la escena pero los detalles pequenos pueden diferir del modelo original; el INT8 es mas fiel pero requiere mas VRAM y RAM.
- El layout `comfy_quant` (convrot) solo se ha verificado en FrugalSDCPP; no hay constancia de compatibilidad con otras herramientas.
- No se dispone de informacion sobre sesgos, alucinacion, idiomas soportados ni calidad cuantitativa frente al bf16.
- Los archivos se proporcionan "as is", sin garantias; las limitaciones de responsabilidad de la licencia se aplican en su totalidad, tambien en favor de los autores originales.
- Modelo de difusion de video: el tiempo de generacion y la calidad dependen de la GPU y la semilla; los tiempos reportados corresponden a un unico equipo (RTX 5060 8 GB, i3-12100F, 64 GB RAM).

## Enlaces
- Hugging Face: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4
- Modelo base Lightricks/LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Repositorio FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
- Encoder Gemma-3-12B INT8-INT4 de FrugalSDCPP: https://huggingface.co/FrugalSDCPP/Gemma-3-12B-Text-Encoder-INT8-INT4
- Pesos bf16 y componentes en Kijai/LTX2.3_comfy: https://huggingface.co/Kijai/LTX2.3_comfy/tree/main/diffusion_models
- VAE y text encoder en Kijai/LTX2.3_comfy: https://huggingface.co/Kijai/LTX2.3_comfy/tree/main/text_encoders y https://huggingface.co/Kijai/LTX2.3_comfy/tree/main/vae
- Licencia completa: https://huggingface.co/FrugalSDCPP/LTX-2.3-Distilled-INT8-INT4/blob/main/LICENSE
- Ejemplo de video con audio (15 s): https://huggingface.co/spaces/FrugalSDCPP/README/resolve/main/video-fox-15s.mp4
