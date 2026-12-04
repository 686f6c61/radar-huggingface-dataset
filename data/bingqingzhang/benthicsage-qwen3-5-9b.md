# bingqingzhang/BenthicSage-Qwen3.5-9B

## Resumen

BenthicSage Qwen3.5-9B es un ajuste fino del modelo vision-lenguaje Qwen/Qwen3.5-9B, desarrollado por bingqingzhang, especializado en la interpretación de imágenes bentónicas (fondos marinos) bajo el esquema de clasificación CATAMI v1.4. El modelo resuelve seis tareas de comprensión de imagen vinculadas a la ecología de arrecifes de coral: etiquetado de puntos, clasificación de hábitat, detección de presencia, localización y conteo, evaluación del estado de corales e identificación de género de coral mediante preguntas y respuestas.

El ajuste se realizó mediante LoRA sobre el split de entrenamiento de Benthic-VLBench (42.526 peticiones), y se distribuyen los pesos fusionados en bf16. Con 9.409.813.744 parámetros, el modelo parte de una arquitectura transformer multimodal de la familia Qwen3.5 y hereda su ventana de contexto, aunque el ajuste se entrenó con secuencias de hasta 10.240 tokens e imágenes reducidas a un máximo de 524.288 píxeles.

Su relevancia radica en que ofrece una alternativa de código abierto (licencia Apache-2.0) para automatizar el análisis de transectos de vídeo e imagen en monitorización de arrecifes, una tarea tradicionalmente manual y costosa. Los resultados publicados muestran mejoras sustanciales frente al modelo base en zero-shot, especialmente en etiquetado de puntos, hábitat y estado de coral, aunque persisten limitaciones en la granularidad fina y en la localización espacial.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (familia Qwen3.5); ajuste LoRA sobre capas lineales del modelo de lenguaje y del codificador visual, proyector congelado |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó secuencias de hasta 10.240 tokens y el ejemplo de servicio con vLLM fija `--max-model-len 20480` |
| Tipos de cuantizacion | no disponible (se distribuyen pesos bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen/Qwen3.5-9B, un transformer multimodal que procesa entradas de imagen y texto. El ajuste se aplicó con LoRA de rango 16, alpha 32 y dropout 0,05 sobre todas las capas lineales del modelo de lenguaje y del codificador visual, manteniendo congelado el proyector que conecta ambas modalidades. El entrenamiento se ejecutó con LLaMA-Factory durante 3 épocas, con tasa de aprendizaje 1e-4, schedule coseno, 3% de warm-up, batch global de 32 sobre 2 GPUs, precisión bf16 y semilla 42.

Los datos de entrenamiento provienen del split de entrenamiento de Benthic-VLBench, con 42.526 peticiones que incluyen solicitudes de etiquetado de puntos y solicitudes agrupadas de múltiples preguntas. Las imágenes se redujeron a un máximo de 524.288 píxeles y las secuencias se limitaron a 10.240 tokens, con el modo de razonamiento (thinking) desactivado. No se documentan en la información disponible detalles sobre composición exacta del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales más allá del propio ajuste LoRA.

## Capacidades

- Comprensión de imágenes submarinas y generación de respuestas textuales o JSON estructurado sobre su contenido.
- Etiquetado de puntos bentónicos según los niveles mayor y fino del esquema CATAMI v1.4.
- Clasificación de hábitat bentónico a partir de la imagen.
- Detección de presencia de categorías CATAMI (por ejemplo, corales pétreos) con salida booleana en JSON.
- Localización y conteo de instancias (cajas delimitadoras y recuento) con métricas de F1 a IoU 0,5 y MAE de conteo.
- Evaluación del estado y la forma de corales.
- Preguntas y respuestas sobre género de coral.
- Conversación de un solo turno de usuario con la imagen primero y el texto de la petición después; decodificación greedy y thinking desactivado en el uso recomendado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el uso documentado es de un único turno.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Monitorización de arrecifes de coral: el modelo permite etiquetar puntos de transectos de imagen y clasificar hábitat bentónico de forma automática, sustituyendo parte del trabajo manual de anotación y aprovechando su accuracy de 0,818 en hábitat y 0,792 en etiquetado de puntos a nivel mayor.
- Detección de presencia de corales pétreos: con una balanced accuracy de 0,860, puede usarse para filtrar imágenes en las que aparecen categorías CATAMI concretas antes de un análisis más detallado o de una revisión experta.
- Evaluación del estado de salud de corales: con macro-F1 de 0,854 en estado y accuracy de 0,873 en forma, resulta adecuado para triajes preliminares de blanqueamiento o daño en campañas de campo.
- Identificación asistida de género de coral: con accuracy de 0,701 en género, puede servir como primera pasada para prellenar registros taxonómicos que luego valide un biólogo marino.
- Conteo aproximado de organismos: aunque su F1 de localización es bajo (0,303), el MAE de conteo de 0,651 permite estimaciones gruesas de abundancia en imágenes con objetos bien visibles.
- Procesamiento por lotes de archivos de imagen: mediante el script `python -m benthicsage.infer` del repositorio de código se puede ejecutar un split completo, integrándolo en pipelines de análisis de campañas de vídeo e imagen.
- Servicio de inferencia vía API compatible con OpenAI: desplegado con vLLM 0.27.1, puede exponerse como endpoint para que herramientas de anotación o visores de imágenes consulten al modelo en tiempo real.

## Benchmarks y rendimiento

Resultados en el split de test de Benthic-VLBench, con intervalos bootstrap del 95% (10.000 remuestreos). Zero-shot corresponde al modelo base con las mismas peticiones.

| Tarea | Métrica | BenthicSage | Modelo base, zero-shot |
|---|---|---|---|
| Etiquetado de puntos | accuracy, nivel mayor | 0,792 [0,750; 0,828] | 0,000 [0,000; 0,000] |
| Etiquetado de puntos | accuracy, nivel fino | 0,480 [0,404; 0,559] | 0,000 [0,000; 0,000] |
| Etiquetado de puntos | macro-F1, nivel mayor | 0,507 [0,467; 0,543] | 0,000 [0,000; 0,000] |
| Etiquetado de puntos | macro-F1, nivel fino | 0,321 [0,285; 0,352] | 0,000 [0,000; 0,000] |
| Hábitat | accuracy | 0,818 [0,782; 0,852] | 0,006 [0,000; 0,015] |
| Hábitat | macro-F1 | 0,828 [0,786; 0,866] | 0,027 [0,000; 0,069] |
| Presencia | balanced accuracy | 0,860 [0,828; 0,891] | 0,696 [0,661; 0,729] |
| Presencia | macro-F1 | 0,852 [0,795; 0,880] | 0,621 [0,549; 0,670] |
| Localizar y contar | F1 a IoU 0,5 | 0,303 [0,236; 0,381] | 0,225 [0,165; 0,293] |
| Localizar y contar | MAE de conteo (menor es mejor) | 0,651 [0,509; 0,818] | 0,970 [0,776; 1,202] |
| Estado de coral | macro-F1 de estado | 0,854 [0,817; 0,883] | 0,210 [0,180; 0,241] |
| Estado de coral | accuracy de forma | 0,873 [0,822; 0,920] | 0,004 [0,000; 0,015] |
| Coral QA | accuracy de género | 0,701 [0,626; 0,775] | 0,188 [0,126; 0,253] |
| Coral QA | macro-F1 de género | 0,638 [0,539; 0,724] | 0,141 [0,096; 0,184] |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos (tamaño del repositorio), más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para servir con vLLM y contexto amplio; una RTX 4090 (24 GB) puede alojar los pesos bf16 justos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 o GPUs con 24 GB o más en bf16; en GPUs con menos VRAM sería necesaria cuantización, no documentada por el autor.
- Opciones de despliegue: vLLM 0.27.1 es el recomendado por el autor (con `--max-model-len 20480`, `--limit-mm-per-prompt '{"image":1}'` y `--trust-remote-code`); también es compatible con transformers. No se documentan opciones para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BenthicSage Qwen3.5-9B | 9.409.813.744 | no disponible (entrenado a 10.240 tokens) | Vision-lenguaje especializado en benthos y CATAMI | Apache-2.0 | Hugging Face (11 descargas) |
| Qwen/Qwen3.5-9B (modelo base) | 9B aprox. | no disponible | Vision-lenguaje generalista | Apache-2.0 | Hugging Face |
| Alternativas especializadas en ecología marina | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible no permite comparar con otros modelos especializados en clasificación bentónica o en el esquema CATAMI; la única referencia cuantitativa es el modelo base en zero-shot, que obtiene puntuaciones cercanas a cero en la mayoría de tareas específicas.

## Limitaciones y advertencias

- El etiquetado a nivel fino de CATAMI es notablemente más difícil que el de grupos mayores: la accuracy fina queda por debajo de 0,5 y el macro-F1 fino en torno a 0,3.
- La localización espacial es débil: el F1 de cajas a IoU 0,5 se mantiene muy por debajo de las puntuaciones de las demás tareas (0,303).
- Sesgo geográfico: alrededor del 80% de las imágenes de entrenamiento de BenthicNet, que constituyen la mayor parte del conjunto de entrenamiento, provienen de estudios en aguas templadas de Australia; el rendimiento en otras regiones y con imágenes tomadas en condiciones distintas (profundidad, cámara, iluminación) es incierto.
- Se recomienda validar contra etiquetas de expertos locales antes de usar el modelo para monitorización.
- El modelo espera los formatos de petición exactos de Benthic-VLBench; otras formulaciones no han sido probadas.
- Riesgo de alucinación: no se documenta explícitamente en la model card, pero es inherente a los modelos generativos; las salidas JSON estructuradas mitigan parcialmente este riesgo en tareas de presencia.
- Idioma: solo se declara inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero los datos de entrenamiento conservan sus propias licencias (véase la tarjeta del dataset).
- El uso recomendado es de un solo turno de usuario con decodificación greedy y thinking desactivado; no se documenta comportamiento en conversaciones multi-turno ni con modo de razonamiento activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bingqingzhang/BenthicSage-Qwen3.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset Benthic-VLBench: https://huggingface.co/datasets/bingqingzhang/Benthic-VLBench
- Repositorio de código: https://github.com/bingqingzhang/BenthicSage
- Paper: no disponible (la model card contiene un marcador `<PAPER_URL>` sin resolver)
- Cita: no disponible (la model card contiene un marcador `<CITATION>` sin resolver)
