# AnosVoldigoad1/Qwen3.5-2B-heretic-INT8-ConvRot

## Resumen

Qwen3.5-2B-heretic-INT8-ConvRot es una cuantizacion INT8 de un modelo de lenguaje y vision de 2.000 millones de parametros derivado de la familia Qwen3.5. El modelo original ha sido sometido a un proceso de "abliteracion" o "heretizacion" (eliminacion de rechazos y sesgos de seguridad) por parte del usuario coder3101, y posteriormente AnosVoldigoad1 lo ha empaquetado en un unico fichero compatible con ComfyUI y con el formato `comfy_quant`.

La relevancia de esta variante reside en su formato de despliegue: un solo fichero que incluye tanto los pesos del transformer como el codificador visual en BF16, eliminando la necesidad de cargar un `mmproj` separado. Esto simplifica la integracion en flujos de trabajo de generacion de imagen y video (como PAI AI Image Studio) y en pipelines de ComfyUI donde se requiere un modelo vision-lenguaje compacto.

La cuantizacion emplea una rotacion de Hadamard Householder-4 con `group_size=256` y una similitud coseno minima de 0,99996 respecto al modelo original, lo que indica una perdida de calidad muy baja. El repositorio ocupa 7,0 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con codificador visual (vision-language), familia Qwen3.5 |
| Parametros totales | 2B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8-ConvRot (group_size=256, Householder-4 Hadamard); GGUF Q8_0 y Q4_K_M en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | comfy_quant single-file (PyTorch), con codificador visual BF16 embebido; GGUF en repo alternativo |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 con capacidad vision-lenguaje, segun indican los tags del repositorio. El codificador visual se ha embebido en BF16 dentro del fichero unico, lo que sugiere una arquitectura multimodal con proyeccion de caracteristicas visuales al espacio del lenguaje. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La variante "heretic" implica que el modelo base (coder3101/Qwen3.5-2B-heretic) ha sido modificado para reducir sus rechazos y alineamiento de seguridad, probablemente mediante tecnicas de abliteracion de direcciones de rechazo en el espacio de activaciones. Sobre esta base, AnosVoldigoad1 aplica una cuantizacion INT8 con rotacion de Hadamard Householder-4, una tecnica que redistribuye la energia de los pesos para minimizar el error de cuantizacion. El parametro `min_cos_sim=0.99996` certifica que la salida cuantizada mantiene una similitud coseno muy alta con la original.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Procesamiento de vision: al incluir codificador visual embebido, puede recibir imagenes como entrada y generar descripciones o responder preguntas sobre ellas.
- Integracion con ComfyUI y flujos de generacion de imagen (tag `pai-ai-image-studio`).
- Razonamiento basico y generacion de codigo (heredado de la familia Qwen).
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado.
- Modo thinking: no confirmado.
- Al no estar alineado (heretic), el modelo tiende a no rechazar peticiones que otros modelos filtrarian.

## Casos de uso

- Descripcion automatica de imagenes en ComfyUI: el modelo puede actuar como nodo de captioning o interrogacion visual dentro de un grafo de generacion, aprovechando el codificador visual embebido sin necesidad de cargar un `mmproj` adicional.
- Preprocesado de prompts en pipelines de imagen: dado que el tag `pai-ai-image-studio` sugiere integracion con estudios de imagen, puede reescribir o enriquecer prompts de texto a partir de una imagen de referencia.
- Prototipado rapido de asistentes conversacionales sin filtros: util para investigacion sobre comportamiento de modelos sin alineamiento, en entornos controlados.
- Generacion de codigo en local: con 2B parametros y cuantizacion INT8, cabe en GPUs de consumo y permite autocompletado o generacion de scripts en estaciones de trabajo sin conexion.
- Educacion e investigacion sobre cuantizacion: el formato INT8-ConvRot con `min_cos_sim` documentado sirve como caso de estudio para evaluar tecnicas de compresion con rotacion de Hadamard.
- Procesamiento de documentos con imagenes: al ser vision-lenguaje, puede extraer informacion de capturas, diagramas o formularios en flujos automatizados de oficina.
- Chatbot de atencion al cliente en local: su tamano reducido permite desplegarlo en hardware modesto, aunque la falta de alineamiento lo hace inadecuado para produccion sin supervisacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 7,0 GB, lo que sugiere que el fichero INT8 con codificador BF16 embebido requiere aproximadamente 7-8 GB de VRAM para cargarse completo en memoria.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100, H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060, etc.), aunque el margen es ajustado en 8 GB.
- Opciones de despliegue: ComfyUI (formato nativo `comfy_quant`), llama.cpp u Ollama mediante los GGUF del repositorio alternativo (Q8_0, Q4_K_M).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-2B-heretic-INT8-ConvRot | 2B | no disponible | Si (embebida) | Apache 2.0 | comfy_quant INT8 |
| Qwen3.5-2B-heretic (base) | 2B | no disponible | Si | Apache 2.0 | safetensors BF16 |
| Qwen3.5-2B-heretic-GGUF (mismo autor) | 2B | no disponible | Si (mmproj separado) | Apache 2.0 | GGUF Q8_0 / Q4_K_M |
| Qwen2.5-VL-3B | 3B | 32k (tipico en la familia) | Si | Apache 2.0 | safetensors / GGUF |

La comparativa con Qwen2.5-VL-3B se incluye como referencia de categoria (modelo vision-lenguaje compacto de la misma familia), si bien los datos de contexto de esta variante no estan confirmados en la informacion disponible.

## Limitaciones y advertencias

- Modelo "heretic": el alineamiento de seguridad ha sido eliminado deliberadamente, por lo que puede generar contenido que otros modelos rechazarian. No apto para produccion sin moderacion externa.
- Riesgo de alucinacion: inherente a modelos de 2B parametros, especialmente en tareas de razonamiento complejo o vision detallada.
- Idiomas soportados no confirmados; el rendimiento fuera del ingles y chino puede degradarse.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificar.
- La cuantizacion INT8 introduce una perdida minima pero no nula (coseno 0,99996), que puede acumularse en generaciones largas.
- El formato `comfy_quant` es especifico del ecosistema ComfyUI; fuera de el requiere conversion a GGUF o safetensors.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineamiento conlleva riesgos legales y reputacionales que deben evaluarse.
- El repositorio tiene solo 161 descargas y 1 like, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/AnosVoldigoad1/Qwen3.5-2B-heretic-INT8-ConvRot
- Repositorio GGUF del mismo autor: https://huggingface.co/AnosVoldigoad1/Qwen3.5-2B-heretic-GGUF
- Modelo base: https://huggingface.co/coder3101/Qwen3.5-2B-heretic
