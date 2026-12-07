# cpral/HomeIMG-1.2B-PL-EN-epoch43

## Resumen

HomeIMG-1.2B-PL-EN-epoch43 es un modelo de generacion de imagenes texto-a-imagen bilingue polaco-ingles desarrollado por el usuario cpral. Se trata de un paso intermedio dentro de un curriculum de resolucion progresiva (64 → 96 → 128 → 256 px) y constituye la tercera etapa de ese plan, entrenada especificamente a 128×128 px. El modelo parte de las pesos EMA de HomeIMG-1.2B-PL-EN-epoch40 (12 bloques, 1235M parametros) y anade micro-condicionamiento de crop junto con posiciones RoPE al estilo RPE-2D.

La arquitectura es un diffusion transformer con objetivo de rectified flow (flow matching), con 1.246.802.432 parametros totales segun los safetensors publicados. El modelo incorpora un text encoder propio denominado Poziomka (bilingue, con expertos en int8) y un VAE basado en el decodificador small de FLUX.2. Su interes radica en que, pese a no haber sido entrenado a 256 px desde hace 21 epocas, el uso de posiciones RoPE aleatorias en entrenamiento le permite generar imagenes coherentes a 256 px con un unico objeto principal.

El modelo esta pensado como pieza de investigacion dentro de una cadena de entrenamiento por etapas, no como un generador de produccion. El propio autor recomienda usar la version posterior epoch46 (256 px) para generacion real. La licencia es Apache-2.0 para el denoiser, el refiner y el codigo, mientras que el text encoder incorpora pesos de Poziomka-Baza bajo licencia openmdw-1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer con rectified flow (flow matching) y posiciones RoPE estilo RPE-2D |
| Parametros totales | 1.246.802.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen); resolucion nativa de entrenamiento 128×128 px, soporta otras resoluciones cuadradas multiplo de 16 |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; text encoder con expertos en int8) |
| Idiomas soportados | polaco (pl), ingles (en) |
| Licencia | Apache-2.0 (denoiser, refiner, codigo); text encoder bajo openmdw-1.1; VAE FLUX.2 small decoder Apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers, custom pipeline `AuroraIMG2Pipeline`) |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer entrenado con objetivo de rectified flow: `z_t = (1−t)·x + t·ε`, con objetivo `ε − x`, perdida MSE y `t` muestreado de una logit-normal(0, 1) sin desplazamiento de horario. El 10% de los prompts se sustituyen por prompt vacio. No usa REPA. La innovacion principal es el uso de posiciones RoPE estilo RPE-2D: durante el entrenamiento, cada muestra y cada eje reciben 8 enteros distintos del rango 0–63 ordenados, formando una rejilla como producto cartesiano; en generacion las posiciones son uniformes sobre el mismo campo de 64 (`rope_ref` 64, rejilla de 64×64 tokens, equivalente a 1024 px). Ademas, se anade micro-condicionamiento (8 numeros en pixeles: tamano original, marco del crop y resolucion destino, codificados con sinusoides como en SDXL y una MLP pequena) sumado al embedding de tiempo.

El entrenamiento parte de las pesos EMA de epoch40 (12 bloques, 1235M) y se prolonga 3 epocas a 128 px: 4307 pasos × 4096 = 17,6 millones de muestras. Los datos son QLNI/FLUX-Reason-6M-flux2-latents (5,88 millones de imagenes con latentes de 128 px preparados desde 256 px), con captions en un 50% traducidos al polaco via cpral/FLUX-Reason-6M-captions-pl (traduccion automatica de un modelo 2B). La mitad de las muestras son ventanas aleatorias de 128×128 px recortadas de latentes de 256 px, y la otra mitad son la imagen completa reducida a 128 px. El optimizador combina MuLoCo (8 replicas promediadas cada 64 pasos) con Muon (CMuon, lr 3e-3, momentum en bf16, Newton-Schulz cada 3 pasos) y AdamW para el resto. El entrenamiento se ejecuto en 8× RTX 3090 Ti en bf16, a unas 780 imagenes/s, y se interrumpio por falta de disco al guardar el paso 4096, reanudandose desde el checkpoint 3584 con el estado del optimizador del paso 4096.

## Capacidades

- Generacion de imagenes texto-a-imagen a resolucion nativa de 128×128 px, con soporte de otras resoluciones cuadradas multiplo de 16 (por ejemplo 256 px) mediante el parametro `resolution=`.
- Generacion bilingue: acepta prompts en polaco y en ingles, con captions de entrenamiento mitad en cada idioma.
- Coherencia de escena a 256 px gracias a las posiciones RoPE estilo RPE-2D, pese a no haber sido entrenado a esa resolucion en las ultimas 21 epocas.
- Control de composicion mediante micro-condicionamiento de crop (tamano original, marco del crop y resolucion destino).
- Inferencia con scheduler Euler, 50 pasos y CFG 3,0 como configuracion de referencia del autor; pesos EMA.
- Uso de prompt negativo implicito mediante prompt vacio en el 10% del entrenamiento (no se documenta CFG negativo explicito).
- Integracion con la app Nightmare Mobile para Android (releases publicos).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.

## Casos de uso

