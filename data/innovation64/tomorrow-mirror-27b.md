# innovation64/Tomorrow-Mirror-27B

## Resumen

Tomorrow-Mirror-27B es un adaptador LoRA publicado por el usuario innovation64 sobre el modelo base Qwen/Qwen3.8-27B, orientado a la previsión de probabilidad de eventos reales formulados como preguntas cerradas de sí o no. El modelo no genera texto libre: lee una pregunta fechada junto con noticias relacionadas de la semana previa y devuelve una probabilidad de "Yes" extraída directamente de los logits de los tokens "Yes" y "No" mediante una diferencia de logits pasada por una sigmoide. Se presenta como un "world model" de eventos reales verificables contra el registro histórico.

El adaptador se entrenó con 10.797 preguntas resueltas antes de julio de 2026, combinando 2.681 preguntas de mercados de predicción y sitios de pronóstico con el resto procedentes de series estadísticas. La relevancia actual radica en su enfoque de calibración probabilística medible con Brier score: sobre preguntas estadísticas pregunta-por-pregunta obtiene 0.209–0.215 frente a 0.254 del modelo base sin ajustar, aunque en preguntas de mercado de predicción no supera el baseline trivial del 50%.

El repositorio ocupa 0.5 GB e incluye tres adaptadores correspondientes a tres semillas de entrenamiento (carpeta raíz para seed 0, y subcarpetas `seed1/` y `seed2/`). La licencia es Apache 2.0 y el modelo está pensado exclusivamente para inglés y respuestas binarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA adapter (PEFT) sobre transformer Qwen3.8-27B |
| Parametros totales | 27B (modelo base); rango LoRA 16 en el adaptador |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y documentado en bfloat16; el adaptador PEFT es compatible con cuantizacion del modelo base) |
| Idiomas soportados | Ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 sobre Qwen/Qwen3.8-27B, con relación `base_model_relation: adapter`. El entrenamiento usó 10.797 preguntas cerradas resueltas antes de julio de 2026: 2.681 de mercados de predicción y sitios de pronóstico (259 de ellas con noticias asociadas) y el resto de series estadísticas. La función de pérdida combina Brier score más 0,5 veces entropía cruzada; las preguntas de mercado ponderan el doble y sus grupos "Yes" y "No" tienen el mismo peso total. En preguntas de mercado el objetivo fue el resultado real en el 30% de los casos y el precio de mercado en el día de la pregunta en el 70% restante, sin incluir nunca el precio en el prompt.

Los hiperparámetros fueron: LoRA rank 16, learning rate 1e-4, batch size 16, una época (674 pasos), aproximadamente 50 minutos en una H100. La elección de settings se hizo sobre preguntas de entrenamiento formuladas a partir de abril de 2026, con un modelo base anterior más pequeño, y se mantuvo sin cambios para el modelo final. Cada adaptador incluye un `train_log.json` con todos los ajustes. El uso requiere un prompt específico (fecha, pregunta, fecha de cierre y noticias con fechas) y una plantilla de chat con `enable_thinking=False`.

## Capacidades

- Previsión de probabilidad binaria (sí/no) sobre eventos reales fechados.
- Lectura de noticias contextuales de la semana previa a la pregunta.
- Calibración probabilística entrenada con Brier score y entropía cruzada.
- Extracción de probabilidad mediante diferencia de logits de los tokens "Yes" y "No" (no genera texto libre).
- Razón de eventos de estadística y de mercados de predicción.
- Funciona estrictamente en inglés y solo con preguntas de respuesta binaria.
- No soporta tool calling, multi-step reasoning conversacional, visión ni audio según la información disponible.
- Modo de razonamiento desactivado explícitamente en la plantilla de chat (`enable_thinking=False`).

## Casos de uso

- Evaluación de calibración de agentes predictivos: usar el modelo como oráculo probabilístico en pipelines de evaluación y medir su Brier score contra resultados históricos antes de integrarlo en producción.
- Investigación sobre world models verificables: replicar el protocolo de preguntas fechadas con noticias del período previo para estudiar cómo se comporta el modelo en eventos similares.
- Estimación de probabilidades para preguntas estadísticas estructuradas: en tareas donde la pregunta tiene respuesta objetiva y fecha de resolución clara, el modelo supera al baseline de tasas históricas (0.215 frente a 0.232).
- Benchmarking de agentes de forecasting: integrar el adaptador junto al GitHub del proyecto, que aporta la búsqueda de noticias y los agentes con roles, para comparar contra modelos comerciales.
- Generación de probabilidades base en simulaciones financieras o económicas que necesiten una estimación calibrada de eventos binarios bien definidos.
- Estudio de sensibilidad a la evidencia contextual: el diseño permite evaluar cómo cambia la probabilidad al añadir o quitar noticias (aunque en los tests la variación observada fue inferior a 0.001).
- Tareas de evaluación de mercado de predicción: con reservas, sirve para analizar la brecha entre probabilidades de un LM ajustado y los precios de mercado (0.145 el precio, 0.255–0.260 el modelo).

