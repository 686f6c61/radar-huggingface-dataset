# dennygod/comfyui-models

## Resumen

`dennygod/comfyui-models` no es un modelo de IA en el sentido estricto, sino un repositorio de pesos de difusion para ComfyUI empaquetado como espejo de descarga para entornos cloud (vast.ai, Colab). Lo mantiene el usuario dennygod y agrupa 32 archivos safetensors que suman 128,93 GiB (138,44 GB) en un repo de 158,4 GB. La estructura del repositorio replica directamente el arbol `<ComfyUI>/models/`, con subcarpetas `diffusion_models/`, `checkpoints/`, `vae/`, `text_encoders/` y `loras/`, de modo que los pesos caen en su ubicacion final sin necesidad de moverlos a mano.

El contenido es heterogeneo: checkpoints de difusion de comunidades como Flux2, Krea 2, Qwen-Image 2.1, MOSS-Image, Anima e Illustrious SDXL; VAE especificos de cada familia; text encoders basados en Qwen 3, Qwen 3.5 y Qwen 3-VL en distintas cuantizaciones (int8, fp8, w4a8 GPTQ); y LoRAs de aceleracion (4 pasos, 8 pasos DMD, Lightning) e identidad. Parte del material es de caracter NSFW y algunos pesos derivan de modelos con licencia Apache-2.0, mientras que otros son mezclas comunitarias sin licencia declarada.

Su relevancia practica es operativa: sirve como origen unico de descarga para reconstruir un entorno ComfyUI completo en una maquina alquilada, con verificacion SHA-256 por archivo y sin prefijo `models/` en las rutas. No aporta arquitectura propia ni entrenamiento original; es infraestructura de distribucion de pesos de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (agregado de pesos de difusion de terceros: UNet/DiT, VAE y text encoders transformer) |
| Parametros totales | no disponible (depende de cada checkpoint; los text encoders Qwen 3.5 son de 9B, Qwen 3-VL de 4B y 8B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (convrot), fp8 (scaled, mixed), w4a8 GPTQ, bf16, INT4 W4A8 |
| Idiomas soportados | no disponible |
| Licencia | no disponible a nivel de repositorio; los pesos individuales conservan la licencia de su publicador original (MOSS-Image: Apache-2.0) |
| Formato de pesos | safetensors (32 archivos) |

## Arquitectura y entrenamiento

El repositorio no define arquitectura ni proceso de entrenamiento propio. Es un agregado de artefactos de inferencia para pipelines de difusion latente orquestados por ComfyUI. Los pesos se organizan por funcion: modelos de difusion (checkpoints completos o `diffusion_models` sueltos), VAE para el decodificador latente, text encoders para el condicionamiento textual y LoRAs para adaptacion o aceleracion por destilacion de pasos.

Las familias representadas incluyen Flux2 (checkpoint de 8,46 GiB), Krea 2 (checkpoints de 12,25 a 13,16 GiB), Qwen-Image 2.1 (INT4 W4A8 de 6,76 GiB), MOSS-Image (int8 de 5,04 GiB, bit a bit identico al original de `Comfy-Org/MOSS-Image`), Anima (3,90 GiB) e Illustrious SDXL (6,46 GiB). Los text encoders Qwen 3.5 de 9B aparecen en int8 (9,08 GiB) y en w4a8 GPTQ (5,06 GiB), este ultimo procedente de `nif0/MOSS-Image-SFT-ComfyUI` y explicitamente no intercambiable con el de Comfy-Org. Las LoRAs de aceleracion incluyen variantes de 4 pasos (rank 72 bf16, 0,30 GiB), 8 pasos DMD (1,11 GiB) y Lightning SDXL de 4 y 8 pasos.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) aplicables al repositorio, ya que no entrena nada.

## Capacidades

- Generacion de imagenes mediante pipelines de difusion latente con los checkpoints incluidos (Flux2, Krea 2, Qwen-Image 2.1, MOSS-Image, Anima, SDXL Illustrious).
- Edicion de imagen con LoRAs especificas, como `moss_image_edit_lora_rank_64_bf16` y `krea2_identity_edit_v1_2`.
- Condicionamiento textual multilingue a traves de text encoders Qwen 3, Qwen 3.5 y Qwen 3-VL.
- Generacion acelerada en 4 u 8 pasos mediante LoRAs de destilacion (Lightning, DMD, LoRA de 4 pasos para MOSS).
- Transferencia de identidad facial con IP-Adapter FaceID Plus v2 para SDXL.
- Despliegue en maquinas alquiladas (vast.ai, Colab) con descarga selectiva por archivo mediante `hf download`.
- Verificacion de integridad por SHA-256 por cada peso listado.

## Casos de uso

