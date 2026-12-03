# 0ppxnhximxr/SnapRef-Moss-PRE1

## Resumen

SnapRef Moss PRE1 es un adaptador de referencia de personaje para el modelo de difusion MOSS-Image, desarrollado por el usuario 0ppxnhximxr (vinculado al proyecto SnapRef de ArcAnima). Su funcion es permitir la generacion de imagenes de un personaje concreto en escenas y poses nuevas a partir de una a cuatro imagenes de referencia, sin necesidad de entrenar un LoRA ni de escribir descripciones del personaje en el prompt. El modelo resuelve el problema de la consistencia de personaje en text-to-image, un caso de uso muy demandado en ilustracion y produccion de contenido visual.

Tecnicamente es un adaptador (no un modelo base) que se monta sobre OpenMOSS-Team/MOSS-Image-Base, con un unico modo de funcionamiento en esta version preview: el personaje se reconstruye junto con el estilo visual de la imagen de referencia. Se distribuye como un unico fichero safetensors de aproximadamente 0,6 GB, lo que sugiere un adaptador ligero tipo LoRA o modulo de inyeccion de referencia, y se integra mediante un nodo personalizado de ComfyUI incluido en el repositorio.

Es relevante ahora porque democratiza el control de personaje en pipelines de difusion abiertos: licencia Apache 2.0, integracion directa en ComfyUI, soporte de multiples referencias y un modo de ponderacion por imagen que permite mezclar looks. La version es explicitamente una preview y esta orientada a ilustracion de estilo anime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de referencia sobre modelo de difusion MOSS-Image (text-to-image); arquitectura interna del adaptador no disponible |
| Parametros totales | No disponible (peso del fichero: ~0,6 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); no disponible |
| Tipos de cuantizacion | No disponible; se distribuye un unico fichero safetensors |
| Idiomas soportados | No disponible (prompts en lenguaje natural; el modelo card esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

SnapRef Moss PRE1 es un adaptador que se aplica sobre MOSS-Image-Base, un modelo de difusion texto-a-imagen. El adaptador inyecta informacion visual de una a cuatro imagenes de referencia para condicionar la generacion del personaje, de forma que el prompt solo necesita describir la escena, la pose, la luz y el encuadre. La model card no detalla la arquitectura interna del adaptador (atencion cruzada, modulos IP-Adapter, inyeccion de tokens de referencia u otra), ni el numero de parametros, ni la composicion del dataset de entrenamiento.

El rasgo tecnico mas destacable es el acoplamiento entre identidad y estilo: en esta version preview, el personaje llega con "el look" de su imagen de referencia, desde colores planos tipo recorte hasta pintura suave. El nodo permite ponderar cada imagen de referencia por separado (Weight) y ajustar la fidelidad (Fidelity) para relajar la adherencia al personaje cuando un outfit antiguo persiste. No se han publicado datos sobre tokens de entrenamiento, uso de RLHF/DPO ni innovaciones de decodificacion.

## Capacidades

- Generacion texto-a-imagen condicionada por referencia de personaje (1 a 4 imagenes).
- Consistencia de personaje en escenas, poses y encuadres nuevos sin entrenamiento de LoRA.
- Transferencia del estilo visual de la imagen de referencia junto con la identidad del personaje.
- Soporte de multiples vistas de un mismo personaje (por ejemplo, primer plano del rostro y cuerpo completo) leidas de forma independiente.
- Ponderacion por imagen de referencia (Weight) para elegir entre dos looks u outfits.
- Control de fidelidad (Fidelity) para permitir cambios de vestuario manteniendo la identidad.
- Integracion en ComfyUI mediante nodo personalizado incluido en el repositorio.
- Enfoque estilistico orientado a anime e ilustracion.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video (es un modelo de imagen).

## Casos de uso

- Ilustracion de personajes recurrentes: un ilustrador sube una imagen de su personaje y genera ilustraciones en escenarios distintos (una cafeteria, un campo de flores, un tren al atardecer) sin reentrenar ni reescribir la descripcion del personaje en cada prompt.
- Storyboards y comic: mantener la identidad del protagonista a lo largo de varias vinetas generando cada escena con el mismo conjunto de referencias, lo que reduce el retrabajo de correccion manual.
- Prototipado de personajes para videojuegos o series: explorar poses, vestuarios y localizaciones de un diseno de personaje antes de encargar el arte final, usando la ponderacion por referencia para comparar variantes de outfit.
- Contenido para redes y merchandising: generar una galeria coherente de un personaje (distintos fondos y encuadres) con una sola referencia, manteniendo el estilo visual de la obra original.
- Iteracion de diseno de vestuario: nombrar un outfit nuevo en el prompt y bajar Fidelity a 0,5-0,75 para que el modelo abandone el vestuario de la referencia sin perder el rostro.
- Flujos de trabajo en ComfyUI: integrar el nodo SnapRef Moss en pipelines existentes de MOSS-Image para produccion por lotes de imagenes de un mismo personaje con seeds y prompts controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma especifica; el adaptador pesa ~0,6 GB y requiere cargar ademas el modelo base MOSS-Image-Base, cuyo consumo determina el grueso de la VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende del modelo base MOSS-Image y del backend de difusion usado.
- Opciones de despliegue: ComfyUI con el nodo personalizado ComfyUI-SnapRef-Moss incluido en el repositorio; tambien existe una demo en Hugging Face Spaces.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SnapRef Moss PRE1 | Adaptador de referencia sobre MOSS-Image | No disponible (~0,6 GB de pesos) | No aplica | Apache 2.0 | Hugging Face, Civitai, ComfyUI |
| SnapRef para Anima | Adaptador de referencia (proyecto SnapRef) | No disponible | No aplica | No disponible | No disponible |
| MOSS-Image-Base | Modelo base text-to-image | No disponible | No aplica | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada. SnapRef para Anima se menciona en la model card como adaptador separado cuyos ficheros y nodos no son intercambiables con los de SnapRef Moss.

## Limitaciones y advertencias

- Version preview con un unico modo: el personaje siempre se genera con el estilo visual de la imagen de referencia; no hay modo de identidad sin transferencia de estilo.
- Inconsistencias en detalles: la propia model card documenta que, en pruebas de una referencia y ocho escenas, el sombrero desaparece en cuatro de las ocho imagenes y el traje se convierte en camisa en el campo de flores.
- Una sola imagen no cubre todo el personaje; es necesario aportar varias vistas (rostro y cuerpo completo) para mejorar la fidelidad.
- El outfit de la referencia puede persistir aunque se pida uno nuevo; requiere bajar Fidelity a 0,5-0,75.
- Compatibilidad limitada a MOSS-Image: los ficheros y nodos no son intercambiables con SnapRef para Anima.
- Enfoque estilistico orientado a anime; el comportamiento en fotorrealismo no esta documentado.
- Riesgo de sesgos y alucinacion visual no evaluado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base MOSS-Image-Base debe verificarse por separado; su licencia no se detalla en la informacion proporcionada.
- No hay datos publicados de benchmarks, latencia ni requisitos de VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1
- Descarga directa del safetensors: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/resolve/main/snapref_moss_v1_pre1.safetensors
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/0ppxnhximxr/snapref-moss
- Repositorio GitHub del proyecto SnapRef: https://github.com/ArcAnima/SnapRef
- Nodo ComfyUI: https://huggingface.co/0ppxnhximxr/SnapRef-Moss-PRE1/tree/main/comfyui/ComfyUI-SnapRef-Moss
- Civitai: https://civitai.com/models/3028191/snapref?modelVersionId=3497592
- Modelo base MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Ko-fi del autor: https://ko-fi.com/luis3207
