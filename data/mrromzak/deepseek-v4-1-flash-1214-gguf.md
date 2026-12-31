# MrRomzak/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-GGUF es la cuantización en formato GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario MrRomzak y generada con la herramienta AtomicChat. El modelo base es un modelo multimodal de tipo image-text-to-text con arquitectura Mixture of Experts (MoE), desarrollado por DeepSeek, con 748.494.643.824 parámetros totales según los metadatos del Hub.

El repositorio ocupa 2.843,3 GB e incluye múltiples variantes de cuantización (MXFP4, Q3_K, Q2_K, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_M, entre otras) pensadas para ejecutarse en llama.cpp y en el cliente Atomic Chat. La cuantización se realizó con una matriz de importancia de 456 ventanas y evaluación pareada frente a controles externos.

La relevancia de esta ficha reside en que permite ejecutar localmente un modelo MoE multimodal de gran escala mediante cuantización agresiva, con métricas publicadas de acuerdo top-1 respecto a la referencia en texto (hasta 97,82 %) y código (hasta 98,45 %) para las variantes de mayor precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal image-text-to-text |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4, Q3_K, Q2_K, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_M, IQ2_XS (AD-IQ2_XS) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base presenta una arquitectura Mixture of Experts (MoE) de tipo multimodal, capaz de procesar texto e imágenes en la tarea image-text-to-text. Los tags del repositorio confirman etiquetas como `moe`, `multimodal` y `deepseek_v41`. No se dispone de información sobre el número de expertos, la dimensión de las capas, la ventana de contexto ni la composición del dataset de entrenamiento del modelo base.

La cuantización fue realizada por AtomicChat con una matriz de importancia de 456 ventanas ("456-window importance matrix"), utilizando ocho GPU A100 de 40 GB y logits de referencia comprimidos. Se ajustaron únicamente las escalas FP16 en los bloques IQ enrutados, manteniendo sin cambios los tensores Q2_K y MXFP4 nativos. Cada variante incluye su propia tabla Engram. Los archivos de métricas documentan tanto la versión sin ajuste como los recuentos exactos de bytes.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Procesamiento de imágenes (pipeline image-text-to-text): el modelo acepta entradas de texto e imagen.
- Generación de código, con métricas de acuerdo top-1 publicadas para corpus de código (98,45 % en la variante MXFP4).
- Capacidad multilingüe: no se especifican idiomas concretos en la información disponible.
- Ejecución local mediante llama.cpp y Atomic Chat.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte explícito de tool calling, agentes o modos de razonamiento en la información disponible.

## Casos de uso

- Asistente local multimodal: el modelo procesa texto e imágenes en local mediante llama.cpp, adecuado para entornos con requisitos de privacidad donde no se puede enviar contenido a APIs externas.
- Análisis de documentos con imágenes: extracción de información de capturas, diagramas o páginas escaneadas combinando la entrada visual con preguntas en texto.
- Generación de código en entornos aislados: las métricas de acuerdo top-1 en código (hasta 98,45 %) permiten usar la variante MXFP4 como asistente de programación local sobre corpus de código.
- Prototipado de aplicaciones conversacionales: el pipeline image-text-to-text y la compatibilidad con endpoints permiten integrar el modelo en un backend de chat.
- Evaluación de cuantizaciones: las métricas publicadas (KL medio, KL p99, top-1 y PPL por muestra) permiten seleccionar la variante que equilibra tamaño en disco y fidelidad respecto a la referencia.
- Despliegue en infraestructura de GPU de datacenter: las variantes de mayor bits por peso (MXFP4, 433,01 GB) están pensadas para ejecutarse en clústeres con GPU A100 40 GB o superiores.
- Investigación sobre modelos MoE multimodales: el repositorio incluye archivos de asignación de tipos de tensor y métricas pareadas que facilitan el estudio de técnicas de cuantización IQ.

## Benchmarks y rendimiento

