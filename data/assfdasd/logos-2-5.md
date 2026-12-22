# assFDASD/logos-2.5

## Resumen
Logos 2.5 (4B) es un ajuste fino del modelo Qwen/Qwen3-4B-Thinking-2507, desarrollado por el usuario assFDASD, orientado a razonamiento paso a paso, programacion en un solo archivo y depuracion practica. El modelo tiene 4.000 millones de parametros y se distribuye en formato GGUF para su uso con Ollama y llama.cpp, con cuantizaciones Q8_0 y Q4_K_M, ademas de adaptadores LoRA. Su propuesta principal es ofrecer capacidades de razonamiento y codigo en un modelo compacto que quepa en GPU de 8 GB de VRAM.

El modelo conserva las etiquetas think del modelo base en la variante Thinking publicada, y el autor ha anunciado una variante Instruct sin trazas de razonamiento para una fase posterior. El entrenamiento se realizo sobre 6.000 ejemplos con una mezcla centrada en codigo (35%), razonamiento (30%) y depuracion (20%), con un maximo de 1.536 tokens por ejemplo. La licencia es Apache 2.0 y el modelo esta etiquetado unicamente para ingles.

Es relevante ahora porque los modelos de 4B con capacidad de razonamiento y codigo permiten ejecutar asistentes locales en hardware de consumo, reduciendo costes de inferencia y dependencia de APIs externas, aunque con limitaciones claras de contexto y conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Thinking-2507) |
| Parametros totales | 4.0B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; entrenado con MAX_LEN = 1536 |
| Tipos de cuantizacion | Q8_0, Q4_K_M (GGUF); adaptadores LoRA en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, LoRA |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un transformer de 4.000 millones de parametros con modo de razonamiento explicito mediante etiquetas think. Sobre esa base se aplico un ajuste fino supervisado (SFT) con 6.000 ejemplos, MAX_LEN de 1.536 tokens, 1 epoca y 243 pasos. Las fuentes de datos citadas son KodCode/KodCode-V1-SFT-R1 (con backfill de KodCode-V1-SFT-4o), OpenCoder-LLM/opc-sft-stage2 (educational_instruct), m-a-p/CodeFeedback-Filtered-Instruction y HuggingFaceH4/ultrachat_200k (train_sft).

La mezcla de entrenamiento se reparte en codigo (35%, poliglota y verificado con tests), razonamiento (30%, trazas think verificadas), depuracion (20%, causa raiz, parche minimo y prevencion), ingles y chat (10%) y diseno de juegos (5%, bucles, colisiones y maquinas de estado en pygame, Godot, Unity y Canvas). La perdida de la ejecucion Thinking evoluciono de 0,566 en el paso 25 a 0,416 en el paso 50 y se estabilizo entre 0,411 y 0,447 en los pasos 75 a 125. Todo el pipeline (entrenamiento, copia del adaptador, fusion, conversion a GGUF, cuantizacion y subida) tardo 146,2 minutos en una unica Colab T4. No se documenta el uso de RLHF ni DPO.

## Capacidades
- Generacion de texto y razonamiento paso a paso con trazas de razonamiento (etiquetas think) en la variante Thinking.
- Programacion en un solo archivo en varios lenguajes, con soluciones verificadas mediante tests segun la mezcla de entrenamiento.
- Depuracion estructurada: identificacion de causa raiz, parche minimo y medidas de prevencion.
- Conversacion multi-turno en ingles con respuestas fundamentadas.
- Diseno de juegos: bucles, deteccion de colisiones y maquinas de estado en pygame, Godot, Unity y Canvas.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial, mediante trazas think; no se documenta integracion de agentes.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales: modo Thinking con etiquetas think; no se documentan vision ni audio.

## Casos de uso
- Generacion de codigo en un solo archivo: el modelo puede producir scripts completos y autocontenidos (por ejemplo, un clon de Snake en Python con pygame) gracias a que el 35% del entrenamiento se centra en codigo poliglota verificado con tests.
- Depuracion asistida en desarrollo: recibiendo una funcion defectuosa, el modelo devuelve causa raiz, parche minimo y prevencion, un flujo directamente alineado con el 20% de la mezcla de entrenamiento dedicado a debugging.
- Asistencia a estudiantes de programacion: el modo Thinking expone trazas de razonamiento paso a paso que permiten revisar y verificar cada etapa de una solucion, util en entornos educativos.
- Prototipado rapido de videojuegos: el 5% de entrenamiento en diseno de juegos permite generar bucles de juego, colisiones y maquinas de estado para pygame, Godot, Unity o Canvas en un modelo local.
- Asistentes locales en GPU de consumo: con cuantizacion Q8_0 o Q4_K_M el modelo cabe en GPU de 8 GB de VRAM, lo que permite ejecutar un asistente de codigo y razonamiento sin depender de APIs en la nube.
- Chat tecnico en ingles multi-turno: el 10% de entrenamiento en ingles y chat y el soporte conversacional permiten mantener conversaciones tecnicas centradas en codigo y logica.
- Razonamiento sobre acertijos y problemas matematicos: el 30% de datos de razonamiento con trazas verificadas hace al modelo adecuado para resolver problemas de logica y matematicas paso a paso.

