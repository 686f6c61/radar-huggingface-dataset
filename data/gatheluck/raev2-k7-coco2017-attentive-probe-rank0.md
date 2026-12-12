# gatheluck/raev2-k7-coco2017-attentive-probe-rank0

## Resumen

RAEv2 K7 con características de DINOv3-L sobre COCO 2017 es un conjunto de sondas atentas (attentive probes) para detección de objetos, entrenadas por el equipo Vision Model Baselines del usuario gatheluck. No se trata de un modelo generativo ni de un modelo de lenguaje, sino de un cabezal de detección entrenado sobre un codificador congelado DINOv3-L (ViT-L/16). El repositorio publica únicamente los pesos entrenados del detector, no el codificador, que debe obtenerse por separado.

La propuesta técnica consiste en leer características de siete capas del codificador (índices 11, 13, 15, 17, 19, 21 y 23, contando desde cero) y promediarlas, añadiendo además la media espacial de la capa 23. Sobre esa representación se entrena un detector completo con pirámide de características, red de propuesta de regiones (RPN) y cabezales de región de interés. Ni el decodificador RAEv2 ni el transformer de difusión intervienen en este pipeline.

El resultado son tres sondas (semillas 0, 1 y 2) con un Box AP entre 40,92 y 41,89 en la escala 0–100 sobre umbrales de IoU de 0,50 a 0,95. Es relevante como referencia reproducible para investigación en detección de objetos con codificadores congelados de gran tamaño, aunque su naturaleza de artefacto de investigación limita el uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sondas atentas sobre codificador DINOv3-L (ViT-L/16) congelado; detector con FPN, RPN y cabezales ROI |
| Parametros totales | No disponible (solo se publican los pesos entrenados de la sonda; el codificador es externo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | DINOv3 License (license_name: dinov3, license: other) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,2 GB |
| Entradas | Imágenes (detección de objetos) |
| Salidas | Cajas, puntuaciones y etiquetas |
| Epocas de entrenamiento | 12 |
| Semillas publicadas | 3 (0, 1, 2) |

## Arquitectura y entrenamiento

El sistema parte de un codificador DINOv3-L congelado (facebook/dinov3-vitl16-pretrain-lvd1689m), un ViT-L/16. La lectura K7 extrae las características de parches de las capas 11, 13, 15, 17, 19, 21 y 23 (indexadas desde cero), las promedia y añade la media espacial de la capa 23. Sobre esta representación se entrena una sonda atenta que incluye un adaptador espacial entrenable, una pirámide de características, una RPN y cabezales ROI para clasificación y regresión de cajas.

El entrenamiento se realizó durante 12 épocas sobre COCO 2017 en un entorno de ocho procesos; cada archivo publicado contiene los parámetros guardados por el rango 0. El repositorio incluye un `task_config.json` con los hashes de la base, las claves entrenables y las sumas de comprobación de los archivos, además de un `LICENSE` y un `NOTICE` que remiten a la licencia DINOv3 de Meta. No se especifican en la información disponible el número de tokens de imagen, la composición exacta del dataset ni si se aplicaron técnicas de aumento más allá de lo estándar en COCO.

## Capacidades

- Detección de objetos sobre imágenes en formato COCO: produce cajas delimitadoras, puntuaciones de confianza y etiquetas de clase.
- Lectura de características de múltiples capas de un codificador congelado (K7) con agregación por promedio y media espacial.
- Adaptación espacial entrenable que ajusta las características del codificador a la tarea de detección.
- Propuesta de regiones mediante RPN y refinamiento con cabezales ROI.
- Evaluación de Box AP en la escala 0–100 sobre IoU 0,50–0,95.
- Reproducibilidad mediante tres semillas independientes con pesos separados.
- Verificación de exportación: se comprobó que las sondas exportadas y las originales producen cajas, puntuaciones y etiquetas idénticas en el mismo orden.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en detección con codificadores congelados: sirve como línea base reproducible para comparar estrategias de lectura de características (K7 frente a otras agregaciones) sin reentrenar el codificador.
- Evaluación de sondas atentas frente a fine-tuning completo: permite medir cuánto rendimiento se obtiene entrenando solo el cabezal sobre DINOv3-L, con Box AP de referencia en torno a 41.
- Estudio de variabilidad entre semillas: las tres semillas publicadas (41,13 / 40,92 / 41,89 Box AP) permiten analizar la estabilidad del entrenamiento y la sensibilidad a la inicialización.
- Prototipado de pipelines de detección en entornos con recursos limitados de entrenamiento: al mantener el codificador congelado, solo se entrena la sonda, lo que reduce el coste computacional del ajuste.
- Auditoría de exportación de pesos: el `task_config.json` y la comprobación de claves entrenables facilitan validar la integridad de los artefactos en un flujo de MLOps.
- Docencia y experimentación sobre detección de objetos: el tamaño reducido del repositorio (0,2 GB) y la separación clara entre codificador y sonda lo hacen adecuado para prácticas guiadas.
- Base para comparativas internas de detectores: puede emplearse como referencia en evaluaciones propias sobre COCO 2017 con el mismo protocolo de métricas.

## Benchmarks y rendimiento

Resultados publicados por el autor (Box AP en escala 0–100, IoU 0,50–0,95, COCO 2017):

| Semilla | Box AP |
|---:|---:|
| 0 | 41,134286 |
| 1 | 40,918482 |
| 2 | 41,889751 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas directas con otros detectores. La comprobación de exportación se realizó con tres imágenes reales por semilla y no repitió el benchmark completo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del codificador DINOv3-L (ViT-L/16) que se carga por separado y de la resolución de entrada.
- GPU recomendadas: no disponible. El codificador ViT-L es relativamente exigente; se requiere una GPU con memoria suficiente para el codificador congelado más el detector.
- ¿Cabe en GPU de consumo? No disponible. El repositorio de la sonda ocupa 0,2 GB, pero el codificador externo condiciona el requisito real.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; son herramientas orientadas a modelos de lenguaje y no aplican directamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, la sonda se apoya en DINOv3-L, un codificador ViT-L/16; otras líneas base de detección con codificadores congelados podrían compararse, pero no se aportan cifras que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Box AP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAEv2 K7 (este) | No disponible (sonda sobre DINOv3-L) | No aplica | 40,92–41,89 | DINOv3 License | Pesos de sonda en HF; codificador aparte |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso fuera de visión por computador es inadecuado.
- El repositorio solo contiene los pesos de la sonda; el codificador DINOv3-L debe obtenerse por separado y su licencia es independiente.
- La licencia es DINOv3 License (license: other), no una licencia de código abierto estándar; es imprescindible revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial.
- El benchmark se limita a COCO 2017; el rendimiento en otros dominios (imágenes médicas, satelitales, industriales) no está validado.
- Solo se publican tres semillas y una verificación de exportación con tres imágenes por semilla; no hay una evaluación exhaustiva de robustez.
- No se documentan sesgos, pero al entrenar sobre COCO 2017 hereda los sesgos de anotación y cobertura de clases de ese dataset.
- Riesgo de falsos positivos y negativos inherente a cualquier detector; las puntuaciones de confianza deben calibrarse para el dominio de despliegue.
- No se especifican requisitos de hardware, latencia ni throughput, lo que dificulta planificar un despliegue en producción.
- El número de descargas y likes es cero en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/raev2-k7-coco2017-attentive-probe-rank0
- Codificador DINOv3-L: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Página del proyecto: https://gatheluck.github.io/VisionModelBaselines/
- Configuración de la tarea: task_config.json (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)
- Aviso legal: NOTICE (incluido en el repositorio)
