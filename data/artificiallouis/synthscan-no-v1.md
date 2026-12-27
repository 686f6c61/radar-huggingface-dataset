# artificiallouis/SYNTHSCAN-NO-v1

## Resumen

SYNTHSCAN-NO-v1 es un clasificador de texto binario derivado de XLM-RoBERTa base, desarrollado por el usuario artificiallouis y alojado en Hugging Face. Su tarea declarada es la deteccion de texto generado por IA (*ai-text-detection*) en noruego (*nb*) y nynorsk (*nn*), dos de las dos formas escritas oficiales del noruego. El modelo se presenta con la etiqueta ``deprecated``, lo que indica que el propio autor lo considera obsoleto o sustituido por iteraciones posteriores de la familia SYNTHSCAN.

El modelo no es un generador de lenguaje, sino un clasificador (*text-classification*): recibe un texto y devuelve una etiqueta de clasificacion, presumiblemente indicando si el texto es humano o sintetico. Su relevancia actual es limitada dado su estado de deprecacion, sus cero descargas y sus cero likes en el momento de la consulta, pero resulta interesante como ejemplo de ajuste fino de un encoder multilingue para una tarea de deteccion especifica en un idioma de bajos recursos como el noruego.

El repositorio ocupa aproximadamente 0,1 GB y el acceso esta restringido (*gated*): es necesario aceptar las condiciones de uso en Hugging Face antes de poder descargar los pesos. La licencia es una licencia personalizada denominada ``synthscan-research``, no una licencia estandar de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | No disponible de forma explicita; el modelo base XLM-RoBERTa base tiene 278 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; XLM-RoBERTa base soporta 512 tokens de entrada |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | Noruego bokmal (nb) y noruego nynorsk (nn) |
| Licencia | synthscan-research (licencia personalizada, no estandar) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (*fine-tune*) de ``FacebookAI/xlm-roberta-base``, un encoder Transformer multilingue de tipo masked language model con 278 millones de parametros. Al tratarse de una tarea de clasificacion de texto, sobre la cabeza del encoder se aplica una capa de clasificacion que produce la prediccion final. El tag ``base_model:finetune`` confirma que los pesos parten del checkpoint publico de XLM-RoBERTa base.

No se dispone de informacion sobre el corpus de entrenamiento, el numero de tokens utilizados, la composicion del dataset (texto humano frente a texto generado por que modelos), ni si se aplicaron tecnicas de regularizacion, *data augmentation* o ajuste con datos balanceados. Tampoco consta informacion sobre validacion, metricas de evaluacion ni proceso de seleccion de hiperparametros. La unica innovacion tecnica observable es el propio uso de un encoder multilingue preentrenado para una tarea de deteccion en noruego, un idioma con menor representacion en datasets de deteccion de texto IA que el ingles.

## Capacidades

- Clasificacion binaria de texto para distinguir texto generado por IA de texto humano, segun la tarea declarada (*ai-text-detection*).
- Procesamiento de texto en noruego bokmal y noruego nynorsk.
- Inferencia sobre secuencias de hasta 512 tokens (limite propio del modelo base XLM-RoBERTa).
- Compatible con la pipeline ``text-classification`` de Hugging Face Transformers.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No dispone de soporte de *tool calling*, *function calling* ni uso como agente.
- No dispone de modo de razonamiento ni etiquetas *think*.

## Casos de uso

