# LocalMuseAI/mlx-moss-image-realism-stable-yogi-4bit

## Resumen

mlx-moss-image-realism-stable-yogi-4bit es un paquete de conversion a formato MLX con cuantizacion INT4 del modelo de generacion de imagenes Realism By Stable Yogi Moss V1.5, un ajuste fino sobre MOSS-Image-SFT del equipo OpenMOSS. Lo publica LocalMuseAI como componente del perfil `mossImage5B4Bit` de su aplicacion iOS LocalMuse, orientada a ejecutar modelos generativos de forma local en hardware Apple Silicon. No se trata de un modelo nuevo: el autor declara explicitamente que no ha realizado entrenamiento adicional ni fusion de modelos, solo la conversion de pesos y la reempaquetacion para el runtime MLX.

El modelo subyacente es un transformer de difusion (DiT) para text-to-image que combina un codificador de texto Qwen3.5 de Alibaba Cloud, un decodificador VAE FLUX.2 small de Black Forest Labs y el DiT ajustado por Stable_Yogi. El checkpoint incorpora destilacion de pocos pasos en sus propios pesos, de modo que el paquete no necesita adaptador turbo y puede generar imagenes en 8 pasos con CFG 1.

Su relevancia es practica: demuestra un pipeline completo de inferencia de difusion cuantizada a INT4 sobre Metal en un Apple M1 Pro de 16 GiB, con canvas de 896x1152 y 1024x1024, a un coste de unos 214 segundos por imagen. Es, por tanto, una referencia util para quien quiera portar modelos de difusion de gran tamano a entornos consumer de Apple, aunque su licencia y su naturaleza de derivado restringen su reutilizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (DiT) para text-to-image, con codificador de texto Qwen3.5 y decodificador VAE FLUX.2 small |
| Parametros totales | no disponible (repo de 10,6 GB en INT4; el perfil se denomina `mossImage5B4Bit`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el autor limita el canvas a un presupuesto validado de 4096 tokens |
| Tipos de cuantizacion | INT4 affine con grupo 64 en lineales de atencion/FFN del DiT y en el codificador de texto; BF16 en embedders, time embedding, modulacion, normas y proyeccion de salida; VAE en FP32 |
| Idiomas soportados | no disponible (el prompt se procesa con el tokenizer de Qwen3.5) |
| Licencia | stable-yogi-model-terms (otros terminos, con atribucion obligatoria y prohibicion de compartir merges); componentes base bajo Apache 2.0 |
| Formato de pesos | safetensors (MLX), mas `runtime_config.json` y `manifest.json` con SHA-256 |

## Arquitectura y entrenamiento

El paquete contiene cuatro bloques: `transformer/model.safetensors` con el DiT del autor, cuyas proyecciones por bloque estaban en float8_e4m3fn y se desquantizaron a BF16 con su escala por tensor antes de aplicar INT4 affine grupo 64; `text_encoder/model.safetensors` con el modelo de texto Qwen3.5 de MOSS-Image-SFT, tambien en INT4 grupo 64; `vae.safetensors` con el decodificador FLUX.2 small y las estadisticas de BatchNorm latentes en FP32; y `tokenizer/` con el tokenizer de la release. En el DiT, el bloque `qkv` fusionado se separo en q, k y v durante la conversion.

No hubo entrenamiento ni merge por parte de LocalMuseAI: el ajuste fino procede de Stable_Yogi sobre MOSS-Image-SFT (revision `fc5de0d56fc910cbca6f6625a70f5f582b26deb1`). La innovacion tecnica relevante es la destilacion de pocos pasos embebida en los pesos del checkpoint, que elimina la necesidad de adaptador turbo (`"embeddedDistillation": true` con lista de adaptadores vacia en `runtime_config.json` version 2). El muestreo usa el solver ER-SDE-Solver-3 sobre sigmas beta de ComfyUI (alpha = beta = 0,6) en una rejilla de flujo con shift 5, con escalador de ruido estocastico por defecto, cuadratura de 200 puntos y offset de SNR inicial. El sampler dispone de su propio flujo de ruido MLX por peticion, por lo que una semilla es reproducible dentro de LocalMuse pero no coincide con la de PyTorch/ComfyUI.

## Capacidades

- Generacion de imagenes text-to-image con prompts en lenguaje natural, en canvas de 896x1152 (por defecto) o 1024x1024.
- Generacion en 8 pasos con CFG 1, gracias a la destilacion embebida en los pesos.
- Estilo realista, segun el ajuste fino del autor (Realism By Stable Yogi Moss V1.5).
- Inferencia local en Apple Silicon mediante MLX y Metal, sin dependencia de servicios en la nube.
- Reproducibilidad de semilla dentro del runtime LocalMuse.
- No soporta negative prompt, Hires Fix ni Face Detail en la configuracion validada.
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de imagenes locales en iPhone y Mac: el paquete esta disenado para el perfil `mossImage5B4Bit` de la app LocalMuse, de modo que un usuario puede crear imagenes realistas sin enviar prompts a un servidor, con un coste medido de unos 214 segundos por imagen en un M1 Pro de 16 GiB.
- Prototipado de interfaces de generacion de imagen en macOS: un desarrollador puede integrar el runtime MLX y el solver ER SDE con la configuracion exacta documentada (8 pasos, CFG 1, schedule beta) para validar experiencias de usuario antes de invertir en infraestructura GPU.
- Evaluacion de cuantizacion INT4 en difusion: el paquete incluye `validation.json` y `er-sde-reference.json` con la comparacion entre el DiT original en fp8 escalado, INT4 calculado al vuelo y el paquete nativo, lo que sirve para estudiar la perdida de detalle, exposicion y color introducida por la cuantizacion.
- Investigacion sobre destilacion de pocos pasos: al no requerir adaptador turbo, es un caso limpio para medir la calidad de un checkpoint destilado a 8 pasos frente a muestreos mas largos.
- Generacion de material visual para documentos y presentaciones en entornos con requisitos de privacidad, donde el contenido no puede salir del dispositivo.
- Base para conversiones a otros runtimes: el manifiesto SHA-256 y el script `Tools/MOSSImage/convert_moss_image.py` del repositorio LocalMuse documentan el procedimiento de conversion y permiten reproducirlo o adaptarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente aporta mediciones de validacion en un Apple M1 Pro de 16 GiB:

| Configuracion | Tiempo | Pico de memoria MLX |
|---|---|---|
| 896 x 1152, 8 pasos ER SDE / Beta | 214,06 s | 3.564.306.452 bytes (aprox. 3,3 GiB) |
| 1024 x 1024, 8 pasos ER SDE / Beta | 215,07 s | 3.575.185.428 bytes (aprox. 3,3 GiB) |

Ambas ejecuciones completaron los ocho pasos sin errores de Metal. Son mediciones en Mac en modo debug con Metal API Validation activada; la validacion en iPhone fisico esta pendiente.

## Requisitos de hardware

- Memoria: el pico medido en MLX es de aproximadamente 3,3 GiB durante la inferencia, aunque el repo completo ocupa 10,6 GB en disco.
- Hardware validado: Apple M1 Pro con 16 GiB de memoria unificada.
- Hardware objetivo: Apple Silicon en general (Mac y iPhone), dado que el formato es MLX con Metal; no se documentan requisitos minimos por dispositivo.
- GPU NVIDIA: no aplicable a este paquete, que depende de MLX; para CUDA habria que usar los pesos originales en PyTorch/ComfyUI.
- Despliegue: runtime MLX de LocalMuse con el solver ER-SDE-Solver-3 sobre sigmas beta; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para un modelo de difusion de imagen.
- Latencia: unos 214 segundos por imagen de 896x1152 u 1024x1024 en M1 Pro; no se proporciona throughput por lotes (batch uno en la configuracion validada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / canvas | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-moss-image-realism-stable-yogi-4bit | no disponible (repo 10,6 GB) | 896x1152 y 1024x1024, presupuesto de 4096 tokens | INT4 grupo 64 | stable-yogi-model-terms | Hugging Face, runtime LocalMuse |
| OpenMOSS-Team/MOSS-Image-SFT | no disponible | no disponible | BF16/FP8 en origen | Apache 2.0 | Hugging Face |
| Realism By Stable Yogi Moss V1.5 (original) | no disponible | 1024x1536 recomendado por el autor | FP8 escalado | terminos del autor en Civitai | Civitai |

No se dispone de datos de rendimiento comparables entre estas variantes en la informacion proporcionada, salvo la validacion cualitativa de que INT4 altera detalle, exposicion y color respecto al origen.

## Limitaciones y advertencias

- La cuantizacion INT4 no es una conversion sin perdida: cambia detalles, exposicion y color respecto al checkpoint original en fp8.
- La licencia stable-yogi-model-terms exige atribucion y prohibe compartir merges; no se ofrece bajo Apache 2.0 de forma incondicional, aunque los componentes base (text encoder, VAE, tokenizer) si son Apache 2.0.
- El paquete no esta afiliado ni respaldado por Stable_Yogi, OpenMOSS Team, Alibaba Cloud ni Black Forest Labs.
- El canvas de 1024x1536 recomendado por el autor supera el presupuesto validado de 4096 tokens y no esta soportado.
- No admite negative prompt, Hires Fix ni Face Detail en la configuracion validada.
- La reproducibilidad de semilla solo se garantiza dentro de LocalMuse; PyTorch/ComfyUI usan un generador de numeros aleatorios distinto.
- La validacion fisica en iPhone esta pendiente; las mediciones proceden de un M1 Pro en modo debug.
- No se documentan sesgos, idiomas soportados ni tasas de alucinacion del modelo de imagen; al ser un modelo generativo, puede producir contenido inexacto o estereotipado segun el prompt.
- El numero de descargas es cero y el modelo se publico en octubre de 2026, por lo que la comunidad de validacion es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/LocalMuseAI/mlx-moss-image-realism-stable-yogi-4bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Licencia del autor: https://civitai.com/models/license/3434060
- Modelo original en Civitai: https://civitai.com/models/3014108?modelVersionId=3434060
- Perfil del autor Stable_Yogi: https://civitai.com/user/Stable_Yogi
