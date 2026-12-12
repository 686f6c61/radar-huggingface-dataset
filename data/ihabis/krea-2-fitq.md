# IHaBiS/Krea-2-FITQ

## Resumen

Krea-2-FITQ es una familia de checkpoints cuantizados del modelo de difusion texto-a-imagen Krea-2, publicada por el usuario IHaBiS. Incluye cuatro ficheros en formato single-file para ComfyUI que cubren las dos variantes oficiales del modelo base (Turbo y Raw) en dos esquemas de cuantizacion distintos: FITQ 1.0 en modo compact (3,655 bits por peso) e INT8-ConvRot con LDLQ. El objetivo es reducir el peso en disco y el consumo de memoria del modelo original en BF16 (24,48 GiB) sin degradar la velocidad de inferencia en hardware de gama baja.

La relevancia de esta publicacion es practica: demuestra que es posible ejecutar un modelo de difusion de gran tamano en una GPU consumer con solo 4 GB de VRAM (RTX 3050 Laptop), manteniendo un ritmo de 5,159 s/it a 1024x1024 con 8 pasos. La variante FITQ compact reduce el fichero a 6,41 GiB (un 73,8 % menos que BF16) y el pico de RAM a 11,70 GiB, a costa de una fidelidad medida de 22,16 dB de PSNR y 0,8028 de WinSSIM frente a la referencia INT8-LDLQ.

El modelo subyacente, Krea-2, es un generador texto-a-imagen de la empresa Krea, distribuido bajo la Krea-2 Community License. Esta ficha describe exclusivamente los artefactos cuantizados y su toolchain, no el modelo original, del que no se dispone de especificaciones de arquitectura en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (texto-a-imagen); detalles internos no disponibles |
| Parametros totales | No disponible (224 capas lineales del transformer cuantizadas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FITQ 1.0 compact (3,655 bpw, Block LDLQ) e INT8-ConvRot + LDLQ (224/224 capas) |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el text encoder es Qwen3-VL 4B) |
| Licencia | krea-2-community-license (modelo base); toolchain ComfyUI-FITQ Apache-2.0 |
| Formato de pesos | safetensors single-file para ComfyUI (`diffusion_models/`) |
| Text encoder | `qwen3vl_4b_int8_convrot.safetensors` (o fp8_scaled / bf16) |
| VAE | `qwen_image_vae.safetensors` |
| Tamano en disco (FITQ compact) | 6,41 GiB (26,2 % del BF16) |
| Tamano en disco (INT8-ConvRot) | 12,57 GiB (51,3 % del BF16) |
| Tamano de referencia BF16 | 24,48 GiB |
| Resolucion de referencia | 1024x1024, 8 pasos, CFG 1.0, sampler euler/simple |

## Arquitectura y entrenamiento

Los ficheros publicados son cuantizaciones de los checkpoints oficiales Krea-2-Turbo y Krea-2-Raw, derivados del repositorio Comfy-Org/Krea-2. No se trata de un modelo entrenado desde cero, sino de una conversion de pesos que aplica dos esquemas distintos sobre las 224 capas lineales del transformer de difusion. El esquema FITQ 1.0 compact emplea una cuantizacion en trellis con Block LDLQ a 3,655 bits por peso, mientras que el esquema INT8-ConvRot aplica una rotacion Regular-Hadamard seguida de INT8 y LDLQ. Ambos esquemas se implementan en el nodo ComfyUI-FITQ, que sigue la especificacion FITQ 1.0 de Morrowmake y se distribuye bajo Apache-2.0.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, el proceso de alineacion (RLHF/DPO) ni innovaciones arquitectonicas del modelo base, ya que la model card se centra en el proceso de cuantizacion. La unica innovacion tecnica documentada es el propio pipeline de cuantizacion: el uso de Block LDLQ sobre las 224 capas lineales y la combinacion de rotacion Hadamard con INT8 para preservar la calidad perceptual. El resultado declarado es una velocidad en estado estacionario practicamente identica entre FITQ (5,159 s/it) e INT8 (5,164 s/it), con una reduccion del 49 % en tamano de fichero respecto a INT8.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (text-to-image) en las variantes Turbo (pocos pasos) y Raw (mayor fidelidad, mas pasos).
- Ejecucion en ComfyUI mediante el nodo estandar `UNETLoader` para los ficheros FITQ y sin nodos extra para los INT8-ConvRot.
- Compatibilidad con text encoder Qwen3-VL 4B, lo que sugiere capacidad de interpretar prompts con componentes visuales o multimodales, aunque no se detalla en la informacion disponible.
- Dos niveles de compromiso calidad/tamano: FITQ compact (6,41 GiB, 3,655 bpw) e INT8-ConvRot (12,57 GiB).
- Inferencia en GPUs con arquitectura SM80/SM86 o superior (RTX 30/40/50) para la variante FITQ, sin necesidad de `nvcc`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio, por tratarse de un modelo de generacion de imagen.

## Casos de uso

