# khushnuddurdana/fs-severity-bert

## Resumen

fs-severity-bert es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de `google-bert/bert-base-uncased` sobre fragmentos de memorias anuales (SEC filings) de empresas implicadas en fraudes financieros. Lo desarrolla el usuario de Hugging Face khushnuddurdana y su función es asignar a cada fragmento previamente marcado por un detector de fraude (denominado F1 en la model card) una etiqueta de gravedad: 0 = baja, 1 = media o 2 = alta. Se trata de la segunda pieza de una cadena de detección de fraude en dos etapas, donde este modelo solo debe ejecutarse sobre los fragmentos que el primer clasificador ha señalado como sospechosos.

El modelo tiene 109.484.547 parámetros (BERT-base, encoder transformer de 12 capas) y una ventana de contexto de 512 tokens, la estándar de la familia BERT. El repositorio ocupa 0,4 GB y los pesos están en formato safetensors. La licencia es MIT, lo que permite uso comercial sin restricciones relevantes, y el único idioma declarado es el inglés.

Su relevancia es acotada pero ilustrativa: demuestra un pipeline de clasificación jerárquica en el dominio financiero con métricas de validación cruzada altas (exactitud 0,971 y macro-F1 0,946 sobre 480 fragmentos reservados), pero el propio autor advierte que el modelo reproduce en gran medida reglas de palabras clave, no un juicio experto de gravedad. Es, por tanto, una pieza útil como filtro de triaje, no como sistema de decisión autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas) |
| Parametros totales | 109.484.547 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (límite estándar de BERT) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un encoder transformer bidireccional de 12 capas y 768 dimensiones de representación oculta, y se ajusta como clasificador de secuencias con tres clases de salida. El entrenamiento se realizó durante 3 épocas con tasa de aprendizaje 2e-5 y 100 pasos de warmup sobre fragmentos extraídos exclusivamente de empresas fraudulentas, con la misma partición por compañía que el clasificador de la etapa anterior (F1). El conjunto de entrenamiento contiene 3.539 fragmentos (2.105 de gravedad baja, 1.147 media y 287 alta) y el de evaluación 1.020 (615, 315 y 90 respectivamente). No se aplicó ningún ciclo de corrección adicional porque la comprobación de fallos no detectó sobreajuste, desequilibrio ni colapso de clases.

La innovación técnica es escasa: no hay RLHF, DPO ni decodificación especulativa, y las etiquetas no provienen de anotación humana sino de reglas de palabras clave. La clase alta se asigna cuando aparecen términos como *going concern*, *restatement*, *material weakness*, *subpoena*, *fraud* o *bankruptcy*; la media con *related party*, *covenant*, *impairment*, *litigation* y similares; el resto se etiqueta como baja. Esta elección de diseño condiciona todo el comportamiento del modelo y explica sus limitaciones.

## Capacidades

- Clasificación de texto en tres niveles de gravedad (baja, media, alta) sobre fragmentos de documentos financieros en inglés.
- Detección implícita de vocabulario de riesgo financiero: continuidad de negocio, reexpresiones contables, debilidades materiales de control interno, citaciones judiciales, fraude y quiebra.
- Reconocimiento de términos de riesgo moderado: partes relacionadas, covenants, deterioros de valor y litigios.
- Integración en pipelines de dos etapas: está pensado para consumir únicamente fragmentos que un clasificador previo haya marcado como sospechosos.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento. Es un clasificador puro, sin generación de texto libre.
- Capacidad multilingüe nula: solo inglés.

## Casos de uso

- Triaje de alertas en auditoría interna: el modelo recibe los fragmentos que un detector de fraude ha marcado y los ordena por gravedad, de modo que el equipo humano revisa primero los de etiqueta alta. Es adecuado porque reduce el volumen de revisión manual con un coste de inferencia mínimo.
- Priorización de expedientes en departamentos de cumplimiento normativo: sobre memorias anuales y comunicaciones a la SEC, permite clasificar cientos de fragmentos por nivel de riesgo y asignar recursos de investigación en consecuencia.
- Filtro previo en herramientas de due diligence para inversores: al analizar el histórico documental de una compañía, el modelo señala los pasajes con lenguaje de riesgo severo (quiebra, fraude, reexpresión) para que el analista los lea con detalle.
- Monitorización continua de carteras: ejecutado periódicamente sobre los filings nuevos de las empresas en cartera, genera alertas cuando aparece vocabulario de gravedad alta, aprovechando su bajo coste computacional y su latencia reducida en CPU.
- Generación de features para modelos posteriores: la probabilidad de cada clase puede alimentar un modelo de scoring de riesgo de crédito o de fraude como variable adicional, dado que el modelo expone logits de tres clases.
- Investigación académica sobre sesgos en NLP financiero: sirve como caso de estudio de clasificadores que aprenden reglas de palabras clave en lugar de juicio semántico, útil para diseñar experimentos de enmascaramiento de términos y comparar con baselines TF-IDF.
- Prototipado rápido en entornos con recursos limitados: con 109 millones de parámetros y 0,4 GB de pesos, cabe en cualquier portátil y permite validar una idea de producto de clasificación de riesgo en horas, no en semanas.

