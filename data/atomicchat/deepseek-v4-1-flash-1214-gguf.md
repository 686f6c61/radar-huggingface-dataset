# AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo multimodal de tipo mixtura de expertos (MoE) desarrollado por DeepSeek, publicado en el Hub bajo el identificador `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Esta ficha corresponde a la cuantización GGUF realizada por AtomicChat, orientada a inferencia local con llama.cpp y con soporte de entrada de texto e imagen (`image-text-to-text`). El checkpoint original tiene 748.494.643.824 parámetros totales (unos 748,5 mil millones), lo que lo sitúa en la categoría de modelos frontera de gran escala.

La relevancia de esta versión radica en que AtomicChat ofrece un abanico de cuantizaciones que van desde 261,49 GB (AD-IQ1_M, 2,795 bits por peso) hasta 433,01 GB (AD-MXFP4, 4,628 bits por peso), permitiendo ejecutar un modelo de casi 750 mil millones de parámetros en hardware de 8 GPU A100 de 40 GB o en configuraciones con gran cantidad de memoria unificada. Incluye tablas "Engram" específicas para los formatos IQ, que deben mantenerse junto con los shards, y métricas de evaluación emparejada frente a controles de Xylolabs.

La licencia es MIT y el repo acumula 73.905 descargas y 30 likes en el momento de la consulta. No se dispone de información sobre longitud de contexto, idiomas soportados ni detalles de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) multimodal, según etiquetas del repo; detalles internos no disponibles |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: AD-MXFP4, AD-Q3_K, AD-Q2_K, AD-IQ2_XS, AD-IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_M (con tablas Engram asociadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), shards múltiples por carpeta |

## Arquitectura y entrenamiento

El modelo base es `deepseek-ai/DeepSeek-V4.1-Flash-1214`, una arquitectura de mixtura de expertos con capacidades multimodales (procesamiento de texto e imagen). Los metadatos del Hub indican 748.494.643.824 parámetros totales, pero no se proporciona el número de parámetros activos por token, el número de expertos, la dimensión del modelo ni la longitud de contexto. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF, DPO u otras.

