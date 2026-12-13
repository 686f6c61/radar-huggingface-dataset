# jsuheb/Qwen3-4B-Instruct-2507-deepseek-v4.1-Distilled-heretic

## Resumen

Qwen3-4B-Instruct-2507-deepseek-v4.1-Distilled-heretic es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507-heretic, publicado por el usuario jsuheb en Hugging Face. Se trata de una destilación del dataset luvette/DeepSeek-V4.1-Flash-SFT sobre una base Qwen3 de 4.022 millones de parámetros, con el añadido del calificativo "heretic", que en la práctica habitual de la comunidad indica que se ha reducido o eliminado el alineamiento de seguridad del modelo base para disminuir las negativas a responder.

El modelo se distribuye en formato safetensors bajo la librería transformers, con pipeline de generación de texto y compatibilidad con text-generation-inference y endpoints. El repositorio ocupa 24,1 GB, lo que sugiere que contiene los pesos en precisión completa o en varios formatos, y el acceso está restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Por su tamaño y naturaleza, es un modelo orientado a generación de texto conversacional en un único nodo consumer, pero su relevancia es limitada: no cuenta con descargas ni likes en el momento de la ficha, no declara licencia ni idiomas, y su procedencia es un ajuste comunitario sin documentación técnica publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3, un transformer decoder-only con atención completa y mecanismos propios de la familia Qwen3 (RoPE, normalización RMSNorm y activaciones SwiGLU, según la arquitectura estándar de la serie). El fine-tune se realizó sobre el checkpoint thewallran/Qwen3-4B-Instruct-2507-heretic, que a su vez es una variante "heretic" del Qwen3-4B-Instruct-2507, es decir, una versión con el alineamiento de seguridad atenuado.

El entrenamiento utiliza el dataset luvette/DeepSeek-V4.1-Flash-SFT, un conjunto de datos de instrucciones generado o destilado a partir de DeepSeek-V4.1-Flash. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO adicionales. Tampoco hay datos publicados sobre innovaciones técnicas en el proceso de ajuste (decodificación especulativa, atención lineal u otras). El calificativo "Distilled" indica que el objetivo es transferir el comportamiento del modelo profesor (DeepSeek-V4.1-Flash) al modelo alumno de 4B, aunque no se documenta la metodología de destilación empleada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de la base Qwen3-Instruct.
- Razonamiento y resolución de problemas de complejidad media, condicionado por el tamaño de 4B parámetros.
- Generación de código y matemáticas a nivel básico-intermedio, según las capacidades de la base Qwen3-4B.
- Soporte de tool calling y function calling: no confirmado en la información disponible; la base Qwen3-Instruct lo soporta, pero el fine-tune no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; la model card no declara idiomas.
- Modo "thinking" (etiquetas think): no documentado para este fine-tune.
- Visión y audio: no soportados (modelo puramente de texto).
- Comportamiento "heretic": se espera una menor tasa de rechazos ante peticiones que el modelo base rechazaría, aunque no hay evaluación publicada que lo cuantifique.

## Casos de uso

- Experimentación con destilación de modelos: el modelo sirve para estudiar cómo se comporta un alumno de 4B entrenado sobre salidas de un profesor mayor (DeepSeek-V4.1-Flash), útil en investigación sobre transferencia de conocimiento.
- Generación de texto conversacional en local: con 4B parámetros cabe en GPU consumer y permite prototipar chatbots sin depender de APIs externas.
- Evaluación de técnicas de "abliteration" o reducción de alineamiento: el sufijo "heretic" lo hace adecuado para comparar tasas de rechazo frente al Qwen3-4B-Instruct original en entornos controlados de investigación.
- Fine-tuning posterior como base: al ser un checkpoint de 4B en safetensors, se puede usar como punto de partida para ajustes específicos de dominio con recursos limitados.
- Pruebas de pipelines de text-generation-inference: el modelo declara compatibilidad con TGI y endpoints, por lo que sirve para validar despliegues de inferencia.
- Generación de datos sintéticos a pequeña escala: puede emplearse para producir respuestas de entrenamiento en tareas donde el alineamiento estricto no sea un requisito, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: unos 4-5 GB; en 4 bits (GGUF Q4_K_M): unos 2,5-3 GB.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 para FP16; A100 o H100 si se busca throughput alto o lotes grandes.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización 4/8 bits, y en 12-16 GB en FP16.
- Opciones de despliegue: transformers, text-generation-inference (declarado en los tags), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-deepseek-v4.1-Distilled-heretic | 4,02B | no disponible | no disponible | gated, 0 descargas |
| Qwen3-4B-Instruct-2507 (original) | 4,02B | 262.144 tokens (según model card oficial de Qwen) | Apache 2.0 (según model card oficial) | público |
| thewallran/Qwen3-4B-Instruct-2507-heretic (base directa) | 4,02B | no disponible | no disponible | público |
| Llama 3.2 3B Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community License | público |

La comparación con el Qwen3-4B-Instruct-2507 original es la más directa: mismo tamaño y arquitectura, pero el original cuenta con licencia Apache 2.0, contexto documentado y amplia adopción, mientras que este fine-tune no declara ni licencia ni contexto ni idiomas. Frente a Llama 3.2 3B, el modelo aquí descrito tiene algo más de parámetros, pero carece de la documentación y el soporte de una release oficial.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar si el uso comercial está permitido; la base Qwen3 es Apache 2.0, pero el fine-tune no lo especifica y el acceso es gated.
- Modelo "heretic": la reducción del alineamiento de seguridad implica mayor probabilidad de generar contenido dañino, sesgado o inapropiado; no debe desplegarse en producción orientada a usuarios sin filtros adicionales.
- Riesgo de alucinación: como todo modelo de 4B, la tasa de invención de hechos es elevada, especialmente en dominios especializados.
- Idiomas no declarados: no hay garantía de calidad fuera del inglés o el chino, idiomas principales de la familia Qwen3.
- Contexto no documentado: se desconoce la ventana real soportada por este fine-tune; no asumir la del Qwen3 original.
- Sin benchmarks ni evaluación publicada: no hay evidencia de que la destilación haya mejorado al modelo base.
- Repositorio de 24,1 GB con 0 descargas y 0 likes: es un artefacto comunitario sin validación externa; conviene auditar los pesos antes de usarlos.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción a la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsuheb/Qwen3-4B-Instruct-2507-deepseek-v4.1-Distilled-heretic
- Modelo base: https://huggingface.co/thewallran/Qwen3-4B-Instruct-2507-heretic
- Dataset de entrenamiento: https://huggingface.co/datasets/luvette/DeepSeek-V4.1-Flash-SFT
- Familia Qwen3 (referencia de arquitectura): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
