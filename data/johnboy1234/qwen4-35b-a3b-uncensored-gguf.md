# johnboy1234/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una cuantización en formato GGUF de una variante "uncensored" (abliterada) del modelo Qwen4-35B-A3B, publicada por el usuario johnboy1234 a partir de un trabajo de cuantización atribuido a AtomicChat. El modelo base es Qwen/Qwen4-35B-A3B, un modelo de la familia Qwen con arquitectura MoE (el sufijo A3B indica aproximadamente 3.000 millones de parámetros activos sobre un total de 35.000 millones) y pipeline declarado image-text-to-text, lo que apunta a capacidades multimodales de imagen y texto.

El propósito de esta publicación es ofrecer una versión con las salvaguardas de contenido reducidas mediante técnicas de abliteration, distribuida en múltiples cuantizaciones GGUF (desde IQ2 hasta IQ4 en el material disponible) para su ejecución local con llama.cpp y aplicaciones compatibles como Atomic Chat. La model card menciona dos versiones de los ficheros (v1.8 original y v6 con una Repair LoRA separada) y afirma una mejora de eficiencia de v6 con Repair frente a v1.8: un 19,1 % menos de tokens de salida y un 17,1 % menos de tiempo en 2.400 ejecuciones emparejadas.

Es relevante ahora porque permite desplegar un modelo MoE de gran tamaño total pero bajo coste de cómputo activo en hardware de consumo mediante cuantización agresiva, y porque documenta un flujo de cuantización con imatrix y ajuste LoRA orientado a la ejecución local. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la información técnica detallada (contexto, idiomas, benchmarks) es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según el sufijo A3B del nombre; detalles de capas no disponibles) |
| Parametros totales | 35B (según el nombre del modelo; no verificado) |
| Parametros activos | ~3B (según el sufijo A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (en dos shards); la model card menciona además BF16, FP8 y NVFP4 en Safetensors y una variante MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); Safetensors en las variantes BF16/FP8/NVFP4 citadas |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, según la nomenclatura del propio identificador. La model card no detalla el número de capas, el número de expertos, la dimensión de atención ni la longitud de contexto del modelo base, por lo que esos datos deben consultarse en la ficha del modelo original de Qwen.

