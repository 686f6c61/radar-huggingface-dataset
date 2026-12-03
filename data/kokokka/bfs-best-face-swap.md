# Kokokka/BFS-Best-Face-Swap

## Resumen

BFS (Best Face Swap) es una colección de adaptadores LoRA para modelos de difusión orientados a la edición de imágenes, especializada en el reemplazo de cara, cabeza y cuerpo (face swap, head swap y body swap). Lo desarrolla el usuario Kokokka y se distribuye bajo licencia MIT. No se trata de un modelo base autónomo, sino de un conjunto de pesos LoRA que se aplican sobre distintos modelos de imagen: Qwen Image 2.1, Qwen Image Edit 2509/2511, FLUX.2 Klein (4B y 9B), Krea 2 y, de forma experimental, LTX-2.

El problema que resuelve es el de transferir la identidad facial o corporal de una imagen de referencia a otra imagen objetivo manteniendo la coherencia del resultado. Cada release tiene su propio contrato de modelo base, orden de entradas, prompt y flujo de trabajo en ComfyUI, lo que lo convierte en un recurso muy orientado a pipelines de edición de imagen más que a un modelo de propósito general. El repositorio ocupa 13,3 GB e incluye pesos en formato safetensors, workflows de ComfyUI y guías por familia de modelo.

Es relevante ahora porque la edición de identidad en imágenes generativas es una de las tareas con más demanda práctica (postproducción, contenido, prototipado), y BFS ofrece variantes específicas para modelos recientes como Qwen Image 2.1 y FLUX.2 Klein, incluyendo una modalidad de body swap selectivo para escenas con varias personas. La información disponible no detalla arquitectura interna ni datos de entrenamiento, por lo que muchos parámetros técnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre modelos de difusión de imagen; arquitectura del modelo base no disponible |
| Parametros totales | no disponible (depende del modelo base; el repo pesa 13,3 GB en total) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; la entrada se define por resolución y número de imágenes de referencia) |
| Tipos de cuantizacion | pesos en safetensors; variantes fp16 y fp32 en algunos releases de Qwen Edit 2511; variantes fp8 solo en los modelos base FLUX.2 Klein referenciados |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

BFS no es un modelo monolítico sino una familia de LoRAs entrenadas por separado para cada modelo base. Los adaptadores se aplican sobre modelos de difusión de imagen (Qwen Image 2.1, Qwen Image Edit 2509/2511, FLUX.2 Klein, Krea 2 y LTX-2 experimental) mediante la librería diffusers o ComfyUI. La model card no especifica la arquitectura interna de los LoRAs (rango, capas objetivo) salvo en algunos nombres de archivo que indican rank 16, rank 32 o rank 128 en releases concretos de FLUX.2 Klein y Qwen Edit 2511.

No se dispone de información sobre el dataset de entrenamiento, el número de imágenes, el proceso de anotación ni si hubo etapas de refinamiento tipo RLHF o DPO (poco habituales en LoRAs de difusión). La innovación destacable es la especialización por tarea y por modelo base: head swap, body swap y body swap selectivo mediante marca magenta, este último pensado para reemplazar solo a la persona marcada en fotos de grupo. El orden de entradas varía entre releases (algunos usan primero el cuerpo y después la cara de referencia), lo que exige seguir la guía de cada versión.

## Capacidades

- Reemplazo de cara (face swap) entre una imagen de referencia y una imagen objetivo.
- Reemplazo de cabeza (head swap) con distintas versiones (V1 a V5 según familia de modelo).
- Reemplazo de cuerpo (body swap) completo sobre Qwen Image 2.1 y Krea 2.
- Body swap selectivo mediante marca magenta para sustituir solo a una persona en escenas con varias.
- Edición de imagen guiada por prompt en los flujos de Qwen Image Edit 2509/2511.
- Integración con ComfyUI mediante workflows JSON incluidos en el repositorio.
- Compatibilidad con múltiples modelos base: Qwen Image 2.1, Qwen Image Edit 2509/2511, FLUX.2 Klein 4B/9B, Krea 2 y LTX-2 experimental.
- Ajuste de intensidad del LoRA (recomendado empezar en 1.0 y ajustar según modelo base, resolución e imagen de referencia).
- No se documentan capacidades de tool calling, agentes, texto, audio ni razonamiento multi-paso; es un modelo exclusivamente de imagen.

