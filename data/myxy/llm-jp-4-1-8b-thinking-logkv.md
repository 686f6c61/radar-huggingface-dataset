# myxy/llm-jp-4.1-8b-thinking-logkv

## Resumen

LLM-jp 4.1 8B Thinking LogKV es un modelo experimental de investigación desarrollado por el usuario independiente myxy a partir de llm-jp/llm-jp-4.1-8b-thinking. Se trata de un fine-tuning por destilación en el que las 32 capas de atención del transformer original se sustituyen íntegramente por un mecanismo denominado LogKV, que agrupa jerárquicamente las claves y valores del pasado de la conversación y hace crecer el estado comprimido de forma logarítmica con la longitud de la secuencia.

El modelo tiene 8.617.463.808 parámetros totales y conserva el tokenizador y los pesos base del modelo LLM-jp 4.1 8B Thinking, sobre los que se añaden adaptadores LoRA en las proyecciones Q/K/V/O de todas las capas. La ventana de contexto de entrenamiento es de 4.096 tokens, y el modelo está orientado a generación de texto conversacional con modo de razonamiento (thinking) configurable en tres niveles: low, medium y high.

Su relevancia es acotada y experimental: el propio autor advierte que no se ha confirmado la calidad del modelo original, que en conversaciones largas aparecen derivas de tema y repeticiones severas, y que no es compatible con los motores de inferencia habituales para Llama. Es un artefacto de investigación sobre compresión de caché KV, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con atención LogKV en las 32 capas (sustituye la atención estándar); código custom (`llm_jp_logkv`) |
| Parametros totales | 8.617.463.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en destilación; el estado comprimido crece de forma logarítmica, pero no se garantiza la referencia correcta a contenidos largos |
| Tipos de cuantizacion | no disponible (distribución en BF16 para pesos base y FP32 para LoRA) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 para pesos y tokenizador; MIT para el código LogKV e interfaz de inferencia |
| Formato de pesos | safetensors en 5 fragmentos; pesos base en BF16 y LoRA adicional en FP32 |
| Parametros entrenables | 27.262.976 (LoRA rank 32, alpha 64, en Q/K/V/O de todas las capas) |
| Checkpoint | `distill-20261123`, step 9.171, 1 epoch |
| Chunk size LogKV | 4, con decaimiento fijo por nivel, inclusión del token actual, RoPE activo, sin CausalConv |
| Cabezas | Q: 32, proyección KV: 8, estado comprimido: 32 |
| Tamaño del repositorio | 17,3 GB |

## Arquitectura y entrenamiento

El modelo parte de llm-jp/llm-jp-4.1-8b-thinking (revisión 7c19bc90e49b717381e4f474ee95964c05217a28) y reemplaza la atención de las 32 capas por LogKV. Este mecanismo mantiene un estado comprimido de claves y valores organizado en niveles jerárquicos: los tokens recientes se conservan en bruto y los bloques antiguos se agregan por niveles con un factor de decaimiento fijo, de modo que el número de ranuras de memoria crece de forma logarítmica con la longitud de la secuencia en lugar de linealmente. El chunk size es 4, se incluye el token actual en el cálculo, se mantiene RoPE y no se emplea CausalConv. La proyección KV tiene 8 cabezas y el estado comprimido 32; las claves y valores se expanden y cada cabeza Q comprime de forma independiente.

