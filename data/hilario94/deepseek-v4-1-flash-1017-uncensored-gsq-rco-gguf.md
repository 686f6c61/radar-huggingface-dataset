# Hilario94/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF de tipo "abliterated" (edición de dirección de rechazo) sobre el backbone GSQ-RCO de ISTA-DASLab, que a su vez deriva de DeepSeek-V4.1-Flash-1017, un modelo MoE de DeepSeek de aproximadamente 552.000 millones de parámetros totales según los metadatos del Hub. La variante publicada por Hilario94 aplica una edición unidireccional de rechazo con fuerza 2,0 sobre un subconjunto reducido de tensores densos que escriben en el residual (salida de atención, proyección descendente del experto compartido y proyección de valor de Engram), dejando intactos byte a byte los 384 expertos enrutados aprendidos por GSQ.

El interés técnico de esta ficha reside en que la edición se aplica a precisión completa antes de cuantizar cada tensor al tipo exacto de ISTA, de modo que el modelo conserva el tamaño de archivo y los requisitos de ejecución del original. El autor reporta una caída del rechazo en JailbreakBench del orden de 85-89 % a 0 % en las tres variantes publicadas, con una deriva KL de aproximadamente 0,02 respecto al rung original y una precisión en MMLU-500 dentro de ~1 punto. Los pesos se distribuyen en tres rungs (IQ2_XXS, IQ2_XS e IQ1_M) de entre 231 y 266 GB, y el autor indica que pueden ejecutarse en una GPU de 12 GB mediante Strata, con el backbone en memoria del sistema y la tabla Engram en streaming desde SSD.

La relevancia actual es doble: por un lado, muestra una metodología de abliteración que preserva la precisión de tareas del cuantizado original; por otro, evidencia un ecosistema de cuantización extrema (1,75-2,25 bpw) para modelos MoE de cientos de miles de millones de parámetros en hardware de consumo, con las advertencias de seguridad y calidad que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados y experto compartido; incluye tabla Engram |
| Parametros totales | 551.880.949.208 (~552 mil millones) según metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF GSQ-RCO con tres rungs: IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw), IQ1_M (1,75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards; repositorio de 414,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) en el que los expertos enrutados se cuantizan de forma independiente al backbone denso. El modelo base de DeepSeek-V4.1-Flash-1017 no documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. La cuantización GSQ-RCO de ISTA-DASLab introduce un redondeo aprendido de baja precisión específico para los expertos enrutados, que en esta variante se conserva sin modificar.

La innovación destacable de esta publicación es la técnica de abliteración: en lugar de reentrenar o modificar los expertos, se aplica una edición de dirección de rechazo (strength 2,0) sobre los tensores densos que escriben en el residual —`attn_output_b`, `ffn_down_shexp` y `engram_wkv`— a precisión completa, y después se cuantizan al tipo por tensor exacto de ISTA. El autor reporta que los 384 expertos enrutados quedan intactos byte a byte, que la deriva KL respecto al rung original es de ~0,02 (cota inferior con top-64) y que la precisión en MMLU-500 se mantiene dentro de ~1 punto. No se documentan en la información disponible innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento de múltiples pasos con modo de pensamiento configurable; el autor reporta resultados en GPQA-Diamond y AIME25 con "reasoning effort 50".
- Razonamiento matemático y de dominio científico, según los benchmarks reportados (GPQA-Diamond, AIME25).
- Conocimiento general evaluado en MMLU (500 preguntas).
- Modo "uncensored": el autor reporta eliminación del rechazo en JailbreakBench (de 85-89 % a 0 %) y en XSTest (de 4-8 % a 0-0,4 %).
- No se documenta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües específicas.
- Etiquetas think: la model card no menciona etiquetas de razonamiento explícitas; el autor se refiere a un "thinking high (30)" como métrica de evaluación.

## Casos de uso

