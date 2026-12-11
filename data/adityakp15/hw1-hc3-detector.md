# adityakp15/hw1-hc3-detector

## Resumen

hw1-hc3-detector es un clasificador de texto basado en BERT, ajustado por el usuario adityakp15, cuyo objetivo es distinguir texto escrito por humanos de texto generado por ChatGPT en el conjunto de datos HC3. Se trata de un modelo de tama\u00f1o compacto (22,7 millones de par\u00e1metros) orientado a una tarea binaria de clasificaci\u00f3n de secuencias, no a generaci\u00f3n de texto.

El problema que aborda es la detecci\u00f3n de contenido sint\u00e9tico en dominios de pregunta-respuesta, un \u00e1rea relevante para moderaci\u00f3n de contenidos, integridad acad\u00e9mica y control de calidad de datos. El autor reporta una precisi\u00f3n de test de 0,9837 frente a una l\u00ednea base congelada de sentence-transformers de 0,8449, lo que indica una mejora sustancial respecto al enfoque sin ajuste fino.

La relevancia actual es limitada pero concreta: sirve como componente de detecci\u00f3n en pipelines de curaci\u00f3n de datos y como referencia acad\u00e9mica para experimentos de detecci\u00f3n de texto IA en el dataset HC3. No obstante, la informaci\u00f3n p\u00fablica disponible es muy escasa (sin licencia declarada, sin idiomas declarados, sin pipeline definido) y el modelo acumula solo 3 descargas, por lo que debe tratarse como un artefacto experimental y no como una soluci\u00f3n lista para producci\u00f3n.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) para clasificaci\u00f3n de secuencias |
| Par\u00e1metros totales | 22.713.986 |
| Par\u00e1metros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no declarada en la model card) |
| Tipos de cuantizaci\u00f3n | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer tipo BERT configurado como `AutoModelForSequenceClassification` con dos etiquetas de salida (0 = texto humano, 1 = texto generado por ChatGPT). El n\u00famero de par\u00e1metros (22,7 M) es coherente con una variante BERT peque\u00f1a o destilada, aunque la model card no especifica el checkpoint base exacto ni la longitud m\u00e1xima de secuencia.

El ajuste fino se realiz\u00f3 sobre el dataset HC3, usando las etiquetas de respuestas humanas y de ChatGPT. Los splits se mantuvieron disjuntos por ID de pregunta para reducir el solapamiento de preguntas entre entrenamiento, validaci\u00f3n y test, una precauci\u00f3n metodol\u00f3gica relevante para evitar filtraci\u00f3n de informaci\u00f3n. Los hiperpar\u00e1metros reportados son: optimizador AdamW, learning rate 2e-5, 5 \u00e9pocas, batch size 32, semilla 42 y m\u00e9trica de evaluaci\u00f3n accuracy. No se documenta el n\u00famero de tokens de entrenamiento, la composici\u00f3n exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un clasificador de este tipo).

## Capacidades

- Clasificaci\u00f3n binaria de texto: distingue entre texto escrito por humanos y texto generado por ChatGPT.
- Detecci\u00f3n de contenido sint\u00e9tico en dominios de pregunta-respuesta, seg\u00fan el dataset HC3.
- Inferencia r\u00e1pida y de bajo coste computacional por su reducido tama\u00f1o (22,7 M de par\u00e1metros).
- Integraci\u00f3n directa con la librer\u00eda `transformers` mediante `AutoTokenizer` y `AutoModelForSequenceClassification`.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multiling\u00fces: no documentadas; el dataset HC3 es predominantemente en ingl\u00e9s, pero la model card no declara idiomas.
- No dispone de modo thinking, visi\u00f3n ni audio.

## Casos de uso

