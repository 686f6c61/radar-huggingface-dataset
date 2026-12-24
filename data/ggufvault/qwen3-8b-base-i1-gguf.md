# ggufvault/Qwen3-8B-Base-i1-GGUF

## Resumen

`ggufvault/Qwen3-8B-Base-i1-GGUF` es una recopilación de pesos cuantizados en formato GGUF del modelo base `Qwen/Qwen3-8B-Base`, publicada por el usuario ggufvault. Se trata, por tanto, de una redistribución cuantizada y no de un modelo entrenado desde cero: el trabajo del autor consiste en aplicar cuantización IQ4_XS con matriz de importancia (imatrix) mediante llama.cpp para reducir el peso del modelo original (8.190.735.360 parámetros) a un repositorio de 5,1 GB.

El modelo resuelve el problema de ejecutar un transformer de 8,19B parámetros en hardware de consumo o en servidores sin GPU de gran memoria, manteniendo una ventana de contexto de 32.768 tokens. Al estar construido sobre Qwen3-8B-Base, hereda la arquitectura Qwen3ForCausalLM y la licencia Apache 2.0 del original, lo que facilita su uso comercial sin restricciones adicionales.

Es relevante ahora porque permite desplegar localmente un modelo de 8B con contexto de 32K en herramientas como Ollama, llama.cpp, LM Studio, Jan o Open WebUI, con un peso en disco de aproximadamente 5 GB en la cuantización principal. La model card incluye la plantilla de chat ChatML de Qwen y el formato de llamada a herramientas, aunque conviene recordar que el modelo base no está ajustado específicamente para diálogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 8.190.735.360 (8,19B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_XS (edicion i1-GGUF con imatrix); los K-Quants estaticos Q8_0, Q6_K, Q5_K_M y Q4_K_M estan en el repo hermano ggufvault/Qwen3-8B-Base-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con tensor de salida y embeddings protegidos en Q8_0) |

## Arquitectura y entrenamiento

La arquitectura subyacente es `Qwen3ForCausalLM`, un transformer causal decoder-only denso de 8,19B parámetros con una ventana máxima de 32.768 tokens. El repositorio no entrena ni ajusta el modelo: parte de `Qwen/Qwen3-8B-Base` y aplica cuantización no lineal del tipo IQ (IQ4_XS) generada con llama.cpp, empleando una matriz de importancia (imatrix) para ponderar la precisión de cada tensor según su relevancia. Como salvaguarda, los tensores de salida y de embeddings se mantienen en Q8_0.

La model card no documenta detalles del entrenamiento original de Qwen3-8B-Base (número de tokens, composición del dataset, uso de RLHF o DPO), por lo que esos datos deben consultarse en la ficha del modelo base. Sí se incluye la plantilla de chat ChatML embebida en el GGUF (`tokenizer.chat_template`, 4.116 caracteres, copiada de Qwen/Qwen3-8B-Base) con soporte para llamadas a herramientas y para etiquetas think en el formato de razonamiento. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

## Capacidades

- Generación de texto en formato conversacional mediante ChatML, con soporte de roles system, user y assistant.
- Llamada a herramientas y funciones: la plantilla incluye el bloque `<tools>` y el formato `<tool_call>` con argumentos en JSON.
- Razonamiento en varios pasos mediante las etiquetas think integradas en la plantilla.
- Relleno de contexto y continuación de texto propios de un modelo base (completado de documentos, summarización, generación condicionada).
- Capacidades multilingües: la model card no declara la lista de idiomas soportados (no disponible).
- Visión y audio: no disponible / no soportado según la información del repositorio.
- Compatible con los endpoints de la API de Hugging Face (etiqueta `endpoints_compatible`).

## Casos de uso

