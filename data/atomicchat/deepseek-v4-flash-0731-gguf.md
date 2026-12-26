# AtomicChat/DeepSeek-V4-Flash-0731-GGUF

## Resumen

DeepSeek-V4-Flash-0731-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo DeepSeek-V4-Flash-0731, publicada por AtomicChat para su uso con llama.cpp y su propia aplicacion de escritorio Atomic Chat. El modelo base, desarrollado por DeepSeek, es un mixture of experts de 284.334 millones de parametros totales (13.000 millones activos por token) con 43 capas, 256 expertos enrutados (6 activos) mas un experto compartido, ventana de contexto de 1M de tokens y vocabulario de 129.280 entradas. Solo soporta ingles y chino.

La particularidad tecnica es que el checkpoint oficial se entreno con quantization-aware training: los expertos enrutados ya estan almacenados en MXFP4 y el resto en FP8 o BF16. En consecuencia, la rung "AD-BF16" no es una cuantizacion de alta precision, sino los pesos originales reempaquetados en un contenedor GGUF sin perdida verificada byte a byte. Todo lo que queda por debajo intercambia bits de expertos por tamano, y al no haber precision sobrante los errores crecen mas rapido por debajo de 3 bits que en un modelo entrenado en BF16.

La relevancia practica esta en que el repo ofrece una escalera completa de cuantizaciones, desde 162,1 GB (BF16 reempaquetado) hasta 70,2 GB (1,81 bits por peso de experto), con metricas medidas por el publicador (perplejidad, KL divergence, top-1 match, RMS de delta de probabilidad) frente a una referencia sin perdidas. El repo acumula 123.415 descargas y 34 likes, con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), 43 capas, 256 expertos enrutados con 6 activos mas 1 experto compartido |
| Parametros totales | 284.334.567.511 (~284,3 B) |
| Parametros activos | ~13 B por token (segun la model card) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | AD-BF16, AD-MXFP4, AD-IQ3_M_XL, AD-IQ3_M, AD-IQ3_S, AD-IQ3_XS, AD-IQ3_XXS, AD-IQ2_M, AD-IQ2_S_XL, AD-IQ2_S, AD-IQ2_XS, AD-IQ2_XXS, AD-IQ1_M_XL, AD-IQ1_M (de 1,81 a 4,25 bits por peso de experto) |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 1.236,4 GB con multiples rungs; libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 43 capas con 256 expertos enrutados (6 activos por token) y un experto compartido, vocabulario de 129.280 tokens y ventana de contexto de 1M. Segun la model card, el checkpoint oficial de DeepSeek-V4-Flash-0731 se somete a quantization-aware training (QAT), de modo que los pesos de los expertos enrutados ya residen en MXFP4 y el resto en FP8 o BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO), datos marcados como no disponibles.

En cuanto al trabajo de cuantizacion, AtomicChat documenta que los expertos representan el 96 % del modelo y ya estan a 4,25 bits, por lo que reempaquetarlos en un formato mayor solo anade bytes sin anadir informacion. Las cuantizaciones se generan con imatrix y la nomenclatura refleja los bits reales por peso de experto, no una clase de tamano: `_XL` indica una rung situada por encima de su etiqueta nominal y `AD-IQ2_M` (2,79 bits) corresponde al presupuesto que otros publicadores etiquetan como `IQ3_XXS`. La rung `AD-BF16` se declara identica byte a byte a los pesos originales dentro de un contenedor GGUF. El 28 de octubre de 2026 se actualizo la plantilla de chat embebida a la version actual de DeepSeek, de modo que el razonamiento de turnos anteriores permanece en el prompt a lo largo de las llamadas a herramientas y el parametro `reasoning_effort` llega al modelo; tambien se incluye `chat_template.jinja` en la raiz del repo.

## Capacidades

- Generacion de texto conversacional multirreno y razonamiento con ventana de 1M de tokens.
- Razonamiento encadenado controlable mediante el parametro `reasoning_effort`, que se propaga al modelo con la plantilla de chat actualizada.
- Soporte de tool calling y function calling, con el razonamiento de turnos previos preservado entre llamadas a herramientas como en el encoder de referencia de DeepSeek.
- Ejecucion de agentes y razonamiento multi-paso gracias a la ventana de contexto larga y al mantenimiento del historial de razonamiento.
- Multilingue limitado a ingles y chino.
- Compatibilidad con `endpoints_compatible` para servidores compatibles con APIs de chat.
- No se documentan capacidades de vision, audio ni generacion de imagenes en la informacion disponible.

