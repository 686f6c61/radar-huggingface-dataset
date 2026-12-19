# Nabbers1999/Bathory-4-35B-A3B

## Resumen

Bathory 4 35B A3B es un fine-tune del modelo Qwen4-35B-A3B (checkpoint BF16 de la variante OpenUncensored) orientado a narracion, rol y escritura guiada en primera persona con perspectiva de narrador. Lo desarrolla el usuario de Hugging Face Nabbers1999 y se distribuye bajo licencia Apache 2.0. El modelo parte de una arquitectura MoE hibrida de 40 capas con 256 expertos enrutados por capa, un experto compartido y una tabla de lookup de n-gramas de 20,5B parametros en la capa 1; los metadatos del Hub indican 56.823.261.843 parametros totales.

El entrenamiento se hizo en dos fases sobre una unica RTX 4090 con 128 GB de RAM de sistema, empleando destilacion de un profesor propio (Bathory-X-26B-A4B-0.2) sobre 1.000 conversaciones sinteticas de narrador generadas con su pipeline SynthGen. La primera fase ajusto solo los "bordes" del modelo (cabeza de salida, pesos de lectura de la tabla de n-gramas y filas tocadas por los datos), reduciendo la perdida de respuesta en held-out de 1,815 a 1,552. La segunda fase aplico un LoRA de rango 16 sobre atencion, atencion lineal y experto compartido, bajando la perdida de pensamiento de 1,506 a 1,196 y la de respuesta de 1,551 a 1,336.

Es relevante porque demuestra un flujo de destilacion de un MoE de gran tamano con tabla de n-gramas mediante ajuste selectivo de componentes y LoRA de bajo rango en hardware de consumo, y porque el modelo resultante hereda la modalidad image-text-to-text del checkpoint base, aunque el entrenamiento descrito es solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida (atencion + atencion lineal), 40 capas, 256 expertos enrutados por capa, experto compartido y tabla de lookup de n-gramas en capa 1 |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | 3B (segun el sufijo A3B del nombre; no se detalla en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint base se uso en BF16 y en 4-bit NF4 durante el entrenamiento) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 113,7 GB |
| Pipeline | image-text-to-text |
| Modelo base | OpenUncensored/Qwen4-35B-A3B-Uncensored |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo es un MoE hibrido de 40 capas con 256 expertos enrutados por capa y un experto compartido. La capa 1 incorpora una tabla de lookup con hash de 160M filas x 128 (20,5B parametros); cada token lee 16 filas (2-gramas y 3-gramas, 8 cabezas de hash cada una) y un bloque pequeno las mezcla mediante key_proj, value_proj, conv1d y tres normalizaciones (unos 21M parametros). La cabeza lm_head no esta atada al embedding y tiene 248.320 x 2.048 (unos 509M parametros). El vocabulario es de 248K tokens.

El entrenamiento consta de dos etapas. La etapa 1 congelo el cuerpo y ajusto la cabeza de salida, los pesos de lectura de la tabla y las filas de la tabla tocadas por los datos (79,0M lecturas totales, 20,2M filas distintas; las filas leidas al menos 5 veces cubren el 68% de las lecturas, 2,05M filas y 263M parametros, con MIN_HITS=5 y MAX_HITS=2000). Las filas se entrenan como delta disperso anadido por un forward hook; los pesos maestros FP32 y los estados AdamW residen en RAM de CPU. La perdida se calcula en bloques de 1.024 posiciones con checkpointing. Los learning rates fueron 1e-5 (cabeza), 5e-5 (pesos de lectura) y 5e-4 (filas de tabla), con 8 conversaciones por paso, 1 epoca, 5% de warmup y decaimiento lineal hasta el 10%, gradientes recortados a 1,0. El pico fue de 18,1 GB de VRAM y unos 45 s por paso.

La etapa 2 aplico un LoRA de rango 16 y alpha 16 (unos 19,2M parametros entrenables) sobre atencion, atencion lineal y el experto compartido, con 7.655 muestras y 41,0M tokens (11,2M entrenados: 6,28M de pensamiento y 4,93M de respuesta), renderizadas con reasoning_effort="xhigh". Los datos son 1.000 conversaciones multi-turno de narrador generadas por Bathory-X-26B-A4B-0.2 (profesor basado en Gemma 4 26B-A4B) con un modelo jugador separado escribiendo los turnos de usuario; 50 conversaciones quedaron en held-out con semilla fija. El formato de dialogo usa comillas para el dialogo y asteriscos para las acciones, con persona de narrador y personaje jugador en el system prompt. Solo se entrenan los tokens del narrador; los system prompts y turnos del jugador son contexto. El modelo emplea etiquetas think para el razonamiento.

## Capacidades