## Benchmarks y rendimiento

| Conjunto | Metrica | Resultado |
|---|---|---|
| Evaluación interna (1.020 fragmentos) | Exactitud | 0,967 |
| Evaluación interna (1.020 fragmentos) | Macro-F1 | 0,944 |
| Evaluación interna | Recall clase baja | 0,98 |
| Evaluación interna | Recall clase media | 0,97 |
| Evaluación interna | Recall clase alta | 0,86 |
| Verificación reservada (480 fragmentos marcados) | Exactitud | 0,971 |
| Verificación reservada (480 fragmentos marcados) | Macro-F1 | 0,946 |
| Cadena completa (122 fragmentos que pasaron F1) | Exactitud | 0,951 |
| Cadena completa (122 fragmentos que pasaron F1) | Macro-F1 | 0,917 |
| Evaluación con palabras clave enmascaradas | Macro-F1 | 0,41 |
| Baseline TF-IDF + regresión logística | Macro-F1 | 0,75 |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- VRAM estimada en fp16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada. Funciona en CPU con latencia de milisegundos por fragmento; para alto throughput, una T4, L4 o RTX 3060 en adelante son más que suficientes. A100 y H100 solo tendrían sentido para procesar volúmenes masivos en paralelo.
- Cabe en cualquier GPU consumer, incluida una GTX 1650 o una iGPU moderna con al menos 2 GB de memoria disponible.
- Opciones de despliegue: Hugging Face Transformers con PyTorch, Text Embedding Inference (TEI), ONNX Runtime, o exportación a llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no están orientados a clasificadores BERT, aunque pueden servirlo con adaptaciones.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, se espera un throughput de varios cientos de fragmentos por segundo en GPU consumer y decenas por segundo en CPU, sin que el autor publique cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-severity-bert | 109,5 M | 512 | Clasificación de gravedad (3 clases) | MIT | Hugging Face |
| bert-base-uncased (base) | 110 M | 512 | Modelo de lenguaje enmascarado | Apache 2.0 | Hugging Face |
| FinBERT | ~110 M | 512 | Análisis de sentimiento financiero | Apache 2.0 | Hugging Face |
| TF-IDF + regresión logística (baseline del autor) | no aplica | no aplica | Clasificación de gravedad | no aplica | Implementación propia |

La comparación con FinBERT es la más directa por dominio y tamaño, pero FinBERT resuelve sentimiento y no gravedad de fraude; no se dispone de métricas comparables entre ambos en la información proporcionada. El baseline TF-IDF del propio autor alcanza un macro-F1 de 0,75 frente al 0,94 del modelo, lo que indica que la red aporta valor sobre las reglas puras, aunque el experimento de enmascaramiento sugiere que buena parte de esa ventaja proviene de aprender combinaciones de palabras clave.

## Limitaciones y advertencias

- El modelo reproduce en gran medida la regla de palabras clave con la que se etiquetaron los datos: al enmascarar los términos clave, el macro-F1 cae de 0,94 a 0,41. No debe interpretarse como juicio experto de gravedad.
- El recall de la clase alta es el más débil (0,86) y los errores se concentran en palabras clave poco frecuentes, como «subpoena».
- Nunca se entrenó con texto limpio: sobre un fragmento marcado erróneamente por el detector previo, su salida no es fiable y puede producir falsos positivos de gravedad.
- Solo procesa inglés y documentos del dominio de memorias anuales de empresas estadounidenses; el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación bajo en el sentido generativo (no produce texto libre), pero riesgo de sobreconfianza alto: las probabilidades reflejan la presencia de términos, no una evaluación semántica del riesgo real.
- Sesgos potenciales derivados de la composición del dataset: solo empresas fraudulentas, desequilibrio de clases (287 ejemplos de gravedad alta frente a 2.105 de baja) y etiquetado automático sin revisión humana.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre la idoneidad del modelo para decisiones financieras o legales; no debe usarse como única fuente en decisiones de crédito, auditoría o cumplimiento.
- El modelo tiene 58 descargas y 0 likes en el momento de la consulta, sin validación externa por parte de la comunidad; trátese como un experimento reproducible más que como un componente listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/khushnuddurdana/fs-severity-bert
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
