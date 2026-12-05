# MTSAIR/RuModernBertSmall

## Resumen

RuModernBertSmall es un codificador (encoder) compacto de tipo ModernBERT desarrollado por MTS AI, diseñado para procesar texto en ruso e inglés. Con 34,4 millones de parámetros, 21 capas y un tamaño oculto de 320, se posiciona como la variante pequena de la familia RuModernBert, pensada para servir de backbone en tareas de clasificacion de texto, clasificacion de tokens y ranking, asi como para experimentos con representaciones congeladas.

El modelo se entreno desde cero con modelado de lenguaje enmascarado (MLM) sobre aproximadamente 128.000 millones de tokens de Russian FineWeb-2, y en su etapa final de 12.000 millones de tokens incorporo una perdida de destilacion KL desde el modelo RuModernBertBase con coeficiente 0,5. Esta combinacion de preentrenamiento propio y destilacion busca retener buena parte de la calidad del modelo base con una fraccion del coste computacional.

Su relevancia actual radica en que ofrece una ventana de contexto configurada de 8.192 tokens (aunque el entrenamiento final uso secuencias de hasta 2.048), un vocabulario BPE de 50.368 tokens y una licencia Apache 2.0 permisiva. Es una opcion atractiva para equipos que necesitan un encoder ligero y rapido para produccion en ruso, con soporte secundario de ingles, y que quieran evitar las restricciones de licencias mas cerradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (encoder transformer) |
| Parametros totales | 34.409.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens configurados (entrenado hasta 2.048 en la etapa final) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 Safetensors) |
| Idiomas soportados | en, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (FP32) |

## Arquitectura y entrenamiento

RuModernBertSmall emplea la arquitectura ModernBERT, un encoder transformer con mejoras de eficiencia respecto a BERT clasico, como atención con sesgo rotatorio (RoPE) y alternancia entre atención global y local. El modelo cuenta con 21 capas, tamano oculto de 320, tamano intermedio de 480 y 8 cabezas de atencion, con un vocabulario BPE de 50.368 tokens. El checkpoint se exporto con Transformers 5.24.1 y se distribuye en FP32 Safetensors.

El entrenamiento se realizo desde cero con MLM sobre aproximadamente 128.000 millones de tokens de Russian FineWeb-2. En la etapa final de 12.000 millones de tokens se anadio una perdida de destilacion KL desde RuModernBertBase con coeficiente 0,5, se amplio la longitud de secuencia de 1.024 a 2.048 tokens y se redujo la tasa de enmascaramiento del 30% al 15%. La mezcla final de datos incorporo English FineWeb, Wikipedia en ruso e ingles, y codigo. El tokenizador se entreno con unos 10 millones de documentos en una proporcion 80/10/10 de Russian FineWeb-2, English FineWeb y codigo, y el preprocesamiento de texto sigue el de ruRoberta.

## Capacidades

- Extraccion de caracteristicas (feature-extraction): genera representaciones contextuales de tokens y embeddings de texto mediante pooling (por ejemplo, mean pooling sobre tokens no de padding).
- Clasificacion de texto supervisada: sirve como backbone para anadir una cabeza de clasificacion y ajustar en tareas como analisis de sentimiento, deteccion de toxicidad o clasificacion de intenciones.
- Clasificacion de tokens: adecuado para tareas de etiquetado a nivel de token como reconocimiento de entidades nombradas (NER) o etiquetado morfosintactico.
- Ranking y recuperacion: puede emplearse como punto de partida para entrenar modelos de retrieval o re-ranking, aunque requiere validacion propia de pooling y calidad de ranking.
- Representaciones congeladas: pensado para experimentos de frozen features, es decir, usar el encoder sin ajuste fino y entrenar solo una cabeza ligera.
- Multilingue limitado: soporta ruso e ingles, con el ruso como idioma principal de entrenamiento.
- No incluye cabeza de prediccion: el release contiene solo los pesos del encoder; las predicciones de etiquetas o de tokens enmascarados requieren una cabeza entrenada aparte.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes: es un encoder, no un modelo generativo.

## Casos de uso

- Clasificacion de tickets de soporte en ruso: se anade una cabeza de clasificacion sobre el encoder y se ajusta para categorizar consultas de clientes (facturacion, tarifas, incidencias tecnicas). La ventana de contexto permite procesar conversaciones o descripciones largas sin truncar en exceso.
- Deteccion de toxicidad y moderacion de contenido: el modelo obtiene una puntuacion alta en la tarea de toxicidad de Encodechka (94,3 sobre 100) con representaciones congeladas, lo que lo hace util para filtros de moderacion con una cabeza ligera y bajo coste de inferencia.
- Reconocimiento de entidades nombradas (NER): al ser un encoder de tokens, se puede ajustar para etiquetado secuencial en textos rusos, con la ventaja de su tamano reducido para despliegues de baja latencia.
- Busqueda semantica y recuperacion de documentos: se puede entrenar un modelo de retrieval bi-encoder partiendo de este backbone, generando embeddings de pasajes y consultas para busqueda en corpus rusos.
- Analisis de sentimiento en resenas: ajuste con una cabeza de clasificacion para resenas de productos o servicios en ruso, aprovechando la representacion de 320 dimensiones y el bajo coste de despliegue.
- Experimentos de investigacion con representaciones congeladas: util para comparar la calidad de embeddings sin ajuste fino, con la ventaja de que el modelo cabe holgadamente en una sola GPU de consumo.
- Clasificacion de intenciones en asistentes conversacionales: la tarea de intents de Encodechka (74,7) sugiere un rendimiento razonable para enrutar consultas de usuarios en sistemas de dialogo.

