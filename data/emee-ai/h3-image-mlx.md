# emee-ai/h3-image-mlx

## Resumen

MiniMax H3 Image es un modelo de difusion texto-a-imagen desarrollado por MiniMax, distribuido originalmente en el repositorio `MiniMaxAI/MiniMax-H3-Image`. Esta ficha describe `emee-ai/h3-image-mlx`, un espejo de los pesos en formato INT8 ConvRot empaquetados en la estructura de directorios exacta que espera el runtime `h3-image-mlx`, una implementacion para Apple Silicon basada en MLX. No se trata de un modelo nuevo ni de una re-cuantizacion: cada fichero es identico byte a byte a su origen upstream y esta verificado contra los hashes SHA-256 fijados en `h3-image-mlx` v0.1.0a10.

El paquete incluye el transformer DiT podado en INT8 (20,98 GB), un text encoder Qwen3-VL de 32B y 50 capas tambien en INT8 ConvRot (27,14 GB), el decodificador VAE en FP16 (1,17 GB) y los ficheros de soporte (tokenizer y config del VAE). El total del repositorio asciende a 49,3 GB. Su proposito es permitir el uso offline del runtime sin depender del comando `fetch`, que descarga los pesos por defecto desde los repositorios de Comfy-Org y MiniMax.

La relevancia de este repositorio es operativa: facilita el despliegue reproducible de un modelo de generacion y edicion de imagenes de gran tamano en hardware Apple Silicon, con verificacion criptografica de integridad y una licencia comunitaria que impone condiciones especificas para uso comercial y servicio alojado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer DiT (diffusion transformer) con 50 bloques, podado; text encoder Qwen3-VL de 50 capas; VAE decoder FP16 |
| Parametros totales | no disponible (el repositorio no declara el recuento; el text encoder es Qwen3-VL 32B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 ConvRot (DiT y text encoder); FP16 (VAE) |
| Idiomas soportados | no disponible |
| Licencia | MiniMax-H3-Image Community License Agreement (pesos); runtime `h3-image-mlx` bajo Apache-2.0 |
| Formato de pesos | safetensors (diffusion-single-file), tokenizer.json, config.json |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion basada en transformer (DiT) con 50 bloques en su variante podada. El pipeline combina tres componentes: el DiT como generador, un text encoder Qwen3-VL de 32B y 50 capas que codifica las instrucciones de texto (y potencialmente entradas visuales, dado el caracter multimodal de Qwen3-VL), y un VAE decoder en FP16 compartido por todas las precisiones de H3 Image. El muestreo emplea un sampler de seis pasos identificado como `pdd_sigmas` en la model card.

La informacion disponible no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que este repositorio es un espejo de pesos y no una model card de entrenamiento. La innovacion tecnica documentada aqui es la cuantizacion INT8 ConvRot y el reempaquetado realizados por Comfy-Org, que reducen el peso del DiT y del text encoder manteniendo el layout que consume el runtime MLX. El modo BF16 requiere un DiT sin cuantizar y un text encoder BF16 separados, no servidos por este repositorio.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image), con resoluciones configurables como 1024x1024.
- Edicion de imagenes, segun la etiqueta `image-editing` de la model card.
- Codificacion de prompts mediante un text encoder Qwen3-VL de 32B, lo que sugiere capacidad para instrucciones complejas y potencialmente entrada visual.
- Integracion con ComfyUI mediante el formato diffusion-single-file.
- Ejecucion nativa en Apple Silicon a traves de MLX, con verificacion de integridad de pesos por SHA-256.
- Soporte de copias alineadas a pagina para el modo `H3_ZERO_COPY=1`, generadas localmente con el comando `align`.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de ilustraciones y material grafico offline: el paquete permite ejecutar el modelo sin conexion una vez descargado, util en entornos con conectividad restringida o requisitos de reproducibilidad.
- Edicion de imagenes en flujos creativos: la etiqueta `image-editing` habilita tareas de modificacion de imagenes existentes dentro de pipelines de diseno.
- Integracion en ComfyUI: al usar el formato diffusion-single-file, los pesos encajan en flujos de trabajo nodales de ComfyUI para produccion artistica.
- Prototipado en equipos Apple Silicon: el runtime MLX y la cuantizacion INT8 permiten experimentar en Mac con memoria unificada sin depender de GPUs NVIDIA.
- Verificacion de integridad en despliegues regulados: los hashes SHA-256 y el comando `verify` facilitan auditorias de cadena de suministro de pesos.
- Despliegue reproducible en investigacion: al ser un espejo byte a byte de los originales, sirve como fuente fija y versionada para experimentos comparables.
- Generacion de imagenes a 1024x1024 con prompts detallados: el text encoder de 32B aporta capacidad de interpretacion de instrucciones extensas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el paquete completo ocupa 49,3 GB; en Apple Silicon se necesita memoria unificada suficiente para cargar DiT, text encoder y VAE simultaneamente, por lo que se recomienda un minimo practico de 64 GB y preferiblemente 96 GB o mas.
- GPU recomendadas: hardware Apple Silicon con memoria unificada amplia (familias M-series Pro, Max y Ultra). No esta pensado para GPUs NVIDIA ni CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta con memoria unificada suficiente; no aplica a GPUs de consumo discretas por el runtime MLX.
- Opciones de despliegue: runtime `h3-image-mlx` (CLI `generate` y `verify`), integracion con ComfyUI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Modo zero-copy: `H3_ZERO_COPY=1` requiere copias alineadas a pagina generadas con `align`, que anaden aproximadamente otros 48 GB de espacio en disco.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| emee-ai/h3-image-mlx (este) | no disponible (text encoder 32B) | no disponible | INT8 ConvRot + FP16 VAE | Comunitaria MiniMax-H3-Image | MLX / ComfyUI |
| MiniMaxAI/MiniMax-H3-Image | no disponible | no disponible | BF16 y otras | Comunitaria MiniMax-H3-Image | Multiples |
| Comfy-Org/MiniMax-H3-Image | no disponible | no disponible | INT8 ConvRot | Comunitaria MiniMax-H3-Image | ComfyUI |

Las alternativas comparables son las variantes upstream del mismo modelo base, ya que la informacion disponible no incluye otros modelos de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Es un espejo de pesos, no un modelo nuevo: no aporta mejoras de calidad ni cambios de comportamiento respecto al original.
- Solo sirve el modo INT8; el modo BF16 requiere pesos distintos no incluidos en este repositorio.
- Dependencia estricta de la estructura de directorios (`diffusion_models/`, `text_encoders/`, `vae/`); alterarla rompe el runtime.
- La licencia comunitaria impone condiciones: entregar copia del acuerdo a los receptores, incluir el texto de NOTICE y respetar restricciones territoriales (territorio mundial excluyendo los territorios excluidos definidos en el acuerdo).
- La seccion IV del acuerdo puede exigir autorizacion escrita adicional para uso comercial o servicio alojado; revisar antes de desplegar en produccion.
- Riesgo de alucinacion visual y sesgos del modelo base no documentados en esta informacion.
- Idiomas soportados no declarados.
- No se documentan capacidades de tool calling ni de agentes.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emee-ai/h3-image-mlx
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Repositorio de pesos Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Runtime h3-image-mlx: https://github.com/Anionex/h3-image-mlx