## Casos de uso

- Postproducción fotográfica: sustituir la cara de un sujeto por otra referencia manteniendo iluminación y encuadre, usando el LoRA de head swap sobre Qwen Image 2.1 con el workflow incluido en ComfyUI.
- Creación de avatares consistentes: generar variaciones de un mismo personaje aplicando el LoRA de body swap sobre distintas imágenes base para conservar identidad entre tomas.
- Edición de fotos de grupo: emplear el body swap selectivo con marca magenta para reemplazar únicamente a una persona sin alterar al resto de la escena.
- Prototipado de contenido audiovisual: usar la variante experimental LTX-2 para probar reemplazo de cabeza en flujos de vídeo antes de comprometerse con un pipeline de producción.
- Integración en pipelines de ComfyUI: automatizar tareas de edición de identidad cargando los workflows JSON del repositorio y encadenando el LoRA con el modelo base correspondiente.
- Investigación en edición de imagen: comparar el comportamiento de un mismo LoRA de head swap sobre Qwen Image 2.1, FLUX.2 Klein y Krea 2 para estudiar diferencias de fidelidad entre modelos base.
- Pruebas de concepto con FLUX.2 Klein 4B: desplegar el LoRA en un modelo base pequeño (4B) para iterar rápido en local antes de escalar a variantes de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base. Los LoRAs añaden poca VRAM sobre el modelo base, pero Qwen Image 2.1 y FLUX.2 Klein 9B requieren GPUs de gama alta.
- GPU recomendadas: no especificadas en la model card; por el tamaño de los modelos base, se esperan A100, H100 o RTX 4090 para las variantes de 9B, y GPUs consumer de gama media para FLUX.2 Klein 4B.
- Cabe en GPU consumer: probablemente para FLUX.2 Klein 4B y variantes fp8; no confirmado para Qwen Image 2.1 ni para las variantes de 9B.
- Opciones de despliegue: ComfyUI (workflows incluidos) y diffusers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de imagen.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Modelos base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BFS (Best Face Swap) | Colección de LoRAs de face/head/body swap | Qwen Image 2.1, Qwen Edit 2509/2511, FLUX.2 Klein, Krea 2, LTX-2 | no aplica | MIT | Hugging Face, 1629 descargas |
| Alternativas de face swap | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar el modelo base correcto para cada LoRA; usar un LoRA con un modelo base distinto puede degradar o romper el resultado.
- El orden de las imágenes de entrada varía entre releases (algunos usan cuerpo primero y cara después); ignorarlo produce resultados incorrectos.
- Solo se declara soporte de idioma inglés en los metadatos.
- Riesgo de alucinación y artefactos propio de los modelos de difusión: la model card advierte que los ejemplos son demostraciones y no garantizan resultados idénticos en cada imagen.
- Uso ético: el autor prohíbe explícitamente usar o compartir resultados con figuras públicas o personas sin consentimiento.
- La licencia MIT cubre los pesos LoRA, pero el uso comercial debe verificar además las licencias de los modelos base (Qwen, FLUX.2, Krea), que pueden tener restricciones propias.
- Algunas variantes (LTX-2) se marcan como experimentales y no deben considerarse estables para producción.
- No se documentan sesgos específicos ni métricas de fidelidad de identidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kokokka/BFS-Best-Face-Swap
- Guía Qwen Image 2.1 (head): docs/qwen-image-2.1.md
- Guía Qwen Image 2.1 (body swap): docs/qwen-image-2.1-body.md
- Guía Qwen Image 2.1 (body swap selectivo): docs/qwen-image-2.1-body-selective.md
- Guía Qwen Image Edit 2509/2511: docs/qwen-image-edit.md
- Guía FLUX.2 Klein: docs/flux-2-klein.md
- Guía Krea 2: docs/krea-2.md
- Guía LTX-2 experimental: docs/ltx-2.md
- Modelo base Qwen Image 2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Modelo base Qwen Image Edit 2511: https://huggingface.co/Qwen/Qwen-Image-Edit-2511
- Modelo base FLUX.2 Klein 9B: https://huggingface.co/black-forest-labs/FLUX.2-klein-9B
- Modelo base FLUX.2 Klein 4B: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base Krea 2 Raw: https://huggingface.co/krea/Krea-2-Raw
