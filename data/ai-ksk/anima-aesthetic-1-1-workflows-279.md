# AI-KSK/anima-aesthetic-1-1-workflows-279

## Resumen

AI-KSK/anima-aesthetic-1-1-workflows-279 no es un modelo de lenguaje en sentido estricto, sino un repositorio de grafos de ComfyUI (archivos JSON) asociados al modelo de generación de imágenes Anima Aesthetic 1.1, orientado a ilustración de estilo anime. El autor, AI-KSK, publica diez flujos de trabajo que cubren text-to-image, image-to-image, ControlNet, muestreo acelerado DMDX a cuatro pasos, renderizado en tres etapas, upscaling por teselas y reparación de caras y manos, además de pruebas con LoRAs Anima-Edit. El repositorio no incluye pesos del modelo ni LoRAs: solo los JSON y las imágenes de portada.

El interés de esta publicación es práctico: sirve como recetario reproducible para quienes ya trabajan con Anima Aesthetic 1.1 en ComfyUI y quieren atajar la configuración de pipelines complejos (ControlNet, upscaling por mosaicos, refinado facial). No aporta arquitectura, datos de entrenamiento ni evaluación de capacidades propias, porque el artefacto distribuido es un conjunto de grafos de nodos, no un checkpoint.

Dado que el tamaño del repositorio es de 0,0 GB y no hay pipeline declarado ni métricas publicadas, cualquier evaluación de rendimiento debe remitirse al modelo base Anima Aesthetic 1.1, cuyas especificaciones no figuran en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio contiene grafos ComfyUI, no pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según metadatos del repo) |
| Licencia | other |
| Formato de pesos | JSON (grafos ComfyUI); no se distribuyen safetensors, GGUF ni checkpoints |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Su contenido son diez archivos JSON de ComfyUI, cada uno con un grafo de nodos distinto: desde 17 nodos en el flujo básico de text-to-image hasta 60 nodos en el pipeline de text-to-image con ControlNet y reparación de cara y manos. Los flujos incluyen variantes de muestreo DMDX a cuatro pasos (19 nodos), renderizado en tres etapas (26 nodos), upscaling por teselas (45 nodos) y pruebas de LoRAs Anima-Edit con métodos IC (52 nodos).

No se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, porque el objeto publicado no es un modelo generativo entrenado por el autor, sino una colección de configuraciones de inferencia para el modelo Anima Aesthetic 1.1 y LoRAs de terceros. La model card indica explícitamente que los archivos JSON se distribuyen sin modificar y que los pesos y LoRAs de terceros conservan sus propias licencias.

## Capacidades

- Generación de imágenes text-to-image mediante grafos de ComfyUI para el modelo Anima Aesthetic 1.1, con estilo orientado a anime.
- Image-to-image con ControlNet para control preciso de composición y estructura.
- Muestreo acelerado DMDX en cuatro pasos, pensado para reducir el coste de inferencia.
- Renderizado en tres etapas para calidad progresiva.
- Upscaling por teselas (tiled upscale) y ampliación a 1,5x.
- Reparación de caras y manos en pipelines de imagen y de texto.
- Pruebas de integración con LoRAs Anima-Edit y métodos de control IC.
- No incluye capacidades de texto, razonamiento, código, tool calling, agentes ni audio.

## Casos de uso

- Prototipado rápido de ilustración anime: el flujo de text-to-image de 17 nodos permite generar imágenes de prueba con el modelo base sin construir el grafo desde cero, útil para validar prompts y semillas antes de invertir en pipelines más costosos.
- Control de composición en encargos de ilustración: el grafo con ControlNet (32 nodos) permite fijar poses y siluetas a partir de una imagen de referencia, lo que resulta adecuado para ilustradores que necesitan consistencia entre boceto y render final.
- Iteración con presupuesto de cómputo ajustado: la variante DMDX de cuatro pasos reduce el número de evaluaciones del modelo por imagen, apropiada para sesiones de exploración masiva de variaciones o para hardware de gama media.
- Producción de imágenes en alta resolución: el flujo de upscaling por teselas (45 nodos) permite ampliar ilustraciones por regiones, útil para láminas, portadas o material imprimible donde el detalle local importa.
- Retoque de retratos generados: los grafos de reparación de caras y manos corrigen los artefactos típicos de la generación anime en extremidades y rostros, un paso habitual en la cadena de posproducción.
- Evaluación de LoRAs de edición: el flujo de pruebas Anima-Edit con métodos IC (52 nodos) sirve para comparar el efecto de distintas LoRAs sobre una misma imagen base antes de adoptarlas en un pipeline estable.
- Reproducción de tutoriales: los enlaces a vídeos en YouTube y Bilibili y a los espejos en Civitai y ModelScope permiten reconstruir el entorno del autor paso a paso, útil para formación de equipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base Anima Aesthetic 1.1 y de las LoRAs empleadas, cuyos pesos no se incluyen en el repositorio.
- GPU recomendadas: no disponible por parte del autor; el uso de ComfyUI con ControlNet y upscaling por teselas sugiere GPUs con memoria suficiente para el checkpoint base y los modelos auxiliares, pero no se aportan cifras.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: ComfyUI como entorno principal; los grafos también se publican en RunningHub como servicio alojado con código de invitación.
- Latencia y throughput: no disponibles; el flujo DMDX de cuatro pasos está diseñado para reducir pasos de muestreo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AI-KSK/anima-aesthetic-1-1-workflows-279 | Grafos ComfyUI (JSON) | no aplica | no aplica | other | Hugging Face, ModelScope, Civitai, RunningHub |
| Anima Aesthetic 1.1 (modelo base) | Checkpoint de generación de imágenes | no disponible | no disponible | no disponible | referenciado, no incluido en este repo |
| Repositorios de workflows ComfyUI de terceros | Grafos JSON | no aplica | no aplica | variable | Hugging Face, Civitai |