El entrenamiento es una destilación del modelo profesor hacia el estudiante con atención LogKV. Solo se entrenan adaptadores LoRA (rank 32, alpha 64) sobre Q/K/V/O de todas las capas, con 27.262.976 parámetros entrenables. La función de pérdida combina la divergencia KL del profesor al estudiante sobre todo el vocabulario, más 0,1 veces la entropía cruzada del siguiente token, más 0,1 veces el MSE medio de salida de los 32 bloques. Se usaron 220.087 ejemplos de entrenamiento y 2.235 de validación, extraídos de los subconjuntos `llmjp_magpie_sft_v1.0`, `logical_math_coding_wizard8x22b` y `llmjp_extraction_wiki_ja_v0.3` del dataset llm-jp/llm-jp-4.1-thinking-sft-data (revisión cb4210190af6a0000fd91cb5bb8361ad6d6ade01), con 10.000 candidatos por nivel de esfuerzo (low/medium/high) y filtrado por longitud, formato conversacional y duplicados. 89.308 ejemplos de entrenamiento son conversaciones de dos turnos. La serie de entrenamiento es de 4.096 tokens.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento (thinking) con tres niveles de esfuerzo configurables: low, medium y high.
- Razonamiento multi-turno dentro de una misma sesión, con estado de conversación persistente en la interfaz web incluida.
- Soporte de plantilla de chat mediante `apply_chat_template` con el parámetro `reasoning_effort`.
- Separación de la traza de razonamiento y la respuesta final mediante canales (`<|channel|>final<|message|>`), no mediante etiquetas think.
- Inferencia en un solo dispositivo con generación greedy y muestreo; no soporta múltiples beams.
- Interfaz de chat local en streaming incluida en el repositorio, con selección de esfuerzo de razonamiento y límite de 2.048 tokens por turno.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de visión ni de audio.
- No se documenta soporte de agentes ni de razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Investigación sobre compresión de caché KV: el modelo sirve como banco de pruebas para estudiar cómo se degrada la calidad al sustituir la atención estándar por un estado jerárquico logarítmico, comparando sus salidas con las del modelo profesor en las mismas entradas.
- Experimentos de destilación con LoRA: dado que solo se entrenan 27,3 millones de parámetros sobre un modelo de 8,6 mil millones, es un caso práctico para estudiar la transferencia de capacidades desde un profesor con atención completa a un estudiante con atención comprimida.
- Prototipado de chat conversacional en japonés en local: la interfaz incluida (`chat.py`) permite levantar un servidor en `127.0.0.1:8000` y mantener conversaciones con estado entre turnos, útil para demos internas en una sola GPU.
- Evaluación de deriva temática en diálogos largos: el autor documenta un experimento de 24 turnos con repetición severa, lo que convierte al modelo en un caso de estudio para medir cuándo se rompe la coherencia en mecanismos de memoria comprimida.
- Pruebas de razonamiento con esfuerzo variable: los niveles low, medium y high permiten comparar el coste en tokens de pensamiento frente a la calidad de la respuesta final en tareas de matemáticas y lógica extraídas del subconjunto `logical_math_coding_wizard8x22b`.
- Extracción de información en textos japoneses: el subconjunto `llmjp_extraction_wiki_ja_v0.3` forma parte del entrenamiento, por lo que puede emplearse en tareas de extracción sobre artículos de Wikipedia en japonés, siempre con validación humana.
- Despliegue educativo en una RTX 3090: con un pico de memoria de aproximadamente 16,14 GiB en BF16, cabe en GPUs de consumo de 24 GiB, lo que facilita su uso en docencia o laboratorios con hardware limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una observación cualitativa de una conversación de 24 turnos (entrada de 898 tokens más 17.502 tokens generados) en la que se produjo una repetición de la palabra "foto" 149 veces consecutivas en el turno 22, con deriva temática desde el inicio. No hay datos de MMLU, HumanEval, GSM8K ni de comparación cuantitativa con el modelo profesor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,14 GiB de pico de asignación en PyTorch con BF16 en una RTX 3090 (24 GiB), según el experimento del autor.
- Descarga de pesos: aproximadamente 17,3 GB.
- GPU recomendadas: una GPU NVIDIA con soporte BF16; el autor cita RTX 3090 como referencia. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo con al menos 24 GiB; no se documenta su comportamiento en GPUs de 16 GiB o menos.
- Despliegue: `transformers` con `trust_remote_code=True` y `use_safetensors=True`; la interfaz web incluida usa `chat.py`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ni con `DynamicCache` estándar ni con los motores de inferencia habituales para Llama.
- Latencia y throughput: no disponibles.
- Entorno de referencia: Linux, Python 3.12, PyTorch 2.11.0 con CUDA 12.8, `huggingface-hub` 1.33.0.
- La opción `--device 0,1` permite cargar un modelo por GPU y atender conversaciones paralelas independientes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| myxy/llm-jp-4.1-8b-thinking-logkv | 8,62 B | 4.096 en entrenamiento | LogKV en 32 capas | Apache 2.0 (pesos) + MIT (código) | Hugging Face, 0 descargas |
| llm-jp/llm-jp-4.1-8b-thinking | no disponible en la información | no disponible en la información | atención estándar | no disponible en la información | Hugging Face (modelo base y profesor) |
| Alternativas de 8B con atención estándar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este modelo y su profesor ni con otras alternativas de la misma categoría. La única comparación documentada es estructural: el modelo aquí descrito sustituye la atención completa por LogKV y entrena únicamente 27,3 millones de parámetros adicionales sobre el modelo base.

