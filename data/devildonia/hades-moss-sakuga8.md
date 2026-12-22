# DeVilDoNia/HaDeS-MOSS-Sakuga8

## Resumen

HaDeS MOSS Sakuga8 v2.0 es un modelo de difusion de texto a imagen especializado en anime e ilustracion, publicado por DeVilDoNia y disenado para funcionar en ComfyUI con un unico archivo safetensors en BF16. Parte de MossYume v0.1 de duongve, un finetune anime de MOSS-Image-Base, y anade influencias de estilo mediante la fusion de cinco LoRA, entre ellas una LoRA turbo propia que permite generar imagenes en solo 8 pasos sin necesidad de cargar LoRA adicionales.

El modelo esta pensado para usuarios de ComfyUI que quieren un flujo de text-to-image rapido y de calidad para estilos anime, ilustracion y comic, con una sola carga de pesos y sin dependencias de LoRA externas. La version 2.0 incrementa la nitidez de lineas y la saturacion de color respecto a la 1.0, segun una prueba ciega del autor en la que la 2.0 fue preferida en 25 de 30 prompts.

Es relevante ahora porque consolida en un solo archivo el modelo base, el LoRA turbo de 8 pasos y varias LoRA de estilo, simplificando el despliegue en pipelines de generacion de imagen con requisitos de latencia bajos. El repo ocupa 29,7 GB e incluye tambien los archivos de la version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (MOSS-Image) con text encoder Qwen3.5 9B y VAE Flux2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (archivo principal); v1.0 incluye BF16, int8 ConvRot y HMS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion para generacion de imagen a partir de texto, derivado de MOSS-Image-Base a traves de MossYume v0.1 (finetune anime en BF16). La construccion de la version 2.0 parte de MossYume v0.1 y aplica cinco LoRA con distintas intensidades: Turbo Faithful 8-steps v0.1 (fuerza 1,00, propia, responsable de los 8 pasos), QwenLook Base (0,60, propia, no publicada por separado), Hassaku MOSS v0.1 de Ikena (0,70, extraida como LoRA de rango 128 respecto a MOSS-Image-Base), una LoRA de estilo de ilustracion (0,60, propia, no publicada) y MOSS-Image-heal de KBlueLeaf (0,20, extraida como LoRA de rango 256). La fusion se guarda con MOSS Model Saver en BF16 con redondeo estocastico.

El archivo principal pesa 10,16 GB (9,47 GiB) y contiene unicamente el modelo de difusion; el text encoder (qwen3.5_9b_int8_convrot.safetensors, tipo moss_image) y el VAE (flux2-vae.safetensors) se cargan por separado desde Comfy-Org/MOSS-Image. El modelo esta optimizado para 8 pasos de muestreo, con CFG en torno a 3,5-4 y flow shift 5 por defecto (9 en la prueba ciega). No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el dataset empleado.

## Capacidades

- Generacion de texto a imagen en estilos anime e ilustracion, con soporte de estilos como ligne claire, maki-e lacquer y scratchboard.
- Generacion en 8 pasos gracias al LoRA turbo integrado, sin necesidad de cargar LoRA turbo adicional.
- Resolucion de trabajo de al menos 2720 x 1536 (segun el workflow de ejemplo) y 1152 x 1536 en la prueba ciega.
- Renderizado de texto y rotulacion dentro de la imagen (el autor indica que el lettering fue dibujado por el modelo).
- Prompt negativo soportado (calidad, artefactos JPEG, estilos fotorrealistas).
- Integracion con ComfyUI mediante Load Diffusion Model o MOSS Loader de HaDeS MOSS Suite.
- No dispone de capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio, al ser un modelo de difusion text-to-image.

## Casos de uso

- Generacion rapida de ilustraciones anime en ComfyUI: con 8 pasos y CFG 3,5-4 el modelo produce una imagen en unos 10 segundos en una RTX 5090, adecuado para iteracion creativa de alto volumen.
- Produccion de portadas y posters ilustrados: el modelo maneja composiciones complejas con multiples elementos (personajes, arquitectura, texto) como muestra el poster de ejemplo a 2720 x 1536.
- Creacion de arte de estilo comic europeo (ligne claire): util para proyectos editoriales que requieren un lenguaje visual limpio y de lineas definidas.
- Ilustracion de estilo japones tradicional (maki-e, lacquer): aplicable a material promocional o editorial con estetica nipona.
- Generacion de arte en blanco y negro tipo scratchboard: para portadas, carteles o piezas graficas de alto contraste.
- Prototipado de escenas para animacion o storyboard: la velocidad de 8 pasos permite generar variantes de una escena con la misma semilla y comparar resultados.
- Flujos de trabajo automatizados en ComfyUI con la suite HaDeS MOSS: el workflow JSON incluido permite integrar la generacion en pipelines repetibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo de difusion. El autor si publica una comparacion interna entre v1.0 y v2.0:

