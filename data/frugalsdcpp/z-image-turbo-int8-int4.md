# FrugalSDCPP/Z-Image-Turbo-INT8-INT4

## Resumen

Z-Image-Turbo-INT8-INT4 es una cuantizacion no oficial de Z-Image-Turbo (Tongyi-MAI), un modelo de difusion de texto a imagen en etapa turbo, redistribuida por FrugalSDCPP en dos variantes: INT8 (6,18 GB) e INT4 (3,10 GB). El objetivo es reducir el peso de los pesos bf16 originales (12,31 GB) para que puedan ejecutarse en ordenadores modestos, sin GPU o con tarjetas de 2 a 6 GB de VRAM, mediante el motor stable-diffusion.cpp.

El modelo base genera imagenes a partir de texto en 8 pasos (minimo 4), con CFG 1 y sampler euler, y admite resoluciones de 512 a 2048 pixeles. Segun la ficha del autor, tambien cubre edicion de imagen, repintado parcial (inpainting) y extension (outpainting), y es capaz de renderizar texto legible en carteles y rotulos. La variante INT8 se presenta como practicamente indistinguible del original y la mas rapida en CPU; la INT4 es la opcion para VRAM muy limitada o equipos con poca RAM.

La relevancia ahora es de acceso: permite probar generacion de imagenes en hardware de gama baja con un ecosistema de cuantizacion ligado a stable-diffusion.cpp y al formato `comfy_quant` de ComfyUI, aunque con el aviso expreso de que solo se ha verificado en FrugalSDCPP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de texto a imagen (variante turbo); arquitectura interna no disponible |
| Parametros totales | no disponible (peso del repo: 9,3 GB; ficheros de 6,18 GB INT8 y 3,10 GB INT4) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (entrada de texto via text encoder Qwen 3 4B) |
| Tipos de cuantizacion | INT8 e INT4, layout `comfy_quant` de ComfyUI (convrot) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un fichero por variante); el original bf16 de Comfy-Org tambien en safetensors |

## Arquitectura y entrenamiento

El modelo base Z-Image-Turbo es un generador de texto a imagen con configuracion de muestreo reducida: 8 pasos recomendados (4 como minimo), CFG 1, sampler euler y scheduler simple. Los pesos oficiales bf16 (12,31 GB) provienen de Comfy-Org y sirven de punto de partida para las cuantizaciones: los ficheros INT8 e INT4 se han generado con la funcion de cuantizacion de FrugalSDCPP ("Quantization"), no como publicacion oficial de los autores del modelo base.

No hay informacion en la ficha sobre numero de tokens de entrenamiento, composicion del dataset, fases de RLHF/DPO ni innovaciones tecnicas de atencion o decodificacion especulativa. Si se indica que la cuantizacion INT8 se aproxima mucho al modelo original, mientras que la INT4 conserva la escena pero puede diferir en detalles pequenos.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) en resoluciones de 512 a 2048 pixeles.
- Generacion en pocos pasos (8 recomendados, 4 minimos) con CFG 1, pensada para ejecucion rapida y recursos reducidos.
- Renderizado de texto legible en la imagen, segun el ejemplo publicado con el rotulo "FRUGAL COFFEE".
- Edicion de imagen: modificacion de una imagen existente.
- Repintado parcial (inpainting) de regiones de la imagen.
- Extension (outpainting) de la imagen mas alla de sus bordes.
- Ejecucion en CPU sin GPU (variante INT8 recomendada para este caso) y en GPUs con 2 a 6 GB de VRAM (variante INT4).
- Integracion con el motor stable-diffusion.cpp (FrugalSDCPP 0.3.0 o superior); disposicion de pesos en formato `comfy_quant` de ComfyUI.
- No se documentan capacidades de tool calling, agentes, audio ni vision mas alla de la generacion/edicion de imagen.

## Casos de uso

- Prototipado de imagenes en equipos sin GPU: con la variante INT8 y el text encoder Qwen 3 4B cuantizado, la generacion de 512x512 tarda unos 122 s en un Core i3-12100 con 16 GB de RAM, suficiente para iterar disenos sin adquirir hardware.
- Ilustraciones para documentacion tecnica en entornos de desarrollo de bajos recursos: la capacidad de renderizar texto legible permite rotulos y etiquetas en diagramas generados a 1024x1024 (9 s en una RTX 5060 de 8 GB, segun el autor).
- Generacion de fondos y recursos graficos para prototipos web: a 512x512 en INT8 en GPU dedicada, cada imagen tarda unos 3 s tras la primera generacion (18 s incluyendo carga del modelo en RTX 5060).
- Edicion y extension de imagenes en aplicaciones de escritorio empaquetadas sobre FrugalSDCPP: el modelo admite modificar una foto existente, repintar zonas concretas y ampliar el encuadre, lo que sirve para flujos de edicion rapida sin dependencias de servicio en la nube.
- Ejecucion local con baja VRAM en portatiles o equipos de oficina con GT 1030 (2 GB): las 8 pasos a 512x512 se completan en unos 118 s, viable para generacion por lotes pequenos y no interactiva.
- Evaluacion comparativa de cuantizaciones en pipelines de investigacion: disponer de INT8, INT4 y el bf16 original (12,31 GB de Comfy-Org) con sumas de verificacion en `SHA256SUMS` permite medir la perdida de fidelidad de las cuantizaciones frente al oficial.
- Automatizacion de imagenes de catalogo o de blog en servidores sin GPU: con INT8 en CPU el coste por imagen es de unos 2 minutos, utiles para encolar tareas offline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen en la informacion disponible. El autor solo aporta datos de tiempos de ejecucion con INT4 a 512x512 (8 pasos), incluyendo la carga del modelo:

