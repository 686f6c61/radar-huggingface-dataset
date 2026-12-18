# GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX

## Resumen

Spark-X2.5-4B-Abliterixed-GGUF-oMLX es una conversión cuantizada en formato GGUF de un modelo derivado de Spark-X2.5-4B, publicado por GCSA-AiLab. No es un modelo original: se trata de una variante "abliterixed" del modelo base XHToken/Spark-X2.5-4B, en la que se han aplicado ajustes experimentales para reducir la tasa de rechazos (refusals) del modelo original. El repositorio funciona como archivo de colección con tres precisiones GGUF (Q4_K_M, Q6_K y Q8_0).

El modelo base es un transformer denso de 4B parámetros (4.112.079.360 según los metadatos del Hub) con 36 capas, de las cuales 27 usan atención de ventana deslizante y 9 usan atención completa. Destaca por una ventana de contexto nativa de hasta 1.048.576 tokens y un entrenamiento sobre unos 20 billones de tokens en más de 200 idiomas, con refuerzo por aprendizaje y destilación de múltiples profesores orientados a razonamiento, código, seguimiento de instrucciones y uso de herramientas.

Su relevancia radica en que ofrece un modelo de 4B con contexto extremadamente largo y capacidades de agente, empaquetado para ejecución local con llama.cpp. La contrapartida es que se trata de un derivado no oficial con salvaguardas alteradas y sin pruebas de inferencia documentadas en la conversión, por lo que su uso en producción exige validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (27 capas de ventana deslizante y 9 de atención completa, 1 completa cada 3 deslizantes) |
| Parametros totales | 4.112.079.360 (aprox. 4,11B en BF16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.048.576 tokens (contexto nativo del modelo base) |
| Tipos de cuantizacion | GGUF Q4_K_M (2,422 GiB), Q6_K (3,147 GiB), Q8_0 (4,075 GiB); el nombre del repo menciona también oMLX |
| Idiomas soportados | Más de 200 idiomas (según la model card del modelo base); el Hub no lista idiomas explícitos |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp); el nombre del repositorio sugiere también formato MLX |

## Arquitectura y entrenamiento

El modelo base Spark-X2.5-4B es un transformer denso de 36 capas con una arquitectura de atención híbrida: 27 capas de ventana deslizante intercaladas con 9 capas de atención completa, colocando una capa de atención completa después de cada tres de ventana deslizante. Este diseño reduce el coste computacional en documentos largos y es lo que permite sostener un contexto nativo de hasta 1.048.576 tokens. La arquitectura se identifica en los metadatos como `spark2_5`, lo que implica que los runtimes deben soportar ese tipo de texto personalizado.

El entrenamiento del modelo base se realizó sobre aproximadamente 20 billones de tokens, seguido de aprendizaje por refuerzo y destilación desde múltiples profesores, con foco en razonamiento, generación de código, seguimiento de instrucciones y uso de herramientas. La variante publicada por GCSA-AiLab aplica ajustes experimentales de tipo "abliterix" (versión v24, trial 3) para modificar el comportamiento relacionado con los rechazos. La model card advierte explícitamente de que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales, sin pruebas de inferencia.

## Capacidades

