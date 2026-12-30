# cosmichackerx/qwen3-1.7b-codereason

## Resumen

Qwen3-1.7B-CodeReason es un ajuste fino del modelo Qwen3-1.7B de Alibaba Qwen, desarrollado por el usuario cosmichackerx y publicado en Hugging Face en diciembre de 2026. El modelo se ha entrenado con QLoRA sobre 1.000 ejemplos curados de razonamiento de cadena de pensamiento (chain-of-thought) y código Python, empleando el dataset propio codereason-1k junto con OpenMathReasoning-mini y python_code_instructions_18k_alpaca.

Su relevancia radica en empaquetar capacidad de código y razonamiento matemático en un modelo de 1,7 mil millones de parámetros con licencia Apache 2.0, lo que permite ejecutarlo en GPU de consumo, en portátiles con llama.cpp o mediante Ollama. Se distribuye en safetensors de 16 bits y GGUF cuantizado en Q4_K_M, lo que facilita su despliegue tanto en Transformers como en entornos locales.

El contexto y la arquitectura heredan directamente de la familia Qwen3, aunque el autor no detalla la arquitectura interna del modelo base en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer dense basada en Qwen3-1.7B, ajustada con QLoRA (r=16, lora_alpha=16) |
| Parametros totales | 1,7B (heredados del modelo base; no verificado en la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; durante el entrenamiento se uso max_seq_length=1536 |
| Tipos de cuantizacion | Safetensors en 16 bits; GGUF Q4_K_M |
| Idiomas soportados | Ingles (segun etiqueta language: en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, la variante densa de 1,7B de la familia Qwen3. El ajuste se ha realizado con Unsloth QLoRA utilizando el checkpoint base unsloth/Qwen3-1.7B-unsloth-bnb-4bit, con configuración r=16, lora_alpha=16, max_steps=80 y max_seq_length=1536. Los pesos resultantes se fusionaron y exportaron en safetensors de 16 bits, además de generar una versión GGUF cuantizada en Q4_K_M lista para Ollama y llama.cpp.

El entrenamiento se realizó sobre el dataset cosmichackerx/codereason-1k (1.000 muestras curadas de razonamiento y código Python), complementado con unsloth/OpenMathReasoning-mini y iamtarun/python_code_instructions_18k_alpaca. La pérdida final de entrenamiento reportada es 0,5952. No se indica en la model card si se aplicaron fases de RLHF, DPO o similares, ni detalles adicionales sobre la composición exacta de los datos por tarea.

## Capacidades

- Generación de texto y razonamiento con cadenas de pensamiento (etiquetas think heredadas de Qwen3).
- Generación de código Python orientada a algoritmos y problemas de programación.
- Resolución de problemas matemáticos paso a paso.
- Conversación multi-turno con formato de chat compatible con el chat template de Qwen3.
- Ejecución mediante Transformers (AutoModelForCausalLM) y mediante llama.cpp/Ollama a través del GGUF Q4_K_M.
- Compatibilidad con el pipeline text-generation y con text-generation-inference (etiqueta tgi).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Asistente local de programación en Python: el modelo puede recibir una función de usuario en el formato chat de Qwen3 y devolver código con explicación paso a paso, siendo adecuado para escritorios o prototipos donde no se dispone de GPU profesional.
- Apoyo a estudiantes de algoritmos: resolución razonada de ejercicios clásicos (ordenación, búsqueda, recursión, estructuras de datos) con la cadena de pensamiento intercalada en etiquetas think, útil como explicación didáctica.
- Generación de fragmentos de código en notebooks: integrado con un script que envuelva el chat template y llame al modelo mediante Transformers, sirve para autocompletar celdas a partir de descripciones en lenguaje natural.
- Despliegue en portátil vía Ollama: con el GGUF Q4_K_M se puede ejecutar `ollama run hf.co/cosmichackerx/qwen3-1.7b-codereason` en equipos sin GPU dedicada para pruebas de prompts y prototipado interactivo.
- Resolución de problemas matemáticos de nivel escolar y universitario básico: el entrenamiento con OpenMathReasoning-mini permite obtener explicaciones paso a paso de ecuaciones, derivadas o aritmética simbólica dentro del límite de 1536 tokens de secuencia de entrenamiento.
- Evaluación comparativa de ajustes finos pequeños: por su tamaño, el modelo sirve como referencia en estudios de QLoRA y en benchmarks caseros de cadena de pensamiento frente a Qwen3-1.7B base.
- Generación de tests unitarios para funciones Python: partiendo del código fuente del usuario, el modelo puede proponer pruebas sencillas con pytest, siempre que el contexto no exceda la ventana práctica del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sólo reporta la pérdida final de entrenamiento (0,5952) y no incluye evaluaciones sobre MMLU, HumanEval, GSM8K, MBPP ni conjuntos equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en 16 bits (1,7B parámetros) y del orden de 1-1,4 GB con el GGUF Q4_K_M. El tamaño del repositorio (4,6 GB) incluye ambos formatos.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, GTX 1660 Super, RTX 4060, etc.) puede ejecutar la versión en 16 bits con holgura. En GPUs con menos VRAM, usar el GGUF Q4_K_M.
- Cabe en GPUs de consumo actuales (RTX 3060, 4070, 4090, Apple Silicon con Metal) y en placas con 8 GB de VRAM sin problemas.
- Opciones de despliegue: Transformers con AutoModelForCausalLM; llama.cpp y Ollama con el archivo qwen3-1.7b-codereason-Q4_K_M.gguf; text-generation-inference por la etiqueta tgi; endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia cualitativa, un modelo denso de 1,7B en Q4_K_M se ejecuta a velocidad interactiva en una GPU de consumo moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cosmichackerx/qwen3-1.7b-codereason | 1,7B | No disponible (entrenado con 1536) | Apache 2.0 | Safetensors, GGUF Q4_K_M | Ajuste QLoRA de Qwen3-1.7B centrado en código Python y matemáticas |
| Qwen/Qwen3-1.7B (base) | 1,7B | Según el modelo base de Qwen3 | Apache 2.0 | Safetensors | Modelo base oficial; sin ajuste específico en código/mate |
| unsloth/Qwen3-1.7B-unsloth-bnb-4bit | 1,7B | Igual que el base | Apache 2.0 | 4 bits (bnb) | Checkpoint de partida del ajuste, cuantizado en 4 bits para QLoRA |
| Otros ajustes de código de ~1-2B (p. ej. derivados de Qwen2.5-Coder-1.5B) | 1,5-2B | Variable | Variable (Apache 2.0 o superior) | Safetensors, GGUF | No se dispone de datos comparativos directos en la información proporcionada |

No se han publicado números de benchmark comparativos en la información disponible; la comparativa anterior se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El tamaño (1,7B) y el presupuesto de entrenamiento (80 pasos de QLoRA sobre 1.000 muestras) limitan la profundidad del ajuste: la propia model card advierte que el modelo funciona mejor en tareas de código Python focalizadas, algoritmos y matemáticas paso a paso.
- Riesgo de errores de sintaxis o notación: el autor señala que la depuración multiarchivo compleja o el formateo LaTeX pesado pueden producir errores; conviene verificar el código y las ecuaciones antes de usarlos en producción.
- Sesgo de dominio: el ajuste está orientado a Python y matemáticas, por lo que en otros lenguajes (C++, Rust, JavaScript, etc.) el rendimiento puede degradarse respecto al Qwen3-1.7B base.
- Idiomas: la model card sólo declara inglés; no hay evaluación en castellano ni en otros idiomas.
- Contexto: el entrenamiento usó secuencias de hasta 1.536 tokens; no se documenta la longitud de contexto soportada en inferencia, y el modelo puede degradarse con prompts muy largos.
- Alucinaciones: como todo modelo de 1,7B ajustado con un dataset pequeño, puede inventar APIs, librerías o pasos matemáticos incorrectos.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar la atribución correspondiente a Qwen y a cosmichackerx.
- En producción, especialmente para generación de código que se ejecutará, se recomienda añadir validación automática (linters, tests) y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cosmichackerx/qwen3-1.7b-codereason
- Dataset de entrenamiento codereason-1k: https://huggingface.co/datasets/cosmichackerx/codereason-1k
- Dataset OpenMathReasoning-mini: https://huggingface.co/datasets/unsloth/OpenMathReasoning-mini
- Dataset python_code_instructions_18k_alpaca: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Modelo base Qwen/Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Checkpoint QLoRA de partida: https://huggingface.co/unsloth/Qwen3-1.7B-unsloth-bnb-4bit
- Space WebGPU del autor (ChatForge): https://huggingface.co/spaces/cosmichackerx/chatforge-webgpu
- Otros modelos del autor enlazados en la model card:
  - https://huggingface.co/cosmichackerx/whisper-large-v3-turbo-rtl
  - https://huggingface.co/cosmichackerx/qwen3-4b-roman-urdu
  - https://huggingface.co/cosmichackerx/llama3.2-3b-roastmaster
  - https://huggingface.co/cosmichackerx/nova-novel-writer-v1
  - https://huggingface.co/datasets/cosmichackerx/roman-urdu-instruct-5k
  - https://huggingface.co/datasets/cosmichackerx/roastmaster-1k
