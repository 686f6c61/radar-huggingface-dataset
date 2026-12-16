# AtomicChat/DeepSeek-V4-Flash-0731-GGUF

## Resumen

DeepSeek-V4-Flash-0731 es un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por DeepSeek y distribuido en formato GGUF por AtomicChat. Cuenta con 284.334.567.511 parámetros totales y 13B activos por token, con 43 capas, 256 expertos enrutados (6 activos), un experto compartido, una longitud de contexto de 1M tokens y un vocabulario de 129.280 tokens. El modelo está entrenado con quantization-aware training (QAT): el checkpoint oficial ya almacena los expertos enrutados en MXFP4 y el resto en FP8 o BF16.

Esta ficha corresponde a la cuantización GGUF publicada por AtomicChat, que ofrece una escalera de cuantizaciones desde AD-BF16 (el peso original en contenedor GGUF, 162,1 GB) hasta AD-IQ1_M (70,2 GB, 1,81 bits por peso de experto). La relevancia de esta publicación radica en que permite ejecutar un modelo MoE de 284B en hardware mucho más modesto que el requerido por el checkpoint original, con métricas de degradación medidas (perplejidad, KLD, coincidencia top-1) para cada nivel de compresión. El modelo base está pensado para generación de texto conversacional en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 284.334.567.511 |
| Parametros activos | 13B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | AD-BF16, AD-MXFP4, AD-IQ3 (M_XL, M, S, XS, XXS), AD-IQ2 (M, S_XL, S, XS, XXS), AD-IQ1 (M_XL, M) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de 43 capas con 256 expertos enrutados, de los cuales 6 se activan por token, más un experto compartido. El vocabulario tiene 129.280 tokens. El checkpoint oficial fue entrenado con quantization-aware training: los expertos enrutados ya se almacenan en MXFP4 (4,25 bits por peso de experto) y el resto del modelo en FP8 o BF16. Esto implica que el modelo fue entrenado en 4 bits y no tiene precisión sobrante que perder: los errores por debajo de 3 bits crecen más rápido que en un modelo entrenado en BF16.

La cuantización GGUF de AtomicChat es una repackaging verificada byte a byte del checkpoint original en el caso de AD-BF16, y una escalera de cuantizaciones con imatrix para los niveles inferiores. Los nombres siguen el número real de bits medios por peso de experto, no una clase de tamaño: por ejemplo, AD-IQ2_M a 2,79 bits carga el mismo presupuesto de expertos que otros publicadores etiquetan como IQ3_XXS. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-turno con contexto de hasta 1M tokens.
- Soporte de tool calling y function calling: el template de chat actualizado (28 Oct 2026) mantiene el razonamiento de turnos anteriores en el prompt a través de llamadas a herramientas y hace llegar el parámetro `reasoning_effort` al modelo.
- Modo de razonamiento configurable mediante `reasoning_effort`.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- No se dispone de información sobre capacidades de visión, audio o generación de código específica más allá de las capacidades generales de generación de texto.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial completo de la interacción sin truncar.
- Asistentes de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de parches y explicación de errores, con la ventaja de que la cuantización IQ2_M (104 GB) reduce los requisitos de hardware frente al checkpoint original.
- Análisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código enteras en una sola pasada, útil para resumen y extracción de información.
- Agentes autónomos multi-paso: el soporte de tool calling y la persistencia del razonamiento entre llamadas a herramientas permiten construir agentes que encadenan acciones con estado.
- Despliegue local en estaciones de trabajo con GPU de gran memoria: la escalera de cuantizaciones permite elegir el nivel de compresión según la VRAM disponible, desde AD-BF16 (162,1 GB) hasta AD-IQ1_M (70,2 GB).
- Servicios de generación de texto en inglés y chino: el modelo está orientado a conversación en ambos idiomas, adecuado para productos bilingües en esos mercados.
- Evaluación e investigación de cuantización: la publicación incluye métricas de perplejidad, KLD y coincidencia top-1 por nivel, útil para estudiar el impacto de la compresión en modelos entrenados con QAT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de calidad de cuantización medidas sobre wikitext-2:

