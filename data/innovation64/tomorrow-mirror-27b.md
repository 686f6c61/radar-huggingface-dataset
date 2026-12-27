# innovation64/Tomorrow-Mirror-27B

## Resumen
Tomorrow-Mirror-27B es un adaptador LoRA de PEFT sobre Qwen/Qwen3.8-27B desarrollado por el proyecto innovation64 (Science in the Foundations of Engineering). El modelo se presenta como un "world model" de eventos reales: dado un texto con una pregunta cerrada de tipo sí/no fechada, una fecha de cierre y, opcionalmente, noticias recientes, devuelve la probabilidad de que la respuesta sea "Yes" leyendo los logits de los tokens "Yes" y "No" tras aplicar sigmoide a la diferencia. No genera texto libre.

El adaptador cubre el nicho de forecasting probabilístico calibrado para mercados de predicción y series estadísticas. El modelo se entrena con Brier score más una componente de cross-entropy y datos que provienen de 10.797 preguntas resueltas antes de julio de 2026, de las cuales 2.681 son de mercados/sitios de predicción y el resto de series estadísticas. La relevancia del proyecto radica en la propuesta de evaluación verificable contra historia: la probabilidad emitida se puede contrastar frente al resultado real, lo que permite cuantificar calibración y comparar con referencias como el precio de mercado o la tasa histórica.

