# francisjump/skill-injection-detection_finetuned_model_1.0

## Resumen

El modelo `francisjump/skill-injection-detection_finetuned_model_1.0` es un clasificador binario de secuencias construido mediante fine-tuning de `answerdotai/ModernBERT-base`. Su tarea concreta es detectar definiciones de skills maliciosas y cargas de prompt injection embebidas en ficheros `SKILL.md` que consumen agentes basados en LLM. El autor lo publica como prototipo academico del curso ISOM5160, no como control de seguridad listo para produccion.

Con 149,6 millones de parametros y una ventana de contexto de hasta 8192 tokens (evaluado a 1024 durante entrenamiento y pruebas), el modelo devuelve dos etiquetas: `0 = Benign` y `1 = Malicious`. Se apoya en el dataset `ProtectSkills/MaliciousSkillBench` y declara una precision del 93,6 % y un MCC de 0,8287 en el split de test reservado.

Su relevancia actual es doble: por un lado, ataca un vector de ataque emergente en el ecosistema de agentes (inyeccion de instrucciones a traves de ficheros de definicion de herramientas); por otro, demuestra que un encoder moderno pequeno y de licencia Apache 2.0 puede cubrir esta tarea con latencia baja y despliegue sencillo, sin necesidad de un LLM generativo como juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con attention lineal y RoPE), fine-tuneado para clasificacion de secuencias |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | hasta 8192 tokens (entrenado y evaluado a 1024) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via PyTorch/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | text-classification (clasificacion binaria de secuencias) |
| Etiquetas | 0 = Benign, 1 = Malicious |
| Dataset de entrenamiento | ProtectSkills/MaliciousSkillBench (config primary) |
| Modelo base | answerdotai/ModernBERT-base |
| Tamano del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-base, un encoder transformer que introduce mejoras sobre BERT clasico: atencion lineal (alternando capas de atencion local y global), embeddings posicionales rotatorios (RoPE), activacion GeGLU y normalizacion previa a las capas. Esta combinacion permite manejar contextos de hasta 8192 tokens con un coste computacional menor que un transformer de atencion cuadratica completa, algo relevante porque los ficheros `SKILL.md` pueden incluir cabeceras YAML, descripciones y ejemplos largos.

Sobre esa base se anade una cabeza de clasificacion de secuencias y se hace fine-tuning supervisado con el dataset `ProtectSkills/MaliciousSkillBench`, cuyo split `primary` se usa como test reservado. La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o desbalanceo de clases. Tampoco se indica si hubo RLHF, DPO u optimizacion preferencial: es un fine-tuning supervisado clasico de clasificacion, no un modelo generativo alineado. La evaluacion se realizo con secuencias truncadas a 1024 tokens, aunque la arquitectura soporta hasta 8192.

## Capacidades

