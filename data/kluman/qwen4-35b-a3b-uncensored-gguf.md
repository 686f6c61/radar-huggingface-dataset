# kluman/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

`kluman/Qwen4-35B-A3B-Uncensored-GGUF` es un repositorio de cuantizaciones GGUF del modelo Qwen4-35B-A3B, una variante "uncensored" obtenida mediante técnicas de abliteration sobre el modelo base `Qwen/Qwen4-35B-A3B` de Alibaba. El trabajo de cuantización y publicación corresponde a AtomicChat (el repositorio de Hugging Face lo replica bajo el usuario kluman), y está orientado a ejecución local con llama.cpp y Atomic Chat.

El modelo conserva el pipeline `image-text-to-text`, lo que indica capacidades multimodales de entrada (imagen y texto), y se distribuye en dos versiones de pesos GGUF: v1.8 (original) y v6 (con un Repair LoRA separado). La nomenclatura "35B-A3B" sugiere una arquitectura Mixture of Experts con aproximadamente 35.000 millones de parámetros totales y 3.000 millones activos por token, aunque la model card no detalla la arquitectura interna.

La relevancia de esta ficha radica en que documenta una familia de cuantizaciones de 2 a 4 bits (AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS) pensadas para reducir el coste de memoria de un modelo de 35B y hacerlo desplegable en equipos de consumo, además de ofrecer una variante sin los filtros de rechazo habituales del modelo base. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), inferida del nombre 35B-A3B; detalles internos no disponibles |
| Parametros totales | 35.000 millones (según nomenclatura; no verificado en la model card) |
| Parametros activos | 3.000 millones (según nomenclatura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S, AD-IQ4_XS (v1.8 y v6); Safetensors BF16, FP8 y NVFP4 (solo v1.8); MLX 4-bit en repositorio aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), Safetensors, MLX |
| Tamano del repo | 517,5 GB |
| Pipeline | image-text-to-text (multimodal entrada imagen+texto) |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del modelo base más allá de la nomenclatura 35B-A3B, que convencionalmente indica un transformer Mixture of Experts con 35.000 millones de parámetros totales y 3.000 millones activos. El pipeline `image-text-to-text` confirma que el modelo acepta imágenes como entrada junto con texto, por lo que incorpora un codificador visual no especificado.

El proceso de "uncensoring" se realiza mediante abliteration, una técnica que identifica y neutraliza direcciones en el espacio de activaciones asociadas al rechazo de peticiones. La versión v6 incorpora además un Repair LoRA separado que, según el autor, reduce el consumo de tokens de salida en un 19,1% y el tiempo de ejecución en un 17,1% frente a v1.8 en 2.400 ejecuciones emparejadas. Las cuantizaciones emplean imatrix (importance matrix) para preservar la calidad en bits bajos. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional en formato multi-turno.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), lo que permite describir imágenes, responder preguntas sobre ellas o extraer información visual.
- Ejecución local en llama.cpp y Atomic Chat mediante pesos GGUF.
- Variante "uncensored": menor tendencia a rechazar peticiones que el modelo base, gracias a la abliteration.
- Soporte de LoRA externo (Repair LoRA en v6) para ajustar el comportamiento de salida.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking explícito: no disponible.

## Casos de uso

- **Asistente local multimodal en escritorio**: desplegar el modelo en GGUF AD-IQ4_XS con llama.cpp para responder preguntas sobre capturas de pantalla o documentos escaneados sin enviar datos a la nube, aprovechando la entrada imagen-texto y la reducción de memoria de la cuantización.
- **Generación de texto sin filtros en investigación**: usar la variante abliterated para estudios sobre comportamiento de modelos, evaluación de sesgos o análisis de respuestas que el modelo base rechazaría, en un entorno controlado y con registro de auditoría.
- **Prototipado de agentes conversacionales**: integrar el modelo en Atomic Chat para pruebas de conversaciones multi-turno con contexto largo, aprovechando la reducción del 19,1% en tokens de salida de v6 con Repair LoRA para abaratar las iteraciones.
- **Procesamiento de documentación técnica con imágenes**: extraer texto y resumir diagramas o figuras de manuales en un pipeline local, usando el formato GGUF con imatrix para mantener calidad en 4 bits.
- **Evaluación comparativa de cuantizaciones**: emplear las cuatro variantes (IQ2_XS, IQ2_XXS, IQ3_S, IQ4_XS) para medir la degradación de calidad frente al tamaño en memoria, útil para decidir el compromiso en hardware limitado.
- **Despliegue en estaciones de trabajo con GPU de consumo**: servir el modelo con llama.cpp en una RTX 4090 o similar usando las variantes de 2 y 3 bits, que reducen el peso en memoria frente a BF16 y permiten inferencia local de un modelo de 35B.
- **Base para fine-tuning con LoRA**: partir de los Safetensors BF16/FP8 de v1.8 para adaptar el modelo a dominios concretos con LoRA, y luego cuantizar el resultado a GGUF para despliegue.