- Moderaci\u00f3n de contenido en foros de preguntas y respuestas: el clasificador puede etiquetar respuestas como humanas o generadas por IA para priorizar revisiones manuales, aprovechando su alta precisi\u00f3n reportada (0,9837) en el dominio HC3.
- Curaci\u00f3n de datasets de entrenamiento: filtrar pares pregunta-respuesta que contengan texto generado por ChatGPT antes de usar el corpus para entrenar otros modelos, reduciendo contaminaci\u00f3n sint\u00e9tica.
- Integridad acad\u00e9mica: se\u00f1alizar respuestas sospechosas de generaci\u00f3n autom\u00e1tica en plataformas educativas, siempre como se\u00f1al de apoyo y no como prueba definitiva.
- Control de calidad en pipelines de anotaci\u00f3n: verificar que los anotadores humanos no est\u00e1n delegando en asistentes generativos, comparando la distribuci\u00f3n de etiquetas del clasificador con la esperada.
- Investigaci\u00f3n sobre detecci\u00f3n de texto IA: servir como l\u00ednea base ajustada frente a enfoques congelados (sentence-transformers), facilitando comparaciones reproducibles con semilla 42 y splits disjuntos por ID de pregunta.
- Filtrado previo en sistemas de b\u00fasqueda o recuperaci\u00f3n: descartar o marcar fragmentos generados por IA en \u00edndices documentales donde se exija contenido humano verificado.
- Detecci\u00f3n por lotes de bajo coste: al ser un modelo de 22,7 M de par\u00e1metros, puede ejecutarse en CPU sobre grandes vol\u00famenes de texto sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

| Modelo | Precisi\u00f3n de test |
|---|---:|
| L\u00ednea base con sentence-transformer congelado | 0,8449 |
| Clasificador ajustado (hw1-hc3-detector) | 0,9837 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informaci\u00f3n disponible. La \u00fanica m\u00e9trica reportada es accuracy sobre el split de test del dataset HC3, con splits disjuntos por ID de pregunta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (22,7 M de par\u00e1metros ocupan aproximadamente 91 MB en pesos); el repositorio completo pesa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; no requiere A100 ni H100. Una GTX 1650, RTX 3060 o incluso una iGPU son suficientes.
- Cabe holgadamente en GPU de consumo: s\u00ed, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con PyTorch (uso documentado por el autor); tambi\u00e9n es compatible con ONNX Runtime y con servidores de inferencia tipo TGI o vLLM si se exporta adecuadamente, aunque no se documentan configuraciones espec\u00edficas.
- Latencia y throughput estimados: no disponibles en la informaci\u00f3n proporcionada; por el tama\u00f1o del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hw1-hc3-detector | 22,7 M | no disponible | Detecci\u00f3n humano/ChatGPT (HC3) | no disponible | Hugging Face (3 descargas) |
| L\u00ednea base sentence-transformer congelado (referencia del autor) | no disponible | no disponible | Detecci\u00f3n humano/ChatGPT (HC3) | no disponible | Referencia interna del experimento |
| Detectores gen\u00e9ricos de texto IA (p. ej., RoBERTa-base ajustados) | ~125 M | 512 tokens t\u00edpicos | Detecci\u00f3n de texto generado | variable | Amplia en Hugging Face |

La comparativa con alternativas comerciales o de mayor tama\u00f1o no puede establecerse con rigor porque la model card no aporta resultados frente a otros detectores p\u00fablicos. La \u00fanica comparaci\u00f3n v\u00e1lida es la l\u00ednea base incluida por el propio autor.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir permiso para uso comercial; es necesario contactar con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: el dataset HC3 es mayoritariamente en ingl\u00e9s, por lo que el rendimiento en castellano u otros idiomas es desconocido y probablemente deficiente.
- Riesgo de sobreajuste al dominio HC3: el modelo puede no generalizar a otros estilos de texto generado (otros modelos distintos de ChatGPT, prompts diferentes, textos largos o t\u00e9cnicos).
- Riesgo de falsos positivos y negativos: la precisi\u00f3n de 0,9837 es sobre un split concreto con splits disjuntos por ID de pregunta; no se reportan precisi\u00f3n, recall ni F1 por clase, lo que impide evaluar el equilibrio entre errores.
- Sesgos conocidos: no documentados; al entrenarse sobre HC3, puede heredar sesgos de dominio, tema o estilo de ese corpus.
- Longitud de contexto no documentada: textos m\u00e1s largos que el l\u00edmite del tokenizador se truncan, lo que puede degradar la clasificaci\u00f3n en documentos extensos.
- Madurez muy baja: 3 descargas y 0 likes; no hay evidencia de uso en producci\u00f3n ni de validaci\u00f3n independiente.
- No es una prueba definitiva de autor\u00eda: cualquier decisi\u00f3n acad\u00e9mica o legal basada en este clasificador debe acompa\u00f1arse de revisi\u00f3n humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adityakp15/hw1-hc3-detector
- Dataset HC3 (referencia del corpus de entrenamiento): no se proporciona enlace directo en la informaci\u00f3n disponible
- Paper o blog del autor: no disponible
- Repositorio de c\u00f3digo: no disponible
- Demo: no disponible
