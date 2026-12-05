# NeelSabharwal/tradelens-intent-distilbert

## Resumen

TradeLens intent classifier es un modelo de clasificación de texto obtenido mediante fine-tuning de DistilBERT-base-uncased sobre un conjunto de preguntas en inglés relacionadas con patrones históricos de trading de BTC y ETH. Lo desarrolla NeelSabharwal en el marco de TradeLens AI, un proyecto universitario de investigación y educación. Su función es enrutar cada pregunta del usuario hacia una de seis intenciones predefinidas, de modo que la aplicación pueda adjuntar la tarjeta de resultados históricos adecuada o rechazar consultas que queden fuera de alcance.

El modelo no genera texto ni razona sobre mercados: es un clasificador ligero de seis etiquetas que actúa como componente de enrutamiento dentro de un pipeline mayor. Con 66,9 millones de parámetros y un peso de repositorio de 0,3 GB, está pensado para ejecutarse en CPU con latencias de milisegundos, lo que lo convierte en una pieza barata de triaje previo a un modelo generativo.

Es relevante ahora como ejemplo de arquitectura de enrutamiento especializado en dominios financieros educativos, y como caso práctico de los límites de los clasificadores pequeños frente a modelos generativos zero-shot: el propio autor documenta que un prompt zero-shot con Qwen2.5-1.5B supera a este checkpoint en macro-F1, por lo que debe tratarse como una línea base rápida y no como la mejor opción disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, destilado de BERT-base) |
| Parametros totales | 66.958.086 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite de DistilBERT); entrenado con max_length 64 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar de transformers/ONNX no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un encoder transformer de 6 capas y 66 millones de parámetros obtenido por destilación de BERT-base. Sobre él se añade una cabeza de clasificación de seis clases. El entrenamiento usó learning rate 5e-5, batch size 16, hasta 4 épocas con selección de época por macro-F1 de validación, weight decay 0,01, warm-up del 10 % y longitud máxima de 64 tokens. Se entrenaron tres semillas (42, 43 y 44); este checkpoint corresponde a la semilla 42.

Los datos de entrenamiento son 701 preguntas en inglés (481 de entrenamiento, 110 de validación y 110 de test), con aproximadamente 115-119 ejemplos por clase. Se generaron mediante parafraseo basado en reglas a partir de 90 preguntas semilla escritas y revisadas por el responsable del proyecto (15 por clase). Se eliminaron casi-duplicados entre grupos de paráfrasis y la partición train/val/test mantiene juntas las paráfrasis de cada semilla, lo que evita fuga de información entre particiones pero también hace que las métricas sean optimistas respecto a preguntas reales. No se documenta uso de RLHF ni DPO, algo esperable en un clasificador.

Como innovación destacable, el repositorio incluye `tradelens_meta.json` con el hash de la configuración de entrenamiento, el SHA-256 del dataset y la semilla, lo que permite verificar la procedencia del checkpoint desde la aplicación. La lógica de la app combina la predicción con umbrales: si la probabilidad top es inferior a 0,5 se recurre a `backtest_methodology`, y una predicción `out_of_scope` con probabilidad ≥ 0,6 dispara una negativa fija.

## Capacidades

- Clasificación de texto en seis intenciones: `momentum_trend`, `mean_reversion`, `volatility_regime`, `volume_orderflow`, `backtest_methodology` y `out_of_scope`.
- Enrutamiento de preguntas hacia tarjetas de resultados históricos dentro de una aplicación de análisis de patrones de trading.
- Detección de consultas fuera de alcance (predicciones de precio, consejos de inversión, temas no relacionados) con recall de 0,86 en validación para este checkpoint.
- Inferencia rápida en CPU: mediana de aproximadamente 11 ms por pregunta con 4 hilos.
- Soporte de `pipeline("text-classification")` de transformers y compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- Capacidad multilingüe: únicamente inglés.

## Casos de uso

- Enrutamiento de consultas en un asistente educativo de trading: el modelo recibe la pregunta del estudiante y la asigna a una de las seis categorías, de modo que la aplicación carga la tarjeta de resultados históricos correspondiente sin necesidad de un LLM.
- Filtro de seguridad previo a un modelo generativo: las peticiones clasificadas como `out_of_scope` con probabilidad ≥ 0,6 se rechazan antes de llegar a un modelo mayor, reduciendo coste y riesgo de respuestas inapropiadas sobre consejos de inversión.
- Clasificación de FAQ en documentación de backtesting: las preguntas sobre costes, look-ahead bias o particiones de datos se dirigen a la sección de metodología, aprovechando la clase `backtest_methodology` como fallback por defecto.
- Triaje de tickets en un foro o sistema de soporte de un curso de finanzas cuantitativas: el modelo etiqueta las consultas entrantes por tema para asignarlas al instructor o al material adecuado.
- Componente de bajo coste en pipelines de CPU: con 11 ms por pregunta y 0,3 GB de repositorio, puede desplegarse en contenedores sin GPU junto a la aplicación web, sirviendo como primera etapa antes de un modelo más caro.
- Etiquetado asistido de nuevos corpus de preguntas: las predicciones con alta confianza pueden usarse para preanotar preguntas reales que luego se revisan y se incorporan al conjunto de entrenamiento, cerrando un ciclo de mejora de datos.
- Línea base reproducible en investigación educativa: el registro de hash de configuración, SHA-256 del dataset y semilla permite replicar experimentos y comparar contra alternativas zero-shot en condiciones controladas.

