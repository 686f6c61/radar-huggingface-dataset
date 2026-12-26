# birder-project/openai_clip_vit_l14

## Resumen

`openai_clip_vit_l14` es una conversion al formato Birder CLIP del modelo CLIP ViT-L/14 original de OpenAI, publicado por el proyecto birder-project. Mantiene intactos los pesos y la arquitectura del modelo original, incluyendo tanto el codificador de imagen como el de texto y sus capas de proyeccion. El modelo tiene 427,6 millones de parametros, procesa imagenes de 224x224 y textos de hasta 77 tokens, y proyecta ambas modalidades a un espacio comun de 768 dimensiones.

Su proposito es la clasificacion de imagenes zero-shot y la recuperacion imagen-texto. Al convertir el modelo al formato que espera la libreria `birder-clip`, se facilita su carga con una API propia de birder, sin necesidad de usar el repositorio original de OpenAI. Es relevante para desarrolladores que ya utilizan el ecosistema birder o que quieren una interfaz mas sencilla para obtener embeddings normalizados de imagen y texto y calcular similitudes por coseno.

La licencia MIT permite uso comercial siempre que se respete el aviso de copyright. Conviene tener en cuenta que se trata de un modelo de vision-lenguaje clasico, no de un modelo generativo: produce similitudes y probabilidades, no texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP con codificador de imagen ViT-L/14 y codificador de texto Transformer (dual encoder) |
| Parametros totales | 427,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 77 tokens de texto; imagen de 224x224 pixeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible explicitamente; el repositorio ocupa 1,5 GB y usa PyTorch |
| Dimension de embedding | 768 |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

Se trata de un modelo CLIP de doble codificador: un ViT-L/14 para imagenes (patches de 14x14 sobre imagenes de 224x224) y un Transformer para texto con ventana de 77 tokens. Cada rama genera embeddings de 768 dimensiones que se normalizan y se comparan mediante producto escalar o similitud coseno. El checkpoint es una conversion de `openai/clip-vit-large-patch14` que conserva los pesos originales y anade las capas de proyeccion de ambas modalidades.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del conjunto de datos ni si se emplearon tecnicas de RLHF o DPO. El modelo hereda el entrenamiento original de CLIP descrito en el paper de Radford et al. (2021), basado en aprendizaje contrastivo sobre pares imagen-texto a gran escala, y el ViT de Dosovitskiy et al. (2021).

## Capacidades

- Clasificacion de imagenes zero-shot mediante prompts textuales como "a photo of a {clase}".
- Recuperacion imagen-texto y texto-imagen calculando similitud coseno entre embeddings.
- Extraccion de embeddings normalizados de imagen (768 dimensiones) y de texto (768 dimensiones).
- Codificacion de texto con tokenizador propio (`load_pretrained_tokenizer`) y ventana de 77 tokens.
- Inferencia en PyTorch con `torch.inference_mode()`.
- Transformacion de preprocesado de imagen con estadisticas RGB propias del modelo (`inference_transform`).
- No dispone de generacion de texto, razonamiento multi-paso, tool calling ni soporte de agentes.

## Casos de uso

- Clasificacion de imagenes sin entrenamiento adicional: dado un conjunto de etiquetas en texto, el modelo asigna probabilidades a cada clase usando la similitud entre el embedding de la imagen y los prompts, lo que permite categorizar fotos sin fine-tuning.
- Organizacion de bibliotecas de imagenes o activos digitales: se codifican las imagenes y las descripciones candidatas, y se ordena por similitud coseno para etiquetar o agrupar contenido.
- Busqueda semantica visual: se calculan embeddings de un corpus de imagenes y se consultan con descripciones en texto para recuperar las mas cercanas.
- Filtrado y moderacion de contenido visual: se comparan embeddings de imagen contra prompts de categorias definidas por el equipo para detectar contenido no deseado.
- Deteccion de similitud y deduplicacion de imagenes: al disponer de embeddings normalizados de 768 dimensiones, se pueden calcular distancias entre imagenes para encontrar duplicados o variantes cercanas.
- Validacion de etiquetas existentes: se compara la etiqueta textual de un registro con el embedding de su imagen para detectar anomalias o errores de catalogacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32) del orden de 1,7 GB para los 427,6 M de parametros, mas memoria de activaciones; el repositorio ocupa 1,5 GB en disco.
- Con cuantizacion no disponible en la informacion proporcionada, no se pueden dar cifras especificas de fp16, int8 o int4.
- Cabe en GPUs de consumo tipo RTX 4090, RTX 3090 o RTX 3060 de 12 GB con holgura en fp32 y en fp16.
- Tambien puede ejecutarse en CPU con PyTorch, aunque con mayor latencia.
- No se especifican opciones de despliegue como vLLM, llama.cpp, Ollama o TGI; el uso previsto es via la libreria `birder-clip` y PyTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| openai_clip_vit_l14 (este) | 427,6 M | 77 tokens de texto, 224x224 imagen | MIT | Hugging Face (birder-project) | Conversion birder de CLIP ViT-L/14 |
| openai/clip-vit-large-patch14 | 427,6 M | 77 tokens, 224x224 | MIT (segun repo original) | Hugging Face (openai) | Modelo original sin conversion a birder |
| CLIP ViT-B/32 | no disponible en la informacion | 77 tokens, 224x224 | MIT (segun repo original) | Hugging Face (openai) | Version mas pequena y rapida del mismo modelo |

La comparativa con otras alternativas fuera del ecosistema CLIP no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de sesgo: al ser una conversion de CLIP original, hereda los sesgos de los datos de entrenamiento del modelo de OpenAI, no documentados en esta ficha.
- Riesgo de alucinacion a nivel de clasificacion: el modelo siempre asigna probabilidades sobre las etiquetas del prompt, aunque ninguna sea correcta; conviene fijar umbrales de confianza.
- Limitacion de contexto: el texto se trunca a 77 tokens, por lo que prompts muy largos pierden informacion.
- La imagen se procesa a 224x224, lo que puede perder detalle en imagenes de alta resolucion.
- No se dispone de informacion sobre idiomas soportados; el comportamiento multilingue del codificador de texto no esta documentado aqui.
- Restricciones de licencia: MIT permite uso comercial con atribucion de copyright y aviso de licencia, pero no se detalla en la informacion disponible si el modelo base original impone condiciones adicionales.
- No se ha validado el rendimiento en tareas concretas en la informacion proporcionada; los resultados dependen del dominio y de la calidad de los prompts.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/birder-project/openai_clip_vit_l14
- Modelo base original: https://huggingface.co/openai/clip-vit-large-patch14
- Repositorio CLIP de OpenAI: https://github.com/openai/CLIP
- Paper ViT: https://arxiv.org/abs/2010.11929
- Paper CLIP: https://arxiv.org/abs/2103.00020
