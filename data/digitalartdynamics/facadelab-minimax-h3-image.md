# digitalartdynamics/facadelab-minimax-h3-image

## Resumen

`digitalartdynamics/facadelab-minimax-h3-image` es un espejo (mirror) no oficial de los ficheros que FacadeLab Studio, la aplicacion de Digital Art Dynamics, descarga para ejecutar el modelo de generacion de imagenes MiniMax-H3-Image. No se trata de un modelo entrenado por el autor del repositorio, sino de copias byte a byte de dos repositorios upstream: `Comfy-Org/MiniMax-H3-Image` y `MiniMaxAI/MiniMax-H3-Image`, en revisiones concretas e identificadas.

El contenido principal es un modelo de difusion para generacion de imagenes en formato safetensors, empaquetado por Comfy Org en int8 con la rama de audio podada y las seis cabezas PDD fusionadas, junto con el VAE del modelo en fp16. El repositorio ocupa 22,1 GB y no incluye el text encoder: este se toma del espejo hermano `digitalartdynamics/facadelab-minimax-h3-mirror`, asociado a MiniMax H3 video.

Su relevancia es fundamentalmente practica: permite reproducir de forma verificable (con hashes sha256 publicados) el entorno de inferencia de FacadeLab Studio, y sirve como referencia de las modificaciones aplicadas por Comfy Org sobre el modelo original de MiniMax. No es una release oficial de MiniMax y MiniMax no lo respalda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (familia MiniMax-H3-Image); detalles internos no disponibles |
| Parametros totales | No disponible (el fichero principal de difusion pesa 20.979.314.802 bytes en int8) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ConvRot) para el modelo de difusion; VAE en fp16 |
| Idiomas soportados | No disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (`license: other`) |
| Formato de pesos | safetensors (diffusion model y VAE); config.json de VAE en formato diffusers |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de identificarlo como un modelo de difusion para imagenes de la familia MiniMax-H3-Image, con un VAE en fp16 empaquetado en formato diffusers (`vae_diffusers/config.json`). El fichero de difusion ha sido modificado por Comfy Org respecto al original de MiniMax: se podo la rama de audio, se convirtieron los pesos a int8 ConvRot y se fusionaron las seis cabezas PDD. Digital Art Dynamics no aplico cambios adicionales sobre ese empaquetado.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si se emplearon tecnicas de RLHF, DPO u otros ajustes. Tampoco hay informacion sobre innovaciones tecnicas especificas mas alla de las modificaciones de empaquetado mencionadas.

## Capacidades

- Generacion de imagenes a partir de texto (el text encoder se obtiene del espejo `digitalartdynamics/facadelab-minimax-h3-mirror`, compartido con MiniMax H3 video).
- Inferencia mediante modelos de difusion con VAE en fp16 para decodificacion a imagen.
- La rama de audio del modelo original fue podada en el empaquetado de Comfy Org, por lo que no hay capacidad de audio en estos ficheros.
- No hay informacion disponible sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No hay informacion disponible sobre modos especiales (thinking mode, vision, etc.) mas alla de la generacion de imagen.

## Casos de uso

