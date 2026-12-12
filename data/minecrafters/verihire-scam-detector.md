# Minecrafters/verihire-scam-detector

## Resumen
VeriHire AI es un clasificador de secuencias basado en `distilbert-base-uncased`, afinado por el usuario Minecrafters para la deteccion de ofertas de empleo y practicas fraudulentas. El modelo resuelve un problema concreto: distinguir anuncios legitimos de trampas de reclutamiento dirigidas a estudiantes, como el cobro de tasas de registro o formacion por adelantado, las tareas retribuidas via WhatsApp o Telegram y los sueldos irreales en teletrabajo. Se publico en el contexto del AI BuildFest 2026 (Track 01, PS 01).

Arquitectonicamente es un transformer encoder destilado de BERT, con 66,9 millones de parametros y una ventana de entrada maxima de 256 tokens durante el entrenamiento. La salida es binaria (LEGITIMATE o FRAUDULENT), lo que lo hace muy ligero y apto para inferencia en CPU o GPU de gama baja. Su relevancia actual radica en que ofrece un punto de partida reproducible y de licencia MIT para filtrar ofertas sospechosas en portales de empleo o bolsas de practicas.

No obstante, conviene tratar con cautela las metricas reportadas por el autor: un accuracy y F1 de 1,0000 en el split de validacion sugieren sobreajuste o una fuga de datos entre entrenamiento y validacion, por lo que no deben interpretarse como rendimiento esperado en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de `distilbert-base-uncased`, un transformer encoder de 6 capas obtenido por destilacion de BERT-base, al que se anade una cabeza de clasificacion de secuencias con dos etiquetas. El ajuste fino se realizo durante 3 epocas con AdamW (learning rate 2e-5, weight decay 0,01), batch size 16 y longitud maxima de 256 tokens. No se documentan en la model card el volumen de tokens de entrenamiento, la composicion exacta del dataset ni el uso de tecnicas como RLHF o DPO, que en un clasificador de este tipo no serian de aplicacion directa.

La innovacion tecnica es limitada por diseno: se trata de un fine-tuning estandar de clasificacion supervisada. El valor diferencial esta en el dominio de aplicacion (fraude en ofertas de empleo para estudiantes) y en el enfasis del autor en patrones como tasas por adelantado, tareas en mensajeria instantanea y dominios de reclutador no verificados. No se mencionan tecnicas de decodificacion especulativa ni atencion lineal, propias de modelos generativos y no de un encoder de clasificacion.

## Capacidades
- Clasificacion binaria de texto: asigna la etiqueta LEGITIMATE o FRAUDULENT a una oferta de empleo o practicas.
- Deteccion de patrones de fraude tipicos: cobro de tasas de registro o formacion, tareas via WhatsApp o Telegram, estipendios irreales de teletrabajo y dominios de reclutador no verificados.
- Procesamiento de texto en ingles, con tokenizador WordPiece sin distincion de mayusculas (`uncased`).
- Entrada de hasta 256 tokens, suficiente para descripciones de oferta de extension corta o media.
- No soporta tool calling ni function calling: es un modelo discriminativo, no generativo.
- No soporta razonamiento multi-paso ni modo de pensamiento (thinking mode).
- Sin capacidades multimodales (vision o audio) ni generacion de texto libre.

