# kaiiddo/LucidexAi

## Resumen

LucidexAi es un modelo de lenguaje pequeño de 98,5 millones de parámetros, desarrollado desde cero por Aryan Rathod (Gujarat, India) y publicado en Hugging Face bajo el identificador `kaiiddo/LucidexAi`. Se trata de un transformer decoder-only entrenado específicamente para conversación en inglés y respuesta a preguntas sencillas, con un formato de chat tipo ChatML y una ventana de contexto de 2.048 tokens.

Su relevancia radica en su tamaño reducido: con 98,5 millones de parámetros en FP16 (unos 0,7 GB en el repositorio), puede ejecutarse en CPU sin necesidad de GPU, lo que lo convierte en una opción práctica para experimentación local, educación sobre arquitecturas de modelos de lenguaje y despliegues con recursos muy limitados. Incluye código de inferencia listo para ejecutar, tokenizador, configuración de generación y plantilla de chat en el propio repositorio.

El modelo no está pensado como un sistema de propósito general ni como alternativa a modelos frontera: sus propios autores lo describen como un modelo de investigación orientado a chitchat en inglés, con capacidades limitadas en matemáticas y razonamiento complejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention (GQA), RoPE y QK normalization |
| Parametros totales | 98.531.904 (98,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch FP16 (`lucidex_model_fp16.pt`) |

Detalles arquitectónicos adicionales: 24 capas, dimensión oculta de 576, 9 cabezas de atención, 3 cabezas KV (GQA), tamaño intermedio de 1.408, vocabulario de 32.768 tokens y embeddings atados (tied embeddings).

## Arquitectura y entrenamiento

LucidexAi es un transformer decoder-only construido desde cero, con 24 capas, dimensión oculta de 576 y 9 cabezas de atención con 3 cabezas KV mediante Grouped Query Attention, lo que reduce el coste de memoria de la caché KV. Incorpora codificación posicional rotatoria (RoPE), normalización QK y embeddings atados entre la entrada y la salida, decisiones habituales para maximizar la eficiencia en modelos de tamaño reducido.

El modelo está entrenado exclusivamente en inglés y su autor lo presenta como "from-scratch" y "made in India". No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con gramática clara y tono amigable.
- Respuesta a preguntas sencillas de conocimiento general.
- Chitchat multi-turno dentro de una ventana de 2.048 tokens.
- Formato de chat ChatML con system prompt obligatorio (`system_prompt.txt` y `chat_template.txt`).
- Generación determinista con parámetros de muestreo recomendados (temperatura 0,3, penalización de repetición 1,5, máximo 60 tokens nuevos).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Experimentación educativa sobre modelos de lenguaje: el repositorio incluye `model.py`, `config.py` y `run.py`, lo que permite estudiar la implementación completa de un transformer decoder-only con GQA, RoPE y QK normalization en menos de 100 millones de parámetros.
- Desarrollo y pruebas en CPU sin GPU: con pesos FP16 de aproximadamente 0,7 GB, el modelo puede ejecutarse en portátiles o entornos sin acelerador, útil para prototipar pipelines de chat antes de escalar a modelos mayores.
- Asistente conversacional básico en inglés para demostraciones: el formato ChatML y los parámetros de generación incluidos permiten montar una demo de chat con respuestas coherentes en frases cortas (hasta 60 tokens nuevos).
- Generación de respuestas de cortesía y small talk en aplicaciones de prueba: el modelo está ajustado para chitchat ("Hi! How are you doing today?"), adecuado para validar interfaces conversacionales.
- Evaluación comparativa de modelos pequeños: sirve como línea base de 98,5 M de parámetros para comparar con otros modelos from-scratch de tamaño similar en tareas de conversación en inglés.
- Integración en entornos con restricciones de memoria: su huella reducida permite incluirlo en contenedores ligeros o dispositivos edge para tareas de generación de texto muy acotadas.
- Estudio de formatos de prompt y plantillas de chat: el repositorio proporciona system prompt y plantilla exactos, útil para investigar el impacto del formato en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el autor indica que el modelo es "small enough to run on a CPU, no GPU required". Con 98,5 M de parámetros en FP16, los pesos ocupan aproximadamente 0,2 GB (el repositorio completo ocupa 0,7 GB), por lo que la inferencia cabe holgadamente en memoria de cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de VRAM es suficiente. El modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el repositorio incluye código PyTorch propio (`run.py`, `model.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el formato de pesos es un checkpoint PyTorch FP16 propietario (`lucidex_model_fp16.pt`), no safetensors ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LucidexAi | 98,5 M | 2.048 | MIT | Hugging Face (`kaiiddo/LucidexAi`) | Inglés, chat, from-scratch, CPU-friendly |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información proporcionada modelos comparables de la misma categoría |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Modelo de investigación de 98,5 M de parámetros: no es un modelo frontera y su conocimiento factual es muy limitado.
- Riesgo alto de alucinación y errores factuales; el propio autor advierte que no debe usarse para consejos médicos, legales o de seguridad.
- Capacidades matemáticas y de razonamiento complejo limitadas por el tamaño del modelo.
- Soporte exclusivamente en inglés; no se documentan capacidades multilingües.
- Ventana de contexto corta (2.048 tokens), insuficiente para documentos largos o conversaciones extensas.
- Requisito estricto de usar los archivos exactos del repositorio (pesos, tokenizador, configuración, system prompt, formato de chat y parámetros de generación); mezclar archivos de otros checkpoints puede producir respuestas incorrectas.
- El system prompt de `system_prompt.txt` es obligatorio según la model card.
- Licencia MIT: permite uso comercial con atribución de copyright y aviso de licencia, sin garantías.
- Sin datos publicados de benchmarks, por lo que el rendimiento cuantitativo no está verificado de forma independiente.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/kaiiddo/LucidexAi
- Cita del autor (BibTeX incluida en la model card): https://huggingface.co/kaiiddo/LucidexAi
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