## Benchmarks y rendimiento
El autor indica que las evaluaciones del modelo ajustado estan pendientes de pruebas locales. La model card incluye la referencia del modelo base antes del ajuste fino y dos modelos comparables:

| Modelo | MMLU-Pro | GPQA Diamond | LiveCodeBench (v6) |
|---|---|---|---|
| Logos 2.5 Thinking (ajustado) | pendiente | pendiente | pendiente |
| Base Thinking (antes del ajuste fino) | 74,0% | 65,8% | 55,2% |
| Claude 3.5 Sonnet (octubre 2024) | 78,0% | 65,0% | 38,9% |
| Gemma 4 E4B | 69,4% | 58,6% | 52,0% |

No se han publicado resultados de benchmarks del modelo ajustado en la informacion disponible; los valores de la fila base corresponden al modelo previo al ajuste fino.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; el autor recomienda Q8_0 para GPU de 8 GB o mas y Q4_K_M para menor huella de VRAM y contexto mas largo.
- GPU recomendadas: el autor menciona GPU de 8 GB de VRAM como objetivo; el entrenamiento se ejecuto en una Colab T4.
- GPU de consumo: el modelo esta disenado para caber en GPU de 8 GB; no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: Ollama (con Modelfiles incluidos), llama.cpp mediante los GGUF, y transformers con los pesos safetensors o adaptadores LoRA. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Logos 2.5 Thinking (4B) | 4.0B | no disponible (MAX_LEN 1536 en entrenamiento) | benchmarks del ajuste pendientes | apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen3-4B-Thinking-2507 (base) | 4.0B | no disponible | MMLU-Pro 74,0%, GPQA Diamond 65,8%, LiveCodeBench v6 55,2% | no disponible en la informacion | Hugging Face |
| Gemma 4 E4B | no disponible | no disponible | MMLU-Pro 69,4%, GPQA Diamond 58,6%, LiveCodeBench v6 52,0% | no disponible en la informacion | no disponible en la informacion |
| Claude 3.5 Sonnet (octubre 2024) | no disponible | no disponible | MMLU-Pro 78,0%, GPQA Diamond 65,0%, LiveCodeBench v6 38,9% | propietaria | API de Anthropic |

## Limitaciones y advertencias
- Capacidad de 4B: el conocimiento general, detalles de librerias poco comunes y casos limite sutiles son mas estrechos que en modelos de escala frontera.
- Techo de contexto: el ajuste fino se realizo con MAX_LEN = 1536, por lo que el modelo rinde mejor en codigo de un solo archivo, algoritmos y depuracion que en bases de codigo grandes con multiples archivos.
- Idioma: etiquetado unicamente para ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; en un modelo de 4B con conocimiento general limitado el riesgo existe en preguntas fuera de codigo y razonamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Thinking-2507 tiene su propia licencia que conviene verificar antes de produccion.
- Variante Instruct: anunciada pero no publicada; los archivos GGUF de la variante Instruct aparecen como planificados.
- Benchmarks: no hay resultados verificados del modelo ajustado, por lo que las cifras de rendimiento real del ajuste no estan confirmadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no tiene validacion de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/assFDASD/logos-2.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Ollama: https://ollama.com
- Banner: https://huggingface.co/assFDASD/logos-2.5/resolve/main/banner.jpg
- Tarjeta de variantes: https://huggingface.co/assFDASD/logos-2.5/resolve/main/variants-card.jpg
- Mezcla de entrenamiento: https://huggingface.co/assFDASD/logos-2.5/resolve/main/model-focus.jpg
- GGUF Q8_0: https://huggingface.co/assFDASD/logos-2.5/resolve/main/logos25-thinking-q8_0.gguf
- Modelfile Q8_0: https://huggingface.co/assFDASD/logos-2.5/resolve/main/Modelfile.thinking.q8
- GGUF Q4_K_M: https://huggingface.co/assFDASD/logos-2.5/resolve/main/logos25-thinking-q4_k_m.gguf
- Modelfile Q4_K_M: https://huggingface.co/assFDASD/logos-2.5/resolve/main/Modelfile.thinking
