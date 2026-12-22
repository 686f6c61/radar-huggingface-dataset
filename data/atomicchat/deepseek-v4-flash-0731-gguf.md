# AtomicChat/DeepSeek-V4-Flash-0731-GGUF

## Resumen

DeepSeek-V4-Flash-0731-GGUF es la version cuantizada en formato GGUF del modelo DeepSeek-V4-Flash-0731, un modelo de lenguaje de tipo mixture of experts (MoE) desarrollado por DeepSeek y cuantizado por AtomicChat para su ejecucion local con llama.cpp. El modelo original cuenta con 284.334.567.511 parametros totales, de los cuales 13B estan activos por token, 43 capas, 256 expertos enrutados con 6 activos, un experto compartido, una longitud de contexto de 1M tokens y un vocabulario de 129.280 tokens.

La particularidad principal de este checkpoint es que fue entrenado con quantization-aware training (QAT): los pesos oficiales ya almacenan los expertos enrutados en MXFP4 (4,25 bits) y el resto en FP8 o BF16. Por ello, las cuantizaciones de AtomicChat no parten de un modelo en BF16 completo, sino de un modelo que ya ha sido entrenado a 4 bits, lo que condiciona la escalera de cuantizaciones disponibles (desde AD-BF16 sin perdida hasta AD-IQ1_M de ~1,8 bits por peso de experto).

Es relevante ahora porque permite ejecutar un modelo de 284B parametros en hardware local mediante cuantizaciones de 70-160 GB, con datos publicados de perplejidad, divergencia KL y coincidencia top-1 frente a la referencia sin perdida, lo que facilita decisiones informadas sobre el compromiso calidad/tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), transformer, 43 capas, 256 expertos enrutados con 6 activos y 1 experto compartido |
| Parametros totales | 284.334.567.511 |
| Parametros activos | 13B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GGUF: AD-BF16, AD-MXFP4, AD-IQ3_M_XL, AD-IQ3_M, AD-IQ3_S, AD-IQ3_XS, AD-IQ3_XXS, AD-IQ2_M, AD-IQ2_S_XL, AD-IQ2_S, AD-IQ2_XS, AD-IQ2_XXS, AD-IQ1_M_XL, AD-IQ1_M |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp) |
| Vocabulario | 129.280 tokens |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-0731 |
| Tamano del repositorio | 1236,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture of experts con 43 capas, 256 expertos enrutados de los cuales 6 se activan por token, y un experto compartido. El modelo base fue sometido a quantization-aware training: el checkpoint oficial almacena los expertos enrutados en MXFP4 (4,25 bits por peso de experto) y el resto de pesos en FP8 o BF16. Los expertos representan aproximadamente el 96% de los parametros del modelo.

Esta caracteristica tiene una consecuencia tecnica importante documentada por AtomicChat: al haber sido entrenado a 4 bits, el modelo no dispone de precision sobrante que sacrificar. Por eso la cuantizacion AD-BF16 no es una cuantizacion de "alta precision" en el sentido habitual, sino los pesos originales dentro de un contenedor GGUF verificados byte a byte. Por debajo de 3 bits los errores crecen mas rapido que en un modelo entrenado en BF16. La model card no proporciona el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento multi-turno con soporte de etiquetas think: la plantilla de chat actualizada (28 de octubre de 2026) conserva el razonamiento de turnos anteriores en el prompt a traves de llamadas a herramientas y permite controlar `reasoning_effort`.
- Soporte de tool calling y function calling, con preservacion del razonamiento entre llamadas a herramientas segun el encoder de referencia de DeepSeek.
- Capacidad de agentes y razonamiento multi-paso, derivada del soporte de tool calling y del razonamiento persistente entre turnos.
- Contexto largo de hasta 1M tokens, adecuado para documentos extensos y conversaciones de muchas interacciones.
- Capacidades multilingues limitadas a ingles y chino segun los metadatos del modelo.
- Capacidad de vision, audio o multimodal: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 1M tokens, manteniendo el historial de razonamiento entre llamadas a herramientas sin perder informacion relevante.
- Generacion de codigo en produccion: el soporte de tool calling y el razonamiento persistente entre llamadas permiten integrarlo en pipelines de CI/CD donde el modelo invoque herramientas de compilacion, tests o linters y conserve el contexto de cada paso.
- Agentes autonomos de varios pasos: con `reasoning_effort` configurable y tool calling, puede orquestar tareas de investigacion o automatizacion que requieran encadenar varias llamadas a APIs externas.
- Analisis de documentos extensos en ingles o chino: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas sin fragmentacion agresiva.
- Asistentes de programacion locales: las cuantizaciones AD-IQ2_M (104 GB) y AD-IQ1_M (70,2 GB) permiten ejecutar el modelo en estaciones de trabajo con GPU de gran memoria, ofreciendo un asistente de codigo con razonamiento y tool calling sin depender de APIs externas.
- Traduccion y generacion bilingue ingles-chino: el modelo cubre ambos idiomas de forma nativa, adecuado para documentacion tecnica o soporte bilingue.
- Prototipado de agentes con razonamiento explicito: la preservacion de las etiquetas think entre turnos facilita depurar y auditar el razonamiento del modelo en flujos de agentes.