## Limitaciones y advertencias

- Modelo experimental no oficial: el autor lo describe explícitamente como un modelo de investigación independiente, no validado frente al original.
- No se ha confirmado la calidad del modelo base ni la equivalencia con el profesor en memoria de largo alcance, precisión de razonamiento o calidad general.
- Deriva temática y repetición severa en conversaciones largas: el autor documenta mezcla de temas desde el inicio y 149 repeticiones consecutivas de una palabra en el turno 22 de un diálogo de prueba. Recomienda detener la generación y reiniciar la conversación si la respuesta se degrada.
- El crecimiento logarítmico del estado comprimido no garantiza que el modelo pueda referenciar correctamente contenidos largos; la longitud de entrenamiento es de 4.096 tokens.
- Incompatibilidad con motores de inferencia estándar: requiere `trust_remote_code=True`, no soporta `DynamicCache`, múltiples beams ni los runners habituales de Llama.
- Ejecución de código remoto: la carga del modelo ejecuta código Python incluido en el repositorio; el autor recomienda revisarlo antes de usarlo y fijar una revisión concreta mediante `--revision` o el parámetro `revision` en `from_pretrained`.
- La interfaz web no tiene autenticación y escucha solo en local por defecto; exponerla requiere medidas adicionales.
- Idiomas limitados a japonés e inglés; no se documenta comportamiento en castellano.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado, pero plausible dado el modo de razonamiento y las advertencias del autor.
- Uso comercial: los pesos y el tokenizador están bajo Apache 2.0, lo que permite uso comercial; el código LogKV e interfaz bajo MIT. Aun así, la falta de validación de calidad desaconseja su uso en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/myxy/llm-jp-4.1-8b-thinking-logkv
- README en inglés: https://huggingface.co/myxy/llm-jp-4.1-8b-thinking-logkv/blob/main/README.en.md
- Modelo base y profesor: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking
- Revisión fijada del modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-8b-thinking/tree/7c19bc90e49b717381e4f474ee95964c05217a28
- Dataset de destilación: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data
- Revisión fijada del dataset: https://huggingface.co/datasets/llm-jp/llm-jp-4.1-thinking-sft-data/tree/cb4210190af6a0000fd91cb5bb8361ad6d6ade01
- Licencia Apache 2.0: https://huggingface.co/myxy/llm-jp-4.1-8b-thinking-logkv/blob/main/LICENSE
- Licencia MIT del código: https://huggingface.co/myxy/llm-jp-4.1-8b-thinking-logkv/blob/main/LICENSE-MIT
- Aviso de cambios y atribución: https://huggingface.co/myxy/llm-jp-4.1-8b-thinking-logkv/blob/main/NOTICE
- Procedencia y hashes SHA-256: https://huggingface.co/myxy/llm-jp-4.1-8b-thinking-logkv/blob/main/provenance.json
