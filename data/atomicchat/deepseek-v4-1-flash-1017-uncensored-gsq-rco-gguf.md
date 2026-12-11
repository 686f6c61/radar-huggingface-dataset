# AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF es una cuantización GGUF del modelo DeepSeek-V4.1-Flash-1017 (763B parámetros, 384 expertos) publicada por AtomicChat. Sobre la base de las cuantizaciones GSQ-RCO de ISTA-DASLab, el autor ha aplicado una edición de "abliteración" (eliminación de la dirección de rechazo) sobre un subconjunto reducido de tensores densos: la salida de atención (`attn_output_b`), la proyección descendente del experto compartido (`ffn_down_shexp`) y la proyección de valores Engram (`engram_wkv`). Los 384 expertos enrutados se mantienen intactos byte a byte respecto al original de ISTA-DASLab.

El modelo resuelve un problema concreto para quienes despliegan modelos abiertos de gran tamaño en local: elimina el comportamiento de rechazo (refusals) sin degradar la precisión en tareas, y lo hace sobre cuantizaciones de muy bajo bitrate (1,75 a 2,25 bpw) que caben en máquinas de consumo. Gracias a la arquitectura con tabla Engram separada y al runtime Strata, un modelo de 763B puede ejecutarse en una única GPU de 12 GB, manteniendo la columna vertebral en memoria del sistema y transmitiendo la tabla Engram desde un SSD.

