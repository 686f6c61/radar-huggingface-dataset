# elrashid/gemma-2-9b-it-GPTQ-4bit

## Resumen

`elrashid/gemma-2-9b-it-GPTQ-4bit` es una cuantizacion GPTQ de 4 bits del modelo `google/gemma-2-9b-it` de Google DeepMind, publicada por el usuario elrashid. No se trata de un modelo nuevo, sino de una version comprimida del Gemma 2 de 9.000 millones de parametros en su variante instruction-tuned, pensada para reducir los requisitos de memoria en inferencia manteniendo el comportamiento del modelo original.

El modelo base Gemma 2 9B es un transformer decoder-only con atencion alternada entre local y global (sliding window attention) y destilacion de un modelo mayor durante el entrenamiento. Esta version cuantizada conserva la licencia Gemma del modelo fuente y los pesos en formato safetensors, con un tamano de repositorio de 6,2 GB.

La relevancia de esta ficha es practica: permite desplegar un modelo de 9B con instrucciones en GPUs de consumo con VRAM limitada. La cuantizacion se genero con GPTQModel 7.12.2, torch 2.13.0 y transformers 5.20.2, usando grupo de 128 y calibracion sobre `allenai/c4` (128 fragmentos de 2.048 tokens, semilla 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con atencion local/global alternada |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 soporta 8.192 tokens) |
| Tipos de cuantizacion | GPTQ 4 bits, group size 128 |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | safetensors (cuantizados GPTQ) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 9B, un transformer decoder-only de Google con atencion por ventanas deslizantes intercalada con atencion global completa, lo que reduce el coste computacional en contextos largos. El modelo base fue entrenado por destilacion desde un modelo de mayor tamano y posteriormente ajustado con instrucciones (variante `-it`), aunque los detalles exactos de tokens de entrenamiento, composicion del dataset y etapas de RLHF/DPO no se recogen en la informacion disponible.

Esta publicacion concreta no reentrena el modelo: aplica cuantizacion post-entrenamiento con GPTQModel 7.12.2 sobre el checkpoint original. La calibracion se realizo con 128 fragmentos de 2.048 tokens del dataset `allenai/c4` (revision `1588ec454efa1a09f29cd18ddd04fe05fc8653a2`, semilla 0) y group size 128. El autor incluye un fichero `calibration_record.txt` con la marca temporal del proceso. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal propias de esta cuantizacion.

## Capacidades

- Generacion de texto en modo conversacional (modelo instruction-tuned).
- Razonamiento de varios pasos y respuesta a instrucciones complejas.
- Generacion y explicacion de codigo, heredada del modelo base.
- Razonamiento matematico basico e intermedio.
- Soporte multilingue heredado del modelo base (los idiomas concretos no se detallan en la informacion disponible).
- Capacidad de mantener conversaciones multi-turno dentro de la ventana de contexto del modelo base.
- No se documenta soporte explicito de tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Asistente conversacional autoalojado: desplegar el modelo en una GPU de consumo para atender consultas de usuarios en una aplicacion interna, aprovechando la reduccion de memoria del formato GPTQ 4 bits frente al checkpoint en bf16.
- Generacion de codigo en entornos con VRAM limitada: usar el modelo como copiloto local en estaciones de trabajo con una sola GPU, generando fragmentos de codigo y explicaciones sin depender de APIs externas.
- Prototipado rapido de aplicaciones LLM: validar prompts, flujos de razonamiento y formatos de salida antes de migrar a un despliegue mayor, gracias al menor coste de memoria.
- Procesamiento por lotes de textos: clasificacion, resumen o extraccion de informacion sobre documentos en pipelines offline donde el throughput importa mas que la latencia interactiva.
- Educacion y experimentacion: servir como modelo de referencia para estudiar el impacto de la cuantizacion GPTQ 4 bits frente al modelo original en tareas concretas.
- Evaluacion comparativa de cuantizaciones: usar esta version como punto de comparacion frente a otras tecnicas (AWQ, GGUF) sobre el mismo modelo base para medir degradacion de calidad.
- Chatbot de soporte en demo publica: desplegar una instancia con vLLM o TGI en una GPU unica para demostraciones con contexto moderado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB solo para los pesos en GPTQ 4 bits, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB de VRAM para contextos moderados.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para despliegue comodo; A100/H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM (por ejemplo RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 16 GB), con margen limitado en contextos largos.
- Opciones de despliegue: vLLM, Text Generation Inference (TGI) y AutoGPTQ/transformers con soporte GPTQ; llama.cpp y Ollama no aplican directamente a este formato safetensors GPTQ salvo conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| elrashid/gemma-2-9b-it-GPTQ-4bit | 9,24B | no disponible | GPTQ 4 bits | Gemma | Hugging Face |
| google/gemma-2-9b-it | 9,24B | 8.192 tokens (modelo base) | bf16/fp16 | Gemma | Hugging Face |
| Mistral 7B Instruct | 7,2B | 32.768 tokens | bf16, GGUF, AWQ, GPTQ | Apache 2.0 | Hugging Face |
| Llama 3.1 8B Instruct | 8,0B | 131.072 tokens | bf16, GGUF, AWQ, GPTQ | Llama 3.1 Community | Hugging Face |

La comparativa con Mistral 7B y Llama 3.1 8B se ofrece como referencia de categoria; los datos de rendimiento de este checkpoint cuantizado no estan disponibles para una comparacion cuantitativa.

## Limitaciones y advertencias

- La cuantizacion GPTQ 4 bits puede introducir degradacion de calidad respecto al modelo en bf16, especialmente en tareas de razonamiento matematico y generacion de codigo.
- Riesgo de alucinacion inherente al modelo base Gemma 2; no se ha evaluado especificamente en esta version cuantizada.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La licencia Gemma impone terminos de uso de Google que deben revisarse antes de cualquier uso comercial; esta cuantizacion mantiene dicha licencia.
- El repositorio no tiene descargas ni likes y fue creado recientemente; no hay evidencia de validacion por la comunidad ni de pruebas de calidad publicadas.
- El pipeline de la model card no esta definido, lo que puede complicar el uso automatico en algunas plataformas.
- El contexto maximo no se especifica en la informacion de esta publicacion; conviene verificar la configuracion del tokenizer y del modelo antes de asumir la ventana del modelo base.
- No se documentan idiomas soportados ni capacidades de tool calling en esta publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-GPTQ-4bit
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- GPTQModel: https://github.com/ModelCloud/GPTQModel
