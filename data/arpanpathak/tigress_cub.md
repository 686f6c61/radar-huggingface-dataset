# arpanpathak/tigress_cub

## Resumen

Tigress Cub es un ajuste fino (fine-tune) del modelo `google/gemma-4-26B-A4B-it` publicado por el usuario arpanpathak en Hugging Face. Se trata de un checkpoint orientado a programación de sistemas, computación científica y razonamiento agéntico, entrenado sobre un corpus propio de 511 ejemplos (1,16 millones de tokens) que combina trayectorias agénticas multiturno con secciones de ingeniería de sistemas. El modelo conserva la arquitectura Mixture-of-Experts (MoE) del Gemma 4 original, con 26 mil millones de parámetros totales y 4 mil millones activos por token, y se distribuye cuantizado en NVFP4 para inferencia local con vLLM sobre hardware NVIDIA Blackwell y Jetson AGX Thor.

El objetivo declarado del autor es corregir cuatro modos de fallo típicos en agentes de código que ejecutan modelos MoE abiertos en local: la fabricación de APIs o versiones de librerías inexistentes, las cadenas de pensamiento excesivamente largas, el tool calling con JSON anidado frágil y la falta de profundidad técnica en explicaciones sobre concurrencia, memoria, sistemas operativos o kernels de GPU. Para ello introduce un formato de llamadas a herramientas basado en bloques `<calls>...</calls>` parsables con LL(1) y un modo de razonamiento interno acotado mediante etiquetas think.

Es relevante ahora porque demuestra un flujo completo de ajuste fino y cuantización NVFP4 ejecutado íntegramente en un dispositivo de borde (Jetson AGX Thor, ~40 W), con un consumo de memoria residente en vLLM de 18,68 GiB, lo que lo sitúa en el rango de despliegue local en hardware de gama consumer alta o estaciones de trabajo compactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Gemma 4; 128 expertos enrutados por capa |
| Parametros totales | 26B (arquitectura); 14.386.941.232 contabilizados en safetensors por el empaquetado NVFP4 (dos pesos de 4 bits por byte U8) |
| Parametros activos | 4B (aproximado, segun nomenclatura A4B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio vLLM) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados); BF16 para atencion, mlp denso, router, torre de vision, embeddings multimodales y lm_head |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma (terminos de licencia de Google Gemma) |
| Formato de pesos | Safetensors (dos shards: model-00001, model-00002); 17,50 GiB en disco |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer MoE con 128 expertos enrutados por capa, 26B de parametros totales y 4B activos, con capacidades multimodales (image-text-to-text) heredadas del base. Sobre esos pesos en BF16 se aplico un adaptador LoRA en BF16 con rango 16, alpha 32 y dropout 0,05, lo que supone 37.171.200 parametros entrenables. El entrenamiento se ejecuto de extremo a extremo en una unica NVIDIA Jetson AGX Thor con 128 GiB de memoria unificada y un consumo medio de GPU de unos 40 W, durante 1 h 54 min 21 s, con optimizador AdamW, decaimiento coseno y learning rate pico de 1e-4, a lo largo de 2 epocas y 156 pasos.

El corpus de entrenamiento es `arpanpathak/scientific-computing-and-autonomous-systems-programming` (licencia Apache 2.0): 511 ejemplos unicos y 1,16 millones de tokens, con 216 diagramas SVG en linea, de los cuales 36 trayectorias agenticas multiturno se sobremuestrearon 4 veces y 475 secciones de ingenieria de sistemas dieron lugar a 619 filas balanceadas. Las perdidas medias fueron 1,0462 en la epoca 1 y 0,8160 en la epoca 2, con perdida final de 0,8394 y norma de gradiente de 0,357. Tras fusionar el adaptador en BF16 (49 GB), el checkpoint se cuantizo a NVFP4 con `nvidia-modelopt 0.49.0` aplicando una politica de cuantizacion selectiva identica a la de `nvidia/Gemma-4-26B-A4B-NVFP4`: solo los expertos MoE enrutados se cuantizan, mientras que atencion, mlp denso, router, torre de vision y lm_head permanecen en BF16 por estabilidad numerica. El despliegue verificado usa vLLM 0.28.1rc1 con backend de atencion TRITON_ATTN, cache KV en FP8 y decodificacion especulativa por Multi-Token Prediction (MTP) con el modelo asistente `google/gemma-4-26B-A4B-it-assistant` y 5 tokens especulativos.

## Capacidades

- Generacion de texto y razonamiento tecnico en ingles, con enfasis en concurrencia, ordenacion de memoria, sistemas operativos, consenso distribuido, internals de almacenamiento y programacion de kernels de GPU.
- Tool calling determinista mediante bloques `<calls>...</calls>` parsables con LL(1), con las herramientas `web_search`, `fetch_url`, `list_files`, `read_file`, `write_file`, `edit_file`, `run_command`, `ask_user` y `finish`.
- Razonamiento agéntico multi-paso: planificacion, verificacion documental y ejecucion de comandos dentro de trayectorias multiturno.
- Modo de razonamiento interno acotado mediante etiquetas think, orientado a cadenas de pensamiento breves y accionables.
- Humildad intelectual inducida: el modelo tiende a declarar desconocimiento de una API o version de libreria y a verificar mediante busqueda o documentacion antes de generar codigo.
- Capacidades multimodales heredadas del base Gemma 4 (image-text-to-text), aunque el ajuste fino se centro en texto.
- Integracion con vLLM mediante `--enable-auto-tool-choice`, `--tool-call-parser gemma4` y `--reasoning-parser gemma4`.

## Casos de uso

