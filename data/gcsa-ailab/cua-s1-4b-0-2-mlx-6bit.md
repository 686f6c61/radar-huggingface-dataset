# GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit

## Resumen

cua-s1-4b-0.2-MLX-6bit es una cuantizacion en 6 bits para MLX del modelo Cua-S1 (version 0.2, 4B), publicado por GCSA-AiLab. Cua-S1 es un modelo vision-language orientado a computer use: recibe imagenes de pantalla junto con texto y produce acciones o respuestas conversacionales para interactuar con interfaces graficas. El modelo original parte de Qwen3.5-4B, sobre el que se ha integrado un LoRA multimodal de Cua mediante fusion de pesos.

Esta variante concreta esta pensada para ejecutarse en Apple Silicon a traves de MLX, con los pesos cuantizados a 6 bits (aproximadamente 3,83 GiB de descarga) mientras el componente de vision se mantiene en BF16. Es relevante porque permite desplegar un agente de computer use de 4B en hardware de consumo Mac, sin depender de GPUs dedicadas, manteniendo el pipeline image-text-to-text.

La ficha se centra en esta publicacion de GCSA-AiLab; los datos de arquitectura, entrenamiento y benchmarks del modelo base no estan documentados en la informacion disponible y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-language) basado en Qwen3.5-4B con LoRA multimodal fusionado |
| Parametros totales | 4B (segun el identificador del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); componente de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), 1 archivo de pesos, ~3,83 GiB |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen3.5-4B, un transformer multimodal de 4B parametros. Sobre esa base, el proyecto Cua-S1 ha entrenado un LoRA multimodal y GCSA-AiLab lo ha fusionado en los pesos del modelo base, manteniendo el componente de vision en BF16. Posteriormente se ha cuantizado el conjunto a 6 bits para el backend MLX. El pipeline declarado es image-text-to-text y la libreria es mlx, lo que implica soporte de imagenes en el runtime (procesador y configuracion de Qwen3.5).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del LoRA de Cua-S1 en la informacion proporcionada. El modelo base declara relacion "quantized" respecto a Qwen/Qwen3.5-4B y cua-ai/cua-s1-4b-0.2.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Comprension de imagenes de pantalla y elementos de interfaz (vision-language).
- Computer use: interpretacion de capturas para proponer acciones sobre interfaces graficas.
- Soporte de conversaciones multi-turno (tag "conversational").
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Soporte de audio: no disponible.

## Casos de uso

- Automatizacion de escritorio en Mac: el modelo puede analizar capturas de pantalla y sugerir clics, escritura o navegacion en aplicaciones nativas, aprovechando el backend MLX para ejecucion local en Apple Silicon.
- Agentes de computer use en pruebas de UI: integrado en un pipeline que captura pantalla y envia la imagen al modelo para generar la siguiente accion, util para validar flujos de interfaz de forma automatizada.
- Asistencia a usuarios no tecnicos: un asistente local que observa la pantalla y guia al usuario paso a paso en tareas concretas (configuracion, formularios, correo) sin enviar datos a la nube.
- Prototipado de agentes multimodales en investigacion: al ser un modelo de 4B cuantizado a 6 bits, permite iterar rapido en local sobre tecnicas de grounding visual y planificacion de acciones.
- Automatizacion de tareas repetitivas de back-office: rellenado de formularios web o extraccion de datos de capturas, con el modelo como planificador de acciones y un ejecutor deterministico por debajo.
- Educacion y demos de IA local: ejecucion en portatiles Mac para mostrar computer use sin GPU dedicada, con un peso en disco de unos 3,83 GiB.
- Evaluacion de modelos de computer use: servir como baseline cuantizado frente a versiones GGUF o de mayor precision del mismo Cua-S1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible de forma oficial; el repositorio ocupa ~3,83 GiB en disco y el componente de vision permanece en BF16, por lo que la memoria de ejecucion sera superior al tamano de los pesos.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (series M). No se especifican modelos concretos.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Opciones de despliegue: runtime MLX con soporte de imagenes de Qwen3.5 (la model card menciona oMLX como backend de referencia). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Latencia y throughput: no disponibles.
- Requisito adicional: conservar los archivos del procesador y cargar la carpeta que contiene `config.json`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit | 4B (no verificado) | No disponible | MLX safetensors 6 bits | Apache-2.0 | Variante MLX cuantizada, vision en BF16 |
| cua-ai/cua-s1-4b-0.2 | 4B (no verificado) | No disponible | No disponible | No disponible | Modelo fuente del LoRA multimodal |
| Qwen/Qwen3.5-4B | 4B | No disponible | Safetensors | No disponible | Modelo base multimodal |
| GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX | No disponible | No disponible | GGUF/MLX | No disponible | Publicacion hermana referenciada en la model card |

Los datos de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros no esta verificado; el tamano de 4B proviene del identificador y no debe usarse para inferir VRAM exacta.
- La cuantizacion a 6 bits puede degradar la precision respecto al modelo original, especialmente en tareas de grounding visual fino.
- El componente de vision se mantiene en BF16, por lo que el ahorro de memoria es menor de lo que sugiere el tamano en disco.
- Requiere un runtime con soporte de imagenes de Qwen3.5 y los archivos del procesador; no basta con descargar los pesos.
- La descarga correcta no garantiza que oMLX u otro backend puedan ejecutar el modelo.
- Riesgo de alucinacion en la interpretacion de capturas de pantalla y en la planificacion de acciones; conviene validar acciones criticas con un ejecutor deterministico.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero deben conservarse avisos de licencia, copyright y atribucion al redistribuir, y respetarse los terminos de los modelos y software upstream.
- El software de runtime tiene sus propios terminos, independientes de la licencia del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit
- Licencia: https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-MLX-6bit/blob/main/LICENSE
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo fuente Cua-S1: https://huggingface.co/cua-ai/cua-s1-4b-0.2
- Guia original (GGUF-MLX): https://huggingface.co/GCSA-AiLab/cua-s1-4b-0.2-GGUF-MLX/blob/5fcc9764334ef077c2c6599a1a04ab4146cabf94/README.md
- Repositorio Cua-S1 en GitHub: https://github.com/trycua/cua/tree/main/libs/cua-s1
