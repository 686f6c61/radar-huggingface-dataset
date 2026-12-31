# Fendrix-Studio/Fridge-AI-Fun-Edition

## Resumen

Fridge AI Fun Edition es una variante de cuantización GGUF Q4 del modelo Qwen2.5-1.5B-Instruct, publicada por Fendrix-Studio (Francia) como proyecto de humor y parodia. El autor la presenta explícitamente como "una IA broma, hecha solo por diversión" y la describe como un chatbot de 1,5B parámetros diseñado para ser "lo más inútil posible", recomendando un modelo alternativo del mismo estudio para usos serios. No se documenta ningún entrenamiento adicional: se trata de una cuantización del modelo base de Alibaba.

Con 1.543.714.304 parámetros en el checkpoint y un repositorio de 3,9 GB, hereda la arquitectura transformer decoder-only y la ventana de contexto de Qwen2.5-1.5B-Instruct (32.768 tokens según la documentación pública de Qwen, no confirmada en la model card). Su relevancia es limitada desde el punto de vista técnico: sirve como ejemplo de publicación de cuantizaciones derivadas en el Hub y como caso de estudio de licencias permisivas (Apache 2.0) aplicadas a material satírico.

La ficha se redacta a partir exclusivamente de los metadatos del Hub y de la model card proporcionada; la mayor parte de los datos de entrenamiento y rendimiento no están documentados, y la propia model card advierte de que sus benchmarks son "científicamente no fiables".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct; no detallada en la model card) |
| Parámetros totales | 1.543.714.304 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (modelo base Qwen2.5-1.5B-Instruct: hasta 32.768 tokens por documentación de Qwen) |
| Tipos de cuantización | GGUF Q4 (indicado por el autor); no se especifica si es Q4_K_M, Q4_0 u otra variante |
| Idiomas soportados | No disponible (el campo de idiomas del Hub está vacío) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

Otros metadatos del Hub: pipeline no disponible, 562 descargas, 2 likes, creado el 6 de diciembre de 2026 y actualizado el 31 de diciembre de 2026.

## Arquitectura y entrenamiento

No se documenta ningún proceso de entrenamiento, ajuste fino, RLHF ni DPO en la información proporcionada. El modelo se declara derivado de `Qwen/Qwen2.5-1.5B-Instruct` mediante el campo `base_model` y el tag `base_model:quantized:Qwen/Qwen2.5-1.5B-Instruct`, lo que indica una conversión de los pesos originales a formato GGUF con cuantización de 4 bits.

La model card no incluye información sobre datos de entrenamiento, número de tokens, composición del dataset ni innovaciones técnicas. El autor etiqueta el proyecto como "humor" y "parody", y afirma que la versión 1.0.6 ("Very Bad Edition") es la más reciente, fechada a 30 de diciembre de 2026. La única indicación sobre el proceso técnico es el uso de LM Studio como vía principal de carga del modelo, lo que confirma el formato GGUF pero no aporta detalles adicionales.

## Capacidades

- Generación de texto conversacional: al derivar de Qwen2.5-1.5B-Instruct conserva la interfaz de chat del modelo base (etiquetas de rol de Qwen), aunque el autor advierte de que las respuestas serán incorrectas como parte de la broma.
- Razonamiento y matemáticas: herencia del modelo base, no verificada por el autor. La model card presenta resultados satíricos ("Math (basic addition): 12%").
- Generación de código: no verificada; la model card indica un 3% en "escribir código que compile" con fines cómicos.
- Tool calling / function calling: no documentado en la model card; el modelo base Qwen2.5-Instruct lo soporta según la documentación de Qwen, pero no hay confirmación para esta cuantización.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponible; el Hub no declara idiomas.
- Modo de razonamiento o etiquetas think: no documentado. No hay mención de visión, audio ni otras modalidades.
- El tag `endpoints_compatible` sugiere compatibilidad con los endpoints de Hugging Face.

## Casos de uso

- Pruebas de carga de GGUF en LM Studio: el propio autor propone LM Studio como vía de uso; sirve para validar el flujo de descarga, carga y ejecución de cuantizaciones Q4 en un equipo local sin necesitar el modelo completo.
- Demostraciones educativas sobre cuantización: comparar las respuestas de esta versión Q4 con el Qwen2.5-1.5B-Instruct original permite ilustrar la pérdida de calidad por cuantización en un modelo pequeño.
- Generación de texto lúdico y bots de humor: conversaciones donde las respuestas incorrectas son el objetivo (competiciones de respuestas absurdas, bots de broma en servidores de chat).
- Pruebas de integración de endpoints compatibles: usar el tag `endpoints_compatible` para verificar pipelines que consumen modelos del Hub vía API, con un modelo ligero y de bajo coste.
- Análisis de licencias y trazabilidad en el Hub: caso práctico para estudiar cómo se documentan los campos `base_model` y `base_model:quantized` y qué obligaciones impone Apache 2.0 al redistribuir derivados.
- Prototipado de interfaces de chat: validar una interfaz de conversación (turnos, streaming, formato de mensajes) contra un modelo pequeño antes de conectar uno serio.

