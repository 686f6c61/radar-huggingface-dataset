# 693448Manu/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Qwen3-1.7B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen3-1.7B de Alibaba Qwen, publicada por el usuario 693448Manu bajo el identificador DAMBot. Se trata de una conversión realizada con el espacio GGUF-my-repo de llama.cpp que empaqueta los pesos originales en cuantización Q4_K_M (4 bits con mezcla de bloques), reduciendo el repositorio a 1,3 GB frente a los aproximadamente 4 GB del modelo en precisión completa. El modelo base cuenta con 2.031.739.904 parámetros y se distribuye bajo licencia Apache 2.0.

El interés de esta ficha radica en que documenta un caso real de despliegue local de un modelo pequeño en hardware de consumo: el autor aporta mediciones de velocidad (169,92 tokens/s en Q4_K_M y 107,02 tokens/s en Q8_0 sobre una RTX 5060 Laptop), consumo de memoria (1,6 GB y 2,4 GB respectivamente con num_ctx 4096) y una batería de evaluación cualitativa de 10 preguntas. Es un artefacto pensado para asistentes de estudio en castellano, con un Modelfile de ejemplo para Ollama que fija temperature 0.3, top_p 0.8 y num_ctx 4096.

La relevancia práctica es doble: por un lado, demuestra que un modelo de 1,7B cuantizado a 4 bits cabe holgadamente en GPUs de portátil con 8 GB de VRAM; por otro, evidencia las limitaciones típicas de esa escala, ya que el propio autor reporta alucinaciones, fallos en cálculos sencillos, mezcla ocasional de portugués y errores de concordancia en español. No es un modelo para producción crítica, sino para prototipado, estudio y tareas de baja exigencia con verificación humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), según el modelo base Qwen/Qwen3-1.7B |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el Modelfile de ejemplo usa num_ctx 4096) |
| Tipos de cuantizacion | Q4_K_M (esta versión); existe Q8_0 del mismo autor |
| Idiomas soportados | es (declarado en la model card); el modelo base Qwen3 es multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (fichero qwen3-1.7b-q4_k_m.gguf); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. Esta ficha no modifica ni reentrena el modelo: la conversión a GGUF y la cuantización Q4_K_M se realizaron con llama.cpp a través del espacio GGUF-my-repo, por lo que los detalles de entrenamiento (número de tokens, composición del dataset, fases de RLHF o DPO) deben consultarse en la model card original de Qwen/Qwen3-1.7B, no incluida en la información disponible.

La innovación técnica de este artefacto no está en la arquitectura sino en el empaquetado: la cuantización Q4_K_M aplica cuantización de 4 bits con escalas por bloques, lo que reduce el peso a 1,3 GB y permite inferencia en CPU y GPU de gama media. El autor documenta además el uso de la etiqueta de control `/no_think` en el prompt de sistema para desactivar el modo de razonamiento extendido de Qwen3, lo que reduce la latencia en tareas conversacionales simples.

## Capacidades

- Generación de texto conversacional en español, orientada a un asistente de estudio (DAMBot) para alumnado de formación profesional.
- Razonamiento básico de un solo paso: el autor reporta 16/20 aciertos en Q4_K_M y 19/20 en Q8_0 sobre una batería de 10 preguntas evaluadas con dos criterios.
- Soporte de modo de razonamiento de Qwen3 mediante etiquetas think, desactivable con `/no_think` en el prompt de sistema.
- Inferencia local en Ollama y llama.cpp, con integración vía Modelfile y comandos `ollama pull`, `ollama create` y `ollama run`.
- Compatibilidad con endpoints de Hugging Face (tag endpoints_compatible) y con el servidor HTTP de llama.cpp (`llama-server`).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información proporcionada.

## Casos de uso

