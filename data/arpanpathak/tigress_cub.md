# arpanpathak/tigress_cub

## Resumen

Tigress Cub es un checkpoint de ajuste fino (fine-tune) del modelo google/gemma-4-26B-A4B-it, publicado por arpanpathak bajo licencia Gemma. Se trata de un Mixture-of-Experts disperso de 26.000 millones de parametros totales con 4.000 millones activos por token, orientado a programacion de sistemas, computacion cientifica y razonamiento agentico. El ajuste se realizo con LoRA en BF16 sobre los pesos base y, posteriormente, los expertos enrutados se cuantizaron de forma selectiva a NVFP4 mediante nvidia-modelopt 0.49.0, reduciendo el checkpoint en disco a 17,60 GiB.

El modelo esta disenado para corregir cuatro modos de fallo concretos en agentes de ingenieria: falta de humildad intelectual (admitir desconocimiento de una API en lugar de inventar codigo), cadenas de pensamiento concisas, llamadas a herramientas deterministas con bloques etiquetados en lugar de JSON anidado, y profundidad en explicaciones de concurrencia, ordenacion de memoria, sistemas operativos, consenso distribuido y programacion de kernels GPU. Su publicacion es relevante porque demuestra un flujo completo de ajuste y cuantizacion NVFP4 ejecutado integramente en una GPU de borde con memoria unificada de 128 GiB y ~38 W de consumo medio.

La ventana de contexto declarada alcanza 262.144 tokens en despliegue con vLLM, aunque el entrenamiento se realizo con longitud maxima de secuencia de 6.144. Solo declara soporte de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts disperso (base gemma4) |
| Parametros totales | 26B (segun model card; el contador de Hugging Face muestra ~14B por el empaquetado NVFP4) |
| Parametros activos | 4B |
| Longitud de contexto | 262.144 tokens en vLLM; 6.144 en entrenamiento |
| Tipos de cuantizacion | NVFP4 para expertos enrutados (E2M1 + escalas de grupo 16); BF16 para atencion, MLP denso, router, vision tower, embeddings y lm_head |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (dos shards: model-00001, model-00002) |
| Tamano del repo | 56,4 GB |
| Pipeline | text-generation (image-text-to-text en tags) |
| Libreria | transformers |
| Modelo base | google/gemma-4-26B-A4B-it |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture-of-Experts disperso con 26B parametros totales y 4B activos, heredada de gemma-4-26B-A4B-it. Cada capa contiene 128 expertos enrutados. El ajuste fino se aplico con un adaptador LoRA en BF16 (r=32, lora_alpha=64, lora_dropout=0.05) que entreno 37.171.200 parametros, el 0,1438% del total, manteniendo congelados los gates del router MoE y la torre de vision. El enmascarado de perdida se aplico solo a turnos del asistente (valor -100 en system, user y turnos de resultados).

El corpus de entrenamiento es arpanpathak/scientific-computing-and-autonomous-systems-programming (Apache 2.0): 1.431 ejemplos unicos, de los cuales 66 son trayectorias agenticas multiturno sobremuestreadas 8 veces y 1.365 son secciones de ingenieria de sistemas, dando 1.893 filas balanceadas, aproximadamente 3,25 millones de tokens y 243 diagramas SVG de Material Design. El entrenamiento duro 5 h 46 min 43 s en 2 epocas y 474 pasos de optimizador con AdamW, decaimiento coseno, tasa de aprendizaje pico 1e-4 y 3% de warmup. La perdida media paso de 1,1028 en la epoca 1 a 0,9104 en la epoca 2 (minimo por ventana 0,6414), con perdida final 0,8161 y norma de gradiente 0,7183. Todo se ejecuto en una unica GPU de borde con 128 GiB de memoria unificada y ~38 W de potencia media (~0,22 kWh).

Tras fusionar el adaptador LoRA en los pesos base (49 GB), se cuantizaron selectivamente los expertos enrutados a NVFP4 con nvidia-modelopt 0.49.0 usando 128 secuencias de calibracion estratificadas y 9.249 cuantizadores. La atencion (self_attn), el MLP denso, el router, la torre de vision, los embeddings multimodales y el lm_head se mantuvieron en BF16 por estabilidad numerica. El checkpoint resultante ocupa 17,60 GiB en disco y 18,68 GiB residentes en vLLM con el backend CUTLASS NVFP4 MoE. Con contexto completo de 262.144 tokens y KV cache FP8, el consumo es de ~30 GiB con utilizacion 0,25 y ~39 GiB con 0,35.

## Capacidades

- Generacion de texto y conversacion multiturno en ingles.
- Razonamiento agentico con cadena de pensamiento concisa (etiquetas think).
- Llamadas a herramientas deterministas mediante bloques etiquetados `calls` con funciones tipadas: list_files, read_file, grep_files, web_search, web_read, write_file, append_file, edit_file, run_command, ask_user y finish.
- Humildad intelectual: el modelo declara desconocimiento de APIs o versiones de librerias y propone verificar mediante documentacion o busqueda en lugar de fabricar codigo.
- Programacion de sistemas: concurrencia, ordenacion de memoria, sistemas operativos, consenso distribuido, internals de almacenamiento y programacion de kernels GPU.
- Computacion cientifica y generacion de diagramas SVG de Material Design.
- Capacidades multimodales heredadas del modelo base (torre de vision preservada en BF16, pipeline image-text-to-text).
- Integracion con vLLM con parser de tool calling y de razonamiento especificos de gemma4, prefix caching y chunked prefill.
- Soporte de despliegue en GPU de borde con memoria unificada (Jetson Thor).

