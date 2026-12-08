# AintNexa/email-phishing-roberta-base

## Resumen

`AintNexa/email-phishing-roberta-base` es un modelo de clasificación de texto derivado de la arquitectura RoBERTa-base, publicado por el usuario AintNexa en Hugging Face. Por su nombre y su base arquitectónica, está orientado a la detección de correos de phishing, una tarea de clasificación binaria o multiclase sobre texto de correo electrónico. El modelo tiene 124.647.170 parámetros, lo que coincide con el tamaño estándar de RoBERTa-base (125M), y se distribuye en formato safetensors con licencia Apache 2.0.

La relevancia de este tipo de modelos radica en que el phishing sigue siendo uno de los vectores de ataque más explotados en entornos corporativos, y un clasificador ligero basado en encoder permite filtrar correos con baja latencia y coste computacional reducido, integrándose en pasarelas de correo o pipelines de seguridad. Al ser un modelo de 125M de parámetros, puede ejecutarse en CPU o en GPUs de consumo con un consumo de memoria muy bajo.

No obstante, la información pública disponible es extremadamente escasa: la model card no incluye descripción, datos de entrenamiento, métricas ni ejemplos de uso, y el repositorio no registra descargas ni interacciones. Cualquier evaluación de su calidad debe hacerse mediante pruebas propias sobre un conjunto de validación representativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (RoBERTa-base admite hasta 512 tokens por configuración estándar, no confirmado por el autor) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización dinámica a int8 vía PyTorch y conversión a GGUF mediante herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura RoBERTa, un transformer encoder bidireccional con 12 capas, 12 cabezas de atención y dimensión oculta de 768, lo que da lugar a los aproximadamente 125M de parámetros observados. Sobre esta base se ha añadido presumiblemente una cabeza de clasificación de secuencias (sequence classification head) adaptada a la tarea de detección de phishing, aunque la model card no lo especifica explícitamente.

No hay información publicada sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset (correos legítimos frente a phishing), ni sobre si se aplicaron técnicas de ajuste fino supervisado, aumento de datos o regularización. Tampoco se documentan hiperparámetros, épocas de entrenamiento ni procedimiento de validación. Esta ausencia de documentación impide evaluar la robustez del modelo frente a distribuciones distintas a la de entrenamiento.

## Capacidades

- Clasificación de texto orientada a la detección de correos de phishing, presumiblemente como tarea principal.
- Codificación contextual bidireccional de secuencias de texto mediante RoBERTa-base.
- Extracción de representaciones (embeddings) del token CLS o de la media de tokens, útil para tareas auxiliares de similitud o clustering.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base RoBERTa está entrenado principalmente en inglés, pero el autor no declara idiomas.
- No se documentan capacidades especiales como modo de razonamiento, visión o audio.

## Casos de uso

- Filtrado de correo entrante en pasarelas SMTP: el modelo puede clasificar cada mensaje como phishing o legítimo antes de la entrega en el buzón, con un coste de inferencia de milisegundos por correo en CPU gracias a sus 125M de parámetros.
- Segunda opinión en sistemas antiphishing existentes: integrar el clasificador como capa adicional sobre reglas heurísticas o listas de bloqueo, reduciendo falsos negativos en campañas que evaden filtros basados en firmas.
- Análisis de bandejas de cuarentena: procesar por lotes correos retenidos y priorizar la revisión humana de aquellos con mayor probabilidad de phishing, optimizando el trabajo de los analistas SOC.
- Enriquecimiento de alertas en SIEM: enviar el texto del correo a un microservicio que ejecute el modelo y adjuntar la puntuación de riesgo al evento, facilitando la correlación con otras señales de seguridad.
- Detección de campañas de phishing dirigido (spear phishing): usar el modelo como componente de un pipeline que combine el texto del correo con metadatos del remitente para identificar mensajes personalizados dirigidos a directivos.
- Investigación y docencia en seguridad: servir como punto de partida para experimentos de clasificación de texto malicioso, ajuste fino adicional o comparación de arquitecturas encoder en tareas de detección de fraude.
- Clasificación de cuerpos de correo en entornos de bajo recursos: desplegar en dispositivos edge o contenedores ligeros donde un modelo de 125M cabe holgadamente en memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 500 MB de pesos (124,6M × 4 bytes) más activaciones, en torno a 1 GB en total.
- VRAM estimada en fp16: aproximadamente 250 MB de pesos, alrededor de 0,5-0,8 GB con activaciones.
- VRAM estimada en int8: aproximadamente 125 MB de pesos, menos de 0,5 GB con activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, T4, A10 o A100 funcionan sin problema, aunque el modelo está claramente sobredimensionado para estas GPUs.
- Cabe en cualquier GPU de consumo e incluso en CPU: la inferencia en CPU con un solo núcleo moderno es viable para volúmenes moderados.
- Opciones de despliegue: PyTorch con `transformers`, ONNX Runtime, TorchScript, FastAPI con `pipeline("text-classification")`, o conversión a GGUF para llama.cpp aunque el soporte de clasificación en llama.cpp es limitado.
- Latencia y throughput estimados: no disponibles; en la práctica, para un encoder de 125M con secuencias de 512 tokens, se esperan latencias de decenas de milisegundos en CPU y de pocos milisegundos en GPU, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AintNexa/email-phishing-roberta-base | 124,6M | no disponible | Clasificación phishing | Apache 2.0 | Hugging Face, sin descargas registradas |
| roberta-base (FacebookAI) | 125M | 512 tokens | Modelo base general | MIT | Hugging Face, ampliamente usado |
| distilbert-base-uncased | 66M | 512 tokens | Modelo base general | Apache 2.0 | Hugging Face, ampliamente usado |
| Modelos antiphishing comerciales | no disponible | no disponible | Detección phishing | Propietaria | Comercial |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas, dado que no hay benchmarks publicados.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe el dataset, el proceso de entrenamiento ni las métricas, lo que impide evaluar su calidad y generalización.
- Riesgo elevado de sobreajuste al corpus de entrenamiento original, especialmente si se entrenó sobre un conjunto pequeño o poco diverso.
- Sesgos desconocidos: al no documentarse la composición del dataset, no es posible identificar sesgos de idioma, dominio, remitente o estilo de escritura.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador, no un generador), pero sí existe riesgo de falsos positivos y falsos negativos con impacto operativo.
- Limitación de contexto: RoBERTa-base está limitada a 512 tokens; correos más largos requerirán truncamiento o segmentación, con posible pérdida de señales relevantes.
- Idiomas no declarados: probablemente entrenado en inglés si se partió de roberta-base, pero no hay confirmación; el rendimiento en castellano es incierto.
- Licencia Apache 2.0 permite uso comercial, pero al no haber garantías del autor sobre el origen de los datos de entrenamiento, conviene revisar posibles restricciones sobre el corpus utilizado.
- Sin descargas ni validación comunitaria: no hay evidencia de que el modelo haya sido probado por terceros, por lo que su uso en producción debe ir precedido de una evaluación rigurosa sobre datos propios.
- Fecha de creación futura en los metadatos (2026-12-07), lo que sugiere posible error de registro o republicación; conviene verificar la integridad del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/AintNexa/email-phishing-roberta-base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