- Asistente de estudio para alumnado de formación profesional: el Modelfile de ejemplo configura un sistema que responde en español, de forma breve y clara, y admite que el modelo diga que no sabe algo; encaja en un aula con portátiles de gama media gracias a los 1,6 GB de memoria en uso.
- Prototipado rápido de chatbots en local: con `ollama pull hf.co/693448Manu/Qwen3-1.7B-Q4_K_M-GGUF` se obtiene un endpoint conversacional en minutos, sin necesidad de GPU dedicada de datacenter.
- Generación de borradores de texto en castellano con revisión humana: adecuado para resúmenes, apuntes o correos de baja criticidad, siempre que se valide la salida por el riesgo de alucinación documentado.
- Pruebas de comparación de cuantizaciones: el autor publica una versión Q8_0 paralela, lo que permite medir el impacto de la cuantización en calidad (16/20 frente a 19/20) y velocidad (169,92 frente a 107,02 tokens/s) sobre el mismo hardware.
- Docencia e investigación sobre cuantización GGUF: sirve como caso de estudio reproducible de conversión con GGUF-my-repo y de despliegue con llama.cpp en Windows 11 con GPU de portátil.
- Experimentos de prompting con modo de razonamiento: la posibilidad de activar o desactivar las etiquetas think permite comparar latencia y calidad en tareas de una sola pregunta.
- Asistente offline en entornos sin conectividad: al ejecutarse con llama.cpp u Ollama sobre un fichero GGUF local, no requiere llamadas a API externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor aporta mediciones propias de velocidad, memoria y una evaluación cualitativa reducida:

| Metrica | Q4_K_M | Q8_0 |
|---|---|---|
| Velocidad (tokens/s, mediana de 3 medidas) | 169,92 | 107,02 |
| Memoria en uso (ollama ps, num_ctx 4096) | 1,6 GB | 2,4 GB |
| Batería de 10 preguntas (sobre 20) | 16/20 | 19/20 |
| Fallos observados | Razonamiento sencillo (problema de manzanas), errores de idioma | Añade formato de código alrededor del JSON |

Equipo de prueba: portátil AMD Ryzen 7 260, 16 GB de RAM, NVIDIA GeForce RTX 5060 Laptop GPU, Windows 11 Pro, Ollama 0.40.16. Estas cifras no son comparables con benchmarks académicos y deben interpretarse solo como referencia de despliegue.

## Requisitos de hardware

- VRAM estimada: 1,6 GB en uso con Q4_K_M y num_ctx 4096 (medición del autor con `ollama ps`); el fichero GGUF ocupa 1,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM libre; el autor valida una RTX 5060 Laptop. Para mayor margen de contexto, se recomienda 8 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y en portátiles con GPU dedicada; también puede ejecutarse en CPU con llama.cpp, aunque la velocidad será menor.
- Opciones de despliegue: Ollama (probado por el autor), llama.cpp (`llama-cli` y `llama-server`), y cualquier runtime compatible con GGUF.
- Latencia y throughput: 169,92 tokens/s en Q4_K_M y 107,02 tokens/s en Q8_0 sobre la RTX 5060 Laptop del autor, con num_ctx 4096.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Q4_K_M-GGUF (este) | 2,03 B | no disponible | Apache 2.0 | GGUF en HF | Cuantización Q4_K_M de Qwen3-1.7B |
| Qwen3-1.7B-Q8_0-GGUF (mismo autor) | 2,03 B | no disponible | Apache 2.0 | GGUF en HF | 19/20 en la batería del autor, 107,02 tokens/s, 2,4 GB |
| Qwen/Qwen3-1.7B (base) | 2,03 B | no disponible | Apache 2.0 | Safetensors en HF | Pesos originales sin cuantizar |

No se dispone de datos de benchmarks comparativos con otras familias de modelos del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- Alucinaciones: el propio autor advierte que el modelo puede inventar datos y no conoce hechos posteriores a su entrenamiento; no debe usarse para decisiones importantes.
- Errores de cálculo: falla problemas de razonamiento sencillos (el caso de las manzanas en Q4_K_M) y algunos cálculos básicos.
- Calidad lingüística: mezcla ocasionalmente palabras en portugués y comete errores de concordancia en español.
- Degradación por cuantización: Q4_K_M obtiene 16/20 frente a 19/20 de Q8_0 en la batería del autor, con más errores de idioma; si la calidad es prioritaria, conviene evaluar Q8_0.
- Formato de salida: Q8_0 tiende a añadir formato de código alrededor del JSON, lo que puede romper parsers estrictos.
- Contexto: no se documenta la longitud de contexto nativa del modelo base en la información disponible; el Modelfile de ejemplo limita num_ctx a 4096.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribuirse al modelo base Qwen/Qwen3-1.7B.
- Advertencia de producción: el autor indica explícitamente que no se use para decisiones importantes; para entornos críticos se recomienda un modelo mayor o verificación humana obligatoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/693448Manu/Qwen3-1.7B-Q4_K_M-GGUF
- Versión Q8_0 del mismo autor: https://huggingface.co/693448Manu/Qwen3-1.7B-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