La contribución técnica destacable de esta ficha es el proceso de cuantización de AtomicChat: se utilizó una matriz de importancia de 456 ventanas sobre el checkpoint original, y se ajustó únicamente la escala FP16 de los bloques IQ enrutados, dejando intactos los tensores de expertos en Q2_K y MXFP4 nativo. La evaluación se realizó con ocho GPU A100 de 40 GB y logits de referencia comprimidos, con 12 ventanas de 4.096 tokens por muestra de texto y código (24.564 posiciones puntuadas por corpus), midiendo acuerdo top-1, KL y perplejidad frente a controles de Xylolabs. Los formatos IQ incluyen tablas Engram independientes (por ejemplo, 64,51 GB en Q2_K para IQ2_XXS/IQ2_XS/IQ2_S, 84,48 GB en Q3_K para IQ3_XXS, 104,45 GB en IQ4_XS para IQ3_M) que deben conservarse junto con los shards.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`), según el pipeline declarado.
- Razonamiento y generación de código, respaldados por las métricas top-1 de texto y código reportadas por el cuantizador (hasta 97,82 % en texto y 98,45 % en código para AD-MXFP4).
- Soporte de cuantización extrema (hasta 2,795 bits por peso en AD-IQ1_M) con degradación controlada de calidad.
- Compatibilidad con endpoints y con el runtime Atomic Chat, además de llama.cpp.
- No se documenta soporte explícito de tool calling, function calling, agentes, modo de razonamiento con etiquetas think, audio ni otros idiomas distintos del inglés (no disponible).

## Casos de uso

- Inferencia local de un modelo frontera multimodal: con 8 GPU A100 de 40 GB o un nodo con memoria unificada amplia, se puede servir el formato AD-MXFP4 (433,01 GB) manteniendo un 97,82 % de acuerdo top-1 en texto y un 98,45 % en código respecto a la referencia, lo que permite ejecutar tareas de razonamiento y generación de código sin depender de API externa.
- Asistentes conversacionales con entrada de imagen: el pipeline `image-text-to-text` permite construir un chatbot que reciba capturas, diagramas o documentos escaneados y responda en texto, usando llama.cpp o Atomic Chat como backend.
- Generación de código asistida en entornos con requisitos de privacidad: al ser un modelo MIT y ejecutable en local, encaja en pipelines donde el código no puede salir de la infraestructura; la cuantización AD-Q3_K (375,30 GB, 96,82 % top-1 en código) ofrece un equilibrio entre calidad y huella de memoria.
- Evaluación comparativa de cuantizaciones: los ficheros `metrics.json`, `allocation.json` y `SHA256SUMS` permiten reproducir la evaluación emparejada frente a los controles de Xylolabs y elegir el formato IQ o AD según la restricción de VRAM disponible.
- Despliegue en clústeres de investigación con presupuesto de memoria ajustado: los formatos IQ2_XXS (213,51 GB) e IQ2_XS (231,76 GB) reducen la huella a menos de un tercio del tamaño del checkpoint original, a costa de un top-1 inferior (85,943 % en texto para el control IQ2_XXS), adecuado para tareas de exploración y prototipado.
- Servicio de API compatible con endpoints: la etiqueta `endpoints_compatible` y la integración con Atomic Chat permiten exponer el modelo tras una interfaz HTTP para aplicaciones internas, manteniendo el control sobre los datos y el hardware.
- Fine-tuning o destilación sobre el modelo base: al estar disponible el checkpoint original en `deepseek-ai/DeepSeek-V4.1-Flash-1214` con licencia MIT, los equipos pueden partir del modelo sin cuantizar para ajustes posteriores y usar las cuantizaciones GGUF solo para despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se reportan métricas de fidelidad de cuantización frente a la referencia:

| Formato | GB | Bits/peso | Top-1 texto | Top-1 código |
|---|---:|---:|---:|---:|
| AD-MXFP4 | 433,01 | 4,628 | 97,82 % | 98,45 % |
| AD-Q3_K | 375,30 | 4,011 | 95,09 % | 96,82 % |
| AD-Q2_K | 325,62 | 3,480 | 91,04 % | 94,07 % |
| AD-IQ2_XS | 307,36 | 3,285 | 90,20 % | 93,78 % |
| AD-IQ1_M | 261,49 | 2,795 | 84,67 % | 90,44 % |

Evaluación emparejada IQ (muestra de texto, 24.564 posiciones):

| Formato | KL medio | KL p99 | Top-1 | PPL |
|---|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | 0,188878 | 2,16121 | 85,943 % | 2,80982 |
| AtomicChat IQ2_XXS | 0,175396 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre 213,51 GB (IQ2_XXS) y 433,01 GB (AD-MXFP4) solo para pesos, más la tabla Engram correspondiente (64,51 GB a 104,45 GB en los formatos IQ) y el espacio de contexto y offload.
- GPU recomendadas: la evaluación del cuantizador se realizó con ocho A100 de 40 GB; para los formatos más grandes se requiere un nodo con 8×A100/H100 80 GB o memoria unificada equivalente.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta; solo es viable con offload masivo a RAM/SSD o en clústeres multi-GPU.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat (cliente recomendado por el autor), y endpoints compatibles según la etiqueta `endpoints_compatible`. No se documenta soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (AtomicChat GGUF) | 748,5 B | no disponible | MIT | GGUF | Hugging Face, 73.905 descargas |
| DeepSeek-V4.1-Flash-1214 (Xylolabs GGUF) | 748,5 B | no disponible | MIT (base) | GGUF | Hugging Face (controles usados en la evaluación) |
| DeepSeek-V4.1-Flash-1214 (checkpoint original) | 748,5 B | no disponible | MIT | safetensors (presumible) | Hugging Face, `deepseek-ai/DeepSeek-V4.1-Flash-1214` |
| DeepSeek-V4.1-Flash-1017-Uncensored (GSQ-RCO) | no disponible | no disponible | no disponible | GGUF | Hugging Face, AtomicChat |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un modelo de gran escala entrenado con datos web es esperable que presente sesgos de género, raza y sesgo cultural; no hay información para cuantificarlos.
- Riesgo de alucinación: no disponible en la información proporcionada; en modelos MoE de este tamaño es un riesgo relevante en producción y debe mitigarse con verificación externa.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; no se puede asumir multilingüismo ni ventanas largas sin verificación.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; sin embargo, el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en la etiqueta MIT del repo.
- Caveats de producción: los formatos IQ requieren mantener todos los shards y la tabla Engram en la misma carpeta y cargar el primer shard; los tamaños de fichero son GB decimales y excluyen ficheros opcionales; el uso real de RAM/VRAM depende del contexto y del offload.
- La cuantización AD-IQ1_M (2,795 bits/peso) degrada el top-1 en texto hasta el 84,67 %, insuficiente para tareas sensibles a la precisión.
- El repo ocupa 2.843,3 GB en total; la descarga completa es inviable en la mayoría de entornos domésticos.
- No se documenta soporte de tool calling ni de modo de razonamiento; no asumir estas capacidades sin pruebas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-deepseek-locally
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
- Variante GSQ-RCO: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Variante Uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Controles Xylolabs: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF/tree/2d1ec71ff202273d9d515fa9483906b6b9b989a5
- Checksums: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF/blob/main/SHA256SUMS
- Métricas AD: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GGUF/blob/main/metrics.json
