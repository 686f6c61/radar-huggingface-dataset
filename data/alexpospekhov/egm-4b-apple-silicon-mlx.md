# alexpospekhov/EGM-4B-Apple-Silicon-MLX

## Resumen

EGM-4B-Apple-Silicon-MLX es una conversion cuantizada a 4 bits en formato MLX del modelo nvidia/EGM-4B, un modelo multimodal de 4.000 millones de parametros orientado a visual grounding (localizacion de regiones en imagenes a partir de expresiones referenciales). El modelo original lo desarrolla NVIDIA Research sobre la base de Qwen3-VL-4B-Thinking y lo afina mediante GRPO (Group Relative Policy Optimization) para emitir coordenadas `bbox_2d` normalizadas en JSON. Esta variante, publicada por alexpospekhov, adapta los pesos para ejecutarse de forma nativa en Apple Silicon mediante memoria unificada y la libreria mlx-vlm.

La relevancia de esta ficha radica en que permite ejecutar un modelo de grounding visual con razonamiento en equipos Mac con 16 GB o mas de memoria unificada, reduciendo el peso en disco de 9,0 GB (BF16) a 4,19 GB (4 bits, group size 64) y acelerando la carga 2,98 veces. La fidelidad numerica frente al modelo original es alta: divergencia KL media de 0,001629 sobre 455.808 logprobs. La arquitectura subyacente es Qwen3-VL (transformer multimodal con encoder de vision y modo de razonamiento), con contexto no especificado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL multimodal (transformer con encoder de vision y modo thinking) |
| Parametros totales | 4B (segun nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 4,18 GB |

## Arquitectura y entrenamiento

El modelo base nvidia/EGM-4B parte de Qwen3-VL-4B-Thinking, un transformer multimodal con encoder de vision y un modo de razonamiento que emite etiquetas think antes de la respuesta final. Sobre esa base, NVIDIA aplico un ajuste con GRPO (aprendizaje por refuerzo con recompensas verificables) para especializarlo en referring-expression visual grounding: dada una imagen y una frase descriptiva, el modelo produce coordenadas `bbox_2d` normalizadas en JSON.

La conversion a MLX realizada por alexpospekhov mantiene sin cambios la configuracion del encoder de vision de Qwen3-VL, la plantilla de chat y los delimitadores de razonamiento, cuantizando unicamente los pesos a 4 bits con `mlx_vlm.convert`. La verificacion de paridad se hizo comparando 455.808 logprobs contra el BF16 original con un oraculo FP64 independiente: coseno de 0,999718, SNR de 27,90 dB y KL media de 0,001629. No se dispone de informacion sobre el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Visual grounding: localizacion de regiones en imagenes a partir de descripciones textuales, devolviendo coordenadas `bbox_2d` normalizadas en JSON.
- Razonamiento multimodal con modo thinking: emite etiquetas think antes de la respuesta final, lo que mejora la precision a costa de mayor latencia.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Conversacion multi-turno (tag conversational).
- Salida estructurada en JSON para integracion en pipelines.
- Capacidad multilingue limitada: solo ingles declarado.
- No se documentan tool calling, function calling ni capacidades de audio.

## Casos de uso

- Anotacion automatica de datasets de vision: el modelo puede generar bounding boxes para expresiones referenciales en lotes de imagenes, acelerando la creacion de datasets de grounding o deteccion en Mac sin GPU dedicada.
- Asistentes de accesibilidad en macOS: integrado en una app nativa, permite describir y localizar elementos visuales ("el boton de enviar", "el grafico principal") en capturas de pantalla, aprovechando la memoria unificada del chip Apple.
- Automatizacion de tareas sobre interfaces graficas: localizar elementos concretos en capturas de pantalla para agentes de automatizacion de escritorio, con la salida JSON lista para consumir por un script.
- Revision de documentacion tecnica: localizar figuras, tablas o diagramas descritos por el usuario dentro de PDFs renderizados a imagen, util en pipelines de extraccion documental.
- Prototipado de investigacion en grounding: validar prompts y metricas (IoU, RefCOCO) en local antes de escalar a GPUs en la nube, gracias a la paridad numerica con el BF16 original.
- Filtrado y moderacion visual: localizar regiones especificas (logotipos, marcas de agua, objetos concretos) en imagenes enviadas por usuarios, con inferencia 100 % local que evita enviar datos a terceros.
- Demos interactivas en portatiles: ejecutar un modelo de grounding con razonamiento en un MacBook con 16 GB de memoria unificada para presentaciones o validacion de concepto sin infraestructura.

## Benchmarks y rendimiento

Datos medidos por el autor en un Apple M3 Max (GPU de 40 nucleos, 48 GB de memoria unificada, macOS 27.3 RC) con MLX 0.32.5 y mlx-vlm 0.8.4:

| Metrica | Valor medido | Notas |
|---|---|---|
| Tamano en disco | 4,19 GB | safetensors 4-bit |
| Tiempo de carga | 1,83 s | 2,98x mas rapido que 5,45 s en BF16 |
| Velocidad de decodificacion | 30,0 a 40,0 tok/s | con cadena de razonamiento activada |
| Memoria Metal pico | 6,68 GB | 32 % menos que 9,77 GB en BF16 |
| KL media vs BF16 | 0,001629 | 455.808 logprobs, 3/3 top-1 |
| Coseno de logprobs vs BF16 | 0,999718 | SNR de 27,90 dB |

En la fotografia publica de la NASA KSC (KSC-20160308-PH-SWW01_0027) con el formato oficial de prompt de referring expression, el modelo localiza 4/4 objetivos con una velocidad media de 24,3 tok/s (rango 13,8 a 34,1 tok/s en 4 consultas largas, frente a 30,0 a 40,0 tok/s en prompts de documento mas cortos). No se han publicado resultados de benchmarks estandar (MMLU, RefCOCO IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: pico medido de 6,68 GB en Metal durante inferencia; el autor recomienda Macs con 16 GB o mas de memoria unificada.
- GPU recomendadas: Apple Silicon (M3 Max medido con 40 nucleos de GPU y 48 GB). No aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: si, en Macs con chip Apple Silicon de gama alta (M1 Pro/Max, M2 Pro/Max, M3 Pro/Max, M4 Pro/Max) con al menos 16 GB de memoria unificada.
- Opciones de despliegue: mlx-vlm (`python3 -m mlx_vlm.generate`), con runners independientes y benchmarks en el repositorio cosmos-egm-apple-silicon. No es compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX.
- Latencia: entre 5,61 y 10,96 s de extremo a extremo por consulta de grounding, debido a los tokens de razonamiento previos al JSON final.
- Throughput: 30,0 a 40,0 tok/s de decodificacion en prompts cortos; 13,8 a 34,1 tok/s en consultas referenciales largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EGM-4B-Apple-Silicon-MLX | 4B | no disponible | MLX 4-bit (safetensors) | Apache 2.0 | Hugging Face, 33 descargas |
| nvidia/EGM-4B (BF16) | 4B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face (modelo original) |
| Qwen/Qwen3-VL-4B-Thinking | 4B | no disponible | safetensors | Apache 2.0 | Hugging Face (base del EGM) |

La diferencia principal frente al EGM-4B original es el formato (MLX 4-bit frente a BF16) y el publico objetivo (Mac frente a GPU NVIDIA). Frente a Qwen3-VL-4B-Thinking, EGM-4B incorpora el afinado con GRPO para grounding, por lo que no es un sustituto generalista sino una especializacion. No se dispone de datos de benchmarks comparativos entre los tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cadena de razonamiento previa al JSON incrementa la latencia extremo a extremo a 5,61-10,96 s, aunque la decodificacion sea rapida.
- La cuantizacion a 4 bits puede degradar los margenes de IoU en evaluaciones estrictas de RefCOCO; el autor recomienda comparar con el BF16 original en esos casos.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- Depende exclusivamente de Apple Silicon y MLX; no se puede desplegar en GPUs NVIDIA, AMD ni en entornos Linux con CUDA.
- Modelo especializado en grounding: no es un asistente generalista y su rendimiento fuera de tareas de localizacion visual no esta documentado.
- Riesgo de alucinacion de coordenadas cuando la region descrita no existe en la imagen; no se documentan mecanismos de absteccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los modelos base (Qwen3-VL y EGM-4B) por si anaden restricciones adicionales.
- El recuento de parametros (4B) no esta verificado por la plataforma y procede del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/alexpospekhov/EGM-4B-Apple-Silicon-MLX
- Modelo base: https://huggingface.co/nvidia/EGM-4B
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Repositorio GitHub: https://github.com/alexpospekhov/cosmos-egm-apple-silicon
- Coleccion en Hugging Face: https://huggingface.co/collections/alexpospekhov/nvidia-cosmos-and-egm-on-apple-silicon-6b1e414471bfb89b06eb88f0
- DOI: 10.57967/hf/12402
- Imagen de ejemplo (NASA KSC): https://huggingface.co/alexpospekhov/EGM-4B-Apple-Silicon-MLX/resolve/main/assets/showcase-egm4b-nasa-grounding.png
