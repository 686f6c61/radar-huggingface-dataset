# Lorrainnn/QingMingShangHeTu

## Resumen

QingMingShangHeTu es un adaptador LoRA de estilo para Stable Diffusion XL (SDXL) diseñado para generar pinturas de rollo horizontal (handscroll) inspiradas en *Along the River During the Qingming Festival*, la obra de Zhang Zeduan. Lo desarrolla el usuario Lorrainnn y se publica bajo el identificador `Lorrainnn/QingMingShangHeTu` en Hugging Face. No es un modelo de lenguaje, sino un adaptador de imagen a imagen condicionado por texto que se monta sobre `stabilityai/stable-diffusion-xl-base-1.0`.

El adaptador se entrena exclusivamente sobre 41 recortes solapados de un único escaneo de la pintura original, redimensionados a 1024 × 1024 y etiquetados con el trigger `qmsht style`. La propuesta practica del proyecto combina este LoRA con Canny ControlNet y MultiDiffusion con ventanas solapadas para producir rollos largos coherentes, algo que SDXL por si solo no resuelve bien por su ventana de generacion cuadrada. El repositorio incluye ademas variantes derivadas de una segunda ronda de dataset (A, B, C y D) y un archivo completo de checkpoints de entrenamiento.

Es relevante ahora por su enfoque de reproducibilidad: publica revisiones inmutables, hashes SHA-256, checkpoints intermedios con estado de optimizador y scheduler, y comparaciones visuales de las distintas variantes. Su utilidad es acotada: es un adaptador de estilo artistico muy especifico, no un modelo generalista, y su calidad esta limitada por entrenar sobre una sola imagen de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de SDXL (Stable Diffusion XL base 1.0); text encoders congelados |
| Parametros totales | No disponible (adaptador LoRA; el modelo base SDXL tiene ~3.500 millones en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; resolucion nativa de entrenamiento 1024 × 1024) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en FP16; el base admite FP16 y variantes cuantizadas de la comunidad) |
| Idiomas soportados | No disponible (prompts en texto; el modelo base SDXL soporta principalmente ingles) |
| Licencia | No disponible |
| Formato de pesos | `pytorch_lora_weights.safetensors` (formato Diffusers) |
| Rango LoRA | 32 (UNet) |
| VAE recomendado | `madebyollin/sdxl-vae-fp16-fix` |
| Tamano del repo | 4,5 GB |
| Revision inmutable | `a5b034c7450df7c73a8aded7902b2acaf235d164` |
| SHA-256 | `e0b71ce74129f2374ed8a9c924a6c26e31ddb77046d35ae9b43cc6c98c8d7c04` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado exclusivamente al UNet de SDXL; los dos text encoders (CLIP y OpenCLIP) permanecen congelados. El entrenamiento se realizo con el ejemplo oficial de Diffusers para LoRA text-to-image de SDXL, en FP16, con batch size 1, acumulacion de gradientes 4, learning rate 1e-4, semilla 42 y 1.200 pasos totales. El adaptador publicado corresponde al checkpoint 1200. El VAE utilizado es `madebyollin/sdxl-vae-fp16-fix`, una correccion conocida para evitar desbordamientos numericos en FP16.

El dataset es extremadamente reducido: 41 recortes solapados de un unico escaneo de la pintura de Zhang Zeduan, todos a 1024 × 1024 y con leyendas que comparten el trigger `qmsht style`. Esta decision limita la supervision especifica de contenido (personas, edificios, barcos, fronteras agua/tierra), tal y como reconoce el propio autor. La innovacion tecnica no esta en el entrenamiento sino en el pipeline de inferencia: el proyecto combina el LoRA con Canny ControlNet para preservar la composicion del rollo y MultiDiffusion con ventanas solapadas para generar imagenes de longitud arbitraria manteniendo coherencia entre tiles. El repositorio incluye tambien una segunda ronda de dataset con cuatro variantes (A, B, C, D) entrenadas con recortes multiescala o de ventana amplia, y checkpoints en los pasos 400, 800 y 1200 con estado completo de optimizador, scheduler, scaler y RNG para reanudar entrenamiento.

## Capacidades

- Generacion de imagenes text-to-image en estilo de pintura china de rollo horizontal, activada con el trigger `qmsht style`.
- Generacion de rollos largos mediante MultiDiffusion con ventanas solapadas y Canny ControlNet para mantener la estructura compositiva.
- Control de composicion mediante imagen de control Canny, lo que permite guiar la disposicion de escenas a lo largo del rollo.
- Estilo artistico especifico: paleta, trazo y convenciones visuales de la pintura Song.
- Compatibilidad con el ecosistema Diffusers: carga via `load_lora_weights`, fusion via `fuse_lora` y ajuste de escala LoRA.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada mas alla de la imagen de control.
- No dispone de modo thinking ni de capacidades de audio o video.
- Capacidades multilingues no documentadas; los prompts se procesan con los text encoders de SDXL, orientados a ingles.

## Casos de uso

