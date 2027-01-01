# Err424/Mihato-Lora

## Resumen

Mihato-Lora es un adaptador LoRA para modelos de difusion de la familia SDXL / Illustrious-XL, publicado por el usuario Err424 en Hugging Face. Su proposito es reproducir el personaje Mihato (美鸠, de la novela visual *毎日キスしてロリータ* de 夜のひつじ) en tareas de generacion de imagen anime, mediante una palabra de activacion (`mihato`) y un conjunto de etiquetas de apariencia y vestuario.

El adaptador se entreno sobre el checkpoint `waiIllustriousSDXL_v170.safetensors`, derivado de `OnomaAIResearch/Illustrious-xl-early-release-v0`, y se distribuye como ficheros safetensors en fp16 de 170 MB cada uno, con un total de 1,0 GB en el repositorio. Incluye ocho checkpoints de distintas epocas (de 2 a 14 epocas), aunque el autor recomienda el de 14 epocas / 756 pasos.

Su relevancia es limitada al ambito del personaje: no es un modelo generalista, sino un adaptador de bajo rango entrenado con solo 54 imagenes CG del juego original, con licencia `other` y restricciones explicitas de uso personal. La ficha documenta sus parametros de entrenamiento, su uso recomendado y sus limitaciones legales y tecnicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de SDXL / Illustrious-XL (red de difusion latente); dim 32, alpha 16, solo UNet |
| Parametros totales | no disponible (adaptador LoRA; ficheros de 170 MB en fp16 por checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de generacion de imagen; resolucion de entrenamiento 1024 px, buckets de 512 a 1536 con paso 64) |
| Tipos de cuantizacion | no se distribuyen versiones cuantizadas; pesos en fp16; compatibles con ComfyUI / A1111 / Forge |
| Idiomas soportados | no aplica (generacion de imagen); prompts en ingles recomendados segun los ejemplos del autor |
| Licencia | other (uso personal / privado; sin redistribucion de pesos ni uso comercial) |
| Formato de pesos | safetensors (fp16), 170 MB por checkpoint |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 16 aplicado unicamente al UNet (`--network_train_unet_only`), entrenado con kohya-ss `sd-scripts` (`sdxl_train_network.py`, commit `da4d0fe` del 5 de agosto de 2024) sobre el checkpoint `waiIllustriousSDXL_v170.safetensors`. El entrenamiento se realizo en fp16 mixed precision, con gradiente checkpointing y SDPA, resolucion 1024 con buckets (minimo 512, maximo 1536, paso 64), optimizador AdamW con learning rate 1e-4, scheduler coseno, 100 pasos de warmup, `--min_snr_gamma 5` y semilla 42.

El dataset consta de 54 imagenes CG del juego, con batch 1 y 54 pasos por epoca. Las captions se generaron por reglas: la palabra de activacion `mihato`, etiquetas de apariencia, vestuario, encuadre y expresion, mas `simple background, white background`. El plan era de 20 epocas (1080 pasos) con guardado cada 2 epocas, pero el entrenamiento se detuvo alrededor del paso 853 a peticion del trainer, por lo que el ultimo checkpoint completo, la epoca 14 (756 pasos), es el publicado como recomendado. El entrenamiento se ejecuto en una NVIDIA RTX 4060 Ti de 8 GB a aproximadamente 39 s por iteracion (unos 70 minutos por intervalo de 108 pasos).

## Capacidades

