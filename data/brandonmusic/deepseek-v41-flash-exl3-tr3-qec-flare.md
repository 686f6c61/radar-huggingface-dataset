# brandonmusic/deepseek-v41-flash-exl3-tr3-qec-flare

## Resumen

DeepSeek-V4.1-Flash-1017 TrellisMX 2.25 bpw es una cuantización extrema de un modelo multimodal de la familia DeepSeek V4.1, publicada por el usuario brandonmusic. No es un modelo entrenado desde cero, sino un checkpoint derivado de `deepseek-ai/DeepSeek-V4.1-Flash-1017` (revisión `1bae0e1088993b9b82de08f59de5be5a34e42170`) comprimido a 2,25 bits por peso mediante la técnica TrellisMX, que combina un codebook procedural (NPK) decodificado a operandos FP4 (E2M1) en tensor cores con activaciones MXFP8 (E4M3) de bloque 1x32 y escalas CSF en línea sin pérdida.

El objetivo del artefacto es ejecutar un modelo MoE de gran tamaño con capacidades de visión y texto sobre dos GPU NVIDIA RTX PRO 6000 Blackwell (96 GB cada una, SM120) en tensor parallel 2, con 71,19 GiB por tarjeta de expertos enrutados (142,38 GiB totales). El repositorio ocupa 711,9 GB, lo que refleja el peso del checkpoint base junto con los formatos de servicio propios del autor.

Su relevancia es doble: por un lado, demuestra que la cuantización a 2,25 bpw puede superar en fidelidad distribucional a formatos de 3 bits y a EXL3 en el mismo bitrate; por otro, documenta de forma explícita la divergencia KL frente al checkpoint oficial, lo que permite evaluar el coste real de la compresión antes de desplegar. La licencia es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text) derivada de DeepSeek-V4.1-Flash-1017; cuantización TrellisMX con codebook procedural NPK y operandos E2M1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con ventanas de 8.192 tokens y secuencias de 2.048 tokens) |
| Tipos de cuantizacion | 2,25 bits por peso (mixed-width TrellisMX); expertos enrutados a 2,25 bpw, pesos portadores MXFP8 32x32, tablas Engram FP8 oficiales, cabezas a 16 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint TrellisMX con codebook procedural NPK; requiere runtime SM120 Hyperflare/Flare con kernels b12x) |

## Arquitectura y entrenamiento

El checkpoint base es un modelo MoE multimodal de DeepSeek orientado a image-text-to-text. Esta versión no reentrena el modelo: aplica una cuantización post-entrenamiento denominada TrellisMX, inspirada en QTIP y en ExLlamaV3/EXL3, que representa los pesos de los expertos enrutados mediante un codebook procedural (NPK) decodificado a operandos FP4 E2M1 en los tensor cores. Las activaciones se cuantizan a MXFP8 (E4M3) con granularidad 1x32, y las escalas de bloque se almacenan en formato CSF en línea sin pérdida. Los pesos portadores se mantienen como matrices MXFP8 fusionadas de 32x32 y las tablas Engram conservan el formato FP8 oficial.

La decodificación a nivel de registro de los operandos procede del trabajo KQuant/QSRT de Luke Alonso, y el runtime de servicio es Hyperflare/Flare para SM120 con la suite de kernels b12x. El autor declara que el despliegue no añade sobrecarga de servicio respecto al formato cuantizado. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esos datos pertenecen al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, evaluado en GSM8K y MMLU-Pro.
- Capacidad multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Tool calling y function calling, evaluado con BFCL v4 en modalidad Multiple y Multi-Turn Base.
- Razonamiento de contexto largo, evaluado con tareas LAVD, Estonia y Hotel sobre ventanas de 8.192 tokens.
- Soporte de agentes con llamadas encadenadas a herramientas, aunque el rendimiento en multi-turno es notablemente inferior al de un solo turno.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un MoE multimodal de gran tamaño en dos GPU de 96 GB: el checkpoint está diseñado para dos RTX PRO 6000 Blackwell en tensor parallel 2, con 71,19 GiB por tarjeta, lo que permite servir el modelo en infraestructura de dos nodos sin recurrir a clústeres mayores.
- Asistentes con contexto largo: las ventanas de evaluación de 8.192 tokens y el buen comportamiento en tareas LAVD/Estonia/Hotel lo hacen adecuado para análisis de documentos extensos y conversaciones con historial amplio.
- Automatización de atención al cliente con herramientas: el 0,92 en BFCL v4 Multiple permite integrar el modelo en flujos donde debe seleccionar y emitir llamadas a funciones correctamente en un solo turno.
- Razonamiento matemático en producción: el 0,965 en GSM8K con temperatura 1,0 y top_p 1,0 respalda su uso en resolución de problemas aritméticos y verificación de cálculos dentro de pipelines.
- Evaluación comparativa de cuantizaciones: la model card publica KLD y acuerdo top-1 frente al checkpoint oficial, lo que permite usar este artefacto como referencia para medir el coste de comprimir a 2,25 bpw antes de adoptar un formato en producción.
- Investigación sobre cuantización extrema: la combinación de codebook procedural NPK, operandos E2M1 y escalas CSF en línea es un caso de estudio reproducible para quienes trabajan en formatos de bajo bitrate sobre hardware Blackwell.
- Clasificación y respuesta sobre imágenes: al ser image-text-to-text, puede emplearse en tareas de descripción, extracción de información y respuesta a preguntas sobre imágenes, siempre que el runtime soporte la torre visual del modelo base.

