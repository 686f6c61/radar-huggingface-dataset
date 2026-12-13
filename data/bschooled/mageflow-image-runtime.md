# bschooled/MageFlow-image-runtime

## Resumen

MageFlow image runtime es un conjunto de pesos cuantizados del denoiser para los dos modelos de imagen de la familia Qwen-Image 2.1 que utiliza la aplicacion MageFlow a traves de stable-diffusion.cpp. No se trata de un modelo entrenado desde cero, sino de una receta de cuantizacion propia (denominada q8hq) aplicada sobre dos checkpoints existentes: una variante Turbo de 8 pasos y una variante Regular de 35 pasos. El autor es el usuario de Hugging Face bschooled, y el repositorio se publica bajo la licencia Qwen Research, lo que restringe su uso a fines no comerciales.

El problema que resuelve es la perdida de fidelidad que introduce la cuantizacion en modelos de difusion de gran tamano cuando se quieren ejecutar en GPUs de consumo. La receta q8hq mantiene en Q8_0 la mayor parte de los tensores, pero conserva en BF16 las capas de modulacion, los bloques transformer de los extremos (0, 1, 30 y 31), las proyecciones de entrada y salida, los embedders de timestep y texto, y las normas. El resultado son ficheros GGUF de unos 8,5 GB cada uno que, segun las mediciones del autor, se acercan mucho mas a la referencia BF16 que un Q8_0 convencional.

Es relevante ahora porque permite ejecutar generacion y edicion de imagenes de la familia Qwen-Image 2.1 en tarjetas de 16 GB con una calidad cercana a BF16, usando el ecosistema stable-diffusion.cpp y manteniendo el text encoder en RAM de host. El repositorio tiene 7.115.124.736 parametros declarados en safetensors y un tamano total de 17,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (denoiser) de la familia Qwen-Image 2.1, ejecutado mediante stable-diffusion.cpp |
| Parametros totales | 7.115.124.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta q8hq: Q8_0 en la mayoria de tensores y BF16 en modulaciones, bloques 0, 1, 30 y 31, proyecciones de entrada y salida, embedders de timestep y texto, y normas |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (Qwen Research License Agreement): solo uso no comercial |
| Formato de pesos | GGUF (ficheros `turbo/mageflow-turbo-q8hq.gguf` y `regular/mageflow-regular-q8hq.gguf`) |

## Arquitectura y entrenamiento

Los ficheros son copias cuantizadas de dos checkpoints preexistentes. El denoiser Turbo procede de `AtomicChat/Qwen-Image-2.1-Turbo-GGUF`, fichero `Qwen-Image-2.1-Turbo-BF16.gguf` en la revision `cbcb9ff8`. El denoiser Regular procede de `chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized`, fichero `qwen-image-2.1-step90000-BF16.gguf` en la revision `e47d5ee9`. No se entreno, ajusto ni fusiono ningun peso: la unica transformacion es la conversion a GGUF con la receta q8hq mediante `sd-cli -M convert --type q8_0 --tensor-type-rules` sobre el commit `32d516c0` de stable-diffusion.cpp.

La innovacion tecnica esta en la receta de cuantizacion. En lugar de aplicar Q8_0 de forma uniforme, se preservan en BF16 los tensores mas sensibles: las capas de modulacion de cada bloque, los dos bloques transformer de cada extremo (0, 1, 30 y 31), las proyecciones de entrada y salida, los embedders de timestep y de texto, y las normas. El autor documenta que un Q5_K con los mismos tensores en BF16 puntua 0,069 de LPIPS, sin mejora frente a AD-Q5_K, porque a cinco bits el error se reparte por los bloques centrales. La mezcla completa que ejecuta MageFlow combina el denoiser con un text encoder Qwen3-VL-8B-Instruct en Q8_0 (para la variante Regular), un proyector de vision F16 para edicion y un VAE BF16 de `Comfy-Org/Qwen-Image-2.1`.

## Capacidades