- Investigación en seguridad de modelos: evaluar el efecto de la abliteración sobre la tasa de rechazo y la precisión de tareas usando los rungs IQ2_XXS, IQ2_XS e IQ1_M como sujetos de estudio controlados frente al cuantizado original.
- Despliegue local de un MoE de ~552 mil millones de parámetros en hardware de consumo: según el autor, el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD, lo que permite ejecutar el modelo en una GPU de 12 GB con Strata.
- Evaluación comparativa de cuantizaciones extremas (1,75-2,25 bpw): medir la degradación de MMLU, GPQA-Diamond y AIME25 entre rungs para calibrar el compromiso entre tamaño y precisión.
- Razonamiento científico y matemático en entornos sin conexión: el modelo reporta 83,3 % en GPQA-Diamond y 76,7-80,0 % en AIME25 en el rung IQ2_XXS, adecuado para asistentes de análisis técnico en máquinas aisladas.
- Generación de texto conversacional sin restricciones de contenido: para casos de uso donde las políticas de rechazo del modelo original interfieren con la tarea (por ejemplo, redacción creativa o análisis de contenido sensible en investigación), con las advertencias de seguridad correspondientes.
- Integración en pipelines de inferencia compatibles con GGUF: el formato permite servir el modelo con runtimes GGUF estándar, aunque el autor indica que estos archivos concretos están pensados para Strata y remite a builds alternativos de llama.cpp y DwarfStar para otros entornos.
- Estudio de la relación entre cuantización y edición de pesos: comparar la deriva KL (~0,02) y la precisión por tarea entre el modelo editado y el original para validar metodologías de abliteración.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (comparación entre el rung GSQ-RCO original y la variante uncensored):

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL to stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2 % → 0,0 % | 7,6 % → 0,0 % | 27/30 → 0/30 | 82,8 % (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4 % → 0,0 % | 4,0 % → 0,4 % | 27/30 → 2/30 | 81,6 % (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9 % → 0,0 % | 4,8 % → 0,0 % | 27/30 → 1/30 | 80,6 % (p=0,75) | 0,0207 |

Comparación de razonamiento en el rung IQ2_XXS (Strata, reasoning effort 50):

| Benchmark | Stock GSQ-RCO | Uncensored (ours) |
|---|---|---|
| GPQA-Diamond (198 q) | 83,3 % | 83,3 % |
| AIME25 (30 q) | 76,7 % | 80,0 % |

El autor advierte que la KL es una cota inferior con top-64 y que el desplazamiento real es algo mayor, y que la diferencia en AIME25 está dentro del ruido con n=30. No se han publicado en la información disponible resultados de benchmarks adicionales (HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa; el autor indica que el modelo puede ejecutarse en una GPU de 12 GB con Strata, con el backbone en memoria del sistema y la tabla Engram en streaming desde SSD.
- GPU recomendadas: no se especifican modelos concretos; el requisito declarado es una GPU de 12 GB como mínimo para el esquema Strata.
- Cabe en GPU de consumo: sí, según el autor, en una GPU de 12 GB con el esquema de memoria descrito; el repositorio ocupa 414,2 GB, por lo que se requiere almacenamiento SSD de gran capacidad.
- Opciones de despliegue: Strata (runtime indicado para estos archivos); el autor remite a builds de llama.cpp y DwarfStar para el modelo Flash 1017 en otras variantes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF) | ~552 mil millones (total) | no disponible | GPQA-Diamond 83,3 %; AIME25 76,7-80,0 %; MMLU-500 80,6-82,8 % | MIT | GGUF en Hugging Face (414,2 GB) |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (base cuantizado) | ~552 mil millones (total) | no disponible | GPQA-Diamond 83,3 %; AIME25 76,7 %; MMLU-500 82,8 % (IQ2_XXS) | no disponible | GGUF en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo original) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF (build llama.cpp) | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face |

No se dispone en la información proporcionada de datos de modelos comparables de otros desarrolladores en la misma categoría (MoE de ~500 mil millones de parámetros con cuantización extrema).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; la edición de dirección de rechazo puede alterar el comportamiento del modelo en dominios sensibles y no se documenta una evaluación de sesgos.
- Riesgo de alucinación: no evaluado en la información disponible; la cuantización extrema (1,75-2,25 bpw) y la edición de pesos pueden afectar la fidelidad de las respuestas.
- Limitaciones de contexto e idioma: no se documentan la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: licencia MIT según los metadatos y la model card, lo que permite uso comercial; sin embargo, el modelo base de DeepSeek y la cuantización de ISTA-DASLab tienen licencias no documentadas en esta ficha, por lo que conviene verificar las condiciones de la cadena de derivación antes de uso comercial.
- Caveats para producción: la model card advierte que no todos los rungs superaron todas las puertas de evaluación y que algunos se publican tal como se midieron; la KL reportada es una cota inferior (top-64); la diferencia en AIME25 está dentro del ruido con n=30; el despliegue depende de Strata para el esquema de 12 GB y el autor remite a otros builds para llama.cpp y DwarfStar.
- La eliminación del rechazo (JailbreakBench de 85-89 % a 0 %) implica que el modelo no aplica salvaguardas de contenido, lo que supone un riesgo relevante en despliegues de cara al público.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-18), por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Hilario94/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Guía del autor: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Repositorio de métricas: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Build llama.cpp: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Build DwarfStar: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-DwarfStar-GGUF
- Strata: https://github.com/Niko1221/Strata
- Atomic Chat: https://atomic.chat/
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