- Agentes de programacion de sistemas en local: el modelo puede leer ficheros, ejecutar comandos y editar codigo dentro de un bucle agéntico usando los bloques `<calls>`, lo que encaja en flujos de trabajo sobre C, Rust, CUDA o scripts de shell donde se requiere verificacion previa de APIs.
- Asistencia en programacion de kernels CUDA y GPU: dado su entrenamiento en computacion cientifica y sistemas autonomos, puede explicar y generar codigo de kernels, gestion de memoria host-device e invocacion, consultando documentacion cuando no conoce la API exacta.
- Despliegue en dispositivos de borde: con 18,68 GiB de memoria residente en vLLM y cuantizacion NVFP4, es viable en Jetson AGX Thor y en estaciones con GPU Blackwell, lo que permite agentes de codigo sin conexion a la nube.
- Automatizacion de tareas de administracion de sistemas: el modelo puede listar ficheros, leer configuraciones, editar ficheros y ejecutar comandos de forma estructurada, lo que facilita pipelines de mantenimiento o diagnostico reproducible.
- Explicacion tecnica de conceptos de concurrencia y memoria: util como asistente de documentacion interna o formacion para equipos que trabajan con modelos de memoria, atomics o primitivas de sincronizacion.
- Prototipado de agentes con tool calling estricto: el formato `<calls>` parsable con LL(1) simplifica la integracion en orquestadores propios frente a esquemas JSON anidados, reduciendo errores de parseo en produccion.
- Investigacion sobre ajuste fino eficiente: el flujo completo (LoRA BF16 sobre MoE, fusion, cuantizacion NVFP4 con ModelOpt y servicio con MTP) sirve como referencia reproducible para entrenar y desplegar modelos grandes en hardware de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de entrenamiento: perdida media de 1,0462 en la epoca 1, 0,8160 en la epoca 2, perdida final de 0,8394 y norma de gradiente de 0,357, ademas de 37.171.200 parametros entrenables y un tiempo de 1 h 54 min 21 s en Jetson AGX Thor.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,68 GiB de memoria residente en vLLM con el modelo MTP de borrador, segun verificacion en Jetson AGX Thor con backend NVFP4 MoE `VLLM_CUTLASS`. El checkpoint en disco ocupa 17,50 GiB.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50, B200) y Jetson AGX Thor, al ser las plataformas con soporte NVFP4 verificado. El modelo base en BF16 requiere aproximadamente 49 GB tras la fusion, por lo que sin cuantizar necesitaria GPU de 80 GB (A100, H100) o memoria unificada amplia.
- Cabe en GPU consumer: si, en tarjetas Blackwell con al menos 24 GB de VRAM para la variante NVFP4, dado el consumo residente de 18,68 GiB mas cache KV y margen de trabajo.
- Opciones de despliegue: vLLM 0.28.1rc1 o superior con backend TRITON_ATTN, cache KV FP8, prefix caching, chunked prefill y decodificacion especulativa MTP. No se documentan otros runners (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. La model card no proporciona metricas de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / cuantizacion | Notas |
|---|---|---|---|---|---|
| arpanpathak/tigress_cub | 26B totales / 4B activos (MoE) | 262.144 tokens | Gemma | Safetensors NVFP4 | Fine-tune especializado en sistemas y agentes; sin benchmarks publicados |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | No disponible en la informacion proporcionada | Gemma | Safetensors BF16 | Modelo base multimodal; referencia de partida del fine-tune |
| nvidia/Gemma-4-26B-A4B-NVFP4 | 26B totales / 4B activos (MoE) | No disponible en la informacion proporcionada | Gemma | Safetensors NVFP4 | Cuantizacion NVFP4 oficial de NVIDIA con la misma politica selectiva; sin ajuste fino de sistemas |
| google/gemma-4-26B-A4B-it-assistant | No disponible | No disponible | Gemma | No disponible | Modelo borrador para decodificacion especulativa MTP |

## Limitaciones y advertencias

- Checkpoint inicial entrenado con solo 511 ejemplos y 1,16 millones de tokens; fuera del system prompt de `<calls>`, el modelo conserva buena parte de la persona de chat del Gemma 4 base, segun admite el propio autor.
- Idioma limitado al ingles; no se declara soporte multilingue y el corpus de entrenamiento esta en ingles.
- Riesgo de alucinacion en APIs, versiones de librerias o comandos poco comunes, mitigado por el sesgo de humildad intelectual pero no eliminado.
- El formato de tool calling `<calls>` es especifico de este ajuste; requiere un orquestador compatible y no es intercambiable con esquemas JSON estandar sin adaptacion.
- La cuantizacion NVFP4 esta verificada unicamente en vLLM sobre hardware NVIDIA Blackwell y Jetson AGX Thor; el comportamiento en otras GPU o runners no esta documentado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de la licencia de Google Gemma, que impone restricciones y obligaciones de atribucion; conviene revisarlos antes de un despliegue en produccion.
- El conteo de parametros mostrado por Hugging Face (~14B) no refleja la arquitectura real (26B totales / 4B activos) debido al empaquetado de dos pesos de 4 bits por byte U8.
- No hay benchmarks publicados que permitan comparar su rendimiento real frente al modelo base o a alternativas de la misma categoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arpanpathak/tigress_cub
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de entrenamiento: https://huggingface.co/datasets/arpanpathak/scientific-computing-and-autonomous-systems-programming
- Visor interactivo del dataset: https://huggingface.co/spaces/arpanpathak/scientific-computing-and-autonomous-systems-programming-viewer
- Cuantizacion NVFP4 de referencia de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Modelo asistente para MTP: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