## Benchmarks y rendimiento

AtomicChat publica una tabla de calidad frente a tamano medida con perplejidad en wikitext-2, divergencia KL media frente a la referencia sin perdida (AD-BF16), coincidencia top-1 y variacion RMS de probabilidad:

| Cuantizacion | Tamano | Bits por experto | PPL | KLD media | Top-1 match | Delta p RMS |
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

La model card advierte de que los valores absolutos no son comparables con los publicados por otros autores (distintos corpus y longitudes de contexto los alteran en decenas de puntos porcentuales), pero los valores relativos dentro de la tabla si lo son. Tambien incluye una comparativa frente a otros publicadores, aunque el contenido de esa tabla esta truncado en la informacion disponible. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 70,2 GB (AD-IQ1_M) y 162,1 GB (AD-BF16), segun la cuantizacion elegida; a ello hay que sumar la memoria del contexto KV, que con 1M tokens puede ser considerable.
- GPU recomendadas: para las cuantizaciones de mayor tamano (AD-BF16, AD-MXFP4, AD-IQ3_M_XL) se requiere hardware multi-GPU de clase A100 80 GB o H100 80 GB; para AD-IQ2_M (104 GB) o AD-IQ1_M (70,2 GB) hace falta al menos una configuracion con 80-128 GB de VRAM agregada.
- Cabe en consumer GPU: no en una unica RTX 4090 (24 GB); seria necesario repartir el modelo entre varias GPU o usar offload a RAM del sistema, con la penalizacion de latencia correspondiente.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); la model card menciona tambien Atomic Chat como cliente recomendado; no se confirma soporte de vLLM, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-GGUF (AtomicChat) | 284B totales, 13B activos | 1M | MIT | GGUF | Cuantizaciones desde AD-BF16 (162,1 GB) hasta AD-IQ1_M (70,2 GB) |
| DeepSeek-V4.1-Flash-1214-GGUF (AtomicChat) | no disponible | no disponible | no disponible | GGUF | Version mas reciente citada en la model card |
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | no disponible | GGUF | Variante uncensored de la version 1214 |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base fue entrenado con QAT a 4 bits; las cuantizaciones por debajo de 3 bits degradan la calidad mas rapido que en modelos entrenados en BF16. La tabla de calidad/tamano muestra caidas notables de coincidencia top-1 (hasta 74,5% en AD-IQ1_M) y aumentos de KLD superiores a 0,5 nats.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad, por lo que existe riesgo de alucinacion y sesgos no caracterizados en produccion.
- El contexto de 1M tokens implica un consumo elevado de memoria KV que puede reducir drasticamente la longitud efectiva en configuraciones de VRAM ajustada.
- La cuantizacion mas pequena (AD-IQ1_M, 70,2 GB) presenta una perplejidad de 6,38 frente a 4,53 de la referencia sin perdida, lo que supone una degradacion sustancial de calidad.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y de los pesos originales de DeepSeek antes de un uso comercial.
- La model card indica que el 28 de octubre de 2026 se actualizo la plantilla de chat embebida; es necesario volver a descargar el primer fichero de cada rung (`*-00001-of-*`) para obtener la version actualizada.
- El repositorio ocupa 1236,4 GB, por lo que descargar todas las cuantizaciones es impracticable; conviene seleccionar solo la cuantizacion deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4-Flash-0731-GGUF
- Modelo base: deepseek-ai/DeepSeek-V4-Flash-0731 (no se proporciona URL directa en la informacion disponible)
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-flash-locally
- Atomic Chat: https://atomic.chat/
- Discord de AtomicChat: https://discord.gg/8wGSsvmg4V
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Perfil en X de AtomicChat: https://x.com/atomic_chat_hq
- Version posterior DeepSeek-V4.1-Flash-1214-GGUF: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Version posterior uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- API uncensored citada en la model card: https://aimlapi.com/uncensored-ai-api