| Metrica | v1.0 | v2.0 |
|---|---:|---:|
| Voto ciego (30 prompts) | 5 | 25 |
| Prompts en frase (15) | 2 | 13 |
| Prompts en tags (15) | 3 | 12 |
| Checklist (6 items por prompt) | 177 / 180 | 172 / 180 |
| Nitidez (varianza laplaciana mediana) | 431 | 778 |
| Color (croma media) | 21,3 | 24,6 |
| Sombras aplastadas | 1,6 % | 4,2 % |
| Segundos por imagen | 10,5 | 9,9 |

La prueba se realizo con 30 prompts nuevos, una semilla por prompt, 1152 x 1536, 8 pasos, CFG 3,5, er_sde / simple, flow shift 9, en una RTX 5090.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el archivo de difusion en BF16 ocupa 10,16 GB, a lo que hay que sumar el text encoder Qwen3.5 9B en int8 y el VAE Flux2, por lo que se requiere una GPU con al menos 16-24 GB de VRAM para cargar todo en memoria.
- GPU recomendadas: RTX 5090 (el autor reporta unos 40 s para una imagen de 2720 x 1536 en el workflow de ejemplo y unos 10 s por imagen a 1152 x 1536). No se han publicado mediciones en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, en tarjetas de gama alta con 24 GB o mas (por ejemplo RTX 4090 o RTX 5090); no se confirma su funcionamiento en tarjetas de 8-12 GB.
- Opciones de despliegue: ComfyUI (Load Diffusion Model o MOSS Loader de HaDeS MOSS Suite), con text encoder y VAE separados de Comfy-Org/MOSS-Image. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 s por imagen a 1152 x 1536 con er_sde en RTX 5090; el sampler heun ejecuta el modelo unas dos veces por paso, por lo que tarda aproximadamente el doble que er_sde con el mismo numero de pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| HaDeS MOSS Sakuga8 v2.0 | Difusion MOSS-Image, merge de LoRA | 8 | Apache 2.0 | Hugging Face (DeVilDoNia) |
| MossYume v0.1 | Difusion MOSS-Image, finetune anime | no disponible | no disponible | Hugging Face (duongve) |
| HaDeS MOSS Sakuga8 v1.0 | Difusion MOSS-Image, merge de LoRA | 8 | Apache 2.0 | Hugging Face (mismo repo) |
| Hassaku MOSS v0.1 | Difusion MOSS-Image | no disponible | no disponible | Civitai (Ikena) |

No se dispone de datos comparativos de parametros, contexto ni rendimiento frente a alternativas fuera del ecosistema MOSS-Image.

## Limitaciones y advertencias

- La evaluacion de v2.0 frente a v1.0 la realizo un unico votante con una semilla por prompt, por lo que los resultados no son estadisticamente concluyentes.
- El modelo puede anadir texto pequeno no solicitado en la imagen.
- v2.0 pierde algunos items de checklist respecto a v1.0 (172/180 frente a 177/180) y presenta mas sombras aplastadas (4,2 % frente a 1,6 %).
- Algunos estilos que v1.0 conocia podrian haberse perdido; el autor indica que no se ha medido.
- No se deben cargar LoRA turbo adicionales al muestrear, porque el archivo ya incorpora una.
- No se dispone de informacion sobre sesgos, idiomas soportados ni comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base MossYume v0.1 y las LoRA de terceros (Hassaku MOSS, MOSS-Image-heal) tienen condiciones propias que no se detallan en la informacion disponible.
- El repo incluye archivos de v1.0 (BF16, int8 ConvRot, HMS); hay que seleccionar el archivo correcto para v2.0.
- No se han publicado datos de entrenamiento ni de composicion del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Sakuga8
- Modelo base MossYume v0.1: https://huggingface.co/duongve/MossYume
- Text encoder y VAE (Comfy-Org/MOSS-Image): https://huggingface.co/Comfy-Org/MOSS-Image
- LoRA turbo propia: https://huggingface.co/DeVilDoNia/HaDeS-MOSS-Turbo
- Hassaku MOSS v0.1 (Civitai): https://civitai.com/models/3042737
- MOSS-Image-heal: https://huggingface.co/KBlueLeaf/MOSS-Image-heal
- Suite de nodos HaDeS MOSS: https://github.com/Devildonia/HaDeS-MOSS-Suite
- Resultados de la comparativa (referencia parcial): https://github.com/ (enlace truncado en la model card)