- Prototipado rapido de conceptos visuales a baja resolucion: el modelo genera bocetos de 128×128 px en decenas de pasos, utiles para explorar composiciones antes de pasar a un generador de mayor resolucion.
- Investigacion sobre curriculum de resolucion progresiva: sirve como punto de control intermedio para estudiar como evoluciona la calidad al pasar de 64 a 96, 128 y 256 px dentro de un mismo entrenamiento.
- Experimentacion con posiciones RoPE estilo RPE-2D: permite reproducir el efecto de reducir duplicaciones de objetos en resoluciones superiores a la de entrenamiento, comparando con epoch40.
- Generacion bilingue polaco-ingles en entornos educativos o de demostracion: acepta prompts en ambos idiomas sin cambio de pipeline, lo que facilita pruebas comparativas.
- Integracion en aplicaciones moviles Android mediante Nightmare Mobile: el tamano reducido (1,2B parametros) y la resolucion de 128 px permiten inferencia en dispositivos con recursos limitados.
- Generacion de datasets sinteticos de baja resolucion para tareas de vision (clasificacion, deteccion en miniatura) donde no se requiere detalle fino.
- Pruebas de pipeline completo con diffusers y `AuroraIMG2Pipeline`: valida la integracion de text encoder Poziomka, VAE FLUX.2 small decoder y denoiser en un flujo custom.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible. El autor unicamente reporta la perdida de validacion EMA a 128 px: 0,6696 (velocity MSE sobre 4096 imagenes reservadas), con descenso hasta 0,6699 en el paso 4096. Esa cifra no es comparable con val/loss de otras resoluciones. FD-DINOv2 no fue medido. La calidad cualitativa se documenta mediante rejillas de 8 prompts con seed 0, 50 pasos Euler y CFG 3,0: buenos resultados a 128 y 256 px con repeticiones menores (por ejemplo, dos astronautas a caballo, tres ninos en lugar de dos, texto repetido en varias lineas) y resultados borrosos y debiles a 64 px.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,2B parametros en bf16 el denoiser ocupa aproximadamente 2,5 GB, a lo que se suma el text encoder Poziomka (expertos en int8) y el VAE FLUX.2 small decoder. La estimacion agregada queda por debajo de los 8 GB en bf16, aunque el autor no publica cifras.
- GPU recomendadas: el autor entreno en 8× RTX 3090 Ti en bf16. Para inferencia, una RTX 3090, RTX 4090 o A100 son suficientes; tambien cabe en GPUs consumer de gama media-alta.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y equivalentes, dado el tamano del modelo y la resolucion de 128 px.
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained(..., custom_pipeline=REPO, trust_remote_code=True)` y `AuroraIMG2Pipeline`; requiere diffusers con `AutoencoderKLFlux2`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a diffusion transformers de este tipo). Existe integracion movil via Nightmare Mobile para Android.
- Latencia y throughput: no disponible para inferencia. En entrenamiento el autor reporta unas 780 imagenes/s en 8× RTX 3090 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch43 | 1,246B | 128×128 px (soporta 256) | pl, en | Apache-2.0 (con text encoder openmdw-1.1) | Hugging Face, 62 descargas |
| HomeIMG-1.2B-PL-EN-epoch40 | 1235M | 96×96 px | pl, en | Apache-2.0 | Hugging Face (etapa previa) |
| HomeIMG-1.2B-PL-EN-epoch46 | no disponible | 256×256 px | pl, en | Apache-2.0 | Hugging Face (etapa posterior, recomendada por el autor) |
| FLUX.2 (referencia del VAE y latentes) | no disponible | no disponible | no disponible | Apache-2.0 (decoder small) | Black Forest Labs |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparativa se limita a parametros, resolucion, idiomas, licencia y disponibilidad.

## Limitaciones y advertencias

- Etapa intermedia de un curriculum: el propio autor recomienda usar epoch46 (256 px) para generacion real; epoch43 no es el punto final.
- A 128 px hay poco espacio para detalle: rostros, texto y objetos pequenos quedan solo esbozados; el texto en las imagenes es ilegible (bełkot).
- A 256 px aparecen repeticiones menores (dos astronautas a caballo, tres ninos en lugar de dos, texto repetido en varias lineas), aunque la escena principal es coherente.
- A 64 px los resultados son borrosos y debiles.
- Los captions en polaco son traducciones automaticas de un modelo de 2B, con los sesgos y errores de esa traduccion; se heredan los sesgos del dataset FLUX-Reason-6M.
- Riesgo de alucinacion visual: el modelo puede inventar elementos no solicitados o duplicar objetos, especialmente en resoluciones superiores a la de entrenamiento.
- Restricciones de licencia: el denoiser, refiner y codigo son Apache-2.0, pero el text encoder incorpora pesos de Poziomka-Baza bajo openmdw-1.1, que debe revisarse para uso comercial; el VAE FLUX.2 small decoder es Apache-2.0 de Black Forest Labs sin modificaciones.
- Requiere `trust_remote_code=True` y diffusers con `AutoencoderKLFlux2`, lo que anade dependencias y superficie de riesgo en produccion.
- Entrenamiento interrumpido por falta de disco y reanudado desde checkpoint: el autor documenta el incidente, pero conviene verificar la reproducibilidad de las cifras.
- No apto para tareas de razonamiento, codigo, matematicas, tool calling ni agentes; es exclusivamente texto-a-imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch43
- Version en ingles de la model card: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch43/blob/main/README_en.md
- Etapa previa (epoch40, 96 px): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch40
- Etapa posterior (epoch46, 256 px): https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch46
- Modelo base Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper RPE-2D: https://arxiv.org/abs/2503.18719
- Codigo de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- App Nightmare Mobile para Android: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