- Moderacion de contenido en plataformas noruegas: el clasificador puede etiquetar automaticamente publicaciones o comentarios sospechosos de ser generados por IA para su revision posterior por moderadores humanos, aprovechando su cobertura de bokmal y nynorsk.
- Filtrado de articulos en medios de comunicacion: redacciones que reciben contenido de colaboradores externos pueden pasar los textos por el clasificador para detectar envios generados automaticamente antes de su publicacion.
- Analisis academico en educacion secundaria y universitaria: instituciones noruegas podrian emplearlo como una senal complementaria en la revision de trabajos escritos, siempre combinada con juicio humano y otras herramientas.
- Investigacion en deteccion de texto IA: el modelo sirve como punto de partida para comparar enfoques de deteccion en idiomas de bajos recursos y para construir datasets etiquetados en noruego.
- Analisis de foros y redes sociales: investigadores que estudian la difusion de contenido sintetico en comunidades noruegas pueden clasificar grandes volumenes de mensajes de forma por lotes.
- Deteccion en entrada de formularios: integrado como paso previo de filtrado en formularios publicos o sistemas de atencion ciudadana para marcar textos potencialmente automatizados antes de su tramitacion.
- Validacion de calidad de corpus: equipos que construyen datasets en noruego pueden usar el clasificador para descartar ejemplos sinteticos antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas de precision, recall, F1 ni AUC sobre conjuntos de validacion o test, ni comparaciones con otros detectores de texto IA.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): en torno a 1,1 GB para un modelo de 278 millones de parametros, mas el sobrecoste de activaciones y *overhead* de ejecucion (aproximadamente 1,5 a 2 GB totales).
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB de pesos, con un total practico en torno a 1 GB.
- GPU recomendadas para produccion: cualquier GPU con al menos 2 GB de VRAM, incluyendo NVIDIA T4, A10, A100 y H100; incluso GPUs integradas o Apple Silicon mediante MPS.
- Cabe sin dificultad en GPUs de consumo (RTX 3060, RTX 4090 y modelos inferiores) y puede ejecutarse en CPU con latencias de decenas de milisegundos por muestra.
- Opciones de despliegue: Hugging Face Transformers, vLLM no aplica como motor de generacion, TGI con soporte de clasificacion, ONNX Runtime, TorchScript y exportacion a GGUF mediante herramientas externas no oficiales.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|---|
| SYNTHSCAN-NO-v1 | 278 M (base) | 512 tokens | Clasificacion IA/no IA | nb, nn | synthscan-research | Deprecado, gated |
| XLM-RoBERTa base (FacebookAI) | 278 M | 512 tokens | MLM, encoder general | 100 idiomas | MIT | Disponible |
| Detectores comerciales (GPTZero, Originality.ai) | No disponible | No disponible | Deteccion IA | Multicapa | Propietaria | Activos |
| Modelos SYNTHSCAN posteriores del mismo autor | No disponible | No disponible | Deteccion IA | No disponible | No disponible | No disponible |

El modelo se compara directamente con su base XLM-RoBERTa base, que no esta entrenado para la tarea de deteccion pero ofrece una licencia mas permisiva. Frente a detectores comerciales como GPTZero, SYNTHSCAN-NO-v1 es local, reproducible y se puede inspeccionar, pero carece de validacion publica y su licencia no es estandar.

## Limitaciones y advertencias

- El modelo esta marcado como ``deprecated``: no se recomienda su uso en nuevos desarrollos ni en produccion; conviene buscar una iteracion mas reciente del autor.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que impide su uso automatico en ciertos flujos de CI/CD sin gestion manual de la solicitud.
- Licencia personalizada ``synthscan-research``: no es una licencia estandar; antes de uso comercial hay que revisar las condiciones exactas del autor, que no aparecen detalladas en la informacion proporcionada.
- Riesgo de alucinacion no aplica al ser un clasificador, pero si existe riesgo de falsos positivos y falsos negativos: la informacion disponible no incluye metricas de precision ni de error.
- Sesgos conocidos: no disponibles. Al ser un ajuste fino de XLM-RoBERTa base, hereda los sesgos del preentrenamiento, y los datos de ajuste pueden introducir sesgos de estilo o dominio no documentados.
- Cobertura limitada a noruego bokmal y nynorsk; comportamiento en otros idiomas o en codigos mezclados no esta documentado.
- Limite de 512 tokens: los textos mas largos necesitan truncado o segmentado, lo que puede afectar la deteccion.
- Sin benchmarks publicados: no hay evidencias empiricas que respalden su precision frente a otros detectores.
- Repositorio con 0 descargas y 0 likes: el proyecto no ha sido validado por la comunidad.
- Desconocido el conjunto de modelos generadores con los que se entreno: la eficacia frente a modelos de IA recientes no esta garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artificiallouis/SYNTHSCAN-NO-v1
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper de XLM-RoBERTa: no disponible en la informacion proporcionada
- Blog o repositorio de SYNTHSCAN: no disponible en la informacion proporcionada
- Demos: no disponible en la informacion proporcionada