Se presentan las métricas publicadas en la model card para las variantes AD (fidelidad top-1 frente a la referencia):

| Variante | GB | Bits por peso | Text top-1 | Code top-1 |
|---|---:|---:|---:|---:|
| AD-MXFP4 | 433,01 | 4,628 | 97,82 % | 98,45 % |
| AD-Q3_K | 375,30 | 4,011 | 95,09 % | 96,82 % |
| AD-Q2_K | 325,62 | 3,480 | 91,04 % | 94,07 % |
| AD-IQ2_XS | 307,36 | 3,285 | 90,20 % | 93,78 % |
| AD-IQ1_M | 261,49 | 2,795 | 84,67 % | 90,44 % |

Métricas pareadas de una comparación IQ2_XXS frente al control Xylolabs (muestra de texto, 12 ventanas de 4.096 tokens, 24.564 posiciones puntuadas):

| Formato | Muestra | Mean KL | p99 KL | Top-1 | PPL |
|---|---|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | Text | 0,188878 | 2,16121 | 85,943 % | 2,80982 |
| AtomicChat IQ2_XXS | Text | 0,175396 | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: depende de la variante. En disco, las cuantizaciones van de 213,51 GB (IQ2_XXS) a 433,01 GB (MXFP4). El uso real de RAM y VRAM depende del contexto y de la configuración de offload; la model card advierte que los pesos por sí solos no describen la memoria necesaria.
- Tabla Engram: cada descarga incluye su propia tabla Engram (por ejemplo, 64,51 GB con Q2_K en IQ2_XXS, IQ2_XS e IQ2_S; 84,48 GB con Q3_K en IQ3_XXS; 104,45 GB con IQ4_XS en IQ3_M), que debe mantenerse junto con los shards.
- GPU recomendadas: la cuantización se realizó en ocho A100 de 40 GB, lo que da una referencia para ejecutar las variantes grandes.
- GPU de consumidor: no disponible; los tamaños mínimos (213,51 GB) exceden la VRAM de las GPU de consumidor habituales, por lo que se requeriría offload a RAM/SSD.
- Opciones de despliegue: llama.cpp y Atomic Chat (cliente de escritorio). Se indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-GGUF (AtomicChat / MrRomzak) | 748.494.643.824 totales (MoE) | no disponible | MIT | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1214-GGUF (Xylolabs) | no disponible | no disponible | no disponible | GGUF en Hugging Face, referencia de control en las métricas |
| DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF (AtomicChat) | no disponible | no disponible | no disponible | GGUF, citado como alternativa de menor descarga |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | GGUF, variante sin censura |

## Limitaciones y advertencias

- El repositorio ocupa 2.843,3 GB y cada variante requiere decenas o cientos de GB de disco y memoria; es imprescindible planificar el almacenamiento y el offload.
- Las variantes IQ1_M e IQ2_XXS pierden fidelidad notable respecto a la referencia (84,67 % y 85,943 % de top-1 en texto, respectivamente); no son adecuadas para tareas sensibles a la precisión.
- La model card advierte de que los pesos por sí solos no describen la memoria necesaria para ejecutar el modelo; hay que conservar todos los shards, incluido el primer shard con los metadatos, y la tabla Engram.
- No se dispone de información sobre sesgos, idiomas soportados ni rendimiento en benchmarks estándar.
- La licencia MIT se aplica al repositorio de cuantización, pero no se especifican restricciones adicionales del modelo base; conviene verificar la licencia del checkpoint original antes de un uso comercial.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El ajuste de escalas FP16 solo afecta a los bloques IQ enrutados; los tensores Q2_K y MXFP4 nativos permanecen sin cambios, lo que puede implicar diferencias de comportamiento entre variantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrRomzak/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio AtomicChat de referencia: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-locally
- Alternativa GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Variante Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Controles Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Repositorio Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Perfil en X de Atomic Chat: https://x.com/atomic_chat_hq