- Despliegue local de un asistente conversacional: con los 32.768 tokens de contexto y la plantilla ChatML embebida, el modelo puede ejecutarse en Ollama o llama.cpp para conversaciones multi-turno en el equipo del desarrollador sin depender de servicios externos.
- Generación de código en pipelines internos: el soporte de tool calling permite integrar el modelo en flujos donde debe invocar funciones (búsqueda, ejecución de tests, consulta de repositorios) mediante el formato `<tool_call>`.
- Resumen y extracción sobre documentos largos: la ventana de 32K token permite procesar contratos, informes o incidencias completos en una sola pasada, útil para tareas batch de extracción estructurada.
- Prototipado de agentes en local: la combinación de etiquetas think y tool calling hace posible construir agentes de razonamiento multi-paso sobre un hardware moderado para experimentación en investigación.
- Evaluación comparativa de cuantizaciones: al existir una edición i1-GGUF (imatrix) y un repositorio hermano con K-Quants, se pueden medir diferencias de perplejidad y latencia entre IQ4_XS y Q4_K_M sobre la misma tarea.
- Servicio de autocompletado y generación condicionada: al derivar de un modelo base, encaja en escenarios de continuación de texto y reescritura masiva de documentación técnica dentro de una intranet.
- RAG interno con indexación propia: el contexto de 32K permite incluir varios fragmentos recuperados en el prompt, reduciendo la necesidad de un modelo de mayor tamaño en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 5,1 GB, lo que corresponde a una cuantización IQ4_XS de un modelo de 8,19B parámetros; la VRAM estimada para inferencia ronda esa cifra más el cache KV para el contexto.
- Con contexto corto cabe en GPU de consumo con 8 GB de VRAM; para contexto cercano a 32K conviene disponer de 12-16 GB.
- GPUs recomendadas para uso cómodo: RTX 4090, RTX 3090, L40S o A10; en entornos de servidor, A100 o H100 para mayor throughput.
- Despliegue compatible con llama.cpp, Ollama, LM Studio, Jan y Open WebUI; también es posible servir con vLLM o TGI si se dispone de los pesos en formato adecuado o se convierte.
- Latencia y throughput exactos: no disponibles en la información proporcionada; dependerán de la GPU y del número de token de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Qwen3-8B-Base-i1-GGUF (este) | 8,19B | 32.768 | IQ4_XS (iMatrix) | Apache 2.0 | Hub HF, 5,1 GB |
| ggufvault/Qwen3-8B-Base-GGUF | 8,19B | 32.768 | Q8_0, Q6_K, Q5_K_M, Q4_K_M | Apache 2.0 | Hub HF (repo hermano) |
| Qwen/Qwen3-8B-Base | 8,19B | 32.768 | safetensors sin cuantizar | Apache 2.0 | Hub HF |

La comparativa se limita a la familia Qwen3-8B porque los modelos comparables (otros cuantizados del mismo base) no constan en la información disponible.

## Limitaciones y advertencias

- Es un modelo base cuantizado, no un modelo ajustado para instrucciones: pese a que la plantilla ChatML está embebida, el comportamiento conversacional puede ser irregular comparado con una versión instruct.
- La cuantización IQ4_XS introduce pérdida de precisión frente a los pesos originales; la cuantización K-Quant Q8_0 del repositorio hermano es preferible para usos sensibles.
- Riesgo de alucinación típico de un modelo de 8B en preguntas factuales y tareas de razonamiento complejo; no se han publicado benchmarks para esta cuantización concreta.
- La model card no indica la lista de idiomas soportados; no se debe asumir cobertura multilingüe sin verificación empírica.
- Aunque la licencia Apache 2.0 permite uso comercial, la cuantización proviene de un repositorio de terceros (ggufvault) y no de la publicación oficial de Qwen; conviene verificar la integridad de los archivos y su procedencia.
- El repositorio no registra descargas ni likes, y no dispone de evaluaciones comunitarias publicadas: el soporte y la validación son mínimos.
- La ventana declarada es de 32.768 tokens, pero el rendimiento más allá de ciertos umbrales no está documentado para esta cuantización.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/ggufvault/Qwen3-8B-Base-i1-GGUF)
- [Modelo base Qwen/Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base)
- [Repositorio hermano con K-Quants estáticos](https://huggingface.co/ggufvault/Qwen3-8B-Base-GGUF)
- [Perfil de ggufvault](https://huggingface.co/ggufvault)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