## Casos de uso

- **Agentes autonomos con historial largo**: la ventana de 1M tokens permite mantener en contexto cientos de turnos de herramientas y observaciones sin truncar; el razonamiento persistente entre llamadas a herramientas evita perder el plan previo al invocar funciones.
- **Integracion en aplicaciones de escritorio con Atomic Chat**: el publicador distribuye las cuantizaciones para su aplicacion Atomic Chat, pensada para ejecutar el modelo en local; los rungs 1-bit y 2-bit (70,2-104 GB) son la via para equipos con VRAM limitada.
- **Servidores de chat multiusuario en llama.cpp**: los IRQ3/IRQ2 ofrecen puntos de equilibrio entre calidad y huella de memoria; `AD-IQ3_M` (135,8 GB, 3,71 bits, top-1 match 86,317 %) es el rung recomendado si el presupuesto de VRAM lo permite.
- **Procesamiento de documentos extensos en ingles o chino**: analisis de corpus legales, registros tecnicos o repositorios completos aprovechando los 1M de tokens de contexto sin chunking.
- **API autoalojada compatible con endpoints**: el tag `endpoints_compatible` permite exponer el modelo tras un servidor compatible con la API de chat y sustituir un endpoint en la nube.
- **Generacion asistida con herramientas (tool calling) en pipelines internos**: la plantilla de chat actual embebe el formato de llamadas a herramientas y `reasoning_effort` permite ajustar el coste de razonamiento por peticion.
- **Investigacion en cuantizacion**: la escalera con perplejidad, KL divergence y top-1 match frente a una referencia sin perdidas es material util para estudiar el impacto de QAT en cuantizaciones de baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. AtomicChat si publica metricas de calidad de cuantizacion frente a la rung sin perdidas `AD-BF16`:

| Cuantizacion | Tamano | Bits/experto | PPL (wikitext-2) | Mean KLD (nats) | Top-1 match | Δp RMS |
|---|---:|---:|---:|---:|---:|---:|
| `AD-BF16` | 162,1 GB | 4,25 | 4,5289 | 0 | 100,000 % | 0,000 % |
| `AD-MXFP4` | 154,5 GB | 4,25 | 4,5446 | 0,1564 | 87,369 % | 12,686 % |
| `AD-IQ3_M_XL` | 143,6 GB | 3,94 | 4,5490 | 0,1675 | 86,864 % | 13,004 % |
| `AD-IQ3_M` | 135,8 GB | 3,71 | 4,5695 | 0,1798 | 86,317 % | 13,615 % |
| `AD-IQ3_S` | 130,8 GB | 3,56 | 4,6016 | 0,1891 | 85,945 % | 13,988 % |
| `AD-IQ3_XS` | 118,2 GB | 3,20 | 4,6657 | 0,2065 | 85,384 % | 14,461 % |
| `AD-IQ3_XXS` | 108,1 GB | 2,91 | 4,8491 | 0,2495 | 83,761 % | 15,947 % |
| `AD-IQ2_M` | 104,0 GB | 2,79 | 4,8822 | 0,2567 | 83,560 % | 16,184 % |
| `AD-IQ2_S_XL` | 96,8 GB | 2,58 | 5,1406 | 0,3187 | 81,461 % | 18,500 % |
| `AD-IQ2_S` | 93,4 GB | 2,48 | 5,2152 | 0,3343 | 81,031 % | 18,996 % |
| `AD-IQ2_XS` | 85,1 GB | 2,25 | 5,4917 | 0,3947 | 79,240 % | 20,817 % |
| `AD-IQ2_XXS` | 78,5 GB | 2,06 | 5,7878 | 0,4544 | 77,459 % | 22,378 % |
| `AD-IQ1_M_XL` | 72,8 GB | 1,89 | 6,1786 | 0,5351 | 75,162 % | 24,695 % |
| `AD-IQ1_M` | 70,2 GB | 1,81 | 6,3813 | 0,5641 | 74,547 % | 25,253 % |

Segun la model card, estos valores se midieron con un unico harness frente a una unica referencia y no son comparables con cifras publicadas por otros publicadores, dado que el corpus y la longitud de contexto desplazan los resultados.

## Requisitos de hardware

