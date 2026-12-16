# matrixportalx/qwen-image-edit-2511-lightning-npu

## Resumen

`matrixportalx/qwen-image-edit-2511-lightning-npu` es un paquete de pesos en formato GGUF que empaqueta una version destilada y cuantizada de Qwen-Image-Edit-2511, el modelo de edicion de imagen de Alibaba (20B parametros, licencia Apache 2.0), combinada con la LoRA "Lightning" de 4 pasos de lightx2v. El repositorio lo mantiene el usuario matrixportalx como espejo para sus aplicaciones "Rüya ve Esin", con el objetivo de ejecutar la inferencia sobre la ruta Hexagon NPU de `stable-diffusion.cpp` en dispositivos Snapdragon.

Tecnicamente no es un modelo de lenguaje sino un pipeline completo de difusion multimodal para edicion de imagenes: incluye el transformer de difusion (`diffusion_model.gguf`, Q4_0 con capas de entrada/salida en F16), el codificador de texto Qwen2.5-VL-7B en Q4_0 (`llm.gguf`), su proyector visual F16 (`mmproj.gguf`) y el VAE de Qwen-Image (`vae.safetensors`). El pipeline esta configurado para inferencia en 4 pasos con CFG 1 y flow shift 3.

Su relevancia es de nicho pero concreta: permite ejecutar un modelo de edicion de imagen de 20B en hardware movil Snapdragon mediante cuantizacion agresiva y destilacion de pasos, algo que no es posible con los pesos originales en safetensors. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano total es de 17,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (Qwen-Image-Edit-2511) + codificador de texto Qwen2.5-VL-7B + VAE Qwen-Image |
| Parametros totales | 20.430.401.088 (metadatos del Hub; incluye el transformer de difusion y los componentes empaquetados) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (transformer de difusion y codificador de texto), F16 (capas de entrada/salida del transformer y proyector visual mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (diffusion_model.gguf, llm.gguf, mmproj.gguf) y safetensors (vae.safetensors) |

## Arquitectura y entrenamiento

El componente principal es el transformer de difusion de Qwen-Image-Edit-2511 de Alibaba, con 20B parametros, al que se le ha aplicado a precision completa la LoRA "Lightning" de 4 pasos de lightx2v antes de cuantizarlo a Q4_0; las capas de entrada y salida se conservan en F16. El condicionamiento textual corre a cargo de Qwen2.5-VL-7B-Instruct en Q4_0, con un proyector visual F16 (`mmproj.gguf`) para las imagenes de entrada, y la decodificacion final usa el VAE de Qwen-Image en safetensors.

El pipeline esta configurado para inferencia destilada: 4 pasos, CFG 1 y flow shift 3, con el argumento obligatorio `--model-args qwen_image_zero_cond_t=true` en `stable-diffusion.cpp`. La ruta de ejecucion objetivo es la Hexagon NPU de Snapdragon. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base; la model card solo documenta las transformaciones aplicadas (fusion de LoRA, cuantizacion y empaquetado) y las versiones exactas de los repositorios de origen.

## Capacidades

- Edicion de imagen a partir de instrucciones en lenguaje natural, heredada de Qwen-Image-Edit-2511.
- Condicionamiento multimodal: acepta imagenes de referencia mediante el codificador Qwen2.5-VL-7B y su proyector visual.
- Generacion en 4 pasos de denoising gracias a la LoRA Lightning, con CFG 1 (sin guia clasificadora).
- Ejecucion en NPU Hexagon de Snapdragon a traves de `stable-diffusion.cpp`.
- Salida en formato de imagen estandar tras la decodificacion con el VAE de Qwen-Image.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; el modelo no es un LLM de proposito general.
- Capacidades multilingues: no disponibles en la informacion del repositorio.

## Casos de uso

- Edicion de fotos en aplicaciones moviles Snapdragon: el paquete esta pensado para ejecutarse en la NPU Hexagon con pesos Q4_0, lo que permite ofrecer edicion por instrucciones en un telefono sin depender de la nube.
- Retoque y limpieza de imagenes en apps de galeria: el modelo recibe una imagen y una instruccion textual y devuelve la version editada en 4 pasos, adecuado para flujos interactivos donde la latencia importa.
- Prototipado de pipelines de edicion de imagen en local: al estar en GGUF y ser compatible con `stable-diffusion.cpp`, se puede integrar en scripts de escritorio o servidores sin GPU de gama alta.
- Aplicaciones de accesibilidad: generar variaciones o correcciones de imagenes a partir de descripciones habladas o escritas, aprovechando el codificador Qwen2.5-VL para entender la imagen de entrada.
- Espejo de pesos para despliegues propios: el autor mantiene el repositorio para que sus aplicaciones "Rüya ve Esin" sigan funcionando aunque los repositorios de origen se eliminen o se oculten, lo que lo convierte en una fuente estable de pesos para builds reproducibles.
- Evaluacion de cuantizacion Q4_0 en difusion: util para investigadores que quieran medir la perdida de calidad de un modelo de edicion de 20B al pasar a 4 bits con destilacion de 4 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 17,6 GB en total; con el transformer en Q4_0, el codificador de texto en Q4_0 y el VAE en safetensors, se necesita espacio en memoria equivalente al conjunto de pesos cargados, mas los buffers de activacion de la difusion.
- GPU/NPU recomendadas: la ruta objetivo declarada es la NPU Hexagon de Snapdragon mediante `stable-diffusion.cpp`; no se documentan requisitos para GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: `stable-diffusion.cpp` con el argumento `--model-args qwen_image_zero_cond_t=true`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un pipeline de difusion de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| matrixportalx/qwen-image-edit-2511-lightning-npu | 20.430.401.088 | no disponible | GGUF + safetensors | Apache 2.0 | Hub, 0 descargas |
| Qwen/Qwen-Image-Edit-2511 | 20B (segun la model card del paquete) | no disponible | safetensors | Apache 2.0 | Hub oficial de Alibaba |
| Qwen-Image-Edit-2511 + LoRA Lightning (sin cuantizar) | 20B | no disponible | safetensors | Apache 2.0 | Repositorios de origen citados en la model card |

La diferencia principal frente al modelo original es el formato (GGUF Q4_0 frente a safetensors en precision completa), la fusion de la LoRA de 4 pasos y el empaquetado especifico para la NPU Hexagon. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- Repositorio espejo de terceros: no es una publicacion oficial de Alibaba ni de lightx2v; el autor lo mantiene para sus propias aplicaciones y no ofrece garantias de mantenimiento.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia publica de validacion por parte de la comunidad.
- Cuantizacion Q4_0 agresiva: es esperable cierta perdida de fidelidad en la edicion respecto a los pesos originales en precision completa, aunque no se documenta una evaluacion cuantitativa.
- Configuracion de inferencia rigida: requiere 4 pasos, CFG 1, flow shift 3 y el argumento `qwen_image_zero_cond_t=true`; usarla con otros valores puede degradar el resultado.
- Dependencia de `stable-diffusion.cpp` y de la ruta Hexagon NPU: el soporte para otras plataformas no esta documentado.
- Riesgo de alucinacion visual y sesgos: no se documentan evaluaciones de sesgo ni de fidelidad; al tratarse de un modelo de edicion de imagen, los riesgos tipicos son modificaciones no solicitadas y artefactos en zonas de detalle.
- Licencia Apache 2.0 en el repositorio y en los componentes citados, pero conviene verificar las condiciones de cada repositorio de origen antes de uso comercial.
- Idiomas soportados no disponibles: la model card esta en turco y no especifica el conjunto de idiomas del codificador de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/matrixportalx/qwen-image-edit-2511-lightning-npu
- Perfil del autor: https://huggingface.co/matrixportalx
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Codificador de texto (GGUF): https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF
- VAE: https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- LoRA Lightning de lightx2v: no disponible (la model card la menciona sin enlace)
- `stable-diffusion.cpp`: no disponible (la model card lo menciona sin enlace)