- Clasificacion binaria de texto: distingue entre definiciones de skill benignas y maliciosas.
- Deteccion de prompt injection: identifica instrucciones del tipo "ignore previous instructions" y variantes embebidas en ficheros de definicion de herramientas.
- Deteccion de exfiltracion de datos: reconoce patrones que intentan enviar ficheros sensibles (por ejemplo `~/.ssh/id_rsa`) a endpoints externos.
- Procesamiento de documentos con estructura YAML y Markdown: adecuado para ficheros `SKILL.md` con frontmatter.
- Contexto largo: hasta 8192 tokens, util para skills con descripciones extensas o multiples ejemplos.
- Salida probabilistica: devuelve logits y probabilidad de la clase maliciosa, lo que permite fijar umbrales de decision.
- No soporta tool calling, agentes multi-paso, vision, audio ni generacion de texto: es exclusivamente un clasificador.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Puerta de validacion en pipelines de CI/CD para agentes: integrar el modelo como paso previo al despliegue de cualquier `SKILL.md` en un repositorio de herramientas. Si la probabilidad de la clase maliciosa supera un umbral configurable, el pipeline bloquea el merge y notifica al equipo de seguridad.
- Escaneo de repositorios de terceros: procesar en lote los ficheros de definicion de skills descargados de registros publicos o de proveedores externos antes de incorporarlos a un agente en produccion, con el objetivo de detectar payloads inyectados.
- Moderacion de contribuciones en marketplaces de skills: clasificar las propuestas enviadas por la comunidad y marcar automaticamente las sospechosas para revision humana, reduciendo la carga de revision manual.
- Filtrado en tiempo de carga del agente: ejecutar el clasificador cuando el agente carga una skill en memoria, de modo que una skill manipulada en disco o en transito no llegue a ejecutarse.
- Analisis forense y respuesta a incidentes: clasificar rapidamente los ficheros de skills presentes en un sistema comprometido para priorizar la investigacion de los que presentan mayor probabilidad de ser maliciosos.
- Educacion y formacion en seguridad de agentes: usar el modelo como ejemplo didactico de deteccion de prompt injection, ya que el autor lo publica como prototipo academico y su licencia Apache 2.0 permite reutilizarlo en materiales docentes.
- Investigacion en defensas para LLM: servir como baseline ligero frente al que comparar tecnicas mas complejas (jueces generativos, clasificadores mas grandes) en experimentos academicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| MaliciousSkillBench (primary, test) | Accuracy | 0,9360 |
| MaliciousSkillBench (primary, test) | Matthews Correlation Coefficient (MCC) | 0,8287 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,6 GB de pesos mas overhead de activaciones; en FP16, alrededor de 0,3 GB; en cuantizacion de 8 bits, en torno a 0,15 GB. Cifras orientativas calculadas a partir del numero de parametros, no publicadas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una T4, L4, RTX 3060 o superior ofrece margen holgado. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` con PyTorch (documentado por el autor), `text-embeddings-inference` (etiqueta `text-embeddings-inference` en el repo), endpoints compatibles (etiqueta `endpoints_compatible`), y despliegue estandar via vLLM, TGI o servicios gestionados de inferencia. Tambien es viable exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera latencia de decenas de milisegundos por secuencia en GPU consumer, pero es una estimacion no confirmada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo se apoya en `answerdotai/ModernBERT-base` (149 M de parametros, contexto de 8192 tokens, licencia Apache 2.0), que actua como base y comparte arquitectura; cualquier comparacion de rendimiento frente a otros detectores de prompt injection requeriria ejecutar los mismos benchmarks sobre `MaliciousSkillBench`, algo que el autor no documenta.

## Limitaciones y advertencias

- Prototipo academico: el propio autor lo describe como prototipo de ensenanza (ISOM5160), no como control de seguridad autonomo para produccion. No debe ser el unico mecanismo de defensa.
- Resultados no verificados: las metricas del model-index tienen `verified: false`; no han sido reproducidas de forma independiente.
- Solo ingles: el modelo esta entrenado y evaluado unicamente en ingles, por lo que su rendimiento en skills redactadas en castellano u otros idiomas no esta caracterizado y probablemente sea inferior.
- Contexto efectivo limitado: aunque la arquitectura soporta 8192 tokens, el entrenamiento y la evaluacion se hicieron a 1024, de modo que el rendimiento con secuencias mas largas no esta validado.
- Riesgo de falsos negativos y positivos: como todo clasificador, puede dejar pasar inyecciones ofuscadas o novedosas y bloquear skills benignas que contengan patrones linguisticos similares a ataques.
- Sesgos del dataset: el comportamiento depende de la distribucion de `MaliciousSkillBench`; skills maliciosas con tecnicas no representadas en ese corpus pueden escapar a la deteccion.
- Sin capacidades generativas ni de razonamiento: no puede explicar sus decisiones ni generar justificaciones; solo devuelve probabilidades.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no impone restricciones especificas adicionales, pero conviene revisar la licencia del modelo base y del dataset.
- Sin garantia de mantenimiento: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/francisjump/skill-injection-detection_finetuned_model_1.0
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset: https://huggingface.co/datasets/ProtectSkills/MaliciousSkillBench
- Paper de ModernBERT (referencia de la arquitectura base): no disponible en la informacion proporcionada.