- Generacion de arte decorativo en formato rollo: el pipeline con MultiDiffusion permite producir imagenes panoramicas de longitud arbitraria con coherencia entre tiles, adecuado para impresion o visualizacion en pantalla ancha.
- Prototipado de escenas historicas: con Canny ControlNet se puede partir de un boceto de composicion y dejar que el LoRA aporte el estilo Song, util para ilustracion editorial o conceptual.
- Investigacion en adaptadores de estilo: el repositorio publica checkpoints intermedios, hashes y comparaciones visuales, lo que lo convierte en un caso de estudio reproducible para experimentos de LoRA con datasets minimos.
- Educacion y divulgacion: generar variaciones visuales de la obra de Zhang Zeduan para explicar tecnicas de pintura de rollo o para materiales didacticos sobre arte chino.
- Pruebas de pipelines MultiDiffusion: sirve como banco de pruebas controlado para validar estrategias de ventanas solapadas y ControlNet en SDXL con un estilo fijo.
- Generacion de fondos tematicos: para videojuegos, presentaciones o escenografias que requieran estetica de pintura china clasica en formato panoramico.
- Comparacion de variantes de dataset: las versiones A, B, C y D permiten evaluar como cambia el estilo segun la estrategia de recorte (multiescala frente a ventana amplia) en un mismo dominio visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparaciones visuales cualitativas entre variantes (A, B, C, D) y renders completos del rollo, pero no metricas cuantitativas como FID, CLIP score ni evaluaciones humanas con puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el pipeline completo (SDXL base + VAE + LoRA + Canny ControlNet) en FP16 requiere aproximadamente 12-16 GB de VRAM. Solo el adaptador LoRA ocupa unos pocos cientos de MB; el grueso corresponde al modelo base y al ControlNet.
- GPU recomendadas: NVIDIA A100, H100 o L40S para generacion de rollos largos con muchas ventanas MultiDiffusion; RTX 4090 (24 GB) para uso comodo; RTX 3090 (24 GB) tambien viable.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 sin cuantizacion adicional. En GPUs de 8-12 GB puede requerir offloading o cuantizacion del base (por ejemplo, via `enable_model_cpu_offload` o variantes FP16/FP8 de la comunidad).
- Opciones de despliegue: Diffusers (recomendado por el autor), con soporte de `load_lora_weights` y `fuse_lora`. Tambien compatible con ComfyUI y Automatic1111/Forge mediante carga de LoRA SDXL, aunque el pipeline MultiDiffusion del proyecto esta implementado en su CLI propio.
- Latencia y throughput: no disponibles. Dependen del numero de tiles, pasos de muestreo y GPU; la generacion de un rollo completo con decenas de ventanas es sensiblemente mas lenta que una sola imagen 1024 × 1024.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QingMingShangHeTu (este) | LoRA de estilo | SDXL 1.0 | Rango 32 en UNet | 1024 × 1024 por tile; rollo via MultiDiffusion | No disponible | Hugging Face, 12 descargas |
| SDXL base 1.0 | Modelo base text-to-image | Propio | ~3.500 M (UNet) | 1024 × 1024 | CreativeML Open RAIL++-M | Ampliamente disponible |
| LoRAs de estilo chino en SDXL (comunidad) | LoRA de estilo | SDXL 1.0 | Variable | 1024 × 1024 | Variable | Civitai / Hugging Face |
| ControlNet Canny SDXL | Adaptador de control | SDXL 1.0 | ~2.500 M | 1024 × 1024 | OpenRAIL | Hugging Face (diffusers/controlnet-canny-sdxl-1.0) |

La comparativa directa con otros LoRAs de estilo chino no esta documentada en la informacion disponible; las alternativas de la comunidad no publican metricas comparables. La principal diferencia de este adaptador es su enfoque en formato rollo horizontal y su pipeline MultiDiffusion asociado, no una mejora de calidad frente a otros LoRAs de estilo.

## Limitaciones y advertencias

- Dataset minimo: 41 recortes de una sola imagen, con leyendas genericas. El propio autor advierte que personas, edificios, barcos y fronteras agua/tierra pueden resultar ambiguos.
- Riesgo de sobreajuste al unico escaneo de referencia: el estilo aprendido puede reproducir sesgos de composicion y paleta de esa obra concreta.
- Sesgos historicos y culturales: la pintura representa una escena urbana de la dinastia Song; el modelo puede reproducir convenciones de representacion de genero, clase y etnia de la obra original.
- Licencia no especificada: no se indica licencia del adaptador, lo que impide confirmar si el uso comercial esta permitido. El modelo base SDXL tiene su propia licencia (CreativeML Open RAIL++-M) que impone restricciones adicionales.
- Idiomas: los prompts se procesan con los text encoders de SDXL, orientados a ingles; el soporte de prompts en castellano no esta documentado.
- Reproducibilidad parcial: el autor reconoce que no se registraron las revisiones historicas de modelo y dependencias ni el commit original del codigo de entrenamiento, y que la carga en GPU en el entorno refactorizado y la reanudacion del optimizador legacy estan pendientes de validacion.
- Calidad de rollo largo: la coherencia entre ventanas depende de la calidad de la imagen de control Canny y de la estrategia de solapamiento; no hay metricas publicadas de consistencia entre tiles.
- Uso en produccion: al ser un adaptador de estilo artistico muy especifico, no es adecuado como modelo generalista de generacion de imagenes; su valor esta en el dominio concreto de pintura de rollo chino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lorrainnn/QingMingShangHeTu
- Repositorio del proyecto en GitHub: https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival
- Codigo del baseline refactorizado: https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/ad56bf84b4146d3d08e3cd3855779b79ad824931
- Creditos de assets y terminos de modelos upstream: https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/blob/main/docs/sharing_review.md
- Comparaciones visuales de la ronda 1 de dataset: https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/main/experiments/dataset-round1
- Variante C-1200 (multiescala): https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/main/dataset-round1/C-1200
- Variante A-1200 (ventana amplia): https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/main/dataset-round1/A-1200
- Checkpoints de entrenamiento: https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/main/dataset-round1/training-checkpoints
- Registros de entrenamiento: https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/main/dataset-round1/training-records
- Renders completos del rollo (notebook): https://github.com/Lorrainnn/Berkeley_Along_the_River_During_the_Qingming_Festival/tree/main/experiments/notebook-full-renders-v1
- Modelo base SDXL 1.0: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE FP16 fix: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Escaneo original en Wikimedia Commons: https://commons.wikimedia.org/wiki/File:Alongtheriver_QingMing.jpg
