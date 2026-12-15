# IHaBiS/Krea-2-FITQ

## Resumen

Krea-2-FITQ es un paquete de checkpoints cuantizados de los modelos de difusion text-to-image Krea-2 (variantes Turbo y Raw) preparados por el usuario IHaBiS para su uso en ComfyUI. No es un modelo entrenado desde cero: es una derivacion de los pesos oficiales publicados por Krea y por Comfy-Org (krea/Krea-2-Turbo, krea/Krea-2-Raw y Comfy-Org/Krea-2), reempaquetados en archivos unicos safetensors con cuantizacion de 4 y 8 bits.

El objetivo es reducir el peso del modelo de 24,48 GiB en BF16 a entre 6,41 y 12,57 GiB, manteniendo la calidad visual lo mas cerca posible del original. Para ello aplica dos esquemas: FITQ 1.0 (cuantizacion trellis con Block LDLQ, 3,655 bits por peso) y W4A8 nativo de ComfyUI con ConvRot-LDLQ, ademas de una variante INT8-ConvRot con LDLQ en las 224 capas lineales del transformer.

Su relevancia practica es inmediata: permite ejecutar un modelo de difusion de gran tamano en GPUs de consumo (el autor reporta inferencia a 1024x1024 en 8 pasos sobre una RTX 3050 Laptop de 4 GB) y en equipos con 16 GB de RAM, sin nodos personalizados en el caso de la variante W4A8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image basado en transformer (224 capas lineales cuantizadas); arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen; el text encoder asociado es qwen3vl_4b) |
| Tipos de cuantizacion | FITQ 1.0 trellis con Block LDLQ (3,655 bpw); W4A8 asimetrico nativo de ComfyUI con ConvRot-LDLQ; INT8-ConvRot con LDLQ |
| Idiomas soportados | no disponibles (prompts de texto; el text encoder es Qwen3-VL 4B) |
| Licencia | krea-2-community-license (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors, archivo unico (diffusion-single-file) para ComfyUI |

## Arquitectura y entrenamiento

Este repositorio no contiene un entrenamiento nuevo, sino una cuantizacion post-entrenamiento de los checkpoints oficiales Krea-2-Turbo y Krea-2-Raw. El proceso se realiza con la herramienta ComfyUI-FITQ (Apache-2.0), que implementa la especificacion FITQ 1.0 de Morrowmake, y con el soporte nativo `asym_w4a8_int8` de ComfyUI.

Las innovaciones tecnicas destacables son tres. Primero, el uso de cuantizacion trellis con Block LDLQ (una variante de cuantizacion con correccion de error por bloques) que alcanza 3,655 bits por peso en la variante compact. Segundo, la aplicacion de LDLQ sobre las 224 capas lineales del transformer, combinada con rotacion de base ConvRot y cuantizacion INT8 en las activaciones, lo que reduce el error respecto a la cuantizacion RTN (round-to-nearest) estandar. Tercero, la variante W4A8 funciona con el nodo estandar `UNETLoader` de ComfyUI sin nodos personalizados, lo que simplifica el despliegue.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts de texto, en resolucion de al menos 1024x1024 (configuracion usada en los benchmarks del autor).
- Dos variantes de comportamiento: Turbo (destilada para pocos pasos, 8 pasos con CFG 1.0 en los benchmarks) y Raw (modelo base sin destilar, para ajuste fino o sampling mas largo).
- Integracion nativa con ComfyUI mediante el nodo Load Diffusion Model (UNETLoader).
- Compatibilidad con el text encoder Qwen3-VL 4B (variantes int8_convrot, fp8_scaled o bf16) y el VAE qwen_image_vae.
- Inferencia en GPUs de consumo con poca VRAM (reportado en RTX 3050 Laptop de 4 GB) y en equipos con 16 GB de RAM.
- No se documentan capacidades de tool calling, agentes, vision de entrada ni modos de razonamiento; es un modelo exclusivamente de generacion de imagen.

## Casos de uso

- Generacion de imagenes en equipos de consumo: la variante `krea2_turbo-w4a8_ldlq.safetensors` (8,21 GiB) permite ejecutar Krea-2-Turbo en una GPU de 4 GB de VRAM con 40,43 s por imagen a 1024x1024 y 8 pasos, lo que hace viable la generacion local en portatiles y estaciones modestas.
- Despliegue en servidores con 16 GB de RAM: la variante `krea2_turbo-fitq-compact-ldlq.safetensors` (6,41 GiB) reduce el pico de RAM a 13,45 GiB, adecuada para hosts con memoria limitada que no pueden cargar el BF16 de 24,48 GiB.
- Prototipado rapido en ComfyUI: al cargarse con el nodo estandar UNETLoader sin nodos personalizados (variantes W4A8 e INT8-ConvRot), se integra en flujos existentes de ComfyUI sin cambios en el grafo.
- Generacion de imagenes por lotes en pipelines de contenido: la variante Turbo con 8 pasos y CFG 1.0 ofrece un coste por imagen bajo (4,421 s/it en el hardware de referencia), adecuado para producir variaciones de ilustracion o material grafico en serie.
- Ajuste fino o investigacion sobre el modelo base: la variante Raw cuantizada en FITQ compact (6,41 GiB) permite experimentar con sampling mas largo y ajustes sobre el modelo sin destilar en hardware limitado.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye cuatro variantes con metricas de calidad (PSNR, WinSSIM, MAE) y tiempos, util como banco de pruebas para estudiar el impacto de FITQ, LDLQ y ConvRot en modelos de difusion.
- Uso en entornos con restricciones de almacenamiento: los archivos de 6,41 a 12,57 GiB frente a los 24,48 GiB del BF16 reducen entre un 48,7 % y un 73,8 % el espacio en disco y el tiempo de carga.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a Krea-2-Turbo a 1024x1024, 8 pasos, CFG 1.0, sampler euler/simple, semilla 20261212, en una RTX 3050 Laptop de 4 GB. La referencia de calidad es la variante INT8-ConvRot-LDLQ; las metricas PSNR, WinSSIM y MAE se comparan frente a ella.

| Variante | Tamano | Tiempo KSampler | Pico RAM / VRAM | PSNR / WinSSIM / MAE |
|---|---:|---:|---|---|
| BF16 (referencia de tamano) | 24,48 GiB | no disponible | no disponible | no disponible |
| W4A8 + LDLQ (nativo ComfyUI) | 8,21 GiB | 40,43 s (4,421 s/it) | 15,29 GiB / 2.589 MiB | 23,09 dB / 0,8531 / 7,33 |
| FITQ compact + LDLQ | 6,41 GiB | 43,91 s (4,698 s/it) | 13,45 GiB / 2.638 MiB | 22,16 dB / 0,8028 / 9,49 |
| INT8-ConvRot + LDLQ | 12,57 GiB | 55,36 s (5,164 s/it) | 16,22 GiB / 2.364 MiB | referencia |
| W4A8 RTN (baseline) | 8,21 GiB | 41,25 s (4,415 s/it) | no disponible | 21,69 dB / 0,7997 / 9,82 |

El autor senala que W4A8 + LDLQ mejora en +1,40 dB y reduce el MAE un 25,4 % respecto a W4A8 RTN. No se han publicado resultados de benchmarks estandar (como FID o CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2.364 a 2.638 MiB de VRAM pico segun variante, con el modelo descargado en RAM del sistema (pico de 13,45 a 16,22 GiB de RAM).
- GPU recomendadas: el autor valida en RTX 3050 Laptop de 4 GB (arquitectura SM86); el toolchain ComfyUI-FITQ soporta CUDA nativo en SM80/SM86 o superior, por lo que son compatibles A100, H100, RTX 3090, RTX 4090 y GPUs Ampere o posteriores.
- Cabe en GPU de consumo: si, con 4 GB de VRAM y 16 GB de RAM como minimo practico reportado.
- Opciones de despliegue: ComfyUI con nodo UNETLoader estandar (variantes W4A8 e INT8-ConvRot, requiere ComfyUI reciente con soporte `asym_w4a8_int8`); ComfyUI con el nodo personalizado ComfyUI-FITQ (variantes FITQ compact); no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo de difusion.
- Latencia y throughput estimados: 4,421 s/it en W4A8+LDLQ, 4,698 s/it en FITQ compact y 5,164 s/it en INT8-ConvRot, medidos en RTX 3050 Laptop 4 GB. El throughput en GPUs de datacenter no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-FITQ (este) | 6,41-12,57 GiB segun variante | no disponible | 23,09 dB PSNR vs INT8-LDLQ (W4A8+LDLQ) | krea-2-community-license | Hugging Face, 1.622 descargas |
| Krea-2-Turbo original (krea) | 24,48 GiB en BF16 | no disponible | referencia completa, sin cuantizar | krea-2-community-license | Hugging Face (krea/Krea-2-Turbo) |
| Krea-2-Raw original (krea) | 24,48 GiB en BF16 | no disponible | referencia completa, sin destilar | krea-2-community-license | Hugging Face (krea/Krea-2-Raw) |
| Comfy-Org/Krea-2 | no disponible | no disponible | no disponible | krea-2-community-license | Hugging Face (Comfy-Org/Krea-2) |

No se dispone de datos de otros modelos de difusion comparables (por ejemplo, de la familia Flux o SDXL) en la informacion proporcionada, por lo que no se incluye comparacion cuantitativa con ellos.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: FITQ compact pierde 0,93 dB de PSNR y aumenta el MAE de 7,33 a 9,49 frente a W4A8+LDLQ; para produccion con requisitos altos de fidelidad conviene validar visualmente en el dominio concreto.
- Las metricas de calidad publicadas son frente a la variante INT8-LDLQ del propio autor, no frente al modelo BF16 original; la distancia real respecto al modelo sin cuantizar no esta documentada.
- La licencia krea-2-community-license impone restricciones de uso comercial que deben revisarse en el PDF enlazado antes de cualquier despliegue productivo.
- El modelo base es de generacion de imagen: no procesa texto libre como un LLM, no soporta tool calling ni agentes, y la longitud de contexto no esta documentada.
- Las variantes FITQ compact requieren instalar el nodo personalizado ComfyUI-FITQ; las variantes W4A8 e INT8-ConvRot requieren una version reciente de ComfyUI con soporte `asym_w4a8_int8` y `comfy-kitchen`.
- Los datos de rendimiento proceden de una unica GPU de gama baja (RTX 3050 Laptop 4 GB); el comportamiento en otras GPUs no esta verificado.
- Riesgo de sesgos y alucinaciones visuales inherente al modelo base Krea-2, cuyos datos de entrenamiento no se detallan en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IHaBiS/Krea-2-FITQ
- Modelo base Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Modelo base Raw: https://huggingface.co/krea/Krea-2-Raw
- Modelo base Comfy-Org: https://huggingface.co/Comfy-Org/Krea-2
- Licencia Krea-2 Community License: https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf
- Toolchain ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
