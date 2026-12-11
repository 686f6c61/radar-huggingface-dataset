# bamnlp/emotionhub-xlmr-base-dims-cpm-reman-experiencer

## Resumen

CPM-REMAN (experiencer) es un modelo de clasificación de texto derivado de FacebookAI/xlm-roberta-base, publicado por el grupo bamnlp y vinculado al ecosistema emotionanalysis.de. Su tarea no es la detección de emociones discretas (alegría, miedo, ira), sino la estimación de las cinco dimensiones del Component Process Model (CPM) de Scherer: componente cognitivo, neurofisiológico, motivacional, expresión motora y sentimiento subjetivo. Cada dimensión se devuelve como una probabilidad en el rango 0..1, de modo que el modelo produce un perfil multidimensional por texto en lugar de una única etiqueta.

El modelo se ha afinado sobre un único corpus, el CPM-REMAN en su variante "experiencer" (Casel, Heindl y Klinger, KONVENS 2021), que anota relatos emocionales desde la perspectiva de quien experimenta la emoción. Con 278 millones de parámetros, arquitectura XLM-RoBERTa base y ventana de 256 tokens en el ejemplo de uso, es un modelo pequeño y ligero, pensado para investigación en análisis emocional fino y para integrarse como componente en pipelines de NLP.

Su relevancia actual es acotada pero específica: cubre una necesidad poco atendida (descomposición dimensional de la emoción según el CPM) y lo hace sobre una base multilingüe preentrenada, aunque el ajuste se limita al inglés. La licencia CC BY 4.0 y el formato safetensors estándar facilitan su reutilización, siempre citando los trabajos del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales adicionales |
| Parametros totales | 278.044.417 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en XLM-RoBERTa base; el ejemplo de uso trunca a 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas en PyTorch) |

## Arquitectura y entrenamiento

La base es XLM-RoBERTa base, un transformer encoder de 12 capas y 768 dimensiones de estado oculto, preentrenado de forma multilingüe sobre corpus web. Sobre la representación del primer token (hidden state de la última capa, posición 0) se aplican cabezas específicas por tarea: para cada tarea definida en `card.json` se construye una red secuencial de dropout 0.1, capa lineal de 768 a 768, activación tanh, dropout 0.1 y capa lineal final del tamaño del número de dimensiones de esa tarea. Las salidas se pasan por sigmoide y quedan en 0..1.

El ajuste se realizó exclusivamente sobre el corpus CPM-REMAN (experiencer) con semilla 13, según indica la model card. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco probables en un modelo de clasificación de este tipo). La innovación técnica destacable es el diseño de cabezas separadas cargadas desde `heads.pt`, que permite añadir o sustituir tareas de anotación sin reentrenar el encoder.

## Capacidades

- Clasificación multi-etiqueta de dimensiones emocionales del CPM: cognitive, neurophysiological, motivational, motor_expression y subjective_feeling, todas como probabilidades en 0..1.
- Producción de un perfil emocional multidimensional por texto, en lugar de una etiqueta única.
- Procesamiento de texto en inglés (único idioma declarado).
- Inferencia sobre la representación del primer token, lo que hace el coste computacional proporcional a la longitud del texto de entrada (hasta el límite de truncado).
- Compatible con la librería transformers y con text-embeddings-inference según los tags del repositorio.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de testimonios y relatos personales: el modelo descompone un texto narrativo en sus componentes cognitivo, fisiológico, motivacional, expresivo y subjetivo, útil para psicología computacional y estudios de emoción en corpus narrativos.
- Investigación en el Component Process Model: permite replicar o extender los experimentos de Casel et al. (2021) sobre nuevos corpus en inglés, con una salida alineada con la anotación original.
- Moderación de contenido sensible con matiz emocional: en lugar de detectar solo "negatividad", se puede observar qué componente (p. ej. motivacional o neurofisiológico) se dispara, lo que ayuda a priorizar revisiones humanas.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas dimensionales débiles sobre grandes volúmenes de texto en inglés que después se filtran o revisan, aprovechando el bajo coste de un encoder de 278 M de parámetros.
- Análisis de experiencia de usuario en encuestas abiertas: procesar respuestas textuales y agregar perfiles CPM por segmento de usuarios para detectar diferencias en la vivencia emocional del producto.
- Componente en pipelines de NLP más amplios: al ser un clasificador de 0,6 GB, puede ejecutarse en CPU o en GPU de gama baja junto a otros modelos, sirviendo como capa de análisis emocional fina antes de un generador o de un sistema de recomendación.

## Benchmarks y rendimiento

La model card reporta una única métrica de validación agregada: 0,587, calculada como Pearson r para las dimensiones valoradas y macro-F1 para las de tipo sí/no. No se han publicado resultados desglosados por dimensión ni comparaciones con otros modelos en la información disponible.

| Metrica | Valor |
|---|---|
| Validacion agregada (Pearson r / macro-F1) | 0.587 |
| Desglose por dimension | no disponible |
| Comparacion con otros modelos | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB solo para pesos (278 M × 4 bytes), más activaciones; en la práctica cabe holgadamente en 2-4 GB.
- En fp16 o bf16 el modelo ocupa alrededor de 0,55 GB de pesos, por lo que es viable en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para lotes pequeños.
- GPU recomendadas: no requiere GPU dedicada; para throughput alto se recomienda una A10, L4, A100 o H100 con batching.
- Despliegue: transformers (vía AutoModelForSequenceClassification), text-embeddings-inference según los tags, y potencialmente ONNX si se exporta (no se publica versión ONNX).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-cpm-reman-experiencer | 278 M | 512 | Dimensiones CPM (multi-etiqueta) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe | MIT | Hugging Face |
| Modelos de emoción discreta tipo GoEmotions (p. ej. roberta-base-go_emotions) | ~125 M | 512 | Etiquetas discretas de emoción | MIT / según variante | Hugging Face |

La comparación con clasificadores de emoción discreta es solo orientativa: CPM-REMAN no compite en la misma tarea, sino que ofrece una descomposición dimensional basada en teoría psicológica. No se dispone de comparaciones directas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (CPM-REMAN, variante experiencer), lo que limita la generalización a otros dominios y registros.
- Solo inglés: aunque la base XLM-RoBERTa es multilingüe, el ajuste se declara únicamente para en.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración deficiente: las probabilidades de las cabezas pueden no estar bien calibradas fuera de la distribución de entrenamiento.
- El score de validación agregado (0,587) es moderado y mezcla dos métricas distintas; no debe interpretarse como precisión global.
- La licencia CC BY 4.0 exige atribución; además, la model card pide citar los papers del corpus de entrenamiento.
- El uso requiere cargar manualmente `heads.pt` y reconstruir las cabezas; un uso descuidado de AutoModelForSequenceClassification sin las cabezas produciría salidas sin sentido.
- No hay información publicada sobre sesgos demográficos o culturales del corpus; al tratarse de anotaciones humanas sobre emoción, es esperable sesgo del anotador y del dominio original.
- No apta para diagnóstico clínico ni para inferir estados emocionales reales de personas; es una herramienta de investigación sobre texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-cpm-reman-experiencer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (Casel, Heindl, Klinger, 2021, KONVENS): https://aclanthology.org/2021.konvens-1.5/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#cpm-reman@experiencer
- Portal del proyecto: https://www.emotionanalysis.de/