El adaptador ocupa unos 0,5 GB en el repositorio y se distribuye en tres semillas (top folder = semilla 0, `seed1/` y `seed2/`), con licencia Apache-2.0 y para uso en inglés. Es un proyecto recién creado (diciembre de 2026) con 0 descargas y 0 likes en Hugging Face en la fecha de consulta; el modelo se publica junto a código, demo y dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de PEFT sobre un modelo base transformer (Qwen/Qwen3.8-27B); el adaptador en sí no es una arquitectura completa |
| Parametros totales | No disponible (repo de 0,5 GB; corresponde a los pesos del adaptador LoRA, no al modelo base) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card solo muestra carga en `torch.bfloat16`) |
| Idiomas soportados | Inglés (`language: en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA de PEFT; librería `peft`) |
| Modelo base | Qwen/Qwen3.8-27B |
| Semillas publicadas | 3 (top folder, `seed1/`, `seed2/`) |
| Hiperparámetros LoRA | rank 16, learning rate 1e-4, batch size 16, 1 epoch (674 pasos) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA (rank 16) añadido a Qwen/Qwen3.8-27B con relación `adapter` respecto al modelo base. La predicción no se obtiene generando texto: se toma el logit del último token de la secuencia de prompt y se calcula `sigmoid(logits["Yes"] - logits["No"])`, es decir, la probabilidad de "Yes" a partir del cociente de probabilidades implícito en el modelo. El prompt debe respetar la plantilla de chat del modelo base, con `enable_thinking=False`, y el formato exacto (fecha actual, pregunta, fecha de cierre, noticias opcionales).

Los datos de entrenamiento consisten en 10.797 preguntas resueltas antes de julio de 2026: 2.681 de mercados de predicción y sitios de forecasting, y el resto de series estadísticas; 259 de las preguntas de mercado incluyen noticias relacionadas. Para las preguntas de estadística el objetivo es el resultado real, mientras que para las de mercado el objetivo mezcla el resultado con peso 0,30 y el precio de mercado del día de la pregunta con peso 0,70; el precio nunca aparece en el prompt. La pérdida combina Brier score más 0,5 veces cross-entropy; las preguntas de mercado se cuentan con peso doble y sus grupos "Yes" y "No" tienen igual peso total. El entrenamiento se ejecutó en una sola H100 durante aproximadamente 50 minutos (674 pasos). La selección de hiperparámetros se realizó con preguntas de abril de 2026 en adelante, usando un modelo base anterior más pequeño, y luego se mantuvo fija para las versiones publicadas. Cada carpeta de adaptador incluye un `train_log.json` con los ajustes empleados.

## Capacidades
- Clasificación binaria probabilística: dada una pregunta cerrada de sí/no con fecha de cierre, emite `P(Yes)` calibrada en forma de probabilidad en [0, 1].
- Integración opcional de noticias recientes: acepta noticias de la semana previa etiquetadas por fecha (formato `[n] fecha ...`).
- Especialización por dominio: preguntas de mercados de predicción y de series estadísticas.
- Predicción sobre eventos fechados y evaluación retrospectiva frente a resultados históricos (el dataset de entrenamiento está construido así).
- No realiza generación de texto libre (no responde "Yes" ni "No" en lenguaje natural; la salida se obtiene por logits).
- No dispone de tool calling ni de modo agente propio; el repositorio de GitHub añade "role agents" y búsqueda de noticias de forma externa.
- Soporte de prompt en plantilla de chat de Qwen con `enable_thinking=False`.
- Pensado para una única pregunta por inferencia; no multitarea.

## Casos de uso
- Experimentación en forecasting probabilístico: usar el adaptador como referencia base para comparar calibración (Brier score) frente a heurísticas como "siempre 50%" o la tasa histórica de eventos similares.
- Investigación académica sobre calibración: permitir la lectura del logit de "Yes" menos el de "No" como probabilidad explícita y reproducible a partir de tres semillas (0, 1 y 2), lo que permite estudiar variabilidad entre entrenamientos.
- Benchmark reproducible contra precios de mercado: la model card documenta una comparativa sobre 518 preguntas de mercado y 1.884 de estadística (20 de agosto a 1 de diciembre de 2026), útil como línea base en trabajos de forecasting de mercados de predicción.
- Evaluación de la contribución de noticias en modelos de lenguaje: el pipeline permite activar o no las líneas de noticias; el autor señala que incluirlas cambia el Brier score menos de 0,001, por lo que sirve para estudiar sensibilidad informativa.
- Base para sistemas de pregunta-respuesta estructurada sobre series estadísticas: encajar la pregunta estadística (por ejemplo, umbrales de inflación o desempleo) en el formato esperado y extraer la probabilidad para construir un pequeño panel de pronóstico interno.
- Prototipos de research sobre "world models" de eventos reales: aplicar el adaptador a una batería personal de preguntas cerradas con fecha de cierre, contrastar contra resultados históricos y estudiar sesgos direccionales (por ejemplo, tendencia a sobrestimar "Yes").
- Generación de datasets etiquetados: para un conjunto de preguntas cerradas (sin valor de mercado), usar la probabilidad emitida como etiqueta blanda adicional en entrenamiento o sistemas de ranking.

## Benchmarks y rendimiento

Average Brier score sobre preguntas formuladas entre el 20 de agosto y el 1 de diciembre de 2026. Menor es mejor.

| Forecaster | 518 preguntas de mercado | 1.884 preguntas de estadística |
|---|---:|---:|
| Siempre 50 % | 0,250 | 0,250 |
| Tasa histórica de eventos similares | 0,312 | 0,232 |
| Qwen3.8-27B sin ajustar | 0,323 | 0,254 |
| **Este modelo (semillas 0 / 1 / 2)** | **0,255 / 0,258 / 0,260** | **0,215 / 0,209 / 0,214** |
| Precio de mercado | 0,145 | no disponible |

Lectura de los resultados: la mejora sobre el modelo base sin ajustar es clara en ambos conjuntos, y sobre la tasa histórica en preguntas de estadística. En preguntas de mercado el modelo no supera a decir siempre 50 %. Retirar las líneas de noticias cambia el Brier score menos de 0,001 según el autor. No hay MMLU, HumanEval ni benchmarks de razonamiento general en la información disponible, lo que es coherente con que el modelo es un adaptador de forecasting binario.

## Requisitos de hardware
- VRAM estimada en inferencia: el autor indica que se necesita una GPU NVIDIA con 64 GB o más. El adaptador LoRA pesa ~0,5 GB; el consumo real lo marca el modelo base Qwen/Qwen3.8-27B en bfloat16.
- GPU recomendadas: H100 (el propio autor usó una H100 para el entrenamiento y la model card cita 64 GB+ como requisito), A100 80 GB, H200 y GPUs con al menos 64 GB de VRAM.
- En GPU de consumo tipo RTX 4090 (24 GB): no cabe en bfloat16 según el requisito publicado de 64 GB+. No hay información de soporte para cuantización de 4 bits ni GGUF en la model card.
- Opciones de despliegue: carga con `transformers` + `peft` + `accelerate`, con `PeftModel.from_pretrained` y `device_map="cuda"`; la model card también menciona `modelscope.snapshot_download` para obtener los dos directorios (base + adaptador) desde ModelScope. No se documentan vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. El autor solo documenta que el entrenamiento (674 pasos, batch 16, LoRA rank 16) tardó unos 50 minutos en una H100.
- Inferencia por pregunta: se computa un único forward y se leen dos logits ("Yes" y "No"); el coste dominante es el tamaño del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomorrow-Mirror-27B | adaptador LoRA sobre 27B (no disponible el detalle de Qwen3.8-27B) | no disponible | Forecasting binario calibrado | Apache-2.0 | HF (`innovation64/Tomorrow-Mirror-27B`), ModelScope |
| Qwen3.8-27B (base) | 27B (según nomenclatura del autor) | no disponible | LLM generalista | no disponible en la información | HF (`Qwen/Qwen3.8-27B`) |
| Forecasters heurísticos (50 %, tasa histórica) | no aplica | no aplica | Heurísticos | no aplica | Referencia interna del autor |
| Precio de mercado | no aplica | no aplica | Señal agregada de mercados | no aplica | Datos de mercados de predicción |

Otras alternativas dentro de la misma categoría (adaptadores de forecasting sobre LLM para mercados de predicción) no están documentadas en la información disponible.

## Limitaciones y advertencias
- Rendimiento lejos de los precios de mercado: sobre 518 preguntas de mercado, Brier 0,255-0,260 frente a 0,145 del precio de mercado.
- En preguntas de mercado no supera a la línea base "siempre 50 %" (0,250).
- Las preguntas de test se formularon en solo 7 fechas distintas, por lo que los intervalos de confianza son amplios y poco representativos.
- La cobertura de noticias es limitada: fundamentalmente grandes acontecimientos mundiales; la mayoría de las preguntas de mercado no tienen noticia asociada. Retirar las noticias cambia el Brier menos de 0,001.
- Restricción severa de idioma y formato: solo inglés y solo preguntas cerradas de sí/no. Cualquier otra tarea (texto libre, clasificación multietiqueta, idiomas distintos) queda fuera del contrato de entrenamiento.
- El prompt debe seguir exactamente la plantilla del autor (fecha actual, pregunta, fecha de cierre, noticias opcionales, pregunta final, `enable_thinking=False`). Desviaciones reducen la fiabilidad.
- La salida no es texto: es una probabilidad calculada por diferencia de logits. Sistemas de despliegue que esperen texto generado deben adaptar el pipeline.
- Riesgo de sobreajuste y de alucinación del modelo base subyacente en preguntas fuera de dominio; no se reportan evaluaciones adicionales.
- Uso prohibido según el propio autor para trading, apuestas o cualquier decisión que afecte a personas.
- El proyecto es muy reciente (creado el 27 de diciembre de 2026) con 0 descargas y 0 likes en HF; no existen informes independientes de terceros en esta información.
- Licencia Apache-2.0 permisiva, incluyendo uso comercial, pero las restricciones de uso responsable del modelo base Qwen deben revisarse por separado (no aparecen en la información disponible).

## Enlaces
- Hugging Face (adaptador): https://huggingface.co/innovation64/Tomorrow-Mirror-27B
- Repositorio GitHub: https://github.com/innovation64/tomorrow-mirror
- Demo: https://innovation64.github.io/tomorrow-mirror/
- Dataset en Hugging Face: https://huggingface.co/datasets/innovation64/Tomorrow-Mirror
- Dataset en ModelScope: https://modelscope.cn/datasets/innovation64/Tomorrow-Mirror
- Data card del dataset: https://github.com/innovation64/tomorrow-mirror/blob/main/data/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: pendiente en arXiv (sin enlace disponible)
