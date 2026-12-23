# chiharoong/SnapRef-Moss-v4

## Resumen

SnapRef Moss v4 es un adaptador de referencia de imagen (reference adapter) para el modelo de difusion MOSS-Image Base, desarrollado por el usuario chiharoong y publicado en Hugging Face bajo licencia Apache 2.0. Su funcion es permitir consistencia de personaje, transferencia de estilo y generacion de grupos multi-personaje a partir de imagenes de referencia, todo ello integrado en un unico nodo de ComfyUI.

El adaptador se distribuye como archivo unico de difusion (`diffusion-single-file`) en dos variantes de precision: FP32 (2,91 GB) y FP8 (740 MB). No es un modelo autonomo: requiere el modelo base OpenMOSS-Team/MOSS-Image-Base junto con un codificador de texto Qwen 3.5 9B y el VAE flux2-vae_small. El repositorio ocupa 3,7 GB en total.

Su relevancia actual radica en que resuelve un problema practico de los flujos de generacion de imagen con difusion: mantener la identidad de un personaje o el estilo visual de una referencia a lo largo de multiples escenas sin reentrenar el modelo base. Los modos disponibles (Character, Character & Style, Style y Mix) cubren los casos de uso mas habituales en ilustracion, anime y diseno de personajes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de difusion sobre MOSS-Image Base (modelo de difusion text-to-image) |
| Parametros totales | No disponible (el adaptador FP32 pesa 2,91 GB; FP8, 740 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (la entrada es una imagen de referencia mas prompt de texto) |
| Tipos de cuantizacion | FP32 y FP8 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo unico de difusion) |
| Modelo base | OpenMOSS-Team/MOSS-Image-Base |
| Relacion con el base | Adapter |
| Libreria | diffusion-single-file |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

SnapRef Moss v4 es un adaptador que se carga sobre el modelo de difusion MOSS-Image Base sin modificar sus pesos. El nodo de ComfyUI actua como pasarela: si no se selecciona ninguna imagen de referencia, deja pasar el modelo base sin cambios; si se aportan imagenes, inyecta la informacion de referencia en el proceso de generacion. El panel acepta hasta ocho imagenes de referencia en total.

El adaptador soporta cuatro modos de operacion: Character (una o varias vistas de un mismo personaje), Character & Style (las mismas imagenes guian identidad y renderizado, con un parametro de Style share para ajustar el balance), Style (linea, paleta o sombreado de una obra) y Mix (cada tarjeta de imagen recibe un rol: Char, Style o C&S). Ademas distingue entre "Same character" (varias imagenes de un mismo sujeto) y "Separate characters" (una referencia por persona), activando un modelo de grupo cuando al menos dos tarjetas aportan identidad.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El adaptador esta orientado a ilustracion anime y a generacion de personajes, segun las etiquetas del repositorio.

## Capacidades

- Generacion de imagenes text-to-image condicionada por imagenes de referencia.
- Consistencia de personaje entre escenas: mantiene la identidad de un sujeto a lo largo de una secuencia de imagenes.
- Transferencia de estilo: aplica linea, paleta y sombreado de una imagen de referencia a un sujeto nuevo.
- Modo combinado Character & Style con control del peso relativo del estilo (Style share).
- Generacion de grupos multi-personaje con hasta ocho imagenes de referencia en total (los ejemplos muestran grupos de dos a cuatro personas).
- Modo Mix para asignar roles distintos (Char, Style, C&S) a cada imagen de referencia.
- Integracion nativa en ComfyUI mediante un nodo dedicado y un workflow JSON listo para usar.
- Soporte de cuantizacion FP32 (calidad de galeria) y FP8 (menor peso, detalles potencialmente distintos con la misma semilla).

## Casos de uso