- Generacion de texto en ingles con enfoque en narracion, rol en primera persona y escritura guiada.
- Razonamiento previo a la respuesta mediante etiquetas think, entrenado con el pensamiento del profesor.
- Capacidad vision-language heredada del checkpoint base (pipeline image-text-to-text), aunque el fine-tune descrito es solo de texto.
- Conversaciones multi-turno con contexto de historial y system prompt con persona y personaje.
- Formato de narrador con dialogo entre comillas y acciones entre asteriscos.
- Modelo "uncensored" y "abliterated" segun los tags del repositorio.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Escritura interactiva de ficcion: el modelo actua como narrador en conversaciones multi-turno con persona y personaje definidos en el system prompt, usando comillas para dialogo y asteriscos para acciones, formato con el que fue entrenado.
- Rol por turnos en juegos de texto: el modelo mantiene el papel de narrador mientras un jugador o un modelo jugador escribe los turnos de usuario, gracias al entrenamiento sobre 1.000 conversaciones de ese tipo.
- Generacion de escenas con planificacion previa: las etiquetas think permiten que el modelo planifique la escena antes de escribir la respuesta, comportamiento reforzado en la etapa 2 con 6,28M tokens de pensamiento.
- Asistencia a escritura guiada: dado un system prompt con descripcion de personaje y escena, el modelo puede continuar narrativas y proponer acciones de personaje.
- Destilacion de estilo narrativo: el modelo puede servir como base para nuevos fine-tunes que repliquen el estilo de narracion del profesor Bathory-X-26B-A4B-0.2.
- Prototipado de pipelines de narracion sintetica: al estar entrenado con datos de SynthGen, encaja en flujos que generan conversaciones de narrador para construir datasets.
- Evaluacion de tecnicas de ajuste selectivo en MoE: el repositorio documenta el flujo de ajuste de bordes y LoRA de rango 16 sobre un MoE de 56,8B en una RTX 4090, util como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta perdidas en held-out:

| Metrica | Stock | Etapa 1 | Etapa 2 |
|---|---|---|---|
| Perdida de respuesta (held-out) | 1,815 | 1,552 | 1,336 |
| Perdida de pensamiento (held-out) | 1,506 | no aplica | 1,196 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa 113,7 GB en el repositorio, por lo que en BF16 requiere del orden de 114 GB de VRAM o descarga a RAM.
- En cuantizacion 4-bit NF4, el cuerpo congelado se cargo durante el entrenamiento con el embedding y unas 23 de 40 capas en RAM de sistema, en un equipo con 128 GB de RAM y una RTX 4090 de 24 GB.
- GPU recomendadas: para BF16, GPUs con 80 GB o mas (A100 80GB, H100); para cuantizacion 4-bit, una RTX 4090 de 24 GB es viable solo con offload parcial a RAM.
- Cabe en GPU de consumo (RTX 4090) unicamente con cuantizacion y offload a RAM de sistema; no cabe en una GPU de consumo en BF16.
- Opciones de despliegue: transformers con Unsloth para carga en 4-bit; el profesor se sirvio con llama.cpp, pero no se indica formato GGUF del estudiante. vLLM, Ollama y TGI: no disponible.
- Latencia y throughput: no disponible. Durante el entrenamiento en etapa 1 se registraron unos 45 s por paso con 8 conversaciones y pico de 18,1 GB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bathory 4 35B A3B | 56,8B totales, 3B activos (segun nombre) | no disponible | Narracion y rol, destilado de Bathory-X-26B-A4B-0.2 | Apache 2.0 | Hugging Face, 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | Base sin censura del Qwen4-35B-A3B | no disponible | Hugging Face (modelo base) |
| Bathory-X-26B-A4B-0.2 | 26B totales, 4B activos (segun nombre) | no disponible | Profesor de narracion y rol basado en Gemma 4 26B-A4B | no disponible | no disponible |

## Limitaciones y advertencias

- Es una primera version: el autor indica que no se han hecho pruebas exhaustivas ni se han establecido los mejores presets.
- Entrenado solo con texto en primera persona con perspectiva de narrador (usuario = protagonista, asistente = narrador); otros formatos dependen de extrapolacion del modelo.
- El pensamiento del modelo tiende a ser corto (unas pocas frases) y las escenas largas derivan, segun la propia model card.
- Solo ingles declarado; no hay soporte multilingue documentado.
- Riesgo de alucinacion no evaluado; no hay benchmarks de calidad ni de seguridad.
- Etiquetado como "uncensored" y "abliterated": puede producir contenido sin las restricciones habituales de seguridad, lo que exige filtros y politicas propias en produccion.
- La licencia Apache 2.0 se hereda del modelo base; el enlace de licencia de la model card apunta al repositorio de Qwen4-35B-A3B.
- El checkpoint ocupa 113,7 GB, lo que dificulta el despliegue sin cuantizacion u offload.
- La model card esta truncada en la descripcion del LoRA de la etapa 2; no se detallan todos los hiperparametros ni el contexto maximo de entrenamiento.
- Capacidad vision-language heredada del base pero no entrenada en este fine-tune; su comportamiento real no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nabbers1999/Bathory-4-35B-A3B
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/6686e9b5a244c4409d9ddf08/pMFn8X8xuVR26UCCzlLbj.png