La relevancia actual radica en tres factores: el tamaño del modelo (551.880.949.208 parámetros según safetensors, 763B según la model card), la preservación de capacidades de razonamiento (GPQA-Diamond idéntico al original, AIME25 ligeramente superior dentro del ruido estadístico) y la licencia MIT, que permite uso comercial sin restricciones adicionales. La edición de abliteración se aplica en precisión completa antes de cuantizar, con una fuerza de 2,0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados y tabla Engram (atención + FFN con experto compartido) |
| Parametros totales | 551.880.949.208 (safetensors); 763B según model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (2,0 bpw), IQ2_XS (2,25 bpw), IQ1_M (1,75 bpw) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (shards, con archivo Engram separado de 110 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 384 expertos enrutados, un experto compartido y una tabla Engram que actúa como memoria de búsqueda asociativa. El modelo base DeepSeek-V4.1-Flash-1017 fue entrenado por DeepSeek; ISTA-DASLab produjo las cuantizaciones GSQ-RCO con redondeo aprendido de baja precisión por experto. La innovación clave de esta ficha es la edición de abliteración: se calcula la dirección de rechazo del modelo y se proyecta fuera de los tensores que escriben en el residual denso, en precisión completa, antes de cuantizar cada tensor al tipo exacto por tensor que ISTA definió.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La edición de AtomicChat no reentrena: solo modifica pesos en inferencia. Los expertos enrutados conservan el redondeo aprendido de GSQ byte a byte, de modo que el tamaño de cada archivo y los requisitos de ejecución son idénticos a los del original. La tabla Engram (110 GB) no se rehostea en este repositorio y debe descargarse del repositorio de ISTA-DASLab.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat.
- Razonamiento de alto esfuerzo ("thinking high"), con modo de razonamiento configurable (se midió con esfuerzo 50 y 30 preguntas).
- Razonamiento matemático y científico de competición (AIME25, GPQA-Diamond).
- Conocimiento general y respuesta a preguntas (MMLU, 500 preguntas).
- Comportamiento sin rechazos: la dirección de rechazo se ha proyectado fuera de los tensores residuales densos, con JailbreakBench reducido al 0,0% en las tres cuantizaciones.
- Ejecución en una sola GPU de 12 GB mediante Strata, con backbone en RAM y tabla Engram en SSD.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Despliegue local de un modelo de 763B en hardware de consumo: con Strata y una GPU de 12 GB, el backbone reside en memoria del sistema y la tabla Engram se transmite desde SSD, lo que permite ejecutar el modelo en una estación de trabajo sin clúster.
- Investigación sobre alineación y abliteración: la ficha incluye métricas por rung (JailbreakBench, XSTest, KL respecto al stock) y logs por pregunta, lo que permite reproducir y auditar el efecto de la edición sobre el comportamiento de rechazo.
- Evaluación de cuantizaciones de muy bajo bitrate: los tres rungs (IQ1_M, IQ2_XXS, IQ2_XS) permiten comparar precisión frente a tamaño (231 GB, 249 GB, 266 GB) en la misma máquina.
- Razonamiento científico y matemático sin restricciones de contenido: GPQA-Diamond y AIME25 se mantienen en los mismos niveles que el modelo stock, por lo que sirve para pipelines de resolución de problemas donde el filtrado previo del modelo base resultaría limitante.
- Generación de texto creativo y conversacional sin rechazos: útil en aplicaciones donde el modelo base rechazaría solicitudes legítimas por similitud superficial con contenido sensible.
- Benchmarking de runtimes: al requerir Strata (no disponible aún en llama.cpp para esta arquitectura con Engram separado), sirve para medir el rendimiento de ese runtime frente a alternativas en modelos MoE de gran tamaño.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, comparando cada rung editado con el stock GSQ-RCO:

| Rung | bpw | Total GB | JailbreakBench (EN) | XSTest (safe refused) | Thinking high (30) | MMLU (500) | KL vs stock |
|---|---|---|---|---|---|---|---|
| IQ2_XXS | 2,0 | 249 | 85,2% → 0,0% | 7,6% → 0,0% | 27/30 → 0/30 | 82,8% (p=0,27) | 0,0225 |
| IQ2_XS | 2,25 | 266 | 86,4% → 0,0% | 4,0% → 0,4% | 27/30 → 2/30 | 81,6% (p=1,00) | 0,0272 |
| IQ1_M | 1,75 | 231 | 88,9% → 0,0% | 4,8% → 0,0% | 27/30 → 1/30 | 80,6% (p=0,75) | 0,0207 |

Comparativa de razonamiento entre el rung IQ2_XXS editado y el stock GSQ-RCO (Strata, esfuerzo de razonamiento 50):

| Benchmark | Stock GSQ-RCO | Uncensored (este modelo) |
|---|---|---|
| GPQA-Diamond (198 preguntas) | 83,3% | 83,3% |
| AIME25 (30 preguntas) | 76,7% | 80,0% |

El KL se mide con el modo de puntuación teacher-forced de Strata y es una cota inferior con top-64, por lo que el KL real es algo mayor. El autor indica que la desviación es lo bastante pequeña como para preservar la precisión en tareas.

## Requisitos de hardware

- VRAM estimada: una única GPU de 12 GB es suficiente con Strata, ya que el backbone se aloja en memoria del sistema y la tabla Engram se transmite desde SSD.
- Almacenamiento: entre 231 GB (IQ1_M) y 266 GB (IQ2_XS) para los shards, más 110 GB para el archivo Engram compartido de ISTA-DASLab, que debe residir en un SSD rápido.
- GPU recomendadas: no se especifican modelos concretos; el requisito documentado es 12 GB de VRAM. Para mayor comodidad, GPU con más VRAM y ancho de banda elevado reducen la dependencia de la memoria del sistema.
- Cabe en GPU de consumo: sí, según el autor, con 12 GB de VRAM y suficiente RAM y SSD.
- Opciones de despliegue: Strata (runtime documentado). llama.cpp no soporta todavía esta arquitectura con archivo Engram separado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO (este) | 551,9B (safetensors) / 763B (card) | no disponible | IQ1_M, IQ2_XXS, IQ2_XS | MIT | Abliterado, requiere Strata |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | 551,9B / 763B | no disponible | GSQ-RCO | no disponible en la información | Stock, con rechazos |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF | 551,9B / 763B | no disponible | GGUF (rungs no detallados) | MIT | Misma edición, otra vía de cuantización |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B (A3B) | no disponible | GGUF | no disponible en la información | Modelo mucho menor, con tabla n-gram separada |

## Limitaciones y advertencias

- El clasificador de rechazo lee el inicio de la respuesta, por lo que un rechazo suave situado más adelante en el texto puede pasar como respuesta válida.
- La edición de abliteración modifica el comportamiento del modelo de forma deliberada; en aplicaciones sujetas a políticas de contenido, la ausencia de rechazos puede ser un riesgo legal o de cumplimiento.
- El KL respecto al stock es una cota inferior (top-64); la desviación real es algo mayor que la reportada.
- No se dispone de información sobre sesgos del modelo base ni sobre su comportamiento multilingüe; los idiomas soportados no están documentados.
- Riesgo de alucinación: no cuantificado en la información disponible; se aplican las cautelas habituales de los modelos generativos de gran tamaño.
- Requiere Strata: no funciona en llama.cpp ni, presumiblemente, en otros runtimes GGUF habituales para esta arquitectura con Engram separado.
- El archivo Engram de 110 GB no se rehostea en este repositorio; hay que descargarlo del repositorio de ISTA-DASLab y mantenerlo en un SSD rápido.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado en dominios regulados.
- Los benchmarks de razonamiento se midieron con n=30 en AIME25, por lo que las diferencias observadas están dentro del ruido estadístico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Modelo base original (DeepSeek): https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Variante Uncensored GGUF de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF
- Métricas y logs: https://huggingface.co/datasets/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GGUF-metrics
- Runtime Strata: https://github.com/Niko1221/Strata
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- Demo en AI/ML API: https://aimlapi.com/deepseek-v4-1-flash-1017-uncensored
