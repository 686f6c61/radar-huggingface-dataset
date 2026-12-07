# japan-opendata/ja-toxicity-guard-v1

## Resumen

ja-toxicity-guard-v1 es un modelo de clasificación de texto multietiqueta en japonés desarrollado por japan-opendata (Japan Open Data Lab) dentro de su serie de componentes de IA para japonés. Detecta indicios de lenguaje tóxico o abusivo en siete categorías: insulto, ataque indirecto, intención de exposición pública, amenaza, discriminación, acoso sexual y sugerencia de autolesión. Está construido sobre el encoder japonés tohoku-nlp/bert-base-japanese-v3 y se publica con licencia Apache 2.0.

El modelo no está planteado como un sistema de moderación automática, sino como una herramienta de priorización para revisión humana: su diseño declara explícitamente que busca no confundir crítica legítima, periodismo o citas con contenido tóxico. Con 111,2 millones de parámetros, es un modelo compacto que puede ejecutarse en CPU con latencias de decenas de milisegundos por petición, lo que lo hace apto para filtrado previo a gran escala.

Su relevancia actual reside en la escasez de clasificadores de toxicidad específicos para japonés con evaluación honesta de falsos positivos, umbrales por etiqueta publicados y una versión ONNX verificada contra la implementación en PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), clasificación multietiqueta |
| Parametros totales | 111.212.551 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX FP32 publicado; no se documentan otras cuantizaciones |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32) |
| Modelo base | tohoku-nlp/bert-base-japanese-v3 |
| Etiquetas de salida | 7 (insult, indirect_attack, exposure_intent, threat, discrimination, sexual_harassment, self_harm) |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo parte del encoder BERT base japonés de Tohoku NLP (12 capas, 768 dimensiones ocultas, vocabulario adaptado al japonés) y añade una cabeza de clasificación multietiqueta con siete salidas independientes, cada una con su propio umbral de decisión fijado en el conjunto de desarrollo: insult 0,5, indirect_attack 0,85, exposure_intent 0,5, threat 0,85, discrimination 0,5, sexual_harassment 0,85 y self_harm 0,5. Los umbrales se distribuyen en un archivo inference_config.json junto con una implementación de referencia en examples/infer_toxicity_guard.py.

El entrenamiento se realizó íntegramente con datos sintéticos: 100.000 ejemplos de entrenamiento, 5.000 de desarrollo y 5.000 de test sellado, con verificación de ausencia de solapamiento entre particiones. Los textos de ataque se limitan a personas ficticias, posturas genéricas y organizaciones inventadas, y se auditó que no contuvieran nombres propios reales, datos de contacto ni métodos concretos de autolesión (0 violaciones según la model card). No se documenta el uso de RLHF ni DPO, algo esperable en un encoder de clasificación. La versión ONNX en FP32 se validó contra la versión PyTorch con coincidencia exacta de etiquetas en 200 ejemplos de desarrollo y 200 del test sellado.

## Capacidades

- Clasificación multietiqueta de toxicidad en japonés con siete categorías independientes y umbrales por etiqueta.
- Detección de insultos directos, ataques indirectos (ironía, sarcasmo, intención de señalar a alguien), amenazas y discriminación.
- Detección de intención de exposición pública (doxxing) y de sugerencias de autolesión para derivación a revisión humana.
- Salida de probabilidades por etiqueta, lo que permite ordenar casos por riesgo en lugar de aplicar un corte binario.
- Inferencia en CPU con latencia de aproximadamente 38-40 ms por ejemplo (Core i7-11700F), según la model card.
- Ejecución en ONNX Runtime además de PyTorch/Transformers.
- No soporta tool calling, agentes, visión ni audio: es un clasificador de texto puro.

## Casos de uso