- Diseno de personajes para ilustracion y anime: a partir de un retrato o varias vistas de un personaje, generar una secuencia de escenas (por ejemplo, una camara que se aleja del personaje en un torno y luego muestra detalles en un banco de trabajo) manteniendo la identidad. Es adecuado porque el modo Character esta pensado precisamente para conservar rasgos como color de pelo, ojos o elementos de vestuario.
- Storyboards y comics: generar varias vinetas con el mismo protagonista en escenarios distintos. El adaptador evita que el personaje cambie de aspecto entre escenas, lo que reduce el retoque manual.
- Transferencia de estilo artistico: usar una obra de referencia para aplicar su linea, paleta o sombreado a un sujeto nuevo en el modo Style, util para explorar variaciones de estilo sin reentrenar.
- Escenas de grupo con varios personajes: en el modo Separate characters, asignar una imagen de referencia por persona y describir acciones para cada una en el prompt. Los ejemplos muestran grupos de dos a cuatro personas.
- Prototipado rapido en ComfyUI: el workflow JSON incluido y el nodo dedicado permiten probar el adaptador sin montar un pipeline a medida, con un flujo de trabajo que arranca en la escena "Winter citrus" y usa una semilla fija para comparar resultados.
- Exploracion de variantes con cuantizacion FP8: para entornos con menos VRAM o descargas mas rapidas, la variante FP8 reduce el peso del adaptador en torno a un 75 % respecto a FP32, a cambio de posibles diferencias en los detalles con la misma semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 2,91 GB en FP32 y 740 MB en FP8, pero la VRAM total depende del modelo base MOSS-Image Base, del codificador de texto Qwen 3.5 9B y del VAE, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; la existencia de una variante FP8 sugiere que se busca reducir el consumo de memoria, pero no se indica que GPU concretas son suficientes.
- Opciones de despliegue: ComfyUI con soporte nativo de MOSS-Image (los ejemplos se hicieron con MOSS-Image Base BF16). El adaptador se instala como nodo personalizado en `ComfyUI/custom_nodes/ComfyUI-SnapRef-Moss/`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos comparables (por ejemplo, otros adaptadores de referencia para difusion). La comparativa no esta disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere MOSS-Image Base, el codificador de texto Qwen 3.5 9B y el VAE flux2-vae_small. Sin ellos no funciona.
- El adaptador FP8 puede producir detalles distintos al FP32 con la misma semilla; la galeria de referencia se genero con FP32.
- El panel de referencia admite como maximo ocho imagenes en total; los ejemplos de grupo muestran entre dos y cuatro personas.
- Si se instala sobre una version previa (PRE1) del nodo Moss, hay que retirar la copia antigua de `custom_nodes` para evitar conflictos.
- No se han publicado datos sobre sesgos, riesgo de alucinacion visual, idiomas del prompt ni evaluacion cuantitativa de fidelidad de identidad o estilo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image Base y los componentes auxiliares (Qwen 3.5 9B, VAE) tienen sus propias licencias que deben verificarse por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/chiharoong/SnapRef-Moss-v4
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Ejemplos y prompts: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/blob/main/EXAMPLES.md
- Galeria sin miniaturas de referencia: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/Everyday-results-only.zip?download=true
- Repositorio GitHub: https://github.com/ArcAnima/SnapRef
- Discord: https://discord.gg/9JfBRpAmPZ
- Nodo ComfyUI (ZIP): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/ComfyUI-SnapRef-Moss.zip?download=true
- Workflow JSON: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/workflows/snapref_moss_v4.json?download=true
- Adaptador FP32: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4.safetensors?download=true
- Adaptador FP8: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4_fp8.safetensors?download=true
- MOSS-Image Base BF16 (Comfy-Org): https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/diffusion_models/moss_image_base_bf16.safetensors
- Codificador de texto Qwen 3.5 9B: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/text_encoders/qwen3.5_9b_bf16.safetensors
- VAE flux2-vae_small: https://huggingface.co/Comfy-Org/MOSS-Image/resolve/main/vae/flux2-vae_small.safetensors
- Apoyo al autor (Ko-fi): https://ko-fi.com/luis3207