- Generacion de imagenes anime con difusion latente (SDXL / Illustrious-XL) mediante prompt de texto.
- Reproduccion del personaje Mihato mediante la palabra de activacion `mihato` combinada con etiquetas de apariencia: `1girl, solo, short hair, light orange hair, blue eyes, black hair ribbon`.
- Recreacion de hasta tres conjuntos de vestuario etiquetados en el dataset: cardigan crema con falda plaid beige, cardigan azul claro con boina negra y uniforme marinero blanco.
- Control de encuadre, expresion y fondo a traves del prompting (el autor documenta un ejemplo con plano medio, ramo de flores, fondo de tienda de flores en tonos pastel y bokeh).
- Integracion con flujos de trabajo de ComfyUI, Automatic1111 y Forge.
- No dispone de capacidades de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso: es exclusivamente un adaptador de generacion de imagen.
- No hay modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Generacion de ilustraciones de fan art del personaje en entornos privados: el adaptador reproduce rasgos concretos (pelo naranja claro corto, ojos azules, cinta negra en el pelo) a partir de la palabra de activacion, con resultados consistentes usando el checkpoint de 14 epocas.
- Creacion de conjuntos de imagenes coherentes de estilo visual para proyectos personales de narrativa visual: al conservar la identidad del personaje entre distintas poses, encuadres y vestuarios del dataset, sirve para ilustrar escenas secuenciales.
- Experimentacion con tecnicas de personalizacion en difusion: el repositorio publica ocho checkpoints intermedios (de 2 a 14 epocas), lo que permite estudiar la evolucion del sobreajuste y del parecido del personaje frente al numero de pasos.
- Pruebas de compatibilidad y despliegue en interfaces de usuario: los ficheros safetensors son directamente cargables en ComfyUI, A1111 y Forge, por lo que resulta util para validar pipelines de inferencia SDXL con LoRAs de tercera parte.
- Evaluacion comparativa de checkpoints base Illustrious-XL: el autor indica que se entreno contra `waiIllustriousSDXL_v170`, de modo que sirve como referencia para medir como afecta el checkpoint base al parecido del personaje.
- Investigacion sobre conjuntos de datos pequeños en ajuste fino de difusion: documenta un caso real de entrenamiento con 54 imagenes y captions generadas por reglas, con hiperparametros completos reproduciblea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 170 MB en fp16 por checkpoint; el requisito dominante es la VRAM del checkpoint base SDXL / Illustrious-XL completo, que no se distribuye en este repositorio.
- No se han proporcionado cifras de VRAM para inferencia con el modelo base. Como referencia general de la familia SDXL, la generacion a 1024 px exige del orden de 8-12 GB en fp16, aunque esa cifra no aparece en la model card.
- GPU de entrenamiento documentada: NVIDIA RTX 4060 Ti de 8 GB, con gradiente checkpointing, SDPA y buckets, a unos 39 s por iteracion.
- El autor valida compatibilidad con ComfyUI, Automatic1111 y Forge como entornos de inferencia.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de difusion.
- No se proporcionan latencias ni throughput de inferencia; los ejemplos publicados son imagenes 3:2 en 4K generadas con `Mihato.safetensors` a peso 0.9 sobre `waiIllustriousSDXL_v170`.

## Comparativa con modelos similares

No se han proporcionado modelos comparables en la informacion disponible. Como referencia indirecta, los modelos base citados en la model card son:

| Modelo | Tipo | Relacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `OnomaAIResearch/Illustrious-xl-early-release-v0` | Checkpoint SDXL base | Modelo base declarado en los metadatos | no disponible en la informacion | Hugging Face |
| `waiIllustriousSDXL_v170.safetensors` | Checkpoint Illustrious-XL | Base recomendada y usada en el entrenamiento | no incluido en el repositorio | No incluido en este repositorio |
| Err424/Mihato-Lora | LoRA de personaje | Objeto de esta ficha | other (uso personal) | Hugging Face |

## Limitaciones y advertencias

- Licencia `other` con restriccion explicita: uso personal o privado unicamente; prohibido el uso comercial y la redistribucion de los pesos. El autor advierte de que el repositorio se retirara si lo solicita el titular de derechos.
- Datos de entrenamiento sujetos a derechos de terceros: las 54 imagenes CG pertenecen al juego *毎日キスしてロリータ* de 夜のひつじ; no se redistribuyen en el repositorio.
- El checkpoint `Mihato.safetensors` fue entrenado con un numero reducido de imagenes (54), lo que limita la generalizacion a poses, angulos y vestuarios no vistos; el propio autor califica los checkpoints de 2 a 8 epocas como infraentrenados o con parecido debil.
- No hay pesos de CLIP entrenados (entrenamiento solo en UNet): la fuerza de CLIP debe igualarse a la del UNet, de lo contrario el adaptador no aplica correctamente.
- El autor recomienda peso 0.9 (rango 0.8-1.0) y advierte de que un peso superior puede hacer que el parecido al personaje se imponga sobre otros elementos del prompt.
- El repositorio no contiene imagenes explicitas en los ficheros publicados, pero la tematica del personaje procede de una novela visual con contenido sensible; conviene revisar las implicaciones eticas y legales de su uso.
- No hay informacion sobre sesgos, tasas de alucinacion visual o comportamiento fuera del dominio anime, por lo que no pueden evaluarse.
- Los estados de entrenamiento (`*-state`) no se han subido al repositorio, lo que impide reanudar el entrenamiento desde la epoca 14.

## Enlaces

- Hugging Face: https://huggingface.co/Err424/Mihato-Lora
- Modelo base (metadatos): https://huggingface.co/OnomaAIResearch/Illustrious-xl-early-release-v0
- Repositorio de entrenamiento kohya-ss `sd-scripts`: https://github.com/kohya-ss/sd-scripts
- No se han encontrado en la busqueda web otros enlaces (paper, blog, demo o repositorio) en la informacion disponible.