## Benchmarks y rendimiento

La model card solo reporta una comparación interna entre versiones: en 2.400 ejecuciones emparejadas, v6 con Repair LoRA usó un 19,1% menos de tokens de salida y tardó un 17,1% menos que v1.8. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) ni comparaciones con modelos de referencia en la información disponible.

| Metrica | v1.8 | v6 + Repair LoRA | Diferencia |
|---|---|---|---|
| Tokens de salida (2.400 ejecuciones) | referencia | -19,1% | menor consumo |
| Tiempo de ejecución (2.400 ejecuciones) | referencia | -17,1% | menor latencia |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repositorio ocupa 517,5 GB, pero incluye todas las variantes y shards; cada cuantización individual es mucho menor. Para un modelo MoE de 35B en 2-4 bits, el peso en memoria sería aproximadamente de 10 a 20 GB según la variante, aunque este dato no está confirmado en la model card.
- **GPU recomendadas**: no especificadas por el autor. Por tamaño de cuantización, las variantes IQ2/IQ3 podrían caber en GPU de consumo de 16-24 GB (RTX 4080, RTX 4090), y las IQ4 en 24 GB o más; no hay confirmación oficial.
- **Despliegue**: llama.cpp (soporte nativo GGUF), Atomic Chat, y potencialmente Ollama u otros frontends compatibles con GGUF; vLLM y TGI no están mencionados.
- **Latencia y throughput**: solo se reporta la mejora relativa de v6 frente a v1.8 (-17,1% de tiempo); no hay valores absolutos de tokens por segundo.
- **Formato MLX 4-bit**: disponible en repositorio aparte para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Uncensored (este) | 35B totales / 3B activos (según nomenclatura) | no disponible | Apache 2.0 | GGUF, Safetensors, MLX | Abliterated, multimodal entrada |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B (según nomenclatura) | no disponible | Apache 2.0 | Safetensors | Modelo original con filtros de rechazo |
| Qwen3.8-27B-GGUF (AtomicChat) | 27B | no disponible | no disponible | GGUF | Referenciado en la model card como otro producto del mismo autor; datos incompletos |

No se dispone de información suficiente para comparar rendimiento numérico con alternativas de la misma categoría.

## Limitaciones y advertencias

- **Abliteration y seguridad**: al eliminar los filtros de rechazo, el modelo puede generar contenido dañino, ilegal o sesgado que el modelo base bloquearía. Requiere supervisión humana y políticas de uso en producción.
- **Riesgo de alucinación**: no se han publicado evaluaciones de fidelidad; como cualquier LLM, puede inventar hechos, especialmente en tareas multimodales.
- **Verificación de parámetros**: el recuento de 35B/3B proviene de la nomenclatura y no está verificado en la model card; no debe usarse para estimar VRAM sin medir los pesos reales.
- **Contexto e idiomas**: no disponibles; no se puede garantizar un rendimiento multilingüe ni una ventana de contexto concreta.
- **Licencia**: Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante uncensored recae en el desplegador.
- **Reproducibilidad**: la comparación v6 vs v1.8 se basa en 2.400 ejecuciones del propio autor; no hay benchmarks independientes.
- **Repositorio de réplica**: el ID `kluman/...` tiene 0 descargas y 0 likes; la fuente principal parece ser `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF`, por lo que conviene verificar la procedencia antes de descargar.

## Enlaces

- Repositorio Hugging Face (réplica): https://huggingface.co/kluman/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio principal citado en la model card: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Colección Uncensored: https://huggingface.co/collections/AtomicChat/qwen4-35b-a3b-uncensored-6b12666ecac890776f865b5d
- Variante MLX 4-bit: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-4bit
- Repair LoRA (v6): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/resolve/v6/Qwen4-35B-A3B-Uncensored-Repair-LoRA.gguf
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
- API de prueba: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
