# 0ppxnhximxr/SnapRef-Moss-v4

## Resumen

SnapRef Moss v4 Stable es un adaptador de referencia para el modelo de difusion MOSS-Image Base, desarrollado por el usuario 0ppxnhximxr y compatible con ComfyUI. Su funcion principal es mantener la consistencia de personajes, transferir estilo y componer escenas con multiples personajes a partir de imagenes de referencia, sin necesidad de reentrenar el modelo base.

El adaptador resuelve un problema clasico de la generacion text-to-image: conservar la identidad de un personaje o el aspecto visual de una imagen a lo largo de distintas generaciones. Se ofrece en dos formatos de pesos (FP32 de 2,91 GB y FP8 de 740 MB) y se integra mediante un nodo propio de ComfyUI que expone cuatro modos de uso: Character, Character & Style, Style y Mix.

Su relevancia actual radica en que simplifica flujos de trabajo que antes exigian tecnicas como LoRA por personaje o IP-Adapter, ofreciendo controles separados de fuerza para identidad y estilo en una unica interfaz, con licencia Apache 2.0 y pesos listos para descargar en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de referencia sobre modelo de difusion (text-to-image); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | FP32 (2,91 GB) y FP8 (740 MB) |
| Idiomas soportados | No disponibles (prompts en lenguaje natural; el ejemplo de la model card esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single file) |

## Arquitectura y entrenamiento

SnapRef Moss v4 es un adaptador (base_model_relation: adapter) que se acopla sobre OpenMOSS-Team/MOSS-Image-Base, un modelo de difusion text-to-image. El adaptador se carga mediante un nodo especifico de ComfyUI mientras el modelo base se mantiene en el nodo Load Diffusion Model; si no se selecciona ninguna imagen, el nodo deja pasar el modelo base sin cambios.

El pipeline completo requiere tres componentes adicionales ademas del adaptador: el checkpoint de difusion moss_image_base_bf16.safetensors, el codificador de texto qwen3.5_9b_bf16.safetensors (Qwen 3.5 de 9B) y el VAE flux2-vae_small.safetensors. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; no hay informacion disponible sobre innovaciones tecnicas internas del adaptador mas alla de su modo de integracion.

## Capacidades

- Generacion text-to-image condicionada por una o varias imagenes de referencia.
- Consistencia de personajes: mantener la identidad de un personaje a traves de escenas distintas.
- Transferencia de estilo: aplicar la linea, paleta o sombreado de una imagen de referencia al sujeto descrito.
- Modo Character & Style: una misma imagen guia tanto la identidad como el renderizado, con fuerzas ajustables de forma independiente.
- Modo Mix con roles por tarjeta (Char, Style, C&S) para asignar acciones a personas concretas en una escena.
- Multi-personaje: modo "Same character" para combinar varias vistas de un mismo sujeto y modo "Separate characters" con una referencia por persona; el modelo de grupo se activa con al menos dos tarjetas con identidad.
- Enfoque en anime y estilos artisticos, con ejemplos de galeria que incluyen retrato en medio tono, escenas marinas y estudio de impresion.
- Integracion con ComfyUI mediante nodo dedicado (version 4.1.0) y flujo de trabajo JSON incluido.

## Casos de uso

