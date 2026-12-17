# akashiitkanpur/indian-legal-lm-58m-judgment-prediction

## Resumen

Indian Legal LM 58M Judgment Prediction es un modelo de clasificación de texto en inglés desarrollado por akashiitkanpur (IIT Kanpur, asignatura CS781) que predice si un recurso ante el Tribunal Supremo de la India fue aceptado o rechazado a partir del texto de la sentencia, una vez eliminada la decisión final. Se trata de un ajuste completo (full fine-tuning) del modelo base `indian-legal-lm-58m` de 59 millones de parámetros, al que se añade un lector jerárquico capaz de procesar sentencias largas mediante ventanas de 510 tokens.

El modelo resuelve el problema de la predicción automática de resultados judiciales (court judgment prediction) sobre documentos extensos, donde la mayoría de los transformers estándar no caben en su ventana de contexto. Para ello trunca la sentencia conservando el inicio y, sobre todo, el final, y procesa las últimas cuatro ventanas con atención bidireccional.

Es relevante como ejemplo de aplicación de modelos pequeños (58,7 M de backbone) a dominios especializados con recursos limitados: se entrenó en una única GPU Tesla T4 de Colab en unos 96 minutos y alcanzó un Macro-F1 de 0,7431 en el conjunto de test oficial de la competición CS781, quedando en el puesto 54 de 130 equipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 10 capas (RMSNorm, RoPE, SwiGLU, atención multi-cabeza) con atención bidireccional y pooling jerárquico por ventanas |
| Parametros totales | 59.033.667 (58,7 M de backbone + 0,33 M de pooling y cabeza) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana efectiva de 510 tokens por ventana; se procesan las 4 últimas ventanas (hasta 8.192 tokens tras truncado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other (sin licencia open source elegida; requiere permiso del autor para usos más allá de investigación y docencia) |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

El backbone es un transformer de 10 capas con dimensión oculta de 576, normalización RMSNorm, embeddings posicionales rotatorios (RoPE), activación SwiGLU y atención multi-cabeza. A diferencia de un decoder Llama estándar, el backbone lee el texto de forma bidireccional: cada token ve toda la ventana. Sobre él se aplica un pooling con atención aprendida (Linear → tanh → Linear) que pondera las cuatro ventanas procesadas, seguido de una cabeza lineal que produce P(accepted). El umbral de decisión se fijó en 0,38, valor que maximizó el Macro-F1 en el conjunto de desarrollo.

El preprocesado trunca las sentencias de más de 60.000 caracteres conservando los primeros 10.000 y los últimos 50.000; tras tokenizar, las secuencias de más de 8.192 tokens conservan los primeros 2.048 y los últimos 6.144. Después se extraen las cuatro últimas ventanas de 510 tokens, cada una envuelta como `<s> … </s>`.

El entrenamiento consistió en un ajuste completo de los 59 M de parámetros partiendo del decoder MHA de la fase 1, durante 3 épocas (el checkpoint publicado corresponde a la mejor época 2 en desarrollo). Se usó AdamW con learning rate de 3e-5 en el backbone y 1e-3 en la cabeza, weight decay de 0,01, warmup del 6 % seguido de decaimiento lineal, gradient clipping de 1,0 y batch de 16 casos (8 × 2 de acumulación). La pérdida fue entropía cruzada con pesos de clase inversos a la frecuencia con raíz cuadrada. Se entrenó en una Tesla T4 con precisión mixta fp16 en aproximadamente 96 minutos. Los datos provienen del conjunto de entrenamiento de la fase 4 de la competición CS781 (casos del Tribunal Supremo de la India, estilo ILDC), deduplicados por identificador de caso, con etiquetas 1 = recurso aceptado (total o parcialmente) y 0 = rechazado.

## Capacidades

- Clasificación binaria de sentencias del Tribunal Supremo de la India en aceptado/rechazado a partir del texto sin la decisión final.
- Predicción sobre una única sentencia o sobre una lista de sentencias mediante `model.predict`.
- Manejo de documentos largos mediante truncado y procesamiento de las últimas cuatro ventanas de 510 tokens.
- Atención bidireccional dentro de cada ventana, lo que permite representaciones contextuales completas del fragmento.
- Salida con etiqueta, identificador de etiqueta y probabilidad de aceptación (`prob_accepted`).
- Umbral de decisión configurable (por defecto 0,38; se puede pasar `threshold=0.5`).
- No dispone de tool calling, modo thinking, capacidades multimodales ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Investigación académica en justicia predictiva: el modelo sirve como línea base reproducible para experimentos de predicción de resultados judiciales sobre el corpus CS781, con métricas publicadas (Macro-F1 0,7431 en test) y verificación de que las probabilidades del repo coinciden con las del entrenamiento original.
- Análisis exploratorio de jurisprudencia: permite etiquetar automáticamente grandes lotes de sentencias del Tribunal Supremo para estudiar patrones de aceptación por materia, época o composición del tribunal, siempre con supervisión humana.
- Docencia en procesamiento de lenguaje natural jurídico: el código de entrenamiento y el modelo sirven para ilustrar fine-tuning completo, pooling jerárquico y manejo de clases desbalanceadas en un caso real.
- Sistemas de triaje documental en despachos: filtrar y priorizar expedientes históricos según la probabilidad de aceptación estimada, como señal auxiliar para abogados que revisan grandes volúmenes de precedentes.
- Evaluación de técnicas de truncado: al conservar solo el final de la sentencia, el modelo permite comparar experimentalmente cuánta información relevante reside en el cierre del documento frente al inicio.
- Detección de sesgos en decisiones judiciales: analizando las probabilidades por subgrupos de casos se pueden estudiar sesgos históricos en los resultados del Tribunal Supremo, con las cautelas propias de un modelo entrenado sobre datos pasados.
- Benchmark de modelos pequeños en dominio jurídico: como referencia de 59 M de parámetros para comparar frente a modelos más grandes o a enfoques de zero-shot en tareas de clasificación legal.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en test oficial | 0,7431 |
| Precision en test oficial | 0,7272 |
| Recall en test oficial | 0,7835 |
| Posición en la competición | 54 de 130 |
| Macro-F1 en dev (umbral 0,5) | 0,7330 |
| Macro-F1 en dev (umbral ajustado 0,38) | 0,7403 |
| Casos de dev evaluados | 2.511 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (59 M de parámetros); en fp16 alrededor de 0,15 GB de pesos más activaciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; el entrenamiento original se realizó en una Tesla T4. También funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por la atención bidireccional personalizada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor indica que las sentencias largas tardan unos pocos segundos cada una en CPU; no se proporcionan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indian Legal LM 58M Judgment Prediction | 59 M | 4 ventanas de 510 tokens | Clasificación aceptado/rechazado (Tribunal Supremo de la India) | other (permiso del autor) | Hugging Face |
| Indian Legal LM 58M (base) | 58,7 M | no disponible | Modelo base de dominio legal indio | no disponible | Hugging Face |
| Modelos jurídicos generalistas tipo Legal-BERT | no disponible en la información | 512 tokens típicos | Clasificación jurídica en inglés | no disponible | no disponible |

No se dispone en la información proporcionada de resultados comparativos frente a otros modelos de predicción de sentencias del Tribunal Supremo de la India ni de cifras de benchmarks de alternativas.

## Limitaciones y advertencias

- No es asesoramiento legal: aproximadamente uno de cada cuatro casos se clasifica mal, por lo que nunca debe usarse para predecir ni decidir un caso real.
- Solo cubre el Tribunal Supremo de la India, en inglés y con la decisión final eliminada; no se ha probado en tribunales superiores, órdenes de tribunales inferiores ni en otros países.
- Solo lee el final de la sentencia: todo lo anterior a los últimos ~2.000 tokens se ignora, lo que puede perder información relevante de los antecedentes del caso.
- Sesgos: el modelo refleja los patrones, incluidos sesgos, de los resultados históricos del Tribunal Supremo.
- No genera explicaciones: la competición también pedía explicaciones, que no se puntuaron y que este modelo no produce.
- Licencia restrictiva: no se ha elegido licencia open source; para usos más allá de investigación y docencia, o antes de redistribuir los pesos, es necesario pedir permiso al autor mediante la pestaña Community.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio.
- El umbral de decisión (0,38) está ajustado al conjunto de desarrollo; en dominios distintos puede requerir recalibración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m-judgment-prediction
- Modelo base: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
- Código de entrenamiento (notebook de la fase 4): https://github.com/akashiitkanpur/cs781-capstone/tree/main/phase4_judgment_prediction
- Conjunto de datos de entrenamiento (gated): https://huggingface.co/datasets/Exploration-Lab/CS-781-Capstone