## Benchmarks y rendimiento

Resultados publicados en la model card. RussianSuperGLUE se reporta como precision de validacion en porcentaje con desviacion estandar sobre diez semillas; Encodechka usa la metrica propia de cada tarea escalada a 100.

| Checkpoint | RussianSuperGLUE (accuracy) | Encodechka (score) |
|---|---:|---:|
| RuModernBertSmall | 66,61% | 60,8 |
| RuModernBertSmallTripleMerge | 67,07% | 60,4 |
| RuModernBertBase | 71,29% | 64,2 |
| RuModernBertBaseTripleMerge | 72,40% | 65,7 |

Desglose de RussianSuperGLUE para RuModernBertSmall:

| Tarea | Precision de validacion (%) |
|---|---:|
| RCB | 54,05 ± 1,06 |
| PARus | 55,90 ± 1,45 |
| MuSeRC | 75,86 ± 0,56 |
| TERRa | 63,36 ± 1,59 |
| RUSSE | 92,79 ± 0,59 |
| RWSD | 56,27 ± 0,69 |
| DaNetQA | 68,04 ± 2,40 |
| Media | 66,61% |

Desglose de Encodechka para RuModernBertSmall:

| Tarea | Puntuacion (escala 0-100) |
|---|---:|
| STS-B | 68,3 |
| Paraphraser | 57,1 |
| XNLI | 33,1 |
| Sentiment | 75,2 |
| Toxicity | 94,3 |
| Inappropr. | 75,5 |
| Intents | 74,7 |
| IntentsX | 48,2 |
| FactRu | 43,7 |
| RuDReC | 38,4 |
| Media | 60,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,4 millones de parametros en FP32, los pesos ocupan aproximadamente 138 MB; en FP16 unos 69 MB. La VRAM total depende del tamano de lote y de la longitud de secuencia, pero en inferencia por lotes pequenos cabe en pocos cientos de MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; una NVIDIA T4, RTX 3060 o superior funciona sin problemas. Para lotes grandes o secuencias de 8.192 tokens, se recomienda una RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo con al menos 2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (AutoModel), text-embeddings-inference (el modelo incluye la etiqueta endpoints_compatible), y servidores de inferencia compatibles con Hugging Face Endpoints. No se documentan pesos GGUF ni soporte nativo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano reducido, se espera una latencia baja en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RussianSuperGLUE | Encodechka | Licencia |
|---|---:|---:|---:|---:|---|
| RuModernBertSmall | 34,4 M | 8.192 config. (2.048 entrenado) | 66,61% | 60,8 | apache-2.0 |
| RuModernBertBase | no disponible | no disponible | 71,29% | 64,2 | no disponible en la informacion |
| RuModernBertSmallTripleMerge | no disponible | no disponible | 67,07% | 60,4 | no disponible en la informacion |
| RuModernBertBaseTripleMerge | no disponible | no disponible | 72,40% | 65,7 | no disponible en la informacion |

La comparativa se limita a la propia familia RuModernBert, ya que la informacion proporcionada no incluye datos de otros encoders rusos como ruRoberta o RuBERT. El modelo Base supera al Small en ambas metricas (71,29% frente a 66,61% en RussianSuperGLUE; 64,2 frente a 60,8 en Encodechka), mientras que la variante TripleMerge del Small mejora ligeramente en RussianSuperGLUE tras ajuste fino pero empeora en representaciones congeladas.

## Limitaciones y advertencias

- Evaluacion centrada en ruso: los resultados se reportan sobre benchmarks rusos; aunque el entrenamiento incluyo datos en ingles, no se aportan metricas especificas para ingles.
- Longitud de contexto no validada al maximo: la etapa final de destilacion uso secuencias de hasta 2.048 tokens, pero la configuracion permite 8.192; la calidad en la longitud maxima esta pendiente de evaluacion.
- Recuperacion sin validar: para retrieval, es necesario validar el pooling y la calidad de ranking con datos propios; el ejemplo de mean pooling es solo una demostracion de extraccion de caracteristicas.
- Fuga de datos detectada: una auditoria encontro tres pares de validacion de STS-B en ingles con etiquetas de similitud en el corpus posterior al entrenamiento, cuyas traducciones al ruso estan en Encodechka; la tabla reporta el agregado completo de diez tareas.
- Sin cabeza de prediccion: el release solo contiene pesos del encoder; para clasificacion o prediccion de tokens enmascarados se necesita entrenar una cabeza.
- Riesgo de alucinacion: al ser un encoder y no un modelo generativo, no genera texto libre, por lo que el riesgo de alucinacion en el sentido generativo no aplica; sin embargo, las cabezas de clasificacion pueden producir predicciones erroneas con confianza alta.
- Sesgos: no se documentan sesgos especificos en la informacion proporcionada; como todo modelo entrenado con datos web, puede heredar sesgos presentes en Russian FineWeb-2 y English FineWeb.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento subyacentes si se requiere cumplimiento estricto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MTSAIR/RuModernBertSmall
- Modelo base para destilacion: https://huggingface.co/MTSAIR/RuModernBertBase
- Variante TripleMerge del Small: https://huggingface.co/MTSAIR/RuModernBertSmallTripleMerge
- Variante TripleMerge del Base: https://huggingface.co/MTSAIR/RuModernBertBaseTripleMerge
- Paper de ModernBERT: https://arxiv.org/abs/2412.13663
- Referencia de preprocesamiento ruRoberta: https://huggingface.co/ai-forever/ruRoberta-large
- Benchmark RussianSuperGLUE: https://russiansuperglue.com/tasks/
- Repositorio Encodechka: https://github.com/avidale/encodechka