- Produccion de manga o anime serializado: fijar un personaje con una o varias vistas de referencia y generar escenas nuevas manteniendo su identidad, gracias al modo Character y al modo "Same character".
- Ilustracion de libros y cuentos: mantener el mismo protagonista a lo largo de las ilustraciones de un capitulo usando una unica imagen de referencia y fijando semilla para comparar variaciones.
- Creacion de avatares y merchandising: generar al personaje en distintos contextos (yate, estudio, ferry nocturno) a partir de un retrato, como muestran los ejemplos de la galeria.
- Composicion de escenas grupales: con el modo "Separate characters" y al menos dos tarjetas con identidad, generar una escena con varios personajes y asignar acciones a cada uno mediante el modo Mix.
- Transferencia de estilo artistico: tomar una obra con linea o paleta deseada y aplicarla a un sujeto nuevo en modo Style, util para prototipado de direccion de arte.
- Exploracion rapida con baja VRAM: usar el adaptador FP8 (740 MB) para pruebas iterativas y cambiar a FP32 (2,91 GB) para la generacion final que coincide con la galeria.
- Flujos de trabajo en entornos de investigacion: integrar el nodo en pipelines de ComfyUI con semillas fijas para comparar sistematicamente como afecta la imagen de referencia a la salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No hay datos oficiales de VRAM en la model card. El adaptador ocupa 2,91 GB en FP32 o 740 MB en FP8, pero el consumo total depende del modelo base MOSS-Image y del codificador de texto Qwen 3.5 9B en BF16, que dominan la huella de memoria.
- GPU recomendadas: no disponibles oficialmente; los ejemplos de la galeria se generaron con MOSS-Image Base en BF16, que requiere memoria considerable. GPUs de clase A100 o H100 son las adecuadas para BF16, mientras que tarjetas de consumo como la RTX 4090 permiten FP8 o cuantizaciones adicionales del base si las hubiera.
- No se indica si cabe en GPU de consumo: dependeria de la cuantizacion del modelo base y del codificador de texto, datos no publicados en la model card.
- Opciones de despliegue: ComfyUI con soporte nativo de MOSS-Image (requisito explicito). Se proporciona nodo custom ComfyUI-SnapRef-Moss y workflow JSON. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de imagenes).
- Latencia y throughput: no disponibles.
- Nota practica: la version FP8 reduce la descarga aproximadamente un 75% y puede producir detalles distintos con la misma semilla que la FP32.

## Comparativa con modelos similares

| Modelo | Tipo | Relacion con base | Licencia | Formato | Contexto de aplicacion |
|---|---|---|---|---|---|
| SnapRef Moss v4 Stable | Adaptador de referencia text-to-image | Adapter sobre MOSS-Image Base | Apache 2.0 | safetensors (FP32, FP8) | Consistencia de personaje, estilo y multi-personaje en ComfyUI |
| MOSS-Image Base (OpenMOSS-Team) | Modelo de difusion base | Base de SnapRef | No disponible | bf16 (via Comfy-Org) | Generacion text-to-image general |
| Alternativas tipo IP-Adapter | Adaptador de imagen de referencia | Variante | No disponible | No disponible | Inyeccion de imagen de referencia en pipelines de difusion |

No se dispone de datos comparativos de rendimiento ni de parametros para los modelos alternativos en la informacion proporcionada; la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay datos publicados de benchmarks, parametros ni evaluaciones cuantitativas; el rendimiento solo se respalda con ejemplos cualitativos de la galeria.
- Sesgos conocidos: no disponibles. Al estar orientado a anime y estilos artisticos, puede tener sesgos inherentes del modelo base y del dataset de entrenamiento no documentados.
- Riesgo de alucinacion visual: no documentado; como todo modelo de difusion, las salidas pueden desviarse de la descripcion del prompt.
- La version FP8 puede generar detalles distintos a FP32 con la misma semilla, lo que afecta a la reproducibilidad entre entornos.
- Idiomas: no confirmados; los ejemplos y la documentacion estan en ingles. No hay garantias de comportamiento con prompts en castellano.
- Licencia Apache 2.0: permite uso comercial, pero el uso debe respetar tambien las condiciones del modelo base MOSS-Image y de los componentes auxiliares (Qwen 3.5, VAE), cuyas licencias no se detallan en la model card.
- Requiere una build de ComfyUI con soporte nativo de MOSS-Image y solo una copia del nodo en custom_nodes; la version 4.1.0 anade controles separados de fuerza de personaje y estilo, y conviene conservar los pesos v4 al actualizar.
- Dependencia de tres archivos base adicionales (checkpoint de difusion, codificador de texto y VAE) que hay que descargar aparte.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4
- Modelo base MOSS-Image Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Pesos base y componentes (Comfy-Org/MOSS-Image): https://huggingface.co/Comfy-Org/MOSS-Image
- Pesos FP32: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4.safetensors
- Pesos FP8: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/snapref_moss_v4_fp8.safetensors
- Nodo ComfyUI (ZIP): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/ComfyUI-SnapRef-Moss.zip
- Workflow JSON: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/workflows/snapref_moss_v4.json
- Prompts, semillas y ajustes (EXAMPLES.md): https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/blob/main/EXAMPLES.md
- Galeria de resultados: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-v4/resolve/main/Everyday-results-only.zip
- GitHub del proyecto: https://github.com/ArcAnima/SnapRef
- Soporte (Ko-fi): https://ko-fi.com/luis3207
- Discord: https://discord.gg/9JfBRpAmPZ
