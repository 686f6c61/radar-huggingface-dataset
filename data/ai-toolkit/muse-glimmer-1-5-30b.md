# ai-toolkit/Muse-Glimmer-1.5-30B

## Resumen

Muse-Glimmer-1.5-30B W4A8 es una cuantizacion de 4 bits en pesos y 8 bits en activaciones del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por ai-toolkit y distribuida en un unico fichero safetensors de 20,8 GB. El paquete incluye el modelo de texto, la torre de vision, el borrador DFlash para decodificacion especulativa y el tokenizador, de modo que un solo fichero permite inferencia imagen-texto-a-texto y generacion de texto.

Su relevancia practica radica en el formato y el empaquetado: reduce un modelo de 30B a un artefacto de menos de 21 GB integrable directamente en AI Toolkit (etiquetado de imagenes y video, entrenamiento de LoRA) y en ComfyUI (como text encoder), con una perdida de fidelidad frente al bf16 original medida y comparada con la cuantizacion INT4 oficial.

El autor reporta una divergencia KL de 0,0091 en subtitulos de imagen y 0,0075 en texto, frente a 0,0309 y 0,0329 del INT4 oficial, y una coincidencia del token top-1 del 96,6 % y 97,1 % (frente a 91,9 % y 94,1 %). La licencia es Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de texto + torre de vision + borrador DFlash para decodificacion especulativa); detalles finos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 asimetrico (`asym_w4a8_int8`) en modelo de texto y borrador; `int8_tensorwise` en embeddings, LM head y torre de vision; bf16 en normas y capas pequenas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, fichero unico `text_encoders/muse_glimmer_1.5_30b_w4a8.safetensors` (20,8 GB) |
| Tamano del repositorio | 20,8 GB |
| Pipeline | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |

## Arquitectura y entrenamiento

El modelo original sigue una arquitectura multimodal de tipo transformer: un modelo de texto, una torre de vision para codificar imagenes, un borrador asociado (Muse-Glimmer-1.5-30B-assistant, identificado como DFlash drafter) que permite decodificacion especulativa y un tokenizador. Todos estos componentes se empaquetan en el unico fichero safetensors de esta version cuantizada. No se dispone de informacion sobre el numero de capas, dimensiones de atencion, numero total de tokens de entrenamiento ni si el modelo base incorpora RLHF o DPO.

La cuantizacion se realizo a partir de los pesos bf16: el modelo de texto se cuantiza a 4 bits en pesos con activaciones de 8 bits (`asym_w4a8_int8`), y el redondeo de 4 bits del modelo de texto se calibro con imagenes con subtitulo y texto. Embeddings, LM head y torre de vision se mantienen en 8 bits (`int8_tensorwise`), mientras que las normas y otras capas pequenas permanecen en bf16. La activacion en 8 bits en el camino de texto y la torre de vision en 8 bits son las principales diferencias frente a la INT4 oficial, que se evaluo con activaciones bf16 y torre de vision bf16.

## Capacidades

- Generacion de texto a partir de imagenes y videos (image-text-to-text) en AI Toolkit.
- Generacion de texto puro (sin vision) en ComfyUI, segun el estado del codigo en diciembre de 2026.
- Subtitulado automatico (captioning) de imagenes y videos para construir datasets de entrenamiento.
- Entrenamiento de LoRA sobre el modelo en AI Toolkit.
- Decodificacion especulativa integrada mediante el borrador DFlash incluido en el fichero.
- Uso como text encoder en pipelines de ComfyUI.
- No se documentan capacidades de tool calling, uso de agentes, razonamiento multi-paso, modo de pensamiento ni audio.

## Casos de uso