- Reproduccion verificable de entornos de inferencia: los sha256 publicados permiten validar que los ficheros descargados coinciden exactamente con los que usa FacadeLab Studio, util en pipelines de auditoria y control de integridad.
- Generacion de imagenes en local con ComfyUI: el fichero int8 ConvRot y el VAE fp16 estan empaquetados por Comfy Org, lo que facilita su carga directa en flujos de trabajo de ComfyUI para sintesis de imagenes.
- Despliegue en entornos con VRAM limitada: la cuantizacion int8 del modelo de difusion reduce el peso en memoria respecto a fp16, adecuado para estaciones de trabajo con GPU consumer de gama alta.
- Investigacion sobre cuantizacion de modelos de difusion: la conversion a int8 ConvRot con fusion de cabezas PDD sirve como caso de estudio de tecnicas de compresion y su efecto en la calidad de generacion.
- Integracion en aplicaciones de diseno asistido: FacadeLab Studio lo usa como motor de generacion de imagenes dentro de su flujo de trabajo, por lo que el espejo es el punto de descarga de referencia para replicar ese comportamiento.
- Evaluacion comparativa de empaquetados: al conservar el VAE original en fp16 junto al modelo cuantizado, permite aislar el impacto de la cuantizacion int8 frente al modelo upstream de MiniMax.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de difusion int8 ocupa aproximadamente 21 GB y el VAE fp16 unos 1,2 GB; se requiere VRAM suficiente para cargar ambos mas las activaciones, no disponible el dato exacto de pico.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano de pesos, GPUs con 24 GB o mas de VRAM son el minimo razonable para el modelo int8, y GPUs de datacenter (A100, H100) para mayor margen.
- Cabe en GPU consumer: no hay confirmacion en la informacion disponible; el peso del modelo int8 (21 GB) excede la VRAM de GPUs consumer de 16 GB y encaja ajustadamente en modelos de 24 GB.
- Opciones de despliegue: empaquetado orientado a ComfyUI (carpetas `comfy-org/diffusion_models` y `comfy-org/vae`), con VAE en formato diffusers; no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusion de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| facadelab-minimax-h3-image (este repo) | No disponible (21 GB int8) | No disponible | Sin benchmarks publicados | MiniMax-H3-Image Community License | Espejo no oficial en HF |
| Comfy-Org/MiniMax-H3-Image | No disponible | No disponible | No disponible | MiniMax-H3-Image Community License | Upstream en HF, revision `bacff394...` |
| MiniMaxAI/MiniMax-H3-Image | No disponible | No disponible | No disponible | MiniMax-H3-Image Community License | Upstream oficial en HF, revision `8ced6006...` |

Los tres repositorios contienen esencialmente los mismos pesos: este espejo replica los ficheros de los dos upstream en revisiones fijas. La diferencia principal es que el repositorio de Comfy Org aplica la cuantizacion int8 ConvRot, la poda de la rama de audio y la fusion de las cabezas PDD, mientras que el de MiniMaxAI es la referencia oficial. No se dispone de datos de rendimiento para comparar numericamente.

## Limitaciones y advertencias

- No es una release oficial de MiniMax: MiniMax no respalda este repositorio, y el autor del espejo (Digital Art Dynamics) no ha realizado cambios sobre los ficheros de Comfy Org.
- La licencia MiniMax-H3-Image Community License Agreement impone limites territoriales (seccion V.4), una Acceptable Use Policy, restricciones de uso (seccion V y Exhibit A) y prohibe usar los Outputs para mejorar otros modelos (seccion V.3). Es obligatorio leer `LICENSE` y `NOTICE` antes de usar cualquier fichero.
- La rama de audio fue podada en el empaquetado de Comfy Org: no se puede usar este modelo para tareas de audio.
- El text encoder no esta incluido en este repositorio; se obtiene del espejo `digitalartdynamics/facadelab-minimax-h3-mirror`, lo que anade una dependencia externa al despliegue.
- El repositorio no registra descargas ni likes (0 en ambos), y no hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma o contexto.
- No se han publicado benchmarks que permitan estimar la degradacion de calidad introducida por la cuantizacion int8 ConvRot frente al modelo original.
- Para uso comercial en produccion es imprescindible verificar el cumplimiento de la licencia comunitaria, incluida la restriccion sobre uso de Outputs para entrenar o mejorar otros modelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/digitalartdynamics/facadelab-minimax-h3-image
- Licencia: https://huggingface.co/digitalartdynamics/facadelab-minimax-h3-image/blob/main/LICENSE
- Upstream Comfy Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image (revision `bacff39403ac8e4a4cb6e34d5a130455b3da3bf2`)
- Upstream MiniMax: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image (revision `8ced60068623def5b74b4d10558117cb61d6482d`)
- Espejo del text encoder: https://huggingface.co/digitalartdynamics/facadelab-minimax-h3-mirror