## Benchmarks y rendimiento

Brier score medio sobre preguntas formuladas entre el 20 de agosto y el 1 de diciembre de 2026 (menor es mejor).

| Pronosticador | 518 preguntas de mercado | 1.884 preguntas de estadística |
|---|---:|---:|
| Siempre 50% | 0.250 | 0.250 |
| Tasa histórica global | 0.312 | 0.232 |
| Tasa histórica por tipo de pregunta | no disponible | 0.226 |
| Qwen3.8-27B sin ajuste | 0.323 | 0.254 |
| Este modelo, semillas 0 / 1 / 2 | 0.255 / 0.258 / 0.260 | 0.215 / 0.209 / 0.214 |
| Precio de mercado | 0.145 | no aplica |

Sobre preguntas de estadística el modelo supera el baseline de una sola tasa histórica en 0.019 [0.007, 0.035], pero la ventaja frente a tasas por tipo de pregunta, 0.013 [−0.005, 0.026], no es concluyente. En preguntas de mercado no supera el 50% constante y retirar las noticias cambia el score menos de 0.001.

## Requisitos de hardware

- El autor indica explícitamente que se necesita una GPU NVIDIA con 64 GB de VRAM o más para bfloat16 con el modelo base de 27B cargado.
- GPU recomendadas: H100 (entrenamiento y inferencia de referencia), A100 80 GB, L40S, A6000 / RTX 6000 Ada.
- No cabe en GPUs de consumo habituales: RTX 4090 (24 GB) y RTX 3090 no soportan el modelo base a bfloat16 sin cuantización severa, y el autor no documenta cuantizaciones para inferencia.
- Despliegue: vLLM, TGI o transformers + PEFT + accelerate según el ejemplo oficial; el adaptador es PEFT-compatible con el modelo base de Qwen/Qwen3.8-27B cargado por separado.
- Latencia: no disponible. El ejemplo solo muestra inferencia directa con `torch.no_grad()` para extraer los logits de "Yes" y "No", sin medición publicada de throughput ni tiempo por consulta.
- Se requiere una sola pasada de forward para obtener probabilidad, sin generación autoregresiva, lo que reduce coste frente a modelos que emiten texto completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Brier) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomorrow-Mirror-27B (este) | 27B base + LoRA r16 | no disponible | 0.209–0.215 en estadística; 0.255–0.260 en mercado | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3.8-27B (base sin ajuste) | 27B | no disponible | 0.254 estadística; 0.323 mercado | Apache 2.0 | Hugging Face |
| Baseline tasas históricas | – | – | 0.226–0.232 estadística; 0.312 mercado | – | método estadístico |
| Precio de mercado (referencia) | – | – | 0.145 mercado | – | referencia externa |

No se han publicado comparaciones con otros adaptadores de forecasting o world models en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo está muy por detrás de los precios de mercado (0.145 frente a 0.255–0.260).
- Las preguntas de test se formularon en solo 7 fechas distintas, por lo que los intervalos de confianza son aproximados y el resultado puede no generalizar.
- No supera el baseline trivial del 50% en preguntas de mercado.
- Cobertura de noticias limitada a eventos mundiales importantes: la mayoría de preguntas de mercado no tienen noticias asociadas.
- Exclusivamente inglés y exclusivamente formato sí/no; cualquier otro idioma o formato de respuesta queda fuera del entrenamiento.
- El modelo no genera texto: la probabilidad se obtiene leyendo los logits de los tokens "Yes" y "No", lo que obliga a respetar estrictamente la plantilla de prompt.
- El autor recomienda explícitamente no usarlo para operar, apostar ni tomar decisiones que afecten a personas.
- Riesgo de alucinación y sesgos: no documentado por el autor; el modelo solo ve la información proporcionada en el prompt, pero no hay evaluación de sesgos ni de robustez frente a noticias incorrectas.
- Licencia Apache 2.0 permite uso comercial, sin condiciones adicionales documentadas por el autor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/innovation64/Tomorrow-Mirror-27B
- Repositorio GitHub: https://github.com/innovation64/tomorrow-mirror
- Demo: https://innovation64.github.io/tomorrow-mirror/
- Dataset (Hugging Face): https://huggingface.co/datasets/innovation64/Tomorrow-Mirror
- Dataset (ModelScope): https://modelscope.cn/datasets/innovation64/Tomorrow-Mirror
- Data card: https://github.com/innovation64/tomorrow-mirror/blob/main/data/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: pendiente de publicar en arXiv ("to follow on arXiv")