La comparación con modelos de lenguaje no procede: este repositorio no compite en la categoría de LLM ni de modelos generativos entrenados, sino en la de recursos de configuración para ComfyUI. Frente a otros repositorios de workflows, su valor diferencial es la cobertura de diez pipelines concretos con espejos verificados y tutoriales en vídeo.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni LoRAs; sin el checkpoint Anima Aesthetic 1.1 y las LoRAs correspondientes, los grafos no son ejecutables.
- La licencia "other" no especifica condiciones de uso comercial; debe consultarse la licencia del modelo base y de cada LoRA de terceros antes de desplegar en producción.
- Los resultados dependen del prompt, la semilla y la configuración del sampler, según advierte el propio autor; no hay garantía de reproducibilidad entre entornos.
- Los enlaces a RunningHub incluyen códigos de invitación que pueden beneficiar económicamente al autor; la model card también incluye un enlace de afiliado a la plataforma 88API.
- El repositorio está etiquetado únicamente en inglés y no documenta sesgos del modelo base ni riesgos de contenido generado.
- No se aportan métricas de calidad, tiempos de inferencia ni comparaciones cuantitativas con otros pipelines, lo que limita la evaluación objetiva.
- La fecha de creación del repositorio (2026-11-07) y la de actualización (2026-12-10) figuran en los metadatos; conviene verificar su vigencia antes de reutilizar los grafos con versiones posteriores de ComfyUI.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AI-KSK/anima-aesthetic-1-1-workflows-279
- Tutorial en YouTube: https://youtu.be/ShiAjBa8EXc
- Tutorial en Bilibili: https://www.bilibili.com/video/BV1xJKB6vEfp/
- Espejo en ModelScope: https://modelscope.cn/models/Sunjian520/anima-aesthetic-1-1-workflows-279
- Civitai, upscale 1.5x: https://civitai.com/models/3040551
- Civitai, ControlNet: https://civitai.com/models/3040552
- Civitai, DMDX 4 pasos: https://civitai.com/models/3040554
- Civitai, render en tres etapas: https://civitai.com/models/3040555
- Civitai, tiled upscale: https://civitai.com/models/3040556
- Civitai, image-to-image con ControlNet y reparación: https://civitai.com/models/3040558
- Civitai, image-to-image: https://civitai.com/models/3040559
- Civitai, text-to-image con ControlNet y reparación: https://civitai.com/models/3040560
- Civitai, text-to-image base: https://civitai.com/models/3040561
- Civitai, pruebas de LoRA Anima-Edit: https://civitai.com/models/3040562
- RunningHub, upscale 1.5x: https://www.runninghub.ai/post/2078721287299805186?inviteCode=rh-v1111
- RunningHub, image-to-image: https://www.runninghub.ai/post/2078721264412741633?inviteCode=rh-v1111
- RunningHub, render en tres etapas: https://www.runninghub.ai/post/2078721272133029889?inviteCode=rh-v1111
- RunningHub, pruebas de LoRA e IC: https://www.runninghub.ai/post/2078721128689258497?inviteCode=rh-v1111
- RunningHub, texto con control y reparación: https://www.runninghub.ai/post/2078374939884212225?inviteCode=rh-v1111
- RunningHub, imagen con control y reparación: https://www.runninghub.ai/post/2078374948430950401?inviteCode=rh-v1111
- RunningHub, text-to-image: https://www.runninghub.ai/post/2078374989396717570?inviteCode=rh-v1111
- RunningHub, DMDX cuatro pasos: https://www.runninghub.ai/post/2078374958207700993?inviteCode=rh-v1111
- RunningHub, tiled upscale: https://www.runninghub.ai/post/2078374969167417346?inviteCode=rh-v1111
- RunningHub, ControlNet: https://www.runninghub.ai/post/2078374978801905666?inviteCode=rh-v1111
- Materiales complementarios del autor: https://pan.quark.cn/s/f2b25509534c
- Plataforma 88API (enlace de afiliado): https://88api.ai/sign-up?aff=usx3
