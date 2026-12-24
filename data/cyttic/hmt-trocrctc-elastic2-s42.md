# cyttic/hmt-trocrctc-elastic2-s42

## Resumen

`cyttic/hmt-trocrctc-elastic2-s42` es un modelo de reconocimiento de texto manuscrito (HTR) entrenado con arquitectura TrOCR y decodificación CTC, desarrollado por el usuario cyttic como parte de un estudio de aumentación de datos denominado "htr-metrics-transfer" (ola 1). El modelo combina un encoder visual del tipo TrOCR con una cabeza CTC, y se ha entrenado específicamente con la estrategia de aumentación "elastic2" y la semilla 42. El problema que aborda es la transcripción automática de texto manuscrito en hebreo, un idioma con alfabeto no latino donde los recursos HTR públicos son escasos.

El modelo pertenece a la categoría de modelos OCR/HTR, con unos 87,3 millones de parámetros en pesos completos (metadatos del Hub), lo que lo sitúa en el rango de los modelos TrOCR base/large. Su relevancia es doble: por un lado, aporta un checkpoint utilizable para HTR en hebreo; por otro, documenta una señal sobre cómo afecta una aumentación geométrica suave (elastic2) frente a otras estrategias, algo útil para investigadores que diseñan pipelines de aumento de datos para reconocimiento de texto manuscrito.

El entrenamiento se realizó sobre `cyttic/hhd-optionb-split` (conjunto de entrenamiento menos los escritores de desarrollo) y se evaluó sobre el conjunto de test HHD Option-B con decodificación greedy y sin modelo de lenguaje externo. La ficha queda limitada porque la model card no documenta arquitectura detallada, cuantizaciones, ni comparaciones con modelos similares; buena parte de los datos aparece como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR + decodificación CTC (según el nombre del modelo, `trocrctc`) |
| Parámetros totales | 87.279.756 (metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de imagen a texto, no de contexto textual) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 (CC BY-NC-SA 4.0) |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,3 GB |
| Descargas / likes en el Hub | 0 / 0 |
| Fecha de creación / actualización | 2026-10-30 / 2026-12-17 |

## Arquitectura y entrenamiento

El modelo sigue la familia TrOCR (Transformer-based OCR), un diseño encoder-decoder donde el encoder procesa la imagen del texto manuscrito y la cabeza CTC traduce las representaciones a una secuencia de caracteres. No obstante, la model card no detalla el número de capas del encoder, el tamaño de la imagen de entrada ni la dimensión de los embeddings; por tanto, esto queda como "no disponible". La denominación `trocrctc` sugiere una adaptación del TrOCR original que sustituye la generación autoregresiva por decodificación CTC, lo que en la práctica suele simplificar la inferencia y evitar errores de bucle, pero no se documenta la implementación concreta.

