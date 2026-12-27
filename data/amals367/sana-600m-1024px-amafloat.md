# AmaLS367/Sana-600M-1024px-AmaFloat

## Resumen

AmaLS367/Sana-600M-1024px-AmaFloat es una version comprimida del modelo de difusion texto-a-imagen SANA 600M de 1024 px, publicado por el usuario AmaLS367 el 24 de diciembre de 2026. Se trata de un checkpoint de la familia Sana (arquitectura transformer de difusion eficiente desarrollada originalmente por Efficient-Large-Model) empaquetado en el formato propietario AmaFloat, un esquema de compresion sin perdida sobre pesos BF16 que reduce el espacio en disco un 31,2 % (de aproximadamente 1,18 GB a 0,814 GB) y la VRAM ocupada por el transformer de 1124 MiB a 835 MiB.

El modelo base Sana_600M_1024px_diffusers genera imagenes de 1024 x 1024 a partir de prompts de texto en ingles, con 600 millones de parametros y un codificador de texto Gemma 2 de aproximadamente 5 GB. AmaFloat no modifica la arquitectura: sustituye el almacenamiento en safetensors convencional por un contenedor .amaf.safetensors que se decodifica capa a capa en la GPU durante la inferencia, con verificacion bit a bit de los 548 tensores frente a la conversion BF16 de referencia.

Su relevancia practica es la reduccion de requisitos de memoria: con el checkpoint AmaFloat y un script de bajo consumo que codifica los prompts por separado y descarga el text encoder antes del denoising, el autor reporta generacion de 1024 x 1024 en 20 pasos en una RTX 3050 Laptop con 4 GB de VRAM, lo que abre el uso de un modelo de difusion de 1024 px a GPUs de portatil.