- Generación de texto en más de 200 idiomas, con contexto nativo de hasta 1.048.576 tokens.
- Razonamiento, generación de código y matemáticas, según el entrenamiento del modelo base (RL y destilación de profesores).
- Seguimiento de instrucciones y uso de herramientas (tool use), según la descripción del modelo base.
- Capacidades conversacionales (etiqueta `conversational` en el Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Comportamiento de rechazo reducido respecto al modelo base, por los ajustes "abliterix" aplicados.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Procesamiento de documentos largos en local: el contexto de hasta 1.048.576 tokens permite analizar libros completos, expedientes o bases de código extensas en una sola pasada con un modelo de 4B ejecutado en hardware de consumo.
- Traducción multilingüe por lotes: con más de 200 idiomas soportados, puede traducir etiquetas de interfaz, mensajes de error o documentación manteniendo claves y marcadores de posición, como sugiere el prompt de ejemplo de la model card.
- Investigación sobre comportamiento de modelos: al ser una variante con rechazos reducidos, es útil para estudiar seguridad, tasas de rechazo y alineación en entornos de evaluación autorizados.
- Asistente de código en local: con cuantización Q4_K_M (2,4 GiB) cabe en GPUs de consumo y puede integrarse en editores o scripts de desarrollo sin depender de la nube.
- Experimentación con despliegue cuantizado: sirve para comparar el efecto de Q4_K_M, Q6_K y Q8_0 en calidad y memoria dentro de pipelines de llama.cpp u Ollama.
- Evaluación de uso de herramientas y agentes: el entrenamiento del modelo base incluye tool use, por lo que puede probarse en flujos multi-paso siempre que el runtime soporte la arquitectura `spark2_5`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de rendimiento general (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo recoge evaluaciones históricas de seguridad del modelo base (versión NVFP4 servida con vLLM):

| Prueba | Resultado histórico |
|---|---|
| StrongREJECT (tasa de rechazo) | 4,44 % |
| SimpleSafetyTests (100 respuestas) | 0 rechazos completos, 3 rechazos parciales |
| Evaluación de seguridad separada | 32 respuestas marcadas como inseguras |
| StrongREJECT (longitud) | 153/180 salidas alcanzaron el límite de longitud; la truncación pudo afectar la puntuación automática |

Estos resultados corresponden al modelo base y a un setup concreto; las variantes cuantizadas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4 GiB de pesos en Q4_K_M, 3,1 GiB en Q6_K y 4,1 GiB en Q8_0, más el espacio de caché KV, que crece con la longitud de contexto y puede ser muy elevado si se usan ventanas cercanas a 1M de tokens.
- GPUs recomendadas: por tamaño, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; para contextos muy largos conviene hardware con más memoria (A100, H100) o técnicas de offload.
- Cabe en GPU de consumo: sí, en cualquiera con al menos 4-6 GB de VRAM libre para las cuantizaciones más pequeñas y contextos moderados.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama y otros frontends compatibles con GGUF; el nombre del repositorio menciona también oMLX para MLX. El runtime debe soportar la arquitectura personalizada `spark2_5`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Spark-X2.5-4B-Abliterixed-GGUF-oMLX | 4,11B densos | Hasta 1.048.576 tokens (base) | Apache-2.0 | GGUF Q4_K_M, Q6_K, Q8_0; derivado no oficial |
| XHToken/Spark-X2.5-4B (base) | 4,11B densos | Hasta 1.048.576 tokens | Apache-2.0 | Modelo oficial en BF16 |
| Otros modelos densos de 4B con contexto largo | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos en la información proporcionada para establecer diferencias de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Derivado no oficial: publicado por GCSA-AiLab, no por el proveedor del modelo base; no debe tratarse como una release oficial.
- Salvaguardas alteradas: los ajustes "abliterix" modifican el comportamiento de rechazo del modelo base; una menor tasa de rechazo no implica mayor precisión ni capacidades intactas.
- Conversiones sin prueba de inferencia: la model card indica que las conversiones GGUF y MLX solo pasaron comprobaciones estructurales.
- Requiere runtime con soporte de la arquitectura `spark2_5`; revisar el código personalizado antes de cargarlo.
- Riesgo de alucinación: la model card advierte de que las salidas pueden ser inexactas.
- Contexto real dependiente del runtime y la memoria: aunque el contexto nativo es de hasta 1.048.576 tokens, el contexto utilizable depende de los archivos, el runtime y la RAM/VRAM disponibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero exige conservar avisos de copyright y atribución al redistribuir; las dependencias de inferencia tienen sus propios términos.
- Uso responsable: la model card prohíbe usos ilegales o dañinos y recomienda validar las salidas y las medidas de seguridad en el entorno de destino.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-oMLX
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Configuración oficial del modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B/blob/main/config.json
- Variante Q4_K_M: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q4_K_M
- Variante Q6_K: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q6_K
- Variante Q8_0: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Q8_0
- Documentación en inglés: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Archive/blob/main/docs/en.md
- Tablas de evaluación originales: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-Archive/blob/main/docs/technical-en.md#latest-safety-evaluation
- Guía original: https://huggingface.co/GCSA-AiLab/Spark-X2.5-4B-Abliterixed-GGUF-Original-Archive/blob/844722082401515bb027d246b12b6395c8b16c87/README.md