- Generacion de imagenes texto-a-imagen en dos regimenes: Turbo con 8 pasos y CFG 1, y Regular con 35 pasos y CFG 5.
- Edicion de imagenes mediante el proyector de vision F16 incluido en la mezcla.
- Ejecucion en stable-diffusion.cpp con soporte de atencion flash para difusion (`--diffusion-fa`) y mapeo de memoria (`--mmap`).
- Descarga del text encoder a RAM de host (`--params-backend te=cpu`), lo que libera la VRAM de la GPU para el denoiser.
- Control fino del muestreo mediante la lista de sigmas predefinida para el modo Turbo de 8 pasos.
- Compatibilidad con el ecosistema GGUF y con las herramientas de conversion de stable-diffusion.cpp.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Generacion de imagenes en estaciones de trabajo con GPU de 16 GB: el denoiser q8hq de 8,51 GB mas el VAE BF16 caben en una tarjeta de 16 GB si el text encoder se mantiene en RAM de host, con un coste de unos 1,4 s por imagen en CPU para el encoder.
- Prototipado rapido de pipelines texto-a-imagen: el modo Turbo de 8 pasos y CFG 1 reduce el numero de evaluaciones del denoiser y, segun las mediciones del autor, completa una imagen de 1024x1024 en unos 28,7 s de tiempo total en una RX 7800 XT, incluyendo arranque de proceso y carga de modelo.
- Edicion de imagenes existentes: la mezcla incluye un proyector de vision F16 que habilita tareas de edicion sobre imagenes de entrada, util para retoque asistido o variaciones controladas.
- Evaluacion de tecnicas de cuantizacion: el repositorio documenta con detalle la receta q8hq y las mediciones LPIPS frente a BF16, por lo que sirve como referencia reproducible para investigadores que comparen esquemas de cuantizacion en modelos de difusion.
- Despliegue en entornos de investigacion no comerciales: al estar bajo Qwen Research License, encaja en laboratorios y proyectos academicos que necesiten generar imagenes sin fines lucrativos.
- Integracion en flujos de trabajo por linea de comandos: la invocacion documentada con `sd-cli` permite automatizar la generacion por lotes desde scripts, con control explicito de pasos, CFG, metodo de muestreo y sigmas.
- Comparacion de variantes Turbo y Regular: el mismo repositorio ofrece ambos denoisers, lo que permite medir el compromiso entre velocidad (8 pasos) y fidelidad (35 pasos) sobre el mismo VAE y encoder.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor usan LPIPS con AlexNet (menor es mas cercano a la referencia BF16), semilla 42 y renderizado a 1024x1024. El ruido de medida entre tarjetas distintas se situa en torno a 0,006.

Denoiser Turbo aislado (14 prompts, mismo encoder en todas las filas):

| Denoiser | Tamano | LPIPS |
|---|---|---|
| AD-Q5_K | 5,40 GB | 0,068 |
| Q8_0 | 7,59 GB | 0,0193 |
| Q8_0 + modulacion BF16 | 7,69 GB | 0,0182 |
| Q8_0 + bloques de extremo BF16 | 8,44 GB | 0,0118 |
| q8hq | 8,51 GB | 0,0096 |

Mezcla Turbo completa (56 prompts, RX 7800 XT de 16 GB, tiempo total por imagen incluyendo arranque y carga):

| Mezcla | LPIPS | Intervalo 95% | Tiempo total |
|---|---|---|---|
| AD-Q5_K denoiser + AD-Q4_K encoder con `--offload-to-cpu` | 0,101 | 0,077-0,124 | 32,0 s |
| q8hq denoiser + Q8_0 encoder en host | 0,030 | 0,020-0,041 | 28,7 s |

En la misma tarjeta y prompts, de forma consecutiva: Q8_0 27,6 s, q8hq 27,9 s y AD-Q5_K residente 32,7 s. En RDNA3 el fichero de 8 bits es el rapido. En una RX 7800 XT, Q6_K corre a 3,4 s por paso frente a unos 2,6 s de Q8_0.

Denoiser Regular (14 prompts, 35 pasos, CFG 5, mismo encoder Q8_0, referencia BF16 en RX 7900 XT; tiempo por imagen de 1024x1024 en RX 7800 XT):