Nota: es un modelo de difusion texto-a-imagen, no un modelo de lenguaje; varias filas de la tabla de especificaciones (parametros activos, context length, idiomas) no aplican o no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (SanaTransformer2DModel, modelo base Sana 600M) |
| Parametros totales | 600M (denominacion del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-a-imagen; usa codificador de texto Gemma 2) |
| Tipos de cuantizacion | BF16 con compresion sin perdida AmaFloat (formato propietario) |
| Idiomas soportados | no disponible (prompts mostrados en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | .amaf.safetensors (contenedor AmaFloat, requiere `amafloat.load`; no legible por el cargador estandar de diffusers) |
| Tamano del repo | 0,8 GB |
| Resolucion de generacion | 1024 x 1024 |
| Tamano de pesos en VRAM (transformer) | 835 MiB (frente a 1124 MiB en BF16) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion/compresion del modelo base Efficient-Large-Model/Sana_600M_1024px_diffusers. La arquitectura subyacente es el transformer de difusion Sana, con 600 millones de parametros, orientado a generacion 1024 x 1024 y pensado para baja carga computacional. El pipeline en diffusers es `SanaPipeline` con `SanaTransformer2DModel`, VAE de decodificacion de imagen y un text encoder Gemma 2 (aproximadamente 5 GB).

AmaFloat es una capa de compresion externa que no altera los pesos modelados: los pesos originales en FP16 se convierten a BF16 (la misma conversion que `torch_dtype=torch.bfloat16` en diffusers), y esa conversion es la unica fuente de perdida; la compresion posterior es sin perdida respecto a los pesos BF16, con los 548 tensores verificados bit a bit. El formato requiere el paquete `amafloat_torch` (wheel 0.2.0 para Linux x86-64 y Windows) y decodifica cada capa en GPU a medida que se ejecuta el forward. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 (20 pasos en los ejemplos del autor, seed 42, classifier-free guidance activado).
- Seguimiento de prompts descriptivos en ingles que cubren fotografia realista (macro, retrato de fauna), paisajes, escenas nocturnas y estilos pictoricos como acuarela.
- Salida reproducible: misma seed y configuracion producen imagenes identicas en píxel a la pipeline BF16 del modelo base, segun el autor.
- Ejecucion en GPUs de consumo con tan solo 4 GB de VRAM si se codifican los prompts por separado y se descarga el text encoder antes del denoising.
- No dispone de tool calling, capacidades de agentes, vision de entrada ni modo de razonamiento: es un modelo de difusion, no un LLM.

## Casos de uso

- Generacion de ilustraciones 1024 x 1024 en portatiles con GPU de 4 GB: usando el script de bajo consumo (codificar prompt, descargar el text encoder, denoising con el transformer AmaFloat), se pueden producir imagenes de alta resolucion en hardware modesto como una RTX 3050 Laptop.
- Prototipado de assets para videojuegos o aplicaciones: generar fondos, escenarios y conceptos visuales a 1024 px con prompts descriptivos, reduciendo el ancho de banda de distribucion del modelo al 31,2 % menos de disco.
- Creacion de contenido editorial y marketing: renders de producto, paisajes y escenas con estilo fotografico o pictorico (acuarela, macro) a partir de prompts en ingles, con pipeline de diffusers integrable en scripts de produccion.
- Investigacion en compresion de modelos: banco de pruebas para evaluar el impacto de un esquema de compresion sin perdida (AmaFloat) en tiempos de denoising (+4,3 % medido) y memoria pico frente a BF16.
- Generacion reproducible para datasets sinteticos: la coincidencia bit a bit con el pipeline BF16 permite sustituir el modelo original por el checkpoint comprimido sin alterar las imagenes generadas con la misma seed.
- Aplicaciones offline o de borde: el tamano reducido (0,8 GB de repo) facilita el despliegue local en entornos sin conexion o con almacenamiento limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, que no aplican a un modelo de difusion. El autor reporta mediciones especificas de memoria y latencia con el text encoder ejecutado previamente, CFG activado y seed 42:

| Metrica | BF16 | AmaFloat |
|---|---:|---:|
| Pesos del transformer en VRAM | 1124 MiB | 835 MiB |
| Memoria asignada tras carga, con VAE | 1735 MiB | 1453 MiB |
| Pico con decodificacion VAE sin tiling | 3416 MiB | 3136 MiB |
| Tiempo de denoising por imagen | 7,19 s | 7,50 s (+4,3 %) |
| Tamano en disco del repo | aproximadamente 1,18 GB | 0,814 GB (-31,2 %) |

No se han publicado resultados comparativos frente a otros modelos de difusion en la informacion disponible.

## Requisitos de hardware

- VRAM minima practica: 4 GB (RTX 3050 Laptop) usando el script de bajo consumo con el text encoder descargado antes del denoising; la pipeline completa en memoria requiere mas (pico medido de 3136 MiB solo para transformer + VAE con decodificacion sin tiling, sin contar el text encoder Gemma 2 de aproximadamente 5 GB).
- VRAM del transformer: 835 MiB en AmaFloat frente a 1124 MiB en BF16.
- GPU recomendadas: cualquier NVIDIA con driver 550 o superior en Linux x86-64 o Windows con PyTorch CUDA. Verificado por el autor en RTX 3050 Laptop de 4 GB; GPUs mayores (RTX 4090, A100, H100) pueden ejecutar la pipeline completa sin trucos de memoria, aunque no hay mediciones publicadas.
- Opciones de despliegue: exclusivamente diffusers con el wheel `amafloat_torch` 0.2.0 (`amafloat.load`). No es compatible con el cargador estandar de diffusers ni con ComfyUI como checkpoint.
- Latencia: 7,50 s por imagen de denoising en la GPU de prueba con 20 pasos y CFG; la decodificacion VAE anade tiempo adicional no cuantificado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto / arquitectura | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Sana-600M-1024px-AmaFloat | 600M | 1024 x 1024 | Transformer de difusion | Apache 2.0 | Hugging Face, 129 descargas |
| Efficient-Large-Model/Sana_600M_1024px_diffusers | 600M | 1024 x 1024 | Transformer de difusion | Apache 2.0 | Hugging Face (base del anterior) |
| Otros modelos texto-a-imagen de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible con datos es frente al modelo base sin comprimir: mismas salidas (identico bit a bit tras conversion BF16), 31,2 % menos de disco y 4,3 % mas de tiempo de denoising.

## Limitaciones y advertencias

- El formato `.amaf.safetensors` no lo puede leer el cargador estandar de diffusers ni ComfyUI; requiere el paquete `amafloat_torch` 0.2.0 y el procedimiento con `init_empty_weights` y `amafloat.load`.
- El termino "sin perdida" se refiere a la compresion tras la conversion FP16 a BF16; los pesos no coinciden bit a bit con el archivo FP16 original, solo con la version BF16.
- Requiere GPU NVIDIA con driver 550 o superior, PyTorch con CUDA y, en Linux, glibc/manylinux_2_28.
- La pipeline completa en memoria carga un text encoder Gemma 2 de aproximadamente 5 GB, lo que excede GPUs pequenas si no se sigue el flujo de bajo consumo.
- Es un modelo de difusion: no apto para tareas de texto, codigo, razonamiento o tool calling.
- Riesgos habituales de modelos generativos de imagen: sesgos en los datos de entrenamiento y contenido potencialmente problematico generado a partir de prompts; no se detallan politicas de moderacion.
- Solo se muestran ejemplos de prompt en ingles; el rendimiento multilingue es no disponible.
- La licencia Apache 2.0 permite uso comercial y modificaciones con atribucion, pero se recomienda revisar la licencia del modelo base y del codificador Gemma 2, que es independiente de la de Sana.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Guia de difusion AmaFloat: https://github.com/AmaLS367/AmaFloat/blob/master/docs/diffusion.md
- Script de bajo consumo: https://github.com/AmaLS367/AmaFloat/blob/master/scripts/diffusion_bench.py
- Pesos: https://huggingface.co/AmaLS367/Sana-600M-1024px-AmaFloat/resolve/main/transformer.amaf.safetensors
- Wheel Linux 0.2.0: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/amafloat_torch-0.2.0-cp39-abi3-manylinux_2_28_x86_64.whl
- Wheel Windows 0.2.0: https://github.com/AmaLS367/AmaFloat/releases/download/torch-v0.2.0/amafloat_torch-0.2.0-cp39-abi3-win_amd64.whl
- Modelo base: https://huggingface.co/Efficient-Large-Model/Sana_600M_1024px_diffusers