## Casos de uso
- Filtrado previo en portales de empleo: integrar el clasificador como primera capa de triaje para marcar ofertas sospechosas antes de la revision humana, aprovechando su bajo coste computacional (66,9 M de parametros).
- Moderacion en bolsas de practicas universitarias: procesar en lote las ofertas recibidas y derivar a revision manual las clasificadas como FRAUDULENT, reduciendo el volumen de trabajo de los moderadores.
- Alertas en plataformas de mensajeria o foros de estudiantes: clasificar mensajes de reclutamiento compartidos por usuarios y advertir cuando se detecten indicios de tasa por adelantado o tareas en WhatsApp.
- Enriquecimiento de pipelines de datos de ofertas: etiquetar automaticamente grandes volumenes de anuncios historicos para construir datasets de entrenamiento o analitica sobre fraude laboral.
- Prototipado rapido en hackathons y proyectos academicos: al ser un DistilBERT con licencia MIT y pesos safetensors, se puede desplegar en minutos con la libreria `transformers` y ajustar a otros idiomas o dominios.
- Servicio de inferencia en CPU: su tamano (repo de 0,3 GB) permite ejecutarlo en contenedores sin GPU para APIs de bajo trafico o entornos de desarrollo.
- Base para fine-tuning adicional: servir de punto de partida para clasificadores de fraude en otros idiomas o sectores (inmobiliario, financiero) reentrenando la cabeza de clasificacion.

## Benchmarks y rendimiento
Los unicos datos publicados son las metricas de validacion reportadas por el autor:

| Metrica | Valor (validacion) |
|---|---|
| Validation loss | 0,0228 |
| Accuracy | 1,0000 |
| F1-score | 1,0000 |
| Recall | 1,0000 |
| Precision | 1,0000 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los valores perfectos en validacion deben interpretarse con escepticismo: son compatibles con sobreajuste o con fuga de datos, y no constituyen evidencia de rendimiento en datos no vistos.

## Requisitos de hardware
- VRAM estimada para inferencia: menos de 1 GB en FP32 (66,9 M de parametros, aproximadamente 268 MB de pesos) y en torno a 0,5 GB considerando activaciones y overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada pueden ejecutar el modelo. En servidor, A100 o H100 estarian sobredimensionadas para esta carga.
- Cabe holgadamente en GPU consumer y en CPU: el repo ocupa 0,3 GB y la inferencia en CPU es viable para lotes pequenos.
- Opciones de despliegue: `transformers` (pipeline de text-classification), TorchServe, FastAPI con `transformers`, ONNX Runtime tras exportacion, o vLLM y TGI para clasificacion (soporte limitado en comparacion con modelos generativos). No hay pesos GGUF publicados, por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y de decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VeriHire scam-detector | 66,9 M | 256 tokens | Clasificacion de fraude en empleo | MIT | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base generico (MLM) | Apache 2.0 | Hugging Face |
| bert-base-uncased | 110 M | 512 tokens | Modelo base generico (MLM) | Apache 2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Modelo base generico (MLM) | MIT | Hugging Face |

La comparativa con alternativas especificas de deteccion de fraude laboral no esta disponible en la informacion proporcionada. Frente a los modelos base, VeriHire ofrece una tarea especializada pero con menor contexto (256 frente a 512 tokens) y sin metricas comparables publicadas en benchmarks estandar.

## Limitaciones y advertencias
- Metricas de validacion perfectas (accuracy y F1 de 1,0000): alta probabilidad de sobreajuste o fuga de datos; no hay evidencia de generalizacion a ofertas reales no vistas.
- Solo ingles: el tokenizador y el entrenamiento estan en `en`, por lo que el rendimiento en castellano u otros idiomas no esta validado.
- Ventana de 256 tokens: ofertas largas se truncan, lo que puede eliminar senales de fraude situadas al final del texto.
- Riesgo de falsos positivos y negativos en dominios distintos al de entrenamiento (por ejemplo, ofertas de otros paises o sectores).
- Sesgos desconocidos: la model card no documenta la composicion del dataset ni posibles sesgos demograficos o geograficos.
- Riesgo de alucinacion no aplica en sentido estricto (es un clasificador), pero si de clasificaciones erroneas con alta confianza.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte.
- Para produccion se recomienda validar con un conjunto de test independiente y anonimizado, y mantener revision humana en las decisiones de rechazo de ofertas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Minecrafters/verihire-scam-detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Documentacion de `transformers` (pipeline de text-classification): https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TextClassificationPipeline
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales especificos de este modelo.
