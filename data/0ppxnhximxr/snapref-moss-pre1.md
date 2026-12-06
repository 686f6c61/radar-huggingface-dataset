# 0ppxnhximxr/SnapRef-Moss-PRE1

## Resumen

SnapRef Moss PRE1 es un adaptador de referencia de personaje para el modelo de difusion MOSS-Image, desarrollado por el usuario independiente 0ppxnhximxr bajo el paraguas del proyecto SnapRef. Su funcion es permitir la generacion de imagenes de un personaje concreto en escenas nuevas a partir de una a cuatro imagenes de referencia, sin necesidad de entrenar un LoRA ni de escribir descripciones del personaje en el prompt. El adaptador se publica como un unico fichero safetensors de aproximadamente 0,6 GB y se integra en ComfyUI mediante un nodo personalizado propio.

El modelo se presenta como una version preview con un unico modo de funcionamiento: el personaje se reproduce junto con el estilo visual de su imagen de referencia, de modo que el resultado hereda tanto la identidad del personaje como la manera en que estaba dibujado (desde colores planos hasta pintura suave). Esta pensado principalmente para ilustracion de estilo anime y personajes 2D, y esta construido sobre OpenMOSS-Team/MOSS-Image-Base como modelo base con relacion de adaptador.

Es relevante ahora porque propone un flujo de consistencia de personaje sin entrenamiento, apoyado en un nodo de ComfyUI y una demo en Hugging Face Spaces, y porque es el primer SnapRef publicado para la familia MOSS-Image, diferenciandose explicitamente del SnapRef para Anima (ficheros y nodos no intercambiables). Su licencia Apache 2.0 facilita la experimentacion y el uso comercial, aunque al tratarse de un preview conviene tratarlo como herramienta en validacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | adaptador de referencia sobre modelo de difusion MOSS-Image (no se detalla la arquitectura interna del adaptador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de texto-a-imagen; no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (se distribuye un unico fichero safetensors) |
| Idiomas soportados | no disponible (los prompts se escriben en texto; la model card esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

SnapRef Moss PRE1 no es un modelo generativo autonomo, sino un adaptador que se acopla al modelo de difusion MOSS-Image (OpenMOSS-Team/MOSS-Image-Base) para condicionar la generacion a imagenes de referencia de un personaje. La model card no detalla la arquitectura interna del adaptador ni el mecanismo exacto de inyeccion de la referencia; se describe su comportamiento: acepta de una a cuatro imagenes del mismo personaje y el resultado combina la identidad del personaje con el estilo de dibujo de la referencia. El repositorio se distribuye como fichero unico safetensors dentro de la libreria diffusion-single-file y se usa a traves de un nodo personalizado de ComfyUI incluido en el propio repositorio.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el uso de RLHF/DPO (no aplicable en un modelo de difusion de este tipo) ni innovaciones tecnicas como decodificacion especulativa. La model card menciona parametros de control en inferencia (Weight por imagen de referencia y Fidelity) que permiten ponderar varias referencias o reducir la fidelidad para cambiar el vestuario, pero no se documenta el metodo de entrenamiento. El autor indica que el adaptador se ha verificado mediante comparaciones de misma semilla y mismo prompt cambiando solo la referencia, y mediante galerias de multiples escenas por personaje.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por imagenes de referencia de personaje (de una a cuatro).
- Consistencia de personaje sin entrenamiento de LoRA ni captioning de la imagen de referencia.
- Transferencia del estilo visual de la referencia: el resultado se dibuja como la imagen de referencia (desde colores planos tipo cut-out hasta pintura suave).
- Control de escena mediante prompt: el usuario describe postura, lugar, iluminacion y encuadre, no el personaje.
- Ponderacion de varias referencias del mismo personaje mediante un parametro Weight por imagen.
- Control de fidelidad (Fidelity) para permitir cambios de vestuario (valores sugeridos entre 0,5 y 0,75 cuando el vestuario original persiste).
- Integracion con ComfyUI mediante nodo personalizado propio (ComfyUI-SnapRef-Moss).
- Enfoque principal en personajes de estilo anime e ilustracion 2D.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking, por no tratarse de un modelo de lenguaje.

## Casos de uso

- Ilustracion de personajes recurrentes en series: dado un unico diseno de personaje, generar variaciones en escenarios distintos (cafeterias, paisajes, interiores) manteniendo la identidad y el estilo de dibujo, util para webcomics o storyboards.
- Prototipado de personajes para videojuegos o animacion: usar una o varias vistas (primer plano del rostro y cuerpo completo) como referencia para explorar poses y encuadres antes de encargar el arte final.
- Generacion de material promocional tematico: crear imagenes del mismo personaje en distintas ambientaciones (estaciones, iluminaciones, localizaciones) para campanas o redes sociales sin reentrenar nada.
- Exploracion de vestuario: con Fidelity entre 0,5 y 0,75 y nombrando la nueva prenda en el prompt, generar al personaje con outfits alternativos conservando el rostro.
- Flujos de trabajo en ComfyUI para artistas: integrar el nodo SnapRef Moss en pipelines existentes de MOSS-Image para anadir consistencia de personaje a la generacion base.
- Pruebas de concepto y demos interactivas: usar el Hugging Face Space publicado para evaluar rapidamente si el estilo de referencia y la fidelidad de personaje encajan con un proyecto antes de desplegar en local.
- Seleccion entre variantes de diseno: aportar dos imagenes del mismo personaje con vestuarios distintos y ajustar el Weight de cada una para elegir el look final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card aporta comparaciones cualitativas (misma semilla y prompt cambiando solo la referencia, galerias de multiples escenas) pero no metricas numericas como FID, CLIP score o similitud de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador sobre MOSS-Image, el consumo vendra determinado principalmente por el modelo base y la resolucion de generacion, no por el adaptador (0,6 GB en disco).
- GPU recomendadas: no disponibles en la informacion proporcionada; al ejecutarse en ComfyUI, se aplican los requisitos del modelo base MOSS-Image.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base y de la configuracion de ComfyUI.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-SnapRef-Moss incluido en el repositorio; Hugging Face Spaces para demo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a difusion en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapRef Moss PRE1 | Adaptador de referencia para MOSS-Image | no disponible | no aplica | Apache 2.0 | Hugging Face, Civitai, Space, ComfyUI |
| SnapRef para Anima | Adaptador de referencia para Anima | no disponible | no aplica | no disponible en la informacion | Proyecto SnapRef (GitHub) |
| MOSS-Image-Base | Modelo de difusion texto-a-imagen base | no disponible | no aplica | no disponible en la informacion | Hugging Face (OpenMOSS-Team) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. La comparativa se limita a categoria, licencia y disponibilidad; el autor advierte que SnapRef Moss y SnapRef para Anima son adaptadores separados y que sus ficheros y nodos no son intercambiables.

## Limitaciones y advertencias

- Version preview con un unico modo: el personaje siempre llega junto con el estilo de su imagen de referencia; no se ofrece un modo que separe identidad y estilo.
- Inconsistencias en detalles: la propia model card reconoce que en algunas escenas desaparecen elementos del vestuario (por ejemplo, el sombrero falta en cuatro de ocho imagenes) y que la ropa puede transformarse (el traje se convierte en camisa en el campo de flores).
- Dependencia de la calidad y cantidad de referencias: una sola imagen no muestra todo el personaje; se recomienda aportar hasta cuatro vistas (rostro y cuerpo completo).
- Cambio de vestuario poco fiable sin ajuste: si el outfit original persiste, hay que bajar Fidelity a 0,5-0,75, lo que puede afectar a la fidelidad del personaje.
- Sesgos conocidos: no documentados en la informacion disponible; al estar orientado a anime e ilustracion, puede heredar los sesgos estilisticos y demograficos de su modelo base y de los datos de entrenamiento.
- Riesgo de alucinacion visual: no documentado de forma especifica; como todo modelo generativo, puede producir detalles anatomicos o de vestuario incorrectos.
- Limitaciones de idioma: no se especifican idiomas soportados para los prompts; la model card esta en ingles y no hay garantia documentada para prompts en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base MOSS-Image, cuya licencia no se detalla en la informacion disponible.
- Caveat de produccion: al ser un preview y un adaptador de un autor independiente, conviene validar la estabilidad de resultados y el soporte del nodo de ComfyUI antes de integrarlo en pipelines criticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1
- Descarga directa del safetensors: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/resolve/main/snapref_moss_v1_pre1.safetensors
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/0ppxnhximxr/snapref-moss
- Repositorio GitHub del proyecto SnapRef: https://github.com/ArcAnima/SnapRef
- Nodo de ComfyUI incluido en el repo: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss
- Modelo base MOSS-Image: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Pagina en Civitai: https://civitai.com/models/3028191/snapref?modelVersionId=3497592
- Apoyo al autor en Ko-fi: https://ko-fi.com/luis3207
- Discord del proyecto: https://discord.gg/9JfBRpAmPZ