| Denoiser | LPIPS medio | Mediana | Tiempo total |
|---|---|---|---|
| chatrlabs Q5_K_M | 0,165 | 0,156 | 223 s |
| chatrlabs Q8_0 | 0,102 | 0,054 | 187 s |
| q8hq | 0,094 | 0,042 | 208 s |

En una tarjeta de 16 GB el fichero Regular q8hq cuesta un 11% mas que Q8_0 simple; en una RX 7900 XT de 20 GB corre tan rapido como Q5_K_M (147 s frente a 149 s).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8,51 GB para el denoiser q8hq, mas el VAE BF16 y el proyector de vision F16 en tareas de edicion. El text encoder puede residir en RAM de host con `--params-backend te=cpu`.
- GPU recomendadas: RX 7900 XT (20 GB) y RX 7800 XT (16 GB) son las tarjetas usadas en las mediciones del autor. Cualquier GPU con al menos 16 GB de VRAM deberia poder alojar el denoiser y el VAE.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RX 7800 XT, manteniendo el text encoder en CPU.
- Opciones de despliegue: stable-diffusion.cpp mediante `sd-cli` con los flags `--diffusion-fa`, `--mmap` y `--params-backend te=cpu`. Otros runners compatibles con GGUF de difusion no estan documentados en la informacion disponible.
- Latencia y throughput: en RX 7800 XT, 28,7 s por imagen de 1024x1024 en modo Turbo (8 pasos) y 208 s en modo Regular (35 pasos). El text encoder tarda unos 1,4 s por imagen en CPU. En RX 7900 XT, el modo Regular q8hq tarda 147 s por imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LPIPS (Turbo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MageFlow q8hq (Turbo) | 7.115.124.736 | No disponible | 0,0096 | qwen-research (no comercial) | Hugging Face, GGUF |
| Q8_0 estandar (Turbo) | No disponible | No disponible | 0,0193 | Segun modelo base | GGUF |
| AD-Q5_K (Turbo) | No disponible | No disponible | 0,068 | Segun modelo base | GGUF |
| MageFlow q8hq (Regular) | 7.115.124.736 | No disponible | No aplica (0,094 en Regular) | qwen-research (no comercial) | Hugging Face, GGUF |

La comparativa se limita a las variantes de cuantizacion del mismo modelo base documentadas por el autor. No se dispone de datos de benchmarks frente a otros modelos de difusion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: los ficheros se distribuyen bajo la Qwen Research License Agreement, que prohibe el uso comercial. Cualquier despliegue en produccion con animo de lucro requiere una licencia distinta del titular de los derechos.
- No son pesos originales: son copias modificadas de modelos de Qwen; el aviso `NOTICE` del repositorio detalla los cambios obligatorios.
- El denoiser Regular procede de un fine-tune comunitario de chatrlabs, publicado bajo el mismo acuerdo, lo que anade una capa de procedencia que conviene verificar.
- Riesgo de alucinacion visual: como todo modelo generativo de imagenes, puede producir contenido incoherente o no solicitado, especialmente en prompts ambiguos.
- Sesgos conocidos: no documentados en la informacion disponible; dependen del dataset de entrenamiento del modelo base Qwen-Image 2.1.
- En el modo Regular, a 35 pasos guiados algunos prompts se recomponen bajo cualquier cuantizacion, lo que infla las medias de LPIPS; la mediana separa mejor los ficheros.
- El rendimiento medido se limita a GPUs AMD RDNA3 (RX 7800 XT y RX 7900 XT); el comportamiento en GPUs NVIDIA o en otras arquitecturas no esta documentado.
- El repositorio no incluye el text encoder, el VAE ni el proyector de vision: hay que descargarlos por separado de los repositorios indicados en la mezcla.
- Idiomas soportados no disponibles: no se documenta el comportamiento multilingue de los prompts.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/bschooled/MageFlow-image-runtime
- Modelo base Turbo: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-GGUF
- Modelo base Regular: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Text encoder Turbo: https://huggingface.co/AtomicChat/Qwen-Image-2.1-Turbo-Uncensored-GGUF
- Text encoder Regular: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct-GGUF
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