- Reconstruccion de un entorno ComfyUI en una instancia cloud: se descargan directamente los pesos necesarios con `hf download` y `--local-dir /root/ComfyUI/models`, quedando en las subcarpetas correctas sin mover archivos.
- Aprovisionamiento reproducible de maquinas de inferencia: los SHA-256 publicados permiten validar que los pesos descargados coinciden con los esperados antes de arrancar el pipeline.
- Generacion de imagen con Flux2 o Krea 2: los checkpoints de 8 a 13 GiB se cargan en ComfyUI para sintesis de alta resolucion con sus VAE y text encoders correspondientes.
- Edicion de imagen con Qwen-Image 2.1: el checkpoint INT4 W4A8 de 6,76 GiB junto al VAE bf16 y el text encoder Qwen 3-VL de 8B permiten flujos de edicion por instruccion con menor huella de VRAM.
- Prototipado rapido con LoRAs de pocos pasos: las LoRAs de 4 y 8 pasos reducen el numero de iteraciones de muestreo, util para iterar prompts en sesiones interactivas.
- Transferencia de identidad en retratos: combinando el LoRA de identidad de Krea 2 o IP-Adapter FaceID Plus v2 con SDXL se mantiene la consistencia facial entre generaciones.
- Cache local para equipos de investigacion: el espejo evita descargas repetidas desde multiples origenes y centraliza las versiones de VAE y text encoders que deben emparejarse con cada checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende del checkpoint. Los text encoders Qwen 3.5 de 9B en int8 ocupan 9,08 GiB en disco; los checkpoints Krea 2 rondan 12 a 13 GiB y Flux2 8,46 GiB. Con cuantizaciones w4a8 o INT4 la huella baja de forma sustancial.
- GPU recomendadas: A100 o H100 de 40/80 GB para pipelines completos con checkpoints de 13 GiB y text encoders de 9B sin cuantizar; RTX 4090 (24 GB) viable para Flux2, MOSS-Image int8 y Qwen-Image 2.1 INT4 con gestion cuidadosa de VAE y encoder.
- Cabe en GPU de consumo: si, con cuantizaciones int8/INT4 y modelos de 3,9 a 6,8 GiB; los checkpoints de 13 GiB requieren 24 GB o cuantizacion adicional.
- Opciones de despliegue: ComfyUI como orquestador principal; descarga mediante `huggingface_hub[cli]`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a pesos de difusion.
- Latencia y throughput: no disponible. Las LoRAs de 4 y 8 pasos reducen el coste de muestreo respecto a schedules de 20 a 50 pasos, pero no se publican cifras.

## Comparativa con modelos similares

| Repositorio | Contenido | Tamano | Licencia | Enfoque |
|---|---|---|---|---|
| `dennygod/comfyui-models` | 32 safetensors de difusion, VAE, text encoders y LoRAs | 158,4 GB | no disponible (hereda por archivo) | Espejo de descarga para ComfyUI en cloud |
| `Comfy-Org/MOSS-Image` | Pesos oficiales MOSS-Image | no disponible | Apache-2.0 | Modelo upstream de referencia |
| `Comfy-Org/Qwen-Image-2.1` | Checkpoint, VAE y text encoder oficiales | no disponible | no disponible | Modelo upstream de referencia |
| `Comfy-Org/Krea-2` | Pesos originales Krea 2 | no disponible | no disponible | Modelo upstream de referencia |

La comparativa relevante no es de rendimiento sino de funcion: este repositorio agrega y espeja pesos de varios upstreams, mientras que los repos de Comfy-Org publican cada familia por separado con su licencia explicita.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay model card tecnica, benchmarks ni garantias de calidad sobre los pesos agregados.
- Licencia no declarada a nivel de repositorio; cada archivo conserva los derechos de su publicador. El uso comercial exige verificar la licencia del peso concreto, y varios checkpoints comunitarios no la especifican.
- Presencia de contenido NSFW explicito en checkpoints y LoRAs; inadecuado para entornos sin filtrado ni para productos dirigidos al publico general.
- Riesgo de incompatibilidad entre piezas: la model card advierte que `flux2-vae.safetensors` no es intercambiable con la version de `Comfy-Org/MOSS-Image`, y que el text encoder w4a8 GPTQ de `nif0` no debe mezclarse con el de Comfy-Org.
- Los pesos con licencia gated no se incluyen y se derivan a un repositorio privado, por lo que el conjunto publico esta incompleto respecto al flujo original del autor.
- Sin garantia de actualizacion ni de correspondencia con versiones futuras de ComfyUI; los nodos personalizados citados (krea2edit) son de terceros.
- El SHA-256 publicado esta truncado a 12 caracteres, suficiente para comprobacion rapida pero no para validacion criptografica completa.
- Alucinacion y sesgos: no aplica en el sentido de un LLM, pero los checkpoints de difusion pueden reproducir sesgos de sus datasets de entrenamiento originales, no documentados aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dennygod/comfyui-models
- MOSS-Image oficial: https://huggingface.co/Comfy-Org/MOSS-Image
- Qwen-Image 2.1 oficial: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- Krea 2 oficial: https://huggingface.co/Comfy-Org/Krea-2
- MOSS-Image-SFT-ComfyUI: https://huggingface.co/nif0/MOSS-Image-SFT-ComfyUI
- LoRA experimental MOSS: https://huggingface.co/Kijai/MOSS-image_experimental
- Nodo krea2edit: https://github.com/lbouaraba/comfyui-krea2edit