| Quant | Tamano | Bits por experto | PPL | Mean KLD | Top-1 match | Δp RMS |
|---|---:|---:|---:|---:|---:|---:|
| AD-BF16 | 162,1 GB | 4,25 | 4,5289 | 0 | 100,000% | 0,000% |
| AD-MXFP4 | 154,5 GB | 4,25 | 4,5446 | 0,1564 | 87,369% | 12,686% |
| AD-IQ3_M_XL | 143,6 GB | 3,94 | 4,5490 | 0,1675 | 86,864% | 13,004% |
| AD-IQ3_M | 135,8 GB | 3,71 | 4,5695 | 0,1798 | 86,317% | 13,615% |
| AD-IQ3_S | 130,8 GB | 3,56 | 4,6016 | 0,1891 | 85,945% | 13,988% |
| AD-IQ3_XS | 118,2 GB | 3,20 | 4,6657 | 0,2065 | 85,384% | 14,461% |
| AD-IQ3_XXS | 108,1 GB | 2,91 | 4,8491 | 0,2495 | 83,761% | 15,947% |
| AD-IQ2_M | 104,0 GB | 2,79 | 4,8822 | 0,2567 | 83,560% | 16,184% |
| AD-IQ2_S_XL | 96,8 GB | 2,58 | 5,1406 | 0,3187 | 81,461% | 18,500% |
| AD-IQ2_S | 93,4 GB | 2,48 | 5,2152 | 0,3343 | 81,031% | 18,996% |
| AD-IQ2_XS | 85,1 GB | 2,25 | 5,4917 | 0,3947 | 79,240% | 20,817% |
| AD-IQ2_XXS | 78,5 GB | 2,06 | 5,7878 | 0,4544 | 77,459% | 22,378% |
| AD-IQ1_M_XL | 72,8 GB | 1,89 | 6,1786 | 0,5351 | 75,162% | 24,695% |
| AD-IQ1_M | 70,2 GB | 1,81 | 6,3813 | 0,5641 | 74,547% | 25,253% |

PPL es la perplejidad sobre wikitext-2; Mean KLD mide la divergencia de la distribución de salida respecto a la referencia sin pérdida; Top-1 match es la frecuencia con la que elige el mismo siguiente token que la referencia; Δp RMS es el desplazamiento de confianza en puntos porcentuales. La model card advierte de que los valores absolutos no son comparables con los publicados por otros autores, ya que distintos corpus y longitudes de contexto los desplazan decenas de por ciento.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 70,2 GB (AD-IQ1_M) y 162,1 GB (AD-BF16) solo para los pesos, más overhead de contexto KV (el contexto de 1M tokens requiere memoria adicional significativa).
- GPU recomendadas: para AD-BF16, configuraciones multi-GPU de 80 GB (A100/H100) o superiores; para niveles IQ2/IQ3, GPUs de 80-96 GB o configuraciones de dos GPUs de 48 GB.
- No cabe en GPU consumer de una sola tarjeta (RTX 4090 con 24 GB) en ningún nivel de cuantización; requeriría offloading a CPU/RAM o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat, y servidores compatibles con endpoints según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos suficientes para una comparativa con modelos de la misma categoría. La model card menciona que la escalera de cuantizaciones se midió contra otros publicadores en un mismo harness, pero los números de esos otros publicadores no están incluidos en la información disponible. Como referencia interna del propio ecosistema, la model card enlaza DeepSeek-V4.1-Flash-1214 y DeepSeek-V4.1-Flash-1214-Uncensored como versiones más recientes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; como modelo generativo de texto, existe riesgo inherente.
- Limitaciones de idioma: solo inglés y chino según los metadatos; no se garantiza rendimiento en castellano.
- Restricciones de licencia: MIT, permite uso comercial con atribución y sin garantías.
- Caveat crítico de cuantización: el modelo fue entrenado en 4 bits (QAT), por lo que no tiene precisión sobrante; los errores por debajo de 3 bits crecen más rápido que en modelos entrenados en BF16. En AD-IQ1_M la coincidencia top-1 cae al 74,5% y la perplejidad sube a 6,38 frente a 4,53 de la referencia.
- El contexto de 1M tokens implica un coste de memoria KV muy elevado; en la práctica, la ventana efectiva estará limitada por la VRAM disponible.
- El template de chat se actualizó el 28 Oct 2026; es necesario redescargar el primer archivo de cada nivel (`*-00001-of-*`) para obtener el template corregido.
- AD-BF16 no es una cuantización de "alta precisión" en el sentido habitual: es el peso original en contenedor GGUF, ya que los expertos están en MXFP4 de origen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4-Flash-0731-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-flash-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Versión más reciente (Flash 1214): https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Versión más reciente uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- API de Flash 1214 Uncensored: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