## Benchmarks y rendimiento

| Modelo | Macro-F1 (validación) | Recall out-of-scope (validación) |
|---|---|---|
| Este checkpoint (semilla 42) | 0,68 | 0,86 |
| Media ± desviación sobre semillas 42/43/44 | 0,65 ± 0,03 | 0,68 ± 0,16 |
| Qwen2.5-1.5B zero-shot (referencia del autor) | 0,78 | no disponible |

La partición de validación se usó también para elegir la época, por lo que estas cifras son in-sample respecto a esa decisión. El split de test reservado y un conjunto difícil escrito por el responsable del proyecto permanecen sellados para la evaluación final. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32; menos de 0,2 GB en fp16 o int8. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con 4 hilos a una mediana de 11 ms por pregunta. Cualquier GPU (T4, RTX 3060, RTX 4090, A100, H100) reduce la latencia a valores inferiores al milisegundo, pero es sobredimensionada para esta tarea.
- Cabe en GPU consumer: sí, en todas, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` pipeline, text-embeddings-inference, endpoints compatibles, exportación a ONNX o cuantización dinámica para CPU; también es viable servirlo con FastAPI o similar.
- Latencia y throughput estimados: mediana de 11 ms por pregunta en CPU con 4 hilos según el autor; el throughput no se documenta, pero con esa latencia se sitúa en decenas de peticiones por segundo por núcleo lógico en función del hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 en la misma evaluación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TradeLens intent (DistilBERT, este) | 66,9 M | 512 tokens (entrenado a 64) | 0,68 | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen2.5-1.5B zero-shot | 1.500 M | 32.768 tokens (modelo base) | 0,78 | Apache-2.0 | Hugging Face, ampliamente usado |
| DistilBERT-base-uncased sin fine-tuning | 66,9 M | 512 tokens | no aplica (no es clasificador de intenciones) | Apache-2.0 | Hugging Face |

La comparación directa con Qwen2.5-1.5B procede de la propia model card: el modelo generativo zero-shot supera a este clasificador en macro-F1 (0,78 frente a 0,68) sin entrenamiento específico, a costa de un tamaño 22 veces mayor y una latencia muy superior. Frente a DistilBERT-base sin ajustar no hay comparación posible porque la tarea es distinta. No se dispone de datos de otros clasificadores de intenciones comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés y solo preguntas cortas; el entrenamiento usó max_length 64, aunque el modelo base admite 512 tokens.
- Entrenado sobre paráfrasis sintéticas generadas por reglas, por lo que se espera una precisión menor con formulaciones reales de usuarios.
- Las métricas de validación son optimistas: la partición se usó para seleccionar época y las paráfrasis de una misma semilla comparten redacción.
- Puede etiquetar erróneamente peticiones de predicción o consejo formuladas de forma poco habitual; la aplicación añade umbrales de recuperación y comprobaciones de respuesta para mitigarlo.
- Riesgo de alucinación no aplica en sentido estricto (no genera texto), pero sí de clasificación errónea silenciosa cuando la confianza es alta y la etiqueta es incorrecta.
- Sesgos conocidos: no documentados por el autor; al derivar de 90 preguntas semilla, el vocabulario y los temas están acotados al dominio de trading histórico de BTC y ETH.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el proyecto se declara exclusivamente para investigación y educación y no constituye asesoramiento financiero; conviene revisar la licencia del modelo base y la política del proyecto antes de integrarlo en un producto.
- El modelo no dice nada sobre mercados: clasifica el tema de una pregunta, no su corrección ni el rendimiento de ninguna estrategia.
- Con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia de uso en producción ni validación externa.
- El conjunto de test reservado y el conjunto difícil del autor aún no se han publicado, por lo que el rendimiento real en producción es desconocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeelSabharwal/tradelens-intent-distilbert
- Código del proyecto TradeLens AI: https://github.com/NeelSabharwal/tradelens-ai
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Modelo de referencia zero-shot Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
