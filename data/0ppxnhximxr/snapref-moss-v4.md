# 0ppxnhximxr/SnapRef-Moss-v4

## Resumen
SnapRef Moss v4 Stable es un adaptador de referencia para el modelo de difusion MOSS-Image Base, desarrollado por OpenMOSS-Team como base y publicado bajo el identificador 0ppxnhximxr. Su funcion es resolver la consistencia de identidad y estilo en generacion texto-a-imagen: permite mantener un personaje a traves de escenas, generar grupos con varios personajes o transferir el estilo visual de una imagen de referencia. Resuelve un problema recurrente en pipelines de generacion de imagenes (la deriva de identidad entre generaciones), y lo hace mediante un adaptador unico que se integra en ComfyUI con un solo nodo.

El modelo no es un modelo base autonomo, sino un adaptador que se aplica sobre MOSS-Image Base BF16 y que se distribuye en dos variantes de precision: FP32 (2,91 GB) y FP8 (740 MB). Incluye un nodo de ComfyUI propio y un workflow preconfigurado, con soporte explicito para cuatro modos de uso: Character, Character & Style, Style y Mix. La licencia es Apache 2.0 y el repo ocupa 3,7 GB.

Es relevante ahora porque la consistencia de personaje es una de las limitaciones practicas mas citadas en generacion de imagen, y esta propuesta la aborda desde un adaptador ligero en lugar de reentrenar el modelo base. La publicacion en Hugging Face acumula 34.208 descargas y 210 likes desde el 22 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de referencia sobre MOSS-Image Base (modelo de difusion) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (2,91 GB) y FP8 (740 MB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (single-file) |

## Arquitectura y entrenamiento
SnapRef Moss v4 es un adaptador de referencia cuya relacion con el modelo base aparece etiquetada como `adapter` sobre OpenMOSS-Team/MOSS-Image-Base. Se distribuye como un fichero unico de safetensors dentro de la libreria `diffusion-single-file`. No se detalla en la informacion disponible el numero de parametros del adaptador, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO; la model card no proporciona esos datos.

La innovacion funcional principal no es arquitectonica sino de control: el nodo SnapRef Moss permite cuatro modos de operacion sobre la referencia y, a partir de la version 4.1.0 del nodo, expone controles separados de Character strength y Style strength en los modos Character & Style y Mix. El nodo convierte los ajustes antiguos de Style share al cargar un workflow previo. En el modo Mix, cada tarjeta de la interfaz recibe un rol (Char, Style o C&S) para asignar que aporta cada imagen. Cuando no hay ninguna imagen de referencia seleccionada, el nodo deja pasar el modelo base sin modificarlo.

El pipeline completo necesita tres archivos base ademas del adaptador: `moss_image_base_bf16.safetensors` en `diffusion_models/`, `qwen3.5_9b_bf16.safetensors` en `text_encoders/` y `flux2-vae_small.safetensors` en `vae/`. El adaptador se coloca en `ComfyUI/models/snapref_moss/`.

## Capacidades
- Generacion texto-a-imagen condicionada por imagenes de referencia.
- Mantenimiento de identidad de personaje a traves de multiples escenas (modo Character).
- Generacion de grupos con varios personajes diferenciados (multi-character).
- Transferencia de estilo visual: linework, paleta y sombreado de una imagen de referencia (modo Style).
- Combinacion simultanea de dos referencias: una para identidad y otra para estilo (modo Character & Style).
- Asignacion por tarjeta de roles Char, Style o C&S en el modo Mix.
- Control independiente de la fuerza de personaje y de la fuerza de estilo desde el nodo.
- Integracion en ComfyUI mediante nodo propio y workflow JSON preconfigurado.
- Reproducibilidad con semilla fija: la model card indica que una misma seed permite comparar cambiando solo el retrato.
- Etiquetado de genero estetico anime entre los tags del modelo.

## Casos de uso
- **Mantenimiento de personaje en serie**: producir una secuencia de escenas con el mismo personaje (por ejemplo, retratos en distintos entornos) usando el modo Character; el adaptador fija la identidad y la descripcion libre del prompt controla accion y ambientacion.
- **Ilustracion de portafolios y productos editoriales**: crear una galeria con una estetica coherente a partir de una imagen de estilo (paleta, linework, sombreado) usando el modo Style, que permite variar el sujeto manteniendo el tratamiento visual.
- **Generacion de grupos y escenas corales**: construir composiciones con varios personajes a partir de varias referencias (modo Mix con roles por tarjeta), adecuado para ilustracion narrativa, cartas de juego o casting visual.
- **Prototipado rapido de personajes para anime**: los tags incluyen `anime` y la model card muestra un retrato en halftone en blanco y negro y marfil; el adaptador permite iterar variantes de un mismo personaje sin perder el dibujo base.
- **Produccion con presupuesto de memoria limitado**: la variante FP8 de 740 MB reduce la descarga en aproximadamente un 75 % frente a FP32 (2,91 GB), lo que facilita despliegue en entornos donde el ancho de banda o el almacenamiento son la restriccion.
- **Automatizacion en pipelines de ComfyUI**: el workflow JSON incluido y el nodo SnapRef Moss permiten encadenar la generacion con referencia en flujos ya existentes, sin reentrenar el modelo base.
- **Comparacion reproducible de resultados**: con semilla fija y el flujo que abre en "Winter citrus", se pueden comparar referencias intercambiando solo la imagen, lo que resulta util para validacion visual en equipos de diseno.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador pesa 2,91 GB en FP32 y 740 MB en FP8, pero la model card condiciona los requisitos al modelo base y no publica cifras de VRAM.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; la model card no especifica hardware de referencia.
- Opciones de despliegue: ComfyUI con soporte nativo de MOSS-Image es el unico entorno documentado (nodo `ComfyUI-SnapRef-Moss`, version 4.1.0, y workflow `snapref_moss_v4.json`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que corresponden a modelos de texto.
- Latencia y throughput: no disponibles.
- Nota de procedimiento: los ejemplos de la model card se generaron con MOSS-Image Base BF16, y el workflow por defecto selecciona FP32. La variante FP8 puede producir detalles distintos con la misma semilla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapRef Moss v4 Stable | Adaptador de referencia sobre MOSS-Image Base | No disponible | No disponible | Apache 2.0 | Hugging Face, ComfyUI |
| OpenMOSS-Team/MOSS-Image-Base | Modelo base de difusion | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de consistencia de personaje | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada. La unica alternativa identificable es el modelo base sobre el que actua, que no cumple la misma funcion: MOSS-Image Base genera imagen, mientras SnapRef Moss v4 aporta referencias de identidad y estilo.

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos ni composicion del dataset de entrenamiento.
- Riesgo de alucinacion y de deriva de identidad no cuantificado: no se publican metricas de fidelidad.
- Los ejemplos se realizaron con MOSS-Image Base BF16; no hay datos sobre el comportamiento con otras versiones o cuantizaciones del base.
- La variante FP8 puede generar detalles distintos con la misma semilla respecto a FP32.
- La comparativa reproducible solo es valida manteniendo semilla fija y el mismo modelo base.
- El adaptador no funciona de forma aislada: requiere ComfyUI con soporte nativo de MOSS-Image y los tres archivos base (diffusion model BF16, text encoder qwen3.5 9B BF16 y VAE flux2 small).
- Instalacion: extraer el ZIP del nodo en `ComfyUI/custom_nodes/`, con una sola copia; si se usaba PRE1, hay que retirar el nodo antiguo antes. Tras actualizar el nodo a 4.1.0 conviene reiniciar ComfyUI y refrescar el navegador.
- Idiomas soportados: no disponibles; no hay informacion sobre gestion multilingue de prompts.
- Licencia Apache 2.0, sin restricciones adicionales documentadas para uso comercial en la informacion disponible.
- El proyecto se financia por Ko-fi; la model card senala que el autor ha cubierto el 99,9 % de los costes de desarrollo y que el soporte economico sufraga la siguiente tanda de entrenamiento, lo que introduce dependencia de un solo desarrollador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4
- Modelo base MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Adaptador FP32 (2,91 GB): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4.safetensors
- Adaptador FP8 (740 MB): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4_fp8.safetensors
- Nodo ComfyUI (ZIP): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/ComfyUI-SnapRef-Moss.zip
- Workflow JSON: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/workflows/snapref_moss_v4.json
- Prompts, semillas y settings: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/blob/main/EXAMPLES.md
- Galeria de resultados: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/Everyday-results-only.zip
- Repositorio GitHub: https://github.com/ArcAnima/SnapRef
- MOSS-Image Base BF16 para ComfyUI: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/diffusion_models/moss_image_base_bf16.safetensors
- Text encoder qwen3.5 9B BF16: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_bf16.safetensors
- VAE flux2 small: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/vae/flux2-vae_small.safetensors
- Soporte economico (Ko-fi): https://ko-fi.com/luis3207
- Comunidad (Discord): https://discord.gg/9JfBRpAmPZ
