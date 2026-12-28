# Mikael6767/Qwen2.5-0.5B-Instruct-uncensored-GGUF

## Resumen

Mikael6767/Qwen2.5-0.5B-Instruct-uncensored-GGUF es un repositorio de cuantizaciones GGUF estáticas derivadas del modelo thirdeyeai/Qwen2.5-0.5B-Instruct-uncensored, una variante sin censura del Qwen2.5-0.5B-Instruct de Alibaba. El repositorio está publicado por el usuario Mikael6767, mientras que la model card atribuye la cuantización a mradermacher; el modelo base es un ajuste del Qwen2.5-0.5B-Instruct original, un transformer decoder-only de 0,5 mil millones de parámetros.

El interés de este paquete reside en su tamaño extremadamente reducido: los ficheros GGUF van de 0,5 GB (Q2_K, Q3_K_S, IQ4_XS) a 1,4 GB (f16), lo que permite inferencia en CPU, Raspberry Pi y GPUs de gama de entrada. La etiqueta "uncensored" indica que el ajuste elimina o relaja las restricciones de contenido del modelo original, lo que cambia el perfil de riesgo para uso en producción.

La información pública es muy escasa: el repositorio tiene 0 descargas y 0 likes, no declara licencia y la model card solo documenta las cuantizaciones disponibles y enlaces a guías de uso de ficheros GGUF. No se han publicado datos de entrenamiento, benchmarks ni evaluación de la variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 630.167.424 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | No disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-0.5B-Instruct: un transformer decoder-only con atención de múltiples cabezas y normalización RMSNorm, preentrenado por Alibaba sobre datos multilingües y posteriormente ajustado con instrucciones. Sobre esa base, thirdeyeai aplicó un ajuste "uncensored" cuyos detalles (dataset, método de destilación o fine-tuning, número de tokens) no están documentados en la información disponible.

El proceso de cuantización documentado corresponde a mradermacher: cuantizaciones estáticas generadas a partir del modelo base en formato Hugging Face. La model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de publicación. No se documenta ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y conversación (etiqueta `conversational` en el Hub).
- Modelo ajustado con instrucciones (Instruct), apto para seguimiento básico de prompts.
- Capacidad multilingüe limitada: los metadatos solo declaran inglés.
- Variante "uncensored": responde sin las restricciones de contenido del ajuste original.
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo "thinking" ni capacidades de visión o audio.

## Casos de uso

- Inferencia en dispositivos con recursos muy limitados: con cuantizaciones Q4_K_M (~0,6 GB) el modelo cabe en Raspberry Pi 4/5 o CPU sin GPU dedicada, útil para prototipos y demos locales.
- Análisis de sentimiento y clasificación de texto en inglés: el tamaño permite ejecutar lotes grandes en CPU en pipelines de preprocesado donde no se necesita alta precisión.
- Generación de respuestas cortas en entornos sin conectividad: chatbots embebidos en aplicaciones offline en inglés.
- Investigación sobre alineación y "uncensoring": el par base/uncensored permite estudiar empíricamente el efecto del fine-tuning sin censura en un modelo de 0,5 B, con bajo coste de evaluación.
- Experimentación con cuantizaciones GGUF: el repositorio cubre 12 tipos de cuantización y sirve para comparar calidad (perplejidad) frente a tamaño de fichero.
- Autocompletado y generación de código sencillo en inglés: aunque sin benchmarks de HumanEval, el modelo hereda parte de las capacidades de la familia Qwen2.5-Coder, aunque en este tamaño son muy limitadas.
- Filtrado y moderación como componente auxiliar: por su baja latencia en CPU puede usarse como clasificador rápido de primera línea, aunque no se ha evaluado su fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,5 GB (Q2_K) y 1,4 GB (f16) solo para pesos; con la caché KV añadida, entre 0,7 y 2 GB aproximadamente, dependiendo del contexto.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU cabe en cualquier modelo con 2 GB o más (GTX 1050, RTX 3050, RTX 4090, A100, H100), donde estaría completamente dominado por el coste de lanzamiento de kernels.
- Cabe en cualquier GPU de consumo actual, así como en Apple Silicon (Metal) y Raspberry Pi 4/5 con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), LM Studio, `llama-cpp-python`, y servidores compatibles con la API de OpenAI (llama.cpp server / Ollama).
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 0,5 B parámetros se espera inferencia de decenas de tokens por segundo en CPU moderna y cientos en GPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mikael6767/Qwen2.5-0.5B-Instruct-uncensored-GGUF | 630 M | No disponible | No disponible | GGUF, Hub (0 descargas) | Cuantizaciones estaticas de la variante uncensored |
| thirdeyeai/Qwen2.5-0.5B-Instruct-uncensored | 630 M | No disponible | No disponible | Hub | Modelo base, pesos completos |
| Qwen2.5-0.5B-Instruct | 500 M aprox. | 32.768 tokens (segun documentacion de Qwen2.5) | Apache 2.0 | Hub, vLLM, llama.cpp | Modelo original de Alibaba con censura y soporte de tool calling |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 tokens | Apache 2.0 | Hub | Mismo tamaño de familia pero el doble de calidad esperada |

Nota: los datos de contexto y licencia de las variantes uncensored no están disponibles en la información proporcionada; las cifras de Qwen2.5-0.5B-Instruct se citan como referencia de la familia pero no aparecen en la ficha consultada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; el repositorio no declara licencia y el modelo base hereda las condiciones de Qwen2.5 (Apache 2.0) sobre las que el fine-tuning no documenta el cumplimiento.
- Variante sin censura: el ajuste "uncensored" puede generar contenido dañino, sesgado o prohibido; no es apto para producción orientada a usuarios sin moderación externa.
- Capacidad limitada: con 630 millones de parámetros y sin benchmarks, el rendimiento en razonamiento, matemáticas y código debe considerarse muy bajo en comparación con modelos de 7 B o superiores.
- Idioma: solo se declara inglés; el rendimiento en castellano no está documentado y se espera pobre.
- Alucinación: con un modelo de 0,5 B y sin ajuste RLHF documentado, el riesgo de inventar hechos es alto.
- Contexto: no se documenta la longitud de contexto soportada en esta variante; la cuantización puede degradar la coherencia en ventanas largas.
- Sin datos de evaluación: no hay medidas de perplejidad por cuantización ni validación de calidad; los enlaces incluidos en la model card al gráfico de ikawrakow son genéricos, no medidas de este modelo.
- Repositorio sin tracción: 0 descargas y 0 likes frente a las cuantizaciones de mradermacher (mismo modelo), lo que sugiere que el paquete de Mikael6767 es un espejo o duplicado.
- Metadato de tamaño: el repositorio declara 6,7 GB totales, muy por encima del mayor fichero individual (1,4 GB), lo que indica que contiene múltiples cuantizaciones o ficheros sobrantes; hay que descargar solo el GGUF deseado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Mikael6767/Qwen2.5-0.5B-Instruct-uncensored-GGUF
- Modelo base (uncensored): https://huggingface.co/thirdeyeai/Qwen2.5-0.5B-Instruct-uncensored
- Repositorio de cuantizaciones de mradermacher (mismo modelo, referenciado en la model card): https://huggingface.co/mradermacher/Qwen2.5-0.5B-Instruct-uncensored-GGUF
- Guía de uso de ficheros GGUF citada en la model card: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de cuantización de mradermacher: https://huggingface.co/mradermacher/model_requests
