# Akbartus/Jeveration-Node-GGUF

## Resumen

Jeveration Node GGUF es un paquete de pesos cuantizados en formato GGUF del modelo de imagen Jeveration, publicado por el usuario Akbartus para su uso exclusivo con la aplicación Jeveration Node, un wrapper en Node.js sobre llama.cpp con interfaz web. No se trata de un modelo de lenguaje convencional ni de un modelo de difusion al uso: es un ensamblado multimodal que integra un modelo de lenguaje Qwen3.5-4B con un adaptador LoRA de Jeveration, un decodificador de imagen TA-TiTok, un codificador de texto CLIP, un codificador de vision, cabezas de segmentacion y profundidad, y mapas guia basados en HED y Depth Anything V2 Small.

El modelo resuelve generacion de imagen a partir de texto, edicion de imagenes por instruccion en lenguaje natural, estimacion de profundidad, segmentacion y reconstruccion 3D aproximada de interiores, todo ello ejecutandose localmente en Mac con Apple Silicon, sin nube ni Python. Su relevancia actual radica en que condensa un pipeline multimodal completo en un unico archivo GGUF de 6-7,2 GB, lo que permite inferencia local en hardware de consumo Apple.

El repositorio tiene un tamano de 13,3 GB y contiene dos variantes de cuantizacion. El dato de parametros totales reportado en safetensors es de 5.963.329.193, aunque la model card describe el componente de lenguaje como Qwen3.5-4B, por lo que la cifra agregada corresponde al conjunto empaquetado y no a un unico transformer. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensamblado multimodal: LLM Qwen3.5-4B + LoRA Jeveration, decodificador TA-TiTok, codificador CLIP, codificador de vision, cabezas de profundidad y segmentacion, mapas guia HED y Depth Anything V2 Small |
| Parametros totales | 5.963.329.193 (dato de safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (Jeveration-8bit.gguf, 7,2 GB) y 4-bit mixta (Jeveration-4bit-mix.gguf, 6,0 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: 8-bit y 4-bit mix) |

## Arquitectura y entrenamiento

El paquete no es un transformer unico sino un ensamblado de varios componentes empaquetados en un solo archivo GGUF. El nucleo de lenguaje es Qwen3.5-4B de Alibaba Cloud, sobre el que se aplica un adaptador LoRA de Jeveration que se activa para tareas de dibujo y se desactiva para conversacion. La parte de imagen la componen un decodificador TA-TiTok de Bytedance, que convierte codigos de imagen en pixeles, y un codificador de texto CLIP de OpenAI. Se anaden cabezas especificas para mapas de sala (objetos, profundidad y superficies) y un componente de vision que permite leer imagenes para preguntas y ediciones.

Los mapas guia se generan con el anotador HED de ControlNet y con Depth Anything V2 Small (79 MB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion de decodificacion mas alla del uso de TA-TiTok para la sintesis de imagen. La cuantizacion se realiza en 8 bits (calidad original, opcion por defecto) y en 4 bits mixta (menor tamano, algo menos exacta).

## Capacidades

- Generacion de imagen a partir de texto: produce cuatro imagenes a partir de una descripcion en unos 4 segundos segun la model card.
- Edicion de imagen por instruccion: permite transformaciones como "make it night" o "make it a snowy winter night" con comparacion antes/despues.
- Estimacion de profundidad: integra Depth Anything V2 Small para generar mapas de profundidad.
- Segmentacion de imagen: cabezas dedicadas a objetos y superficies.
- Mapas de sala y vista 3D: identifica que hay donde (sofa, mesa, pared, suelo) y ofrece una vista 3D rotable.
- Conversacion: el LLM Qwen3.5-4B con el LoRA desactivado actua como chat.
- Vision: lectura de imagenes para responder preguntas y guiar ediciones.
- Ejecucion local en Mac con Apple Silicon, sin nube ni Python.

## Casos de uso

- Generacion rapida de bocetos conceptuales: un disenador describe una escena y obtiene cuatro variantes en segundos, lo que acelera la exploracion de ideas antes de pasar a herramientas de produccion.
- Edicion iterativa de imagenes por lenguaje natural: util para ajustar iluminacion, estacion del ano o ambiente sin necesidad de mascaras manuales, gracias al componente de vision y al LoRA de edicion.
- Reconstruccion 3D aproximada de interiores: a partir de una foto de una habitacion, el modelo genera mapas de objetos, profundidad y superficies que permiten una vista 3D rotable, adecuada para previsualizacion inmobiliaria o diseno de interiores.
- Segmentacion y analisis de escenas: las cabezas de objetos y superficies permiten extraer informacion estructurada de una imagen para tareas de catalogacion o analisis.
- Asistente conversacional local con capacidad visual: al desactivar el LoRA, el modelo responde preguntas sobre imagenes en un entorno totalmente local, util para prototipos de privacidad.
- Demostraciones y docencia: el wrapper Node.js con interfaz web facilita mostrar un pipeline multimodal completo en un portatil Apple Silicon sin infraestructura cloud.
- Prototipado de aplicaciones creativas: desarrolladores pueden integrar el flujo de generacion y edicion en herramientas propias mediante el wrapper, aunque limitado al ecosistema Jeveration Node.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente menciona que la generacion de cuatro imagenes tarda aproximadamente 4 segundos en hardware Apple Silicon, sin especificar el modelo de chip ni la variante de cuantizacion empleada.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el archivo de 8 bits ocupa 7,2 GB y el de 4 bits 6,0 GB, por lo que se necesita al menos esa cantidad de memoria disponible, mas el overhead del runtime.
- Hardware objetivo: Mac con Apple Silicon (GPU o CPU), macOS, Node 26 o superior y las herramientas de linea de comandos de Xcode.
- GPU dedicadas tipo A100, H100 o RTX 4090: no soportadas por el wrapper, que esta disenado para Apple Silicon.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no se documenta soporte para GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente Jeveration Node. La model card indica explicitamente que LM Studio, Ollama y llama.cpp estandar no pueden abrir estos archivos.
- Latencia y throughput: aproximadamente 4 segundos para cuatro imagenes, segun la model card; no se detalla el hardware exacto de la medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jeveration Node GGUF | 5.963.329.193 (ensamblado) | no disponible | Generacion y edicion de imagen local con LLM integrado | Apache 2.0 | Solo via Jeveration Node |
| Stable Diffusion (familia) | no disponible | no disponible | Difusion texto-a-imagen | CreativeML / varias | Amplia, multiples runtimes |
| FLUX.1 | no disponible | no disponible | Difusion texto-a-imagen | Apache 2.0 / no comercial segun variante | Amplia |
| Depth Anything V2 Small | no disponible | no disponible | Estimacion de profundidad | Apache 2.0 | Amplia |

La comparativa es orientativa: Jeveration Node GGUF no es directamente intercambiable con modelos de difusion porque su empaquetado y runtime son propietarios del wrapper. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Dependencia total del runtime: los archivos solo funcionan con Jeveration Node; no son compatibles con LM Studio, Ollama ni llama.cpp estandar.
- Plataforma restringida: requiere macOS, Apple Silicon, Node 26 o superior y Xcode command line tools; no hay soporte documentado para Linux o Windows.
- Idiomas soportados no documentados: se desconoce el rendimiento multilingue del componente de lenguaje y del codificador CLIP.
- Longitud de contexto no disponible: no se puede planificar su uso en conversaciones o prompts largos sin datos.
- Riesgo de alucinacion: al incorporar un LLM generativo, las respuestas conversacionales y las instrucciones de edicion pueden desviarse de la intencion del usuario.
- Sesgos: no se documentan sesgos conocidos, pero al heredar componentes de Qwen3.5-4B, CLIP y TA-TiTok es probable que arrastre sesgos de sus datos de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los componentes subyacentes (Qwen, CLIP, TA-TiTok) deben verificarse por separado.
- Escasa validacion externa: el repositorio tiene 2 descargas y 0 likes, sin benchmarks publicos ni evaluaciones independientes.
- Cuantizacion 4-bit mixta: la propia model card advierte de menor exactitud frente a la version de 8 bits.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Akbartus/Jeveration-Node-GGUF
- Modelo base Jeveration: https://huggingface.co/linlinlinlinsdada/Jeveration
- Repositorio Jeveration Node: https://github.com/akbartus/Jeveration-Node
- Depth Anything V2 Small: https://huggingface.co/depth-anything/Depth-Anything-V2-Small-hf
- Anotador HED de ControlNet: https://github.com/lllyasviel/ControlNet-v1-1-nightly/blob/main/annotator/hed/__init__.py
- Archivo 8-bit: https://huggingface.co/Akbartus/Jeveration-Node-GGUF/resolve/main/Jeveration-8bit.gguf
- Archivo 4-bit mix: https://huggingface.co/Akbartus/Jeveration-Node-GGUF/resolve/main/Jeveration-4bit-mix.gguf