| Equipo | Pasos | Tiempo |
|---|---|---|
| GeForce RTX 5060 8 GB, Core i3-12100F, 64 GB RAM | 8 | 18 s (siguiente imagen: 3 s); 1024x1024: 9 s |
| GeForce GT 1030 2 GB, Core i3-12100F | 8 | 118 s |
| Sin GPU, Core i3-12100, 16 GB RAM | 8 | 122 s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el autor recomienda INT4 para GPU con 2 a 6 GB e INT8 para CPU o para resultados casi identicos al original.
- GPU recomendadas por el autor: GeForce RTX 5060 de 8 GB como referencia medida y GeForce GT 1030 de 2 GB como caso minimo medido.
- Cabe en GPU de consumo: si, incluidas tarjetas de 2 a 8 GB (medidas RTX 5060 y GT 1030) y en CPU sin aceleracion dedicada.
- Opciones de despliegue: FrugalSDCPP 0.3.0 o superior (Windows y Linux), con los ficheros en `models/diffusion_models`, `models/text_encoders` y `models/vae`. Se usa el layout `comfy_quant` de ComfyUI, pero los ficheros solo se han verificado en FrugalSDCPP. Compatibilidad con vLLM, llama.cpp, Ollama o TGI no disponible (no son motores de difusion).
- Latencia y throughput: segun la tabla anterior, entre 3 s por imagen (RTX 5060, tras la primera) y unos 118-122 s por imagen en GT 1030 o en CPU.
- Componentes adicionales obligatorios: text encoder `qwen_3_4b_fsdcpp_int8.safetensors` (FrugalSDCPP/Text-Encoders-INT8-INT4) y VAE `ae.safetensors` (FrugalSDCPP/VAE).

## Comparativa con modelos similares

| Modelo | Parametros / peso | Resolucion | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-INT8 (este repo) | 6,18 GB | 512-2048 px | 8 (min. 4) | Apache 2.0 | Hugging Face (FrugalSDCPP) |
| Z-Image-Turbo-INT4 (este repo) | 3,10 GB | 512-2048 px | 8 (min. 4) | Apache 2.0 | Hugging Face (FrugalSDCPP) |
| Z-Image-Turbo bf16 oficial (Comfy-Org) | 12,31 GB | no disponible en la ficha | 8 (min. 4) | Apache 2.0 (herencia del base) | Hugging Face (Comfy-Org/Z-Image-Turbo) |
| Tongyi-MAI/Z-Image-Turbo (base) | no disponible | no disponible | 8 (min. 4) | Apache 2.0 | Hugging Face (Tongyi-MAI) |

No hay datos de calidad comparada (benchmarks de imagen) entre las variantes; la unica comparacion cualitativa del autor es que INT8 apenas difiere del original y que INT4 conserva la escena con diferencias en detalles pequenos.

## Limitaciones y advertencias

- Es una publicacion no oficial de los autores del modelo base; el autor declara explicitamente que no cuenta con su respaldo.
- Verificacion restringida: los ficheros solo se han probado en FrugalSDCPP, aunque usen el layout `comfy_quant` de ComfyUI; su comportamiento en otros motores no esta garantizado.
- Fidelidad en INT4: la escena se mantiene, pero los detalles pequenos pueden diferir del original; para mayor fidelidad se recomienda INT8.
- Requiere archivos adicionales (text encoder Qwen 3 4B cuantizado y VAE `ae.safetensors`) que deben proceder de los repositorios del mismo autor o ser compatibles.
- No hay informacion sobre sesgos del modelo base, idiomas soportados ni comportamiento ante prompts en castellano.
- Riesgo de alucinacion visual y de texto mal formado en rotulos: el ejemplo muestra texto legible, pero no hay datos sobre tasas de error.
- Licencia Apache 2.0 con descargo de garantias total y limitacion de responsabilidad, extensible a los autores originales; uso comercial permitido por la licencia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: nula validacion de la comunidad.
- Rendimiento en CPU o GPUs de 2 GB: 118-122 s por imagen a 512x512, insuficiente para flujos interactivos.
- La model card esta redactada en ingles; no se proporcionan datos de entrenamiento ni composicion del dataset del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FrugalSDCPP/Z-Image-Turbo-INT8-INT4
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Pesos bf16 oficiales (Comfy-Org): https://huggingface.co/Comfy-Org/Z-Image-Turbo/blob/main/split_files/diffusion_models/z_image_turbo_bf16.safetensors
- Text encoders del autor: https://huggingface.co/FrugalSDCPP/Text-Encoders-INT8-INT4
- VAE del autor: https://huggingface.co/FrugalSDCPP/VAE
- Motor FrugalSDCPP: https://github.com/Rogala/FrugalSDCPP