- Generacion de imagenes en equipos con GPU de 4 GB de VRAM: la variante FITQ compact permite ejecutar Krea-2-Turbo a 1024x1024 con 8 pasos en una RTX 3050 Laptop, con un pico de 1.599 MiB de VRAM y 11,70 GiB de RAM, lo que habilita flujos creativos en portatiles de gama de entrada.
- Prototipado rapido en ComfyUI: al ser ficheros single-file que se cargan con el nodo estandar, un disenador puede probar prompts y estilos sin montar infraestructura de servidor ni descargar los 24,48 GiB del BF16.
- Despliegue en entornos con RAM limitada: la reduccion de 4,52 GiB de RAM respecto a INT8 y de mas de 18 GiB respecto a BF16 hace viable la inferencia en maquinas con 16 GB de RAM total.
- Comparacion de calidad entre esquemas de cuantizacion: los dos formatos (FITQ e INT8-ConvRot) permiten a un investigador medir el impacto de 3,655 bpw frente a INT8 sobre el mismo seed y configuracion, con metricas PSNR y WinSSIM ya reportadas.
- Generacion de imagenes por lotes en pipelines de CI o scripts: la velocidad estable de ~5,16 s/it y la ausencia de dependencias de compilacion (`nvcc`) simplifican la automatizacion en contenedores.
- Evaluacion de la toolchain FITQ: el repositorio ComfyUI-FITQ (Apache-2.0) sirve como referencia para aplicar el mismo esquema a otros modelos de difusion, y estos checkpoints actuan como caso de prueba reproducible.
- Uso educativo y de investigacion sobre cuantizacion post-entrenamiento: la documentacion incluye comparativas visuales con diferencia ampliada (x4) que facilitan el analisis del error de cuantizacion.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad y fidelidad realizadas por el autor en una RTX 3050 Laptop 4GB con `rtx3050-comfy-opt`, a 1024x1024, 8 pasos, CFG 1.0, sampler euler/simple y seed 20261212.

| Metrica | FITQ compact | INT8-ConvRot + LDLQ | BF16 (referencia) |
|---|---:|---:|---:|
| Tamano de fichero | 6,41 GiB | 12,57 GiB | 24,48 GiB |
| Ratio vs BF16 | 26,2 % | 51,3 % | 100 % |
| Velocidad (s/it) | 5,159 | 5,164 | No disponible |
| Tiempo 8 pasos | 65,18 s | 55,36 s | No disponible |
| Pico de RAM | 11,70 GiB | 16,22 GiB | No disponible |
| Pico de VRAM | 1.599 MiB | 2.364 MiB | No disponible |
| PSNR vs INT8-LDLQ | 22,16 dB | referencia | No disponible |
| WinSSIM vs INT8-LDLQ | 0,8028 | referencia | No disponible |

No se han publicado resultados de benchmarks estandar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de la tabla corresponden exclusivamente a las mediciones del autor sobre su propio hardware.

## Requisitos de hardware

- VRAM estimada: 1.599 MiB para FITQ compact y 2.364 MiB para INT8-ConvRot en la configuracion de referencia (1024x1024, 8 pasos), sin contar text encoder ni VAE.
- RAM del sistema: 11,70 GiB (FITQ) y 16,22 GiB (INT8-ConvRot) de pico.
- GPU recomendadas: arquitectura SM80/SM86 o superior para FITQ (RTX 30/40/50 series). El autor valida en RTX 3050 Laptop 4GB; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, incluida una RTX 3050 Laptop de 4 GB con la variante FITQ.
- Opciones de despliegue: ComfyUI con el nodo `UNETLoader` (FITQ) o carga nativa (INT8-ConvRot); requiere el custom node ComfyUI-FITQ para los ficheros FITQ. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al ser un modelo de difusion.
- Latencia y throughput: 5,159 s/it (FITQ) y 5,164 s/it (INT8) en el hardware de referencia; 65,18 s y 55,36 s para 8 pasos respectivamente. No hay datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea-2-FITQ (esta ficha) | No disponible | No aplica | safetensors, 6,41-12,57 GiB | krea-2-community-license | Hugging Face (IHaBiS) |
| Krea-2-Turbo / Raw (oficial) | No disponible | No aplica | BF16, 24,48 GiB | krea-2-community-license | Hugging Face (krea) |
| Comfy-Org/Krea-2 | No disponible | No aplica | Varios (incluye text encoder y VAE) | krea-2-community-license | Hugging Face (Comfy-Org) |

No se dispone de informacion sobre otros modelos de difusion comparables (por ejemplo, variantes cuantizadas de FLUX o SDXL) en la documentacion proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- La cuantizacion FITQ compact introduce perdida de fidelidad medible: 22,16 dB de PSNR y 0,8028 de WinSSIM frente a INT8-LDLQ; no se reporta comparacion directa contra BF16.
- Los benchmarks de velocidad y memoria proceden de un unico equipo (RTX 3050 Laptop 4GB) y no son extrapolables a otras GPUs sin validacion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que la publicacion es muy reciente; conviene verificar la integridad de los ficheros antes de usarlos.
- La licencia krea-2-community-license no es de codigo abierto y puede imponer restricciones al uso comercial; es necesario revisar el PDF de licencia enlazado antes de cualquier despliegue en produccion.
- El uso de la variante FITQ exige instalar el custom node ComfyUI-FITQ (Apache-2.0) y una GPU SM80/SM86 o superior; en hardware anterior la inferencia puede fallar o degradarse.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- Al ser un modelo de generacion de imagen, no es adecuado para tareas de texto, razonamiento, codigo o agentes, pese a que el text encoder sea un modelo de lenguaje.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la fecha habitual de consulta; conviene tratar los metadatos con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IHaBiS/Krea-2-FITQ
- Modelo base Krea-2-Turbo: https://huggingface.co/krea/Krea-2-Turbo
- Modelo base Krea-2-Raw: https://huggingface.co/krea/Krea-2-Raw
- Repositorio Comfy-Org/Krea-2: https://huggingface.co/Comfy-Org/Krea-2
- Licencia Krea-2 Community License: https://huggingface.co/krea/Krea-2-Turbo/blob/main/LICENSE.pdf
- Toolchain ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