## Casos de uso

- Agente de programacion local en estaciones de trabajo de ingenieria: el modelo emite bloques `calls` LL(1)-parseables para leer, editar y ejecutar archivos, lo que permite integrarlo en un bucle de agente sin esquemas JSON fragiles ni heredocs de shell que sobrescriban archivos existentes.
- Asistente de sistemas operativos y concurrencia: responde con explicaciones tecnicas sobre ordenacion de memoria, primitivas de sincronizacion y consenso distribuido, aprovechando el corpus de 1.365 secciones de ingenieria de sistemas con el que se ajusto.
- Generacion y revision de kernels GPU: el ejemplo publicado muestra al modelo reconociendo que no dispone de `cuda-oxide` ni `nvcc` en el entorno y proponiendo buscar la documentacion oficial, comportamiento util para evitar codigo inventado en pipelines de CI/CD.
- Despliegue en dispositivos de borde con memoria unificada: con 18,68 GiB residentes en vLLM y cuantizacion NVFP4, cabe en una GPU Jetson Thor de 128 GiB con margen para contexto largo y concurrencia (2,62x a 6,44x con 262k tokens y KV FP8).
- Atencion tecnica especializada en ingles para consultas de APIs y librerias: el entrenamiento en humildad intelectual reduce la tasa de alucinacion de firmas de funciones y versiones inexistentes, derivando a busqueda cuando corresponde.
- Generacion de diagramas tecnicos: el corpus incluye 243 SVG de Material Design, por lo que el modelo puede producir diagramas de arquitectura en ese formato dentro de documentacion de sistemas.
- Evaluacion de agentes con suites Rust: el proyecto thor-thunder-tigress-platform incluye una suite de evaluacion en Rust que permite medir el comportamiento agentico del checkpoint en tareas de programacion de sistemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento (perdida media por epoca, perdida final y norma de gradiente) y metricas de huella de memoria en vLLM, no resultados de evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,68 GiB de pesos residentes en vLLM con backend CUTLASS NVFP4 MoE; ~30 GiB con contexto completo de 262.144 tokens y KV cache FP8 a utilizacion 0,25, y ~39 GiB a utilizacion 0,35.
- Checkpoint en disco: 17,60 GiB en dos shards safetensors; el repositorio completo ocupa 56,4 GB.
- GPU recomendadas: GPU de borde con memoria unificada de 128 GiB (Jetson Thor), donde se verifico el entrenamiento y el despliegue. No se han publicado pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no hay datos publicados; los 18,68 GiB de pesos residentes superan la VRAM de una RTX 4090 de 24 GB solo con margen escaso para KV cache y activaciones, por lo que no se confirma viabilidad en consumer GPU.
- Opciones de despliegue: vLLM 0.28.1rc1 con TRITON_ATTN, KV cache FP8, prefix caching, chunked prefill, parser de tool calling gemma4 y parser de razonamiento gemma4. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| arpanpathak/tigress_cub | 26B totales / 4B activos (MoE) | 262.144 en vLLM; 6.144 en entrenamiento | Gemma | Hugging Face, 161 descargas | Fine-tune NVFP4 de gemma-4-26B-A4B-it, solo ingles |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (MoE) | no disponible en la informacion | Gemma | Hugging Face (modelo base) | Modelo base sin ajuste; multilingue segun su propia card |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- Solo declara soporte de ingles; no hay evidencia de capacidades multilingues en este checkpoint.
- El entrenamiento se realizo con 1.893 filas y ~3,25 millones de tokens, un volumen muy pequeno que limita la generalizacion fuera de los dominios de programacion de sistemas y computacion cientifica.
- La longitud de contexto de entrenamiento es 6.144 tokens, muy inferior a los 262.144 tokens que soporta el runtime; el rendimiento mas alla de 6.144 tokens no esta validado.
- La cuantizacion NVFP4 de los expertos enrutados puede introducir degradacion numerica no medida; no se publican evaluaciones comparativas frente al modelo base en BF16.
- El contador de parametros de Hugging Face (~14B) no refleja la arquitectura real (26B totales / 4B activos) por el empaquetado de dos pesos de 4 bits por byte uint8; hay que tenerlo en cuenta al planificar memoria.
- Licencia Gemma: existen terminos de uso asociados que deben revisarse antes de uso comercial; no es una licencia permisiva tipo Apache o MIT.
- Riesgo de alucinacion en APIs y versiones de librerias: el ajuste busca mitigarlo con humildad intelectual, pero no hay metricas publicadas que cuantifiquen la mejora.
- El backend NVFP4 requiere vLLM con soporte CUTLASS NVFP4 MoE y GPU compatible; no se garantiza funcionamiento en otros runtimes.
- El modelo no ha sido evaluado en benchmarks publicos, por lo que no hay evidencia independiente de su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/arpanpathak/tigress_cub
- Dataset de entrenamiento: https://huggingface.co/datasets/arpanpathak/scientific-computing-and-autonomous-systems-programming
- Visor interactivo del dataset: https://huggingface.co/spaces/arpanpathak/scientific-computing-and-autonomous-systems-programming-viewer
- Paper tecnico y release v2.0: https://github.com/arpanpathak/thor-thunder-tigress-platform/releases/tag/v2.0-tigress-cub
- Plataforma y suite de evaluacion en Rust: https://github.com/arpanpathak/thor-thunder-tigress-platform
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
