# BotHEX/bothex-gpt-1

## Resumen

BotHEX GPT-1 es un modelo de lenguaje causal de tipo GPT-2 con 406.106.112 parámetros reales (etiquetado como "400M" por su autor), entrenado desde cero por Hekima Benjamin Yilika (Hebyl), de HEX-Robotics (Tanzania). El modelo se distribuye en formato safetensors bajo la librería transformers y está pensado como ejercicio de aprendizaje del funcionamiento de los LLM, no como un modelo de producción.

El modelo se ha entrenado con 9,17 GB de texto en inglés extraído de internet (278.295 líneas según la model card) y, de forma destacada, con 7,13 MB de datos personalizados para inculcarle una identidad concreta: que se identifique como BotHEX y atribuya su creación a Hekima Benjamin Yilika. Esta técnica de "identity training" es el rasgo diferencial del proyecto frente a otros modelos pequeños.

Por su tamaño, contexto y volumen de entrenamiento, BotHEX GPT-1 se sitúa en la categoría de modelos experimentales de juguete o educativos. Es relevante como ejemplo documentado de entrenamiento desde cero en un entorno con recursos limitados y como caso de estudio de inyección de identidad mediante fine-tuning, pero no compite en capacidades generales con modelos pequeños consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (según tag `gpt2`; detalles no disponibles) |
| Parametros totales | 406.106.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; sin GGUF publicado) |
| Idiomas soportados | Inglés únicamente (según la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `gpt2` y lo describe como un modelo de lenguaje causal, lo que apunta a una arquitectura transformer decoder-only con atención causal estándar. No se especifican el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto. Con 406 millones de parámetros, el tamaño es coherente con una variante pequeña de la familia GPT-2 (el GPT-2 medium tiene 355M), aunque la configuración exacta no está publicada.

El entrenamiento se realizó desde cero con 9,17 GB de texto en inglés obtenido de internet, lo que equivale aproximadamente a entre 2.000 y 2.500 millones de tokens si se asume una ratio típica de 4 bytes por token (estimación propia, no confirmada por el autor). A esto se añaden 7,13 MB de datos personalizados para enseñar al modelo su identidad (nombre y creador). No se documenta el uso de RLHF, DPO ni ninguna técnica de alineación adicional, ni innovaciones como decodificación especulativa o atención lineal. El autor reconoce explícitamente que el inglés del modelo "todavía es débil".

## Capacidades

- Generación de texto en inglés: continuación de texto y respuestas básicas de conversación.
- Identidad propia: el modelo está entrenado para identificarse como BotHEX y atribuir su creación a Hekima Benjamin Yilika (Hebyl).
- Capacidades multilingües: limitadas al inglés; la model card indica explícitamente que no incluye suajili en esta versión.
- Tool calling / function calling: no documentado; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; improbable dado el tamaño y los datos de entrenamiento.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Razonamiento avanzado, código y matemáticas: no documentados; el autor describe el modelo como "todavía aprendiendo".

## Casos de uso

- Demostración educativa de entrenamiento de LLM: sirve para ilustrar el pipeline completo (tokenización, entrenamiento causal, publicación en Hugging Face y demo en Spaces) en charlas, cursos o talleres sobre fundamentos de modelos de lenguaje.
- Experimentos de inyección de identidad: el conjunto de 7,13 MB de datos de identidad permite estudiar cómo un fine-tuning pequeño modifica el comportamiento autorreferencial de un modelo, comparándolo con la versión base.
- Pruebas de integración con transformers: al ser un checkpoint estándar de la librería, es útil para validar pipelines de carga, inferencia y despliegue con modelos de menos de 500M de parámetros.
- Chatbot de demostración en Hugging Face Spaces: el propio autor mantiene una demo pública, de modo que el modelo puede usarse como ejemplo de despliegue de bajo coste en CPU.
- Referencia para proyectos de IA en contextos con recursos limitados: documenta un caso real de entrenamiento desde cero fuera de los grandes laboratorios, útil para iniciativas de formación y divulgación.
- Generación de texto creativo breve en inglés: continuaciones de párrafos, eslóganes o textos cortos donde la coherencia exigida es baja y se acepta un estilo simple.
- Base para fine-tuning experimental: al ser pequeño, puede ajustarse en una sola GPU de consumo para tareas de clasificación o generación muy específicas, aunque sin garantías de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB (406M parámetros × 4 bytes), coherente con el tamaño del repo (1,6 GB).
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB, más el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en RTX 3060, RTX 4060, T4, L4 y superiores. También es viable en CPU para inferencia interactiva.
- GPU de consumo: sí, cabe en prácticamente cualquier GPU de consumo moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (librería indicada en la model card) y Hugging Face Spaces; no hay pesos GGUF publicados, por lo que llama.cpp u Ollama requerirían conversión previa.
- Latencia y throughput: no disponibles; para un modelo de este tamaño en GPU moderna se espera un throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| BotHEX GPT-1 | 406M | No disponible | No disponible | Hugging Face (27 descargas) | Entrenado desde cero, inglés, identidad inyectada |
| GPT-2 medium | 355M | 1.024 tokens | MIT (pesos OpenAI) | Hugging Face, muy extendido | Entrenado con WebText, ecosistema maduro |
| GPT-2 large | 774M | 1.024 tokens | MIT (pesos OpenAI) | Hugging Face, muy extendido | Mayor capacidad, mismo contexto |
| SmolLM-135M / 360M | 135M / 360M | 2.048 tokens | Apache 2.0 | Hugging Face | Entrenados con datasets curados de billones de tokens |

La comparación cualitativa es desfavorable para BotHEX GPT-1 en volumen de entrenamiento (9,17 GB frente a billones de tokens en SmolLM), licencia (no declarada frente a MIT o Apache 2.0) y documentación técnica. Su interés es principalmente educativo y como caso de estudio de identidad.

## Limitaciones y advertencias

- Calidad del inglés limitada: el propio autor reconoce que el modelo "todavía es débil" en inglés.
- Volumen de entrenamiento reducido: 9,17 GB de texto están muy por debajo de lo habitual en modelos de este tamaño, lo que aumenta la incoherencia y las alucinaciones.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Contexto desconocido: no se publica la longitud de contexto, lo que dificulta planificar conversaciones multi-turno.
- Solo inglés: no soporta castellano ni suajili, según la model card.
- Riesgo elevado de alucinación y de respuestas factualmente incorrectas por el escaso corpus y la ausencia de alineación documentada.
- Sesgos: no se documenta ningún análisis de sesgos; al entrenarse con texto de internet sin filtrado descrito, es probable que herede sesgos del corpus.
- Sin garantías de producción: no hay benchmarks, ni evaluación de seguridad, ni soporte del autor más allá de la demo pública.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BotHEX/bothex-gpt-1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/BotHEX/Bothex-Demo