## Benchmarks y rendimiento

Fidelidad distribucional frente al checkpoint oficial (datos declarados por el autor, no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| KLD media (referencia ‖ candidato), ventanas de 8.192 tokens | 0,1264 nats | 128 ventanas, 1.048.448 posiciones |
| Acuerdo top-1, ventanas de 8.192 tokens | 89,51 % | 128 ventanas |
| KLD media, secuencias de 2.048 tokens | 0,0790 nats | 512 secuencias |
| Acuerdo top-1, secuencias de 2.048 tokens | 90,68 % | 512 secuencias |

Rendimiento downstream (SM120 TP=2 Hyperflare, temperature=1,0, top_p=1,0):

| Benchmark | Preguntas | Precision |
|---|---|---|
| GSM8K | 200 | 96,5 % |
| MMLU-Pro | 200 | 91,0 % |
| BFCL v4 Multiple (AST) | 200 | 92,0 % |
| BFCL v4 Multi-Turn Base | 200 | 63,0 % |
| LAVD / Estonia / Hotel (contexto largo) | 30 ejecuciones | 100 % |

Comparativas declaradas por el autor: frente a TrellisMX K3 de 3 bits (0,1300 nats), esta versión mejora la KLD con 50 GiB menos de VRAM de expertos (142,38 GiB frente a 192,35 GiB); frente a `turboderp/DeepSeek-V4.1-Flash-1017-exl3` a 2,25 bpw (0,2118 nats) reduce la KLD un 40,3 %; frente a `0xSero/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw` (0,1469 nats) la reduce un 14,0 % con un 20 % menos de huella.

## Requisitos de hardware

- VRAM: 142,38 GiB totales de expertos enrutados, 71,19 GiB por tarjeta en tensor parallel 2.
- GPU objetivo: dos NVIDIA RTX PRO 6000 Blackwell de 96 GB (SM120). El runtime requiere soporte SM120 (Hyperflare/Flare con kernels b12x).
- No cabe en GPU de consumo convencional (RTX 4090, 24 GB) ni en una única tarjeta de 80 GB; el diseño exige el par de 96 GB.
- Opciones de despliegue: runtime Hyperflare/Flare con kernels b12x; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Bits por peso | VRAM de expertos | KLD (nats) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (TrellisMX 2.25 bpw) | 2,25 | 142,38 GiB | 0,1264 | MIT | Hugging Face |
| TrellisMX K3 (3 bits) | 3 | 192,35 GiB | 0,1300 | no disponible | Hugging Face |
| turboderp EXL3 2.25 bpw | 2,25 | no disponible | 0,2118 | no disponible | Hugging Face |
| 0xSero EXL3 2.7 bpw | 2,7 | no disponible | 0,1469 | no disponible | Hugging Face |

Los tres modelos comparados derivan del mismo checkpoint base DeepSeek-V4.1-Flash-1017, por lo que la comparación es directa en fidelidad y huella.

## Limitaciones y advertencias

- Los benchmarks y métricas de KLD están declarados por el autor y marcados como no verificados (`verified: false`); no han pasado una revisión independiente.
- El modelo pierde aproximadamente un 10 % de acuerdo top-1 frente al checkpoint oficial, lo que puede traducirse en degradación en tareas sensibles a la distribución exacta de probabilidades.
- El rendimiento en tool calling multi-turno (63 %) es sustancialmente inferior al de un solo turno (92 %), lo que limita su uso en agentes con cadenas largas de llamadas.
- El despliegue requiere hardware SM120 y un runtime específico (Hyperflare/Flare, kernels b12x); no hay evidencia de compatibilidad con stacks estándar como vLLM o llama.cpp.
- El repositorio ocupa 711,9 GB, con requisitos de almacenamiento y transferencia considerables.
- No se documentan sesgos conocidos, idiomas soportados ni política de uso comercial más allá de la licencia MIT.
- Riesgo de alucinación: no cuantificado en la información proporcionada; debe evaluarse en el dominio de aplicación antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brandonmusic/deepseek-v41-flash-exl3-tr3-qec-flare
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Checkpoint TrellisMX K3: https://huggingface.co/brandonmusic/DeepSeek-V4.1-Flash-1017-TrellisMX-K3
- Cuantización EXL3 2.25 bpw de turboderp: https://huggingface.co/turboderp/DeepSeek-V4.1-Flash-1017-exl3
- Cuantización EXL3 2.7 bpw de 0xSero: https://huggingface.co/0xSero/DeepSeek-V4.1-Flash-1017-EXL3-2.7bpw
- Dataset de logits del profesor: https://huggingface.co/datasets/brandonmusic/DeepSeek-V4.1-Flash-1017-Teacher-Logits
- Créditos del proyecto: `CREDITS.md` (referenciado en la model card, no se proporciona URL directa)
