# houyuanchen/MT-Forcing

## Resumen

MT-Forcing es un modelo de edición de imágenes multi-turno desarrollado por houyuanchen (con el repositorio de inferencia en la organización houyuanchen111). Resuelve un problema concreto de los editores de imagen generativos: la degradación acumulativa a lo largo de ediciones sucesivas. En lugar de tratar cada edición como una operación independiente, MT-Forcing entrena al editor sobre secuencias de sus propias salidas, de modo que el modelo aprende a preservar tanto la calidad visual como las ediciones anteriores mientras aplica una nueva instrucción.

Técnicamente, el método se aplica sobre la arquitectura SenseNova U1.5 8B MoT (Mixture of Transformers), un modelo de 17.532.854.464 parámetros (aproximadamente 17,5 mil millones) distribuido en formato safetensors con pesos BF16. El checkpoint principal ocupa 35,07 GB y el repositorio completo 229,9 GB, e incluye variantes para inferencia en Python y para ComfyUI, además de un modelo auxiliar de expansión de prompts (MT-Forcing-Prompt-Enhancer).

Su relevancia actual radica en que aborda el caso de uso realista de la edición iterativa —refinar una imagen a lo largo de varias instrucciones— sin que se acumulen artefactos ni se alteren regiones fuera del cambio solicitado. La licencia Apache 2.0 facilita su integración tanto en investigación como en productos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SenseNova U1.5 8B MoT (Mixture of Transformers) |
| Parámetros totales | 17.532.854.464 (~17,5 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (checkpoints publicados); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (las instrucciones de edición se recomienda expandirlas a inglés mediante el Prompt Enhancer) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

MT-Forcing se construye sobre SenseNova U1.5 8B MoT, una arquitectura de tipo Mixture of Transformers. El núcleo del método es el entrenamiento sobre secuencias de salidas propias del modelo: en cada turno, un modelo profesor aplica todas las instrucciones acumuladas hasta ese momento sobre la imagen original en una sola pasada, generando una referencia de calidad visual. El editor aprende así a igualar esa referencia mientras conserva los cambios de turnos anteriores, apoyándose también en secuencias de edición de referencia para preservar ediciones previas.

El resultado es un editor que mitiga la deriva acumulativa (drift), la aparición de artefactos y la pérdida de detalle fino, y que restringe las modificaciones a la región solicitada sin alterar zonas ajenas al cambio. El release aplica el método al checkpoint SenseNova U1.5 8B MoT; la model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Edición de imágenes multi-turno: aplica secuencias de instrucciones sucesivas sobre una misma imagen manteniendo coherencia entre turnos.
- Preservación de ediciones previas: conserva los cambios realizados en turnos anteriores en lugar de sobrescribirlos o perderlos.
- Preservación de regiones fuera de la edición: limita las modificaciones a la zona solicitada.
- Edición guiada por instrucciones en lenguaje natural (image-to-image).
- Expansión de prompts: el modelo auxiliar MT-Forcing-Prompt-Enhancer (basado en Qwen3_5ForConditionalGeneration) transforma instrucciones cortas en prompts de edición detallados en inglés, indicando qué cambiar y qué preservar.
- Soporte de edición de punto de vista: el Prompt Enhancer contempla instrucciones de órbita de cámara (dirección, ángulo, encuadre, oclusiones).
- Integración con ComfyUI mediante checkpoint específico.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso textual, visión general, audio ni modo thinking.

## Casos de uso

- Refinamiento iterativo de imágenes de producto: un diseñador parte de una foto de una taza y aplica cambios sucesivos ("cambia el color a azul", "añade rayas blancas finas"); MT-Forcing mantiene el color y las rayas de turnos anteriores sin degradarlos, algo crítico en catálogos de e-commerce.
- Edición conversacional en herramientas de diseño: integrar el modelo en un editor donde el usuario encadena instrucciones y espera que cada paso respete los anteriores, usando el Prompt Enhancer para convertir peticiones breves en descripciones precisas.
- Flujos de posproducción fotográfica: aplicar ajustes acumulativos (color, textura, detalles) sobre una imagen base sin que se acumulen artefactos tras varias rondas, gracias al entrenamiento sobre secuencias de salidas propias.
- Cambios de punto de vista controlados: generar órbitas de cámara alrededor de una escena estática siguiendo dirección y ángulo solicitados, útil para visualización de productos o escenas 3D simuladas.
- Prototipado rápido en ComfyUI: usar el checkpoint específico de ComfyUI en `ComfyUI/models/checkpoints/` para incorporar edición multi-turno en pipelines de nodos existentes sin escribir código.
- Generación de variaciones controladas para marketing: producir versiones sucesivas de una creatividad (cambios de color, añadidos gráficos) preservando la identidad visual y el layout originales.
- Investigación en edición generativa: servir como referencia reproducible del método MT-Forcing sobre SenseNova U1.5 para experimentos de mitigación de drift en edición iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos BF16 ocupan 35,07 GB, por lo que se necesita al menos ~36-40 GB de VRAM para cargar el checkpoint completo en BF16 sin cuantizar.
- GPU recomendadas: A100 (40/80 GB), H100, o GPUs con 48 GB o más para BF16. La model card exige una GPU NVIDIA con CUDA.
- GPU de consumo: no cabe en GPUs consumer de 24 GB (RTX 4090, 3090) en BF16 sin cuantización; no se publican cuantizaciones alternativas en la información disponible.
- Opciones de despliegue: inferencia en Python mediante el repositorio de inferencia (Python 3.11.13, CUDA), e integración en ComfyUI con el checkpoint dedicado. No se documentan soportes de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de edición de imágenes multi-turno.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al ser un modelo de edición de imágenes, puede heredar sesgos del dataset de entrenamiento de SenseNova U1.5, no detallado en la información disponible.
- Riesgo de alucinación visual: como todo editor generativo, puede introducir o modificar detalles no solicitados; el método MT-Forcing mitiga la deriva, pero no la elimina por completo.
- Idiomas: no se especifican idiomas soportados; el Prompt Enhancer devuelve prompts en inglés, por lo que se recomienda trabajar en ese idioma.
- Requisitos de hardware elevados: BF16 de ~35 GB exige GPUs profesionales; no hay cuantizaciones publicadas para GPUs de consumo.
- Dependencia de la arquitectura base: requiere los directorios de arquitectura U1.5 y el tokenizador extendido, además del checkpoint, lo que complica el despliegue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de la arquitectura base SenseNova U1.5 y del modelo Qwen3.5 usado en el Prompt Enhancer.
- La model card no detalla el dataset de entrenamiento ni los tokens utilizados, lo que limita la evaluación de riesgos de reproducción de contenido protegido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/houyuanchen/MT-Forcing
- Pesos: https://huggingface.co/houyuanchen/MT-Forcing/tree/main
- Paper: https://arxiv.org/abs/2610.25404
- Repositorio GitHub: https://github.com/houyuanchen111/MT-Forcing
- Galería del proyecto: https://houyuanchen111.github.io/mt-forcing.github.io/
- Demo (MT Forcing Studio): https://huggingface.co/spaces/houyuanchen/MT-Forcing
- Guía de configuración del checkpoint: https://github.com/houyuanchen111/MT-Forcing/blob/main/docs/INFERENCE.md
- Guía de inicio rápido: https://github.com/houyuanchen111/MT-Forcing#quick-start
- Pesos del Prompt Enhancer: https://huggingface.co/houyuanchen/MT-Forcing/tree/main/MT-Forcing-Prompt-Enhancer