Los detalles de entrenamiento que sí aparecen en la model card son: entrenamiento sobre `cyttic/hhd-optionb-split` (conjunto de train excluyendo los escritores de dev), estrategia de aumento `elastic2`, semilla 42 y evaluación sobre el test HHD Option-B con decodificación greedy y sin modelo de lenguaje. No se menciona el número de tokens o imágenes de entrenamiento, la composición del dataset, ni el uso de RLHF/DPO (irrelevante en este tipo de tareas). El nombre "elastic2" probablemente aluda a una augmentación de tipo elastic (deformación suave de trazados), coherente con la práctica habitual en HTR, pero la definición exacta no se especifica.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en hebreo, orientado a línea o palabra manuscrita.
- Decodificación CTC con decodificación greedy (según la evaluación reportada), lo que implica que el modelo emite secuencias de caracteres sin necesidad de un mecanismo autoregresivo.
- Transcripción de imagen a texto, el flujo típico de TrOCR.
- Evaluación documentada con CER 0.0972 y WER 0.4058 en el conjunto de test HHD Option-B sin LM.
- Soporte de tool calling / function calling: no disponible (no es una capacidad de este tipo de modelo).
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al hebreo (`he`).
- Solo se ha probado un pipeline de inferencia; el campo `pipeline` del Hub figura como "no disponible", por lo que no hay una tarea oficial declarada en el Hub.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo transcribe líneas manuscritas a texto plano con CER en torno al 10 % reportado; es adecuado para colecciones donde se puede aplicar revisión humana posterior o un modelo de lenguaje para corregir errores.
- Investigación en HTR sobre idiomas no latinos: sirve como checkpoint base para comparar contra otras arquitecturas o técnicas de aumentación, ya que viene acompañado de una configuración experimental reproducible (`elastic2`, seed 42).
- Estudio de aumentación de datos: el repositorio está explícitamente diseñado como parte de la ola 1 del estudio "htr-metrics-transfer" para medir la transferencia de métricas HTR; útil para investigar cómo varía CER/WER con distintas aumentaciones.
- Extracción de texto en formularios y manuscritos administrativos hebreos: si el corpus se asemeja al HHD, el WER de ~40 % es alto, por lo que el uso sensato es como primera pasada seguida de corrección.
- Componente en pipelines de OCR con post-corrección: al ser CTC y no autoregresivo, se integra como bloque rápido en un pipeline que combine modelo de visión + CTC + corrector basado en diccionario o LM.
- Comparación de modelos de OCR dentro de una suite de evaluación: dado que la model card incluye `results.json`, se puede emplear como referencia numérica en comparativas internas.

## Benchmarks y rendimiento

| Benchmark | Métrica | Valor | Condiciones |
|---|---|---|---|
| HHD Option-B test | CER | 0.0972 | Decodificación greedy, sin LM |
| HHD Option-B test | WER | 0.4058 | Decodificación greedy, sin LM |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con ~87 millones de parámetros en safetensors, la carga en FP32 supone ~0,35 GB solo de pesos; sumado a activaciones de imagen, cabe cómodamente en GPUs de consumo (estimación orientativa: menos de 2-4 GB en FP16 según batch y resolución de entrada).
- GPU recomendadas: no disponibles; por tamaño, cualquiera desde una GPU de consumo con ≥4 GB sería suficiente, pero no se documenta un requisito mínimo.
- Cabida en GPU de consumo: previsiblemente sí en modelos como GTX 1660, RTX 2060/3060/4060 y superiores; no obstante, no se ha verificado oficialmente.
- Opciones de despliegue: no disponible; no se documentan vLLM, llama.cpp, Ollama, TGI ni el pipeline de Transformers usado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la información disponible. Como referencia estructural, TrOCR (familia de Microsoft) suele utilizarse como alternativa en OCR/HTR, pero no hay resultados medidos en esta ficha que permitan una comparación numérica fiable. Por tanto, no se incluye tabla comparativa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; la distribución de obras derivadas debe hacerse bajo la misma licencia y con atribución. Para producción comercial es un bloqueo serio.
- WER de ~40 % sin LM: el modelo comete muchos errores a nivel de palabra, por lo que no es apto para aplicaciones donde el texto final se use sin revisión.
- Limitado al hebreo (`he`) y con dataset específico (HHD Option-B); el rendimiento fuera de dominio es desconocido.
- No se documentan datos de entrenamiento, composición demográfica ni posibles sesgos; la ausencia de información sobre escritores y dominios hace imposible evaluar generalización.
- Repositorio recién creado con 0 descargas y 0 likes; sin validación externa ni pipeline oficial en el Hub.
- No se documentan cuantizaciones oficiales ni herramientas de despliegue; quien lo use deberá preparar su propio pipeline de inferencia.
- La model card menciona `results.json` pero no se incluye el contenido en la información disponible; los números reportados son los citados literalmente.
- Etiquetas think: no se mencionan en la información disponible.
- Riesgo de alucinación: aplicable a modelos OCR en sentido amplio; no se documenta ningún comportamiento específico.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrctc-elastic2-s42
- Repositorios o papers adicionales: no disponible.
