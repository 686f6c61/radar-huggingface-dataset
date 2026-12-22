# 0ppxnhximxr/SnapRef-Moss-v4

## Resumen

SnapRef Moss v4 Stable es un adaptador de referencia para el modelo de difusion MOSS-Image Base, desarrollado por el usuario 0ppxnhximxr. Su funcion es permitir la generacion de imagenes condicionadas por una o varias imagenes de referencia, de modo que un personaje mantenga su identidad entre escenas, se pueda componer un grupo de personajes o se pueda transferir el estilo de una imagen a otra. Se integra en ComfyUI mediante un nodo especifico y usa el pipeline text-to-image del modelo base.

El adaptador anade cuatro modos de uso (Character, Character & Style, Style y Mix) que permiten decidir que aporta cada imagen de referencia: identidad, estilo o ambos. El panel admite hasta ocho imagenes en total, con soporte para modos de grupo con dos a cuatro personajes. El modelo base es OpenMOSS-Team/MOSS-Image-Base, y el adaptador se distribuye en dos variantes de precision: FP32 (2,91 GB) y FP8 (740 MB).

Es relevante ahora porque aborda uno de los problemas practicos mas habituales en la generacion de imagenes con difusion: la consistencia de personajes y estilos entre generaciones, sin necesidad de reentrenar el modelo base. Al ser un adaptador ligero sobre un modelo base abierto, reduce el coste de almacenamiento y despliegue frente a un fine-tuning completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de difusion sobre MOSS-Image Base (diffusion-single-file) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (2,91 GB) y FP8 (740 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file); nodo ComfyUI en ZIP; workflow en JSON |

## Arquitectura y entrenamiento

SnapRef Moss v4 es un adaptador de referencia disenado para el modelo de difusion MOSS-Image Base. La model card no detalla la arquitectura interna del adaptador ni el proceso de entrenamiento, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica informacion estructural disponible es que se distribuye como fichero unico safetensors (diffusion-single-file) y que se carga mediante un nodo especifico de ComfyUI que actua sobre el modelo base sin modificarlo de forma permanente.

La innovacion principal es la exposicion de cuatro modos de condicionamiento por referencia (Character, Character & Style, Style y Mix) y la capacidad de combinar varias imagenes de referencia con roles distintos (Char, Style o C&S). El modo de grupo se activa cuando al menos dos tarjetas aportan identidad, y el panel admite hasta ocho imagenes. La model card indica que la variante FP8 puede producir detalles distintos a la FP32 con la misma semilla, lo que sugiere que la cuantizacion afecta a la fidelidad del adaptador.

## Capacidades

- Generacion de imagenes text-to-image condicionada por imagenes de referencia.
- Consistencia de personajes entre escenas (modo Character).
- Transferencia de estilo a partir de una imagen de referencia (modo Style).
- Combinacion de identidad y estilo (modo Character & Style) con control del peso relativo mediante el parametro Style share.
- Composicion de grupos con multiples personajes (modo Mix), con asignacion de roles por tarjeta (Char, Style o C&S).
- Soporte de hasta ocho imagenes de referencia en el panel.
- Integracion con ComfyUI mediante nodo propio (ComfyUI-SnapRef-Moss) y workflow JSON incluido.
- Orientado a ilustracion, anime y retrato, segun las etiquetas y los ejemplos de la model card.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio o video.

## Casos de uso

- Consistencia de personajes en narrativa visual: usar un retrato o varias vistas de un personaje en modo Character para generar una secuencia de escenas manteniendo rasgos como el color de pelo, los ojos o la vestimenta. La model card muestra un ejemplo de secuencia con un mismo personaje en escenas distintas.
- Ilustracion de manga o anime con elenco fijo: en modo Mix, asignar una referencia de identidad a cada personaje y describir la escena con acciones por personaje, adecuado para portadas, paneles o fichas de personaje.
- Transferencia de estilo para direccion de arte: usar una obra de referencia en modo Style para aplicar su paleta, linework o sombreado a un sujeto nuevo, util en previsualizacion de conceptos o moodboards.
- Generacion de variaciones controladas: fijar una semilla y cambiar solo la imagen de referencia para comparar resultados, tal como propone el workflow incluido, util para iterar en diseno de personajes.
- Composicion de grupos en proyectos de merchandising o editorial: combinar dos a cuatro personajes con referencias separadas para ilustraciones de grupo, posters o portadas.
- Prototipado rapido en ComfyUI: cargar el nodo y el workflow JSON para producir imagenes de referencia en local, sin reentrenar el modelo base, lo que reduce el coste frente a un fine-tuning completo.
- Integracion en pipelines de generacion de contenido: al ser un adaptador ligero (740 MB en FP8), puede desplegarse junto al modelo base en entornos con VRAM limitada para generar ilustraciones consistentes de forma repetible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El adaptador ocupa 2,91 GB en FP32 y 740 MB en FP8, pero la VRAM total depende del modelo base MOSS-Image Base, el text encoder (qwen3.5_9b_bf16) y el VAE (flux2-vae_small), cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. La model card menciona que los ejemplos se generaron con MOSS-Image Base en BF16, sin especificar GPU.
- Cabe en GPU de consumo: no disponible; depende del modelo base y del text encoder de 9B, que condicionan el requisito de VRAM.
- Opciones de despliegue: ComfyUI con soporte nativo de MOSS-Image y el nodo ComfyUI-SnapRef-Moss. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusion).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapRef Moss v4 | Adaptador de referencia sobre MOSS-Image Base | no disponible | no disponible | Apache 2.0 | Hugging Face, ComfyUI |
| MOSS-Image Base | Modelo de difusion base | no disponible | no disponible | no disponible | Hugging Face (OpenMOSS-Team) |
| Adaptadores IP-Adapter (familia) | Adaptadores de referencia para difusion | no disponible | no disponible | variable | Hugging Face, ComfyUI |

No se dispone de datos de rendimiento ni de parametros de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero la generacion de imagenes puede producir artefactos o detalles no solicitados; la variante FP8 puede generar detalles distintos a FP32 con la misma semilla.
- Limitaciones de contexto o idioma: no disponible; no se especifican idiomas soportados ni longitud de prompt maxima.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image Base tiene su propia licencia, que no se detalla en la informacion proporcionada y debe verificarse antes de uso comercial.
- El adaptador requiere el modelo base, el text encoder y el VAE; no es autonomo.
- La model card advierte de que si se uso una version PRE1, debe eliminarse el nodo antiguo de custom_nodes para evitar conflictos.
- El panel admite hasta ocho imagenes; los ejemplos de grupo solo cubren de dos a cuatro personajes.
- No se documentan resultados de benchmarks ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Ejemplos y prompts: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/blob/main/EXAMPLES.md
- GitHub: https://github.com/ArcAnima/SnapRef
- Discord: https://discord.gg/9JfBRpAmPZ
- Ko-fi: https://ko-fi.com/luis3207
- Nodo ComfyUI: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/ComfyUI-SnapRef-Moss.zip
- Workflow: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/workflows/snapref_moss_v4.json
- Pesos FP32: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4.safetensors
- Pesos FP8: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4_fp8.safetensors