- **VRAM estimada para inferencia**: entre 70,2 GB (`AD-IQ1_M`) y 162,1 GB (`AD-BF16`) solo para los pesos, mas el coste de la cache KV. Con 1M de tokens de contexto la cache KV puede ser muy superior al propio modelo, por lo que en la practica conviene reducir la longitud de contexto.
- **GPU recomendadas**: para los rungs superiores (`AD-BF16`, `AD-MXFP4`, `AD-IQ3_*`, 108-162 GB) se requiere al menos un nodo con 2x H100 80 GB o 4x A100 40 GB; 4x A100 80 GB o 2x H200 son opciones comodas. Para los rungs `AD-IQ2_M` y `AD-IQ2_XXS` (78,5-104 GB) cabe en 2x H100 80 GB o 2x RTX 4090/5090 de 24/32 GB solo si se reparte con offload parcial, que degrada fuertemente la latencia.
- **GPU de consumo**: con 24 GB de VRAM (RTX 4090) no cabe el conjunto de pesos completo; es obligatorio offload a RAM del sistema y disco, y el rendimiento sera de orden de pocos tokens por segundo o inferior. Con 128 GB de RAM del sistema puede ejecutarse en CPU con llama.cpp a velocidades reducidas.
- **Opciones de despliegue**: llama.cpp (soportado explicitamente), Atomic Chat (aplicacion del publicador) y servidores compatibles con endpoints (tag `endpoints_compatible`). No se documenta vLLM, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles en la ficha ni en la model card.

## Comparativa con modelos similares

No se dispone de datos publicados para modelos comparables en la informacion proporcionada; la model card no incluye cifras de terceros. Como referencia interna, la escalera completa de cuantizaciones del propio modelo se compara en la seccion de benchmarks.

| Modelo | Parametros totales | Contexto | Bits por peso | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| DeepSeek-V4-Flash-0731-GGUF (`AD-BF16`) | 284,3 B | 1M | 4,25 | MIT | Hugging Face (repo AtomicChat) |
| DeepSeek-V4-Flash-0731-GGUF (`AD-IQ3_M`) | 284,3 B | 1M | 3,71 | MIT | Hugging Face (repo AtomicChat) |
| DeepSeek-V4-Flash-0731-GGUF (`AD-IQ2_M`) | 284,3 B | 1M | 2,79 | MIT | Hugging Face (repo AtomicChat) |
| DeepSeek-V4-Flash-0731-GGUF (`AD-IQ1_M`) | 284,3 B | 1M | 1,81 | MIT | Hugging Face (repo AtomicChat) |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles y chino; cualquier uso en castellano queda fuera de los idiomas declarados.
- La model card advierte de que el checkpoint esta entrenado en 4 bits (QAT), por lo que los errores por debajo de 3 bits crecen mas rapido que en un modelo entrenado en BF16; los rungs `AD-IQ1_*` tienen una perdida notable (top-1 match del 74,5-75,2 % y KL divergence de 0,535-0,564).
- Riesgo de alucinacion habitual en modelos de lenguaje; no se documenta un proceso de alineamiento en la informacion disponible.
- La ventana de contexto de 1M no implica que el modelo mantenga calidad a la maxima longitud; no se documentan pruebas de aguja en pajar ni de degradacion por longitud.
- El repo ocupa 1.236,4 GB en total, lo que exige muy buen ancho de banda y espacio en disco para descargar los ficheros; conviene descargar solo la rung seleccionada.
- La cache KV para 1M de tokens puede consumir cientos de GB de memoria; en la practica hay que limitar el contexto a lo que admita el hardware.
- El contenido de la model card incluye enlaces de marketing y versiones posteriores del modelo (Flash 1214, Uncensored); no son parte de este artefacto.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia del modelo base original de DeepSeek antes de distribuir derivados.
- El rendimiento de cuantizaciones por debajo de 3 bits en una GPU de consumo con offload a RAM no esta medido en la informacion disponible; no debe asumirse un rendimiento aceptable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4-Flash-0731-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Guia del publicador: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-flash-locally
- Atomic Chat: https://atomic.chat/
- Discord del publicador: https://discord.gg/8wGSsvmg4V
- GitHub Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X del publicador: https://x.com/atomic_chat_hq
- Repositorio de la version posterior: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio de la version posterior sin censura: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- API de terceros (sin GPU): https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
