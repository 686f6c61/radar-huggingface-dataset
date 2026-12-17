# antocreadev/xlm-roberta-xstance-onnx

## Resumen

`antocreadev/xlm-roberta-xstance-onnx` es una conversión a ONNX con cuantización dinámica de 8 bits del modelo `MatteoFasulo/xlm-roberta-xstance`, un clasificador de postura (stance detection) basado en XLM-RoBERTa y entrenado sobre el corpus X-Stance (Vamvas y Sennrich, 2020). El modelo recibe una pareja formada por un mensaje y una frase, y devuelve una etiqueta binaria: `AGAINST` (en contra) o `FAVOR` (a favor), en francés, alemán e italiano.

La aportación de esta versión no es el entrenamiento, sino la portabilidad: se ha exportado con `optimum` para el pipeline `text-classification` y se ha cuantizado a `QInt8` con cuantización por canal y rango reducido (`per_channel`, `reduce_range`), de modo que pueda ejecutarse en el navegador mediante `transformers.js` y `onnxruntime-web` (WebAssembly). El autor documenta que, sin esa configuración de cuantización, el cálculo de 8 bits en WebAssembly deriva según el tamaño del lote hasta 0,55 puntos de probabilidad, y que con ella la decisión coincide con el modelo PyTorch original en 6 de 6 pares franceses, con una desviación máxima de 0,18 en la probabilidad.

El repositorio ocupa unos 0,6 GB y está pensado para aplicaciones ligeras de análisis de opinión o moderación en cliente, no para despliegues de servidor a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (base, según el modelo original) |
| Parametros totales | No disponible (no se indica el recuento en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX con cuantización dinámica de 8 bits (`QInt8`), por canal y rango reducido (`per_channel`, `reduce_range`) |
| Idiomas soportados | Francés (`fr`), alemán (`de`), italiano (`it`) |
| Licencia | MIT (el modelo original se entrenó con datos X-Stance bajo CC-BY-NC-4.0) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`), distribuido para `transformers.js` / `onnxruntime-web` |

## Arquitectura y entrenamiento

El modelo subyacente es un XLM-RoBERTa configurado como clasificador de secuencias para una tarea de clasificación binaria de postura. La entrada es una pareja (mensaje de referencia, frase candidata) y la salida es una probabilidad sobre dos clases, `AGAINST` y `FAVOR`. Esta versión ONNX no introduce ningún reentrenamiento: conserva los pesos y las etiquetas del modelo `MatteoFasulo/xlm-roberta-xstance` (revisión `4aac760c`).

El entrenamiento original se realizó sobre el corpus X-Stance (Vamvas y Sennrich, 2020), un conjunto multilingüe de detección de postura con anotaciones en francés, alemán e italiano. No se dispone en la información proporcionada de detalles sobre el número de tokens, la composición exacta del dataset, el uso de RLHF/DPO ni hiperparámetros de entrenamiento. La innovación técnica de esta ficha es la exportación: `optimum` para el pipeline `text-classification` y cuantización dinámica de 8 bits con `per_channel` y `reduce_range`, que según el autor evita la deriva numérica observada en `onnxruntime-web` al variar el tamaño del lote.

## Capacidades

- Clasificación binaria de postura (`AGAINST` / `FAVOR`) sobre pares de mensaje y frase.
- Procesamiento multilingüe limitado a francés, alemán e italiano.
- Ejecución en navegador mediante `transformers.js` y `onnxruntime-web` (WebAssembly).
- Inferencia por frase individual o por lotes, con decisión verificada frente al modelo PyTorch original.
- No incluye generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Moderación de comentarios en foros multilingües: el modelo permite etiquetar automáticamente si una respuesta apoya o rechaza un mensaje previo, con ejecución en el propio navegador del usuario y sin enviar el texto a un servidor.
- Análisis de encuestas abiertas en francés, alemán o italiano: se empareja cada respuesta libre con la afirmación de la encuesta y se obtiene la postura agregada por participante.
- Investigación en ciencias sociales: clasificación masiva de intervenciones en debates parlamentarios o hilos de discusión, con la ventaja de que la inferencia local evita problemas de privacidad y coste de API.
- Filtrado previo en pipelines de anotación: el modelo actúa como primera pasada para separar mensajes claramente a favor o en contra y reservar la revisión humana para los casos ambiguos.
- Aplicaciones web sin backend de IA: integración directa en una página con `transformers.js` para clasificar pares de texto en tiempo real, aprovechando el tamaño reducido del ONNX cuantizado.
- Detección de polarización en comunidades online: análisis por lotes de hilos completos para medir la proporción de respuestas `AGAINST` frente a `FAVOR` respecto a un mensaje inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una verificación cualitativa en navegador: coincidencia de decisión con el modelo PyTorch original en 6 de 6 pares franceses, con una desviación máxima de 0,18 en la probabilidad, y una deriva de hasta 0,55 puntos sin la configuración `per_channel` + `reduce_range`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB y el archivo cuantizado `onnx/model_quantized.onnx` es la variante destinada a ejecución ligera.
- GPU recomendadas: no se especifican; el objetivo declarado es CPU y navegador mediante WebAssembly.
- Cabe en GPU de consumo: sí, por tamaño, aunque el caso de uso principal es ejecución en CPU/navegador.
- Opciones de despliegue: `transformers.js`, `onnxruntime-web`, y en servidor cualquier runtime compatible con ONNX (por ejemplo `onnxruntime`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `antocreadev/xlm-roberta-xstance-onnx` | No disponible | No disponible | Clasificación de postura (`AGAINST`/`FAVOR`), fr/de/it | MIT | Hugging Face, formato ONNX |
| `MatteoFasulo/xlm-roberta-xstance` | No disponible | No disponible | Clasificación de postura (`AGAINST`/`FAVOR`), fr/de/it | No disponible en la información | Hugging Face, pesos PyTorch |
| XLM-RoBERTa base (multilingüe) | No disponible | No disponible | Codificador multilingüe genérico | MIT | Hugging Face |

La comparativa se limita al modelo original y al codificador base, ya que no se han proporcionado datos de otros clasificadores de postura comparables.

## Limitaciones y advertencias

- El modelo solo cubre tres idiomas (francés, alemán, italiano); no se ha validado en castellano ni en otros idiomas.
- La tarea es estrictamente binaria (`AGAINST`/`FAVOR`); no modela posturas neutras ni matices intermedios.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí de clasificación errónea en frases ambiguas, irónicas o con postura mixta.
- La licencia del repositorio es MIT, pero los datos de entrenamiento originales (X-Stance) están bajo CC-BY-NC-4.0, lo que puede condicionar el uso comercial del modelo derivado; conviene revisar la licencia del modelo base antes de un despliegue comercial.
- La cuantización a 8 bits introduce una desviación numérica documentada de hasta 0,18 en la probabilidad frente al modelo PyTorch; para decisiones sensibles conviene calibrar umbrales sobre la versión cuantizada.
- El modelo no incluye tokenizador ni pipeline de preprocesado propios más allá de lo que aporta `transformers.js`; la construcción de pares (mensaje, frase) debe hacerse externamente.
- No se han publicado métricas de evaluación formales (F1, precisión, recall) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/antocreadev/xlm-roberta-xstance-onnx
- Modelo base: https://huggingface.co/MatteoFasulo/xlm-roberta-xstance
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Corpus X-Stance (Vamvas y Sennrich, 2020): no se proporciona enlace en la información disponible.