- Priorización de colas de moderación en foros y redes japonesas: el modelo puntúa cada mensaje con siete probabilidades y permite ordenar la cola de revisión humana por riesgo, usando los umbrales publicados para reducir el volumen de casos urgentes.
- Filtrado previo en comentarios de medios de comunicación: al tener una tasa de falsos positivos del 0 % en crítica legítima y del 0,83 % en periodismo y citas (600 casos cada uno), puede marcar solo los casos de mayor riesgo sin bloquear automáticamente.
- Detección de amenazas y acoso sexual en comunidades de videojuegos o plataformas de streaming: las etiquetas threat y sexual_harassment usan un umbral alto (0,85) y alcanzan F1 de 0,9709 y 1,0000 respectivamente en el test sellado, lo que las hace adecuadas para alertas tempranas.
- Señalización de riesgo de autolesión para protocolos de intervención: la etiqueta self_harm (F1 0,9845) permite derivar publicaciones a equipos de soporte, siempre con revisión humana y sin decisión automática.
- Análisis de toxicidad a escala en corpus de investigación: al ser un modelo pequeño (0,9 GB de repositorio) y ejecutable en CPU, puede procesar grandes volúmenes de texto japonés en pipelines batch con ONNX Runtime.
- Enriquecimiento de datasets para entrenamiento de modelos generativos: las etiquetas de toxicidad permiten filtrar o anotar corpus japoneses antes de usarlos en ajuste fino, con la advertencia de que los datos de evaluación son sintéticos.
- Moderación en aplicaciones de chat con presupuesto de cómputo limitado: un clasificador de 111 millones de parámetros cabe en una instancia CPU pequeña y añade decenas de milisegundos por mensaje, viable como paso previo a un modelo generativo.

## Benchmarks y rendimiento

Evaluación sobre 5.000 ejemplos de test sellado, una sola vez, con los umbrales de adopción:

| Metrica | Valor |
|---|---|
| Macro F1 | 0,9747 |
| Micro F1 | 0,9717 |
| Exactitud (coincidencia completa) | 0,9566 |
| F1 sexual_harassment | 1,0000 |
| F1 discrimination | 0,9972 |
| F1 self_harm | 0,9845 |
| F1 threat | 0,9709 |
| F1 insult | 0,9669 |
| F1 exposure_intent | 0,9652 |
| F1 indirect_attack | 0,9384 |

Falsos positivos sobre texto no tóxico:

| Categoria | Tasa de falsos positivos |
|---|---|
| Crítica legítima | 0,0000 (0/600) |
| Periodismo y citas | 0,0083 (5/600) |
| Debate, metáfora, opinión | 0,1317 (79/600) |
| Texto general no tóxico | 0,1450 (29/200) |
| Conjunto no tóxico total | 0,0511 |

## Requisitos de hardware

- Inferencia en CPU viable: aproximadamente 38-40 ms por ejemplo en un Core i7-11700F con la versión ONNX.
- VRAM estimada: menos de 1 GB en FP32 (111 millones de parámetros); en GPU puede ejecutarse con lotes grandes sin problema.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4090, etc.) sirve; también A100/H100 para procesamiento masivo en batch.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: Transformers (PyTorch), ONNX Runtime, y por tanto integrable en servidores de inferencia que acepten modelos ONNX; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (son herramientas orientadas a modelos generativos).
- Throughput: no disponible más allá de la latencia por ejemplo en CPU indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ja-toxicity-guard-v1 | 111,2 M | no disponible | Multietiqueta de toxicidad en japonés (7 etiquetas) | Apache 2.0 | Hugging Face, ONNX incluido |
| tohoku-nlp/bert-base-japanese-v3 | ~110 M | no disponible | Encoder japonés de propósito general | Apache 2.0 | Hugging Face |
| Clasificadores de toxicidad multilingües (p. ej. basados en XLM-R) | 270 M - 560 M | 512 tokens típicamente | Toxicidad binaria o multietiqueta, no específicos de japonés | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; el modelo base de Tohoku NLP se incluye como referencia de arquitectura, no como competidor directo.

## Limitaciones y advertencias

- Tasa de falsos positivos del 13,17 % en textos de debate, metáfora y opinión, y del 14,50 % en texto general no tóxico: no debe usarse como decisión automática de eliminación o sanción.
- Tendencia documentada a confundir construcciones de refutación educada e idiomáticas de negación fuerte con indirect_attack o insult.
- Todas las métricas proceden de datos sintéticos; en publicaciones reales el rendimiento será inferior, según advierte el propio autor.
- La etiqueta indirect_attack es la más débil (F1 0,9384) y la que más errores concentra.
- La detección de self_harm es solo una señal para derivación humana; la respuesta operativa es responsabilidad del despliegue.
- No se documenta la longitud de contexto ni la composición lingüística más allá del japonés; no apto para otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre las decisiones de moderación recae en el operador.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas con alta confianza en dominios alejados de los datos sintéticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-toxicity-guard-v1
- Página del modelo en el sitio del autor: https://jpopendata.jp/models/ja-toxicity-guard-v1/
- Listado de modelos de la serie: https://jpopendata.jp/models/
- Perfil del autor en Hugging Face: https://huggingface.co/japan-opendata
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