Sobre el modelo base se ha aplicado un proceso de abliteration para reducir los mecanismos de rechazo, y la cuantización se ha realizado con imatrix (matrices de importancia) para preservar calidad en bits bajos. La model card describe dos generaciones de ficheros: v1.8 (original) y v6 (actual), esta última pensada para usarse junto con una Repair LoRA separada que corrige el deterioro introducido por la abliteration. Según el autor, en 2.400 ejecuciones emparejadas, v6 con Repair produjo un 19,1 % menos de tokens de salida y consumió un 17,1 % menos de tiempo que v1.8. No se especifican datos de entrenamiento (tokens, composición del dataset) ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en el modelo base Qwen4-35B-A3B.
- Capacidad multimodal de imagen y texto, según el pipeline declarado image-text-to-text.
- Ejecución local mediante llama.cpp y aplicaciones compatibles (Atomic Chat).
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones sensibles gracias a la abliteration.
- Ajuste fino de comportamiento mediante la Repair LoRA opcional en la versión v6.
- Soporte de cuantizaciones de muy baja precisión (IQ2, IQ3, IQ4) para reducir requisitos de memoria.
- No se documenta en la información disponible soporte de tool calling, agentes, modo thinking, audio ni capacidades multilingües específicas.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteration afecta a la tasa de rechazos y a la calidad de las respuestas, comparando v1.8 frente a v6 con Repair LoRA en un entorno controlado.
- Evaluación de cuantizaciones extremas: con variantes IQ2_XXS, IQ2_XS, IQ3_S e IQ4_XS se puede medir la degradación de calidad frente al modelo en BF16 o FP8 y decidir el compromiso óptimo de memoria y fidelidad.
- Despliegue local en estaciones de trabajo con GPU de consumo: al ser un MoE con unos 3B de parámetros activos, la inferencia con IQ4_XS puede ejecutarse en GPUs de 24 GB o en configuraciones con offload parcial a CPU mediante llama.cpp.
- Generación de texto creativo sin filtros editoriales: escritura de ficción, guiones o diálogos donde el autor quiere control total sobre el contenido sin rechazos automáticos.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer y resumir información de capturas, diagramas o páginas escaneadas en flujos locales.
- Integración en aplicaciones de escritorio tipo chat: la publicación incluye enlaces a Atomic Chat, que actúa como front-end para cargar los GGUF y gestionar conversaciones multi-turno en local.
- Comparación de formatos de cuantización en pipelines de CI: automatizar la carga de cada shard con llama.cpp y medir latencia y perplejidad para elegir la variante desplegada en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica aportada por el autor es la comparación interna entre v1.8 y v6 con Repair LoRA en 2.400 ejecuciones emparejadas: 19,1 % menos de tokens de salida y 17,1 % menos de tiempo para v6 con Repair. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones multimodales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa basada en el tamaño nominal de 35B, IQ2_XXS/IQ2_XS rondarían los 10-14 GB, IQ3_S los 15-18 GB e IQ4_XS los 19-22 GB, siempre que la cuantización respete el tamaño del nombre; el autor no publica cifras verificadas.
- GPU recomendadas: no especificadas. Por tamaño, una RTX 4090 (24 GB) podría alojar IQ4_XS; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) exigirían IQ2/IQ3 o descarga parcial a CPU; A100/H100 permitirían mayor precisión y contexto.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 con cuantizaciones IQ4_XS o inferiores; en GPUs de 8-12 GB solo con offload a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Atomic Chat (cliente citado por el autor), y potencialmente otros runners compatibles con GGUF como Ollama o LM Studio, aunque no se mencionan explícitamente.
- Latencia y throughput: no disponibles. El autor solo reporta la mejora relativa de tiempo de v6 frente a v1.8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (esta ficha) | 35B totales / ~3B activos (no verificado) | no disponible | solo comparativa interna v6 vs v1.8 | Apache 2.0 | GGUF en dos shards, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (según nombre) | no disponible | no disponible | Apache 2.0 (según esta ficha) | Safetensors en Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (fuente citada) | 35B totales / ~3B activos | no disponible | 19,1 % menos tokens y 17,1 % menos tiempo en v6 vs v1.8 | Apache 2.0 | GGUF, Safetensors BF16/FP8/NVFP4, MLX 4-bit |
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | formato MLX 4-bit para Apple Silicon |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de alternativas de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o reduce los mecanismos de rechazo, lo que aumenta el riesgo de generar contenido dañino, ilegal o sesgado sin advertencia; no es apta para producción orientada al público sin filtros adicionales.
- La Repair LoRA de v6 es opcional y necesaria para recuperar calidad según el autor; usar v6 sin ella puede degradar las respuestas.
- Los ficheros v1.8 y v6 comparten nombres, por lo que deben almacenarse en carpetas separadas para evitar mezclas accidentales.
- El repositorio tiene 0 descargas y 0 likes, y el autor johnboy1234 no es el cuantizador original citado (AtomicChat); conviene verificar la procedencia y la integridad de los shards antes de usarlos.
- No se documentan idiomas soportados ni longitud de contexto; el comportamiento multilingüe y con contextos largos no está garantizado.
- El tamaño del repositorio es de 517,5 GB, lo que implica descargas muy pesadas si se quieren todas las variantes.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks publicados que permitan estimar su fiabilidad.
- Aunque la licencia declarada es Apache 2.0, el uso comercial de una variante abliterada puede acarrear responsabilidades legales y reputacionales según la jurisdicción.
- La información de parámetros no está verificada por el recuento oficial de Hugging Face; el tamaño real de los pesos y la VRAM necesaria deben confirmarse al descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/johnboy1234/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de AtomicChat (citado en la model card): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- API de prueba: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