## Benchmarks y rendimiento

La model card incluye una tabla de "Totally Real Performance Benchmarks" que el propio autor califica de "científicamente no fiable" y con fines de parodia. No hay resultados de benchmarks reales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Benchmark (autor, satírico) | Fridge AI | Ornithorhynchus anatinus | Un estuche |
|---|---|---|---|
| Math (basic addition) | 12% | 14% | 0% |
| Geography | Lyon | 42 | N/A |
| Writing code that compiles | 3% | 1% | 0% |
| Confidence | 100% | 0% | 100% |
| Staying on topic | "Wait, what was the topic?" | No | Yes |
| Being a good friend | "Surprisingly high" | Low | High |

Estos valores no deben interpretarse como métricas reproducibles. No se han publicado resultados de benchmarks reales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en Q4 ocupa aproximadamente 1 GB (el repositorio completo pesa 3,9 GB, probablemente con varias variantes o archivos auxiliares); se puede estimar en torno a 1,5-2,5 GB de VRAM contando caché KV y overhead de runtime, aunque el dato exacto no está disponible.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM. Cabe en GPU de consumo como RTX 3060, RTX 4060, RTX 4070 y superiores; también en GTX 1650 de 4 GB con margen ajustado. Para contexto largo (hasta 32.768 tokens) la caché KV aumenta el requisito.
- Cabe en consumer GPU: sí, incluido hardware modesto; la model card propone LM Studio, que ejecuta el modelo en CPU o GPU.
- Opciones de despliegue: LM Studio (recomendado por el autor), llama.cpp, Ollama y cualquier runtime compatible con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con los endpoints del Hub. vLLM y TGI no están confirmados para GGUF en esta ficha.
- Latencia y throughput estimados: no disponibles. En un modelo de 1,5B en Q4 sobre GPU consumer se esperan decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fridge-AI-Fun-Edition | 1,5B | No disponible en card (base: 32.768) | Sin benchmarks reales; modelo de broma | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | Publicado por Qwen en su model card | Apache 2.0 | Pesos safetensors y GGUF oficiales |
| Stera-AI (Fendrix-Studio) | No disponible | No disponible | No disponible | No disponible | Hugging Face; el autor lo presenta como la opción seria |
| Llama 3.2 1B Instruct | 1,2B | 128K tokens | Publicado por Meta | Llama 3.2 Community License | Pesos oficiales y cuantizaciones GGUF |

La comparación con Qwen2.5-1.5B-Instruct es la más directa, ya que esta ficha es una cuantización de ese modelo. Frente a Llama 3.2 1B, el contexto oficial de Qwen es menor, pero el rendimiento real de Fridge AI no está documentado. Stera-AI se menciona únicamente porque el autor la señala como alternativa; no hay datos técnicos en la información disponible.

## Limitaciones y advertencias

- Es un modelo de broma: el autor lo declara explícitamente y pide que no se use para trabajo serio, deberes, medicina ni "elegir un sándwich".
- Riesgo de alucinación: elevado por diseño (el modelo se presenta como "lo más inútil posible"), agravado por la cuantización Q4 de un modelo ya pequeño.
- La model card incluye una "FAQ" con afirmaciones falsas ("Yes! Please do not check", "tiene 3.000.658 años") que no deben tomarse como documentación técnica.
- Sesgos conocidos: no documentados. Al derivar de Qwen2.5-1.5B-Instruct, se heredan los sesgos del modelo base, no evaluados en esta variante.
- Limitaciones de contexto e idioma: no disponible. No se declaran idiomas en el Hub y la model card no especifica el contexto efectivo.
- Licencia Apache 2.0: permite uso comercial y redistribución con atribución y aviso de cambios; sin embargo, el uso en producción no está recomendado por el propio autor y la calidad esperada es baja.
- Caveat de producción: no usar en sistemas de atención al cliente, generación de código ni decisiones automatizadas. Si se necesita un modelo de 1,5B fiable, usar directamente Qwen2.5-1.5B-Instruct o su GGUF oficial.
- Advertencia sobre el contenido de la model card: incluye HTML, vídeo y enlaces a sitios marcados como "coming soon", que pueden no estar operativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Fendrix-Studio/Fridge-AI-Fun-Edition
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Alternativa del mismo autor: https://huggingface.co/Fendrix-Studio/Stera-AI
- Aplicación mencionada (marcada como "coming soon"): https://stera-ai-fendrix-studio.netlify.app/
- LM Studio: https://lmstudio.ai/
- Vídeo de demostración citado en la card: https://huggingface.co/Fendrix-Studio/Stera-AI/resolve/main/Stera%20OS.mp4

No se han encontrado papers, blogs técnicos ni repositorios adicionales en la información proporcionada.
