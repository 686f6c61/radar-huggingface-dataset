# Launchmetrics/Prometheus-industry-gemma4-26B-A4B-GSPO-v9

## Resumen

Prometheus-industry-gemma4-26B-A4B-GSPO-v9 es un ajuste fino (finetune) del modelo Launchmetrics/Prometheus-industry-gemma4-26B-A4B-TEST, desarrollado por Launchmetrics, empresa especializada en herramientas de medición de rendimiento de marca para los sectores de moda, lifestyle y belleza. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a tareas de generación de texto e imagen-texto a texto (pipeline image-text-to-text), lo que sugiere capacidades multimodales heredadas de la familia Gemma 4.

El nombre del modelo indica una arquitectura Gemma 4 con mezcla de expertos (MoE), con aproximadamente 26.000 millones de parámetros totales y unos 4.000 millones de parámetros activos por token (sufijo A4B). El recuento real de parámetros en los pesos safetensors es de 25.805.933.872, lo que confirma el orden de magnitud de 26B. El modelo se entrenó con Unsloth, según indica la propia model card, lo que permitió un entrenamiento aproximadamente 2 veces más rápido.

La información pública disponible es muy limitada: la model card es una plantilla genérica de subida de modelo ajustado, sin detalles sobre datos de entrenamiento, benchmarks ni composición del dataset. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 9 de diciembre de 2026. La relevancia principal radica en su carácter de modelo especializado del sector moda/lifestyle, aunque la ausencia de documentación técnica limita su evaluación rigurosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 con mezcla de expertos (MoE), según nomenclatura del modelo; no confirmado en documentación |
| Parametros totales | 25.805.933.872 (≈25,8B) |
| Parametros activos | ≈4B (según sufijo A4B; no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; compatible con TGI y transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada es Gemma 4, la familia de modelos de Google, en una variante con mezcla de expertos (MoE) de aproximadamente 26B parámetros totales y unos 4B activos. El pipeline declarado es image-text-to-text, lo que indica que el modelo conserva la torre de visión de la familia Gemma 4 y puede procesar entradas multimodales. No obstante, la model card no aporta detalles sobre la configuración exacta de expertos, el número de capas, la dimensión oculta ni el mecanismo de enrutamiento.

El entrenamiento se realizó mediante ajuste fino supervisado (el sufijo GSPO podría referirse a un método de optimización tipo Group Sequence Policy Optimization, aunque no se confirma en la documentación) sobre el modelo base Prometheus-industry-gemma4-26B-A4B-TEST, también de Launchmetrics. La model card indica que se usó Unsloth para acelerar el entrenamiento. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo está etiquetado como "conversational" y "endpoints_compatible", lo que sugiere un ajuste orientado a diálogo y despliegue en endpoints de inferencia.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" y el pipeline text-generation.
- Procesamiento de imagen y texto (image-text-to-text), lo que permite tareas de descripción de imágenes, respuesta a preguntas visuales y generación condicionada por imagen.
- Ajuste específico para el sector industria/moda/lifestyle, según el nombre "Prometheus-industry" y la actividad de Launchmetrics.
- Compatibilidad con Text Generation Inference (TGI) y transformers, lo que facilita su despliegue en infraestructura estándar.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Análisis de imágenes de campañas de moda: el modelo puede recibir una imagen de producto o editorial y generar descripciones textuales, etiquetas o resúmenes, aprovechando su pipeline image-text-to-text para clasificar y documentar activos visuales de marca.
- Medición de rendimiento de marca asistida: dado el origen de Launchmetrics, el modelo puede integrarse en flujos de análisis de menciones, cobertura mediática y sentimiento, generando resúmenes en inglés de los datos recopilados por la plataforma.
- Generación de informes de industria: el modelo puede redactar borradores de informes sobre tendencias de moda y lifestyle a partir de datos estructurados, gracias a su ajuste específico de dominio y su naturaleza conversacional.
- Asistencia en atención al cliente del sector: con su formato conversacional, puede gestionar diálogos multi-turno en inglés para consultas sobre productos o servicios de moda, aunque la longitud de contexto no está documentada.
- Descripción automática de catálogo visual: para equipos de e-commerce, el modelo puede generar metadatos y descripciones de producto a partir de imágenes, reduciendo el trabajo manual de catalogación.
- Prototipado de aplicaciones multimodales: al estar en safetensors y ser compatible con transformers y TGI, sirve como base para experimentar con modelos Gemma 4 MoE ajustados en entornos de investigación aplicada al sector moda.
- Clasificación y etiquetado de contenido visual de marca: el modelo puede asistir en la categorización de imágenes de eventos, pasarelas o campañas, apoyando flujos de DAM (gestión de activos digitales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 52 GB solo para pesos (25,8B × 2 bytes), más overhead de activaciones y caché KV; requiere GPUs de 80 GB (A100, H100) para funcionar con comodidad.
- Cuantización a 8 bits: aproximadamente 26 GB de pesos, viable en una RTX 4090 (24 GB) solo con cuantizaciones más agresivas o con offloading parcial.
- Cuantización a 4 bits: aproximadamente 13-15 GB de pesos, lo que permitiría su ejecución en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080, siempre que existan pesos GGUF/AWQ disponibles (no confirmados en el repo).
- Al ser un modelo MoE con ~4B parámetros activos, el throughput por token puede ser favorable en comparación con un modelo denso de 26B, aunque el requisito de memoria para cargar todos los expertos sigue siendo el de 26B.
- Opciones de despliegue: Text Generation Inference (TGI, etiqueta endpoints_compatible), transformers, y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no disponibles en el repo).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Prometheus-industry-gemma4-26B-A4B-GSPO-v9 | ≈25,8B totales / ≈4B activos | no disponible | Apache 2.0 | Sí (image-text-to-text) | Hugging Face, 0 descargas |
| Gemma 4 26B A4B (base de Google) | ≈26B totales / ≈4B activos | no disponible | Gemma license (no Apache) | Sí | Hugging Face, amplia adopción |
| Modelos densos de ~27B (p. ej. familia Gemma 2 27B) | ≈27B | 8K-128K según variante | Gemma license | No en todas las variantes | Hugging Face |

La comparativa se limita a la familia de origen, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas específicas del sector moda. La principal diferencia frente al modelo base de Google es la licencia Apache 2.0 (más permisiva) y el ajuste de dominio, a costa de una documentación técnica prácticamente inexistente.

## Limitaciones y advertencias

- Documentación insuficiente: la model card es una plantilla genérica sin datos de entrenamiento, benchmarks ni composición del dataset, lo que impide evaluar su calidad de forma rigurosa.
- Riesgo de alucinación: al ser un ajuste fino sin datos publicados sobre alineación (RLHF/DPO), no hay garantías documentadas sobre la tasa de alucinación en producción.
- Sesgos conocidos: no disponibles; no se documenta ningún análisis de sesgo.
- Limitación de idioma: el modelo está etiquetado únicamente para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto desconocida: no se especifica la ventana de contexto, lo que impide planificar casos de uso con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Gemma 4 de Google puede tener condiciones adicionales que el autor no detalla; conviene verificar la cadena de licencias.
- Madurez: 0 descargas y 0 likes, creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación por la comunidad.
- Especialización de dominio: su ajuste para el sector moda/lifestyle puede degradar su rendimiento en tareas generales fuera de ese ámbito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Launchmetrics/Prometheus-industry-gemma4-26B-A4B-GSPO-v9
- Modelo base: https://huggingface.co/Launchmetrics/Prometheus-industry-gemma4-26B-A4B-TEST
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- Launchmetrics (sitio corporativo): https://www.launchmetrics.com/
- Launchmetrics (sobre la empresa): https://www.launchmetrics.com/about-launchmetrics