- Generacion masiva de subtitulos de imagenes: el modelo puede etiquetar un conjunto de imagenes para crear datasets de entrenamiento o metadatos indexables; se usa desde AI Toolkit, que descarga el fichero automaticamente al elegir Muse Glimmer 1.5 30B.
- Etiquetado de video: AI Toolkit permite captioning de video en este modelo, lo que sirve para preparar datasets de texto-video o catalogar archivos audiovisuales sin salir del pipeline de entrenamiento.
- Entrenamiento de LoRA personalizados: el formato W4A8 y la licencia Apache 2.0 permiten adaptar el modelo a dominios concretos (estilos visuales, terminologia tecnica) en AI Toolkit.
- Integracion en ComfyUI como text encoder: colocando el fichero en `models/text_encoders`, se usa el modelo de texto para generar prompts en flujos de generacion de imagen, con la limitacion de que ComfyUI, a fecha de diciembre de 2026, solo usa el componente de texto.
- Investigacion sobre cuantizacion: el repositorio incluye metricas de fidelidad frente al bf16 y frente al INT4 oficial, por lo que sirve como referencia reproducible para comparar esquemas W4A8 frente a W4 con activaciones bf16.
- Despliegue en entornos con VRAM limitada: un unico fichero de 20,8 GB simplifica la distribucion en maquinas o contenedores con menos memoria que la version bf16 del modelo base.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Publica una evaluacion propia de fidelidad respecto al modelo bf16 original sobre datos no usados en la calibracion (800 tokens de subtitulos procedentes de 24 imagenes y 3.072 tokens de codigo Python):

| Metrica (menor es mejor en KL) | Este repo | INT4 oficial |
|---|---|---|
| Divergencia KL, subtitulos de imagen | 0,0091 | 0,0309 |
| Divergencia KL, texto | 0,0075 | 0,0329 |
| Mismo token top-1, subtitulos de imagen | 96,6 % | 91,9 % |
| Mismo token top-1, texto | 97,1 % | 94,1 % |

Advertencia del autor: esta prueba mide cercania al bf16, no rendimiento en tareas; los numeros de este repo incluyen activaciones de 8 bits en texto y torre de vision en 8 bits, mientras que el INT4 oficial se evaluo con activaciones bf16 y torre de vision bf16, lo que favorece ligeramente a este ultimo.

## Requisitos de hardware

- Tamano en disco: 20,8 GB para el fichero safetensors; la VRAM de inferencia debe cubrir los pesos (unos 20 GB) mas el contexto, las activaciones de 8 bits y la cache KV, por lo que se estiman del orden de 24-32 GB segun la longitud de contexto (estimacion no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, encajan GPU profesionales tipo A100/H100 o consumer de gama alta con 24 GB o mas.
- Cabe en GPU consumer: si, en tarjetas con al menos 24 GB (por ejemplo RTX 4090), siempre que el contexto y el overhead lo permitan; no hay datos oficiales de latencia ni throughput.
- Opciones de despliegue documentadas: AI Toolkit y ComfyUI. No se documentan vLLM, llama.cpp, Ollama ni TGI para este fichero concreto.
- La decodificacion especulativa mediante el borrador DFlash puede reducir la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| ai-toolkit/Muse-Glimmer-1.5-30B (esta ficha) | 30B | W4A8 + int8 + bf16 parcial | No disponible | Apache 2.0 | Fichero unico con texto, vision, borrador DFlash y tokenizador; integrado en AI Toolkit y ComfyUI |
| meta-models/Muse-Glimmer-1.5-30B | 30B | bf16 | No disponible | Apache 2.0 | Modelo base sin cuantizar |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | INT4 oficial | No disponible | Apache 2.0 | KL de 0,0309 (imagenes) y 0,0329 (texto) frente al bf16 |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | No disponible | Borrador DFlash incluido en este repositorio |

## Limitaciones y advertencias

- En ComfyUI, a diciembre de 2026, el codigo solo soporta el modelo como texto: la torre de vision esta en el fichero pero no se usa, de modo que la entrada de imagen y video solo funciona en AI Toolkit.
- La cuantizacion W4A8 introduce perdida frente al bf16: el propio autor reporta un 3,4 % de tokens top-1 distintos en subtitulos y un 2,9 % en texto.
- Los resultados de fidelidad provienen de una prueba pequena (24 imagenes y 3.072 tokens de codigo) y no equivalen a benchmarks de tarea.
- El idioma del modelo base no esta documentado en esta ficha; no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los componentes (borrador y torre de vision) en sus repositorios oficiales.
- Contexto maximo, requisitos de VRAM y rendimiento no estan especificados; conviene validarlos en el entorno de despliegue antes de produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-toolkit/Muse-Glimmer-1.5-30B
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Cuantizacion INT4 oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Borrador DFlash: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- AI Toolkit: https://github.com/ostris/ai-toolkit
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
- Paper, blog o demo: no disponibles en la informacion proporcionada.
