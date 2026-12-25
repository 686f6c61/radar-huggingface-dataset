# lichtj/Eva

## Resumen

Eva es un adaptador LoRA de generacion texto-a-imagen publicado por el usuario lichtj en Hugging Face, entrenado sobre el modelo base Krea-2-Raw (krea/Krea-2-Raw). Segun la model card, reproduce un personaje creado en IA por el propio autor (a partir de Midjourney temprano y ChatGPT) como referencia artistica. No se trata de un modelo fundacional, sino de un peso diferencial que se aplica sobre el base para sesgar la generacion hacia esa identidad visual concreta.

El repositorio ocupa 0,2 GB y se distribuye en formato compatible con la libreria diffusers, con la etiqueta de plantilla `template:diffusion-lora`. No se declara licencia, idiomas, tamanos de parametros ni resultados de benchmarks. El modelo registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 25 de diciembre de 2026, por lo que su adopcion publica es practicamente nula.

Su relevancia es limitada fuera del uso personal del autor: se trata de un LoRA de personaje sin documentacion tecnica, sin prompt de instancia declarado (`instance_prompt: null`) y sin ejemplos de prompt funcionales en la model card. Para desarrolladores e investigadores solo resulta relevante como ejemplo de LoRA de personaje sobre un modelo de difusion reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion texto-a-imagen (base: Krea-2-Raw) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo texto-a-imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | repositorio diffusers (0,2 GB); formato exacto de los ficheros no disponible |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (etiquetas `lora`, `template:diffusion-lora`, `text-to-image`) pensado para cargarse junto al modelo base krea/Krea-2-Raw. No se documenta la arquitectura del backbone, el rango del LoRA, la tasa de aprendizaje, el numero de pasos, el tamano del dataset de imagenes ni la composicion del mismo. Tampoco se indica si hubo tecnicas de regularizacion, captions automaticos o uso de DreamBooth/ajuste diferencial.

La model card es minima: se limita a indicar que representa a un personaje creado por el autor en IA ("Early Midjourney and ChatGPT") y a incluir un widget con una imagen de salida de ejemplo generada en ComfyUI. El campo `instance_prompt` figura como `null`, lo que impide saber que token de activacion dispara el concepto. No hay informacion sobre datos de entrenamiento, repeticiones, mix de prompts ni evaluaciones.

## Capacidades

- Generacion de imagenes a partir de texto condicionada por el LoRA, heredando las capacidades del modelo base Krea-2-Raw.
- Reproduccion de un personaje concreto (la identidad "Eva" definida por el autor), presumiblemente con coherencia entre generaciones.
- Compatible con pipelines `diffusers` (etiqueta `diffusers`) y con flujos ComfyUI segun la imagen de ejemplo del widget.
- No dispone de capacidades de tool calling, razonamiento multi-paso, agentes, vision, audio ni modo de pensamiento, por ser un modelo de difusion texto-a-imagen.
- No se documenta soporte multilingue de prompts (el campo de idiomas figura como no disponible).

## Casos de uso

- Ilustracion de personaje para proyectos personales del autor: aplicar el LoRA sobre Krea-2-Raw para generar imagenes consistentes de "Eva" en distintas poses y escenas.
- Referencia artistica: segun la propia model card, el modelo se creo como referencia de arte, por lo que encaja en flujos de concept art con un personaje fijo.
- Generacion de variaciones estilisticas en ComfyUI: el widget del autor muestra una imagen de ComfyUI, de modo que el flujo natural es su uso en ese entorno con nodos LoRA Loader.
- Prototipado rapido de hojas de personaje para comics o narrativa visual, variando prompts de fondo y vestuario manteniendo la identidad.
- Pruebas de experimentacion con LoRA de personaje sobre un modelo base reciente: sirve como ejemplo para estudiar como se comporta un LoRA de concepto unico sobre Krea-2-Raw.
- Integracion en pipelines `diffusers` via `load_lora_weights`, util para scripts de generacion por lotes de imagenes de un mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible especificamente para el LoRA; depende por completo del modelo base Krea-2-Raw, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. Dependera del modelo base y de la precision usada.
- Encaje en GPU de consumo: no se puede confirmar sin conocer el tamano del base Krea-2-Raw. El adaptador en si ocupa aproximadamente 0,2 GB, por lo que el grueso de la VRAM lo consume el base.
- Opciones de despliegue: `diffusers` (libreria declarada) y ComfyUI (imagen de ejemplo en el widget). No se mencionan llama.cpp, Ollama, vLLM ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lichtj/Eva | LoRA texto-a-imagen | krea/Krea-2-Raw | no disponible | no disponible | Hugging Face, 0 descargas |
| LoRA de personaje tipico (DreamBooth/PEFT) | LoRA texto-a-imagen | SDXL, FLUX, etc. | no disponible | variable | amplia en Hugging Face |
| Krea-2-Raw (modelo base) | Texto-a-imagen completo | propio | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de benchmarks para establecer una comparativa cuantitativa con alternativas concretas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial ni redistribucion sin contactar con el autor.
- No hay prompt de instancia ni token de activacion documentado, lo que dificulta reproducir el personaje en produccion.
- El dataset y el proceso de entrenamiento no estan documentados; el riesgo de sesgos y de sobreajuste al conjunto del autor es desconocido.
- Al ser un LoRA sobre un base de difusion, el riesgo de artefactos, alucinaciones visuales y deriva anatomica depende del base y del peso del adaptador, que no se especifica.
- Cero descargas y cero likes: no existe validacion de la comunidad ni soporte tecnico.
- La model card cita Midjourney y ChatGPT como origen del personaje; conviene revisar restricciones derivadas de esos servicios antes de usarlo comercialmente.
- No se documentan resoluciones de entrenamiento, por lo que la calidad fuera de la resolucion esperada del base es incierta.

## Enlaces

- Hugging Face: https://huggingface.co/lichtj/Eva
- Repositorio de ficheros: https://huggingface.co/lichtj/Eva/tree/main
- Modelo base: https://huggingface.co/krea/Krea-2-Raw
