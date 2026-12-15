# korxz/clef-flash-pilly

## Resumen

clef-flash-pilly es un ajuste fino (fine-tuning) con LoRA del modelo multimodal Cloudflare/clef-flash, desarrollado por el usuario korxz. Su propósito es especializar al modelo base en una tarea concreta de clasificación: determinar, a partir de las secciones "Pregnancy" y "Contraindications" de las fichas técnicas de medicamentos (SmPC), si un fármaco es utilizable durante el embarazo (desglosado por trimestre) y durante la lactancia.

El modelo se distribuye en formato safetensors y se carga igual que el modelo base, lo que permite reutilizar infraestructura existente de despliegue (SGLang, `load_release_model`, `systemone`). El ajuste se realizó con LoRA de rango 16 fusionado junto con una cabeza de clasificación conjunta ("joint schema head"), sobre 1279 registros de entrenamiento y 265 de test separados por texto de SmPC para evitar fuga de datos.

Es relevante porque demuestra un patrón de especialización vertical sobre un modelo multimodal de propósito general: en lugar de entrenar un modelo pequeño desde cero, se adapta un modelo base para una tarea regulatoria concreta del ámbito farmacéutico, con una mejora de precisión de en torno a 12 puntos porcentuales sobre el modelo base en modo zero-shot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen 3.5 según tag `qwen3_5`; adaptación LoRA rango 16 fusionada más cabeza de clasificación conjunta |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Cloudflare/clef-flash, un modelo multimodal de entrada imagen-texto a texto con arquitectura basada en Qwen 3.5 (según el tag `qwen3_5`). Sobre dicho modelo base se aplicó un ajuste fino con LoRA de rango 16 que posteriormente se fusionó en los pesos, acompañado de una cabeza de clasificación conjunta ("joint schema head") que produce las etiquetas de las cuatro preguntas objetivo: embarazo en primer, segundo y tercer trimestre, y lactancia.

El conjunto de entrenamiento consta de 1279 registros y el de test de 265, divididos por texto de SmPC de modo que ningún texto aparece en ambos conjuntos. El entrenamiento se realizó durante 3 épocas con learning rate de 1e-4 para el LoRA, 2e-5 para la cabeza de clasificación y batch efectivo de 8. Las etiquetas de referencia provienen de Pilly (un sistema de extracción basado en LLM), por lo que las métricas reportadas miden concordancia con Pilly y no corrección verificada frente a revisión humana.

## Capacidades

- Clasificación de seguridad de fármacos durante el embarazo, desglosada por trimestre (primer, segundo y tercer trimestre).
- Clasificación de compatibilidad con la lactancia.
- Procesamiento de texto de fichas técnicas de medicamentos (secciones "Pregnancy" y "Contraindications" del SmPC).
- Capacidad multimodal heredada del modelo base (pipeline image-text-to-text), aunque la tarea ajustada es de clasificación textual.
- Modo conversacional (tag `conversational`) heredado del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling, agentes, razonamiento multietapa o modos de pensamiento: no documentado específicamente para este ajuste.

## Casos de uso

- Cribado regulatorio de fármacos: procesar automáticamente las secciones "Pregnancy" y "Contraindications" de un SmPC para obtener una clasificación estructurada por trimestre y lactancia, reduciendo el trabajo manual en revisiones de seguridad.
- Sistemas de apoyo a farmacéuticos y personal sanitario: integrar el modelo como componente de clasificación en una herramienta que consulte fichas técnicas y devuelva una etiqueta de compatibilidad con el embarazo y la lactancia.
- Enriquecimiento de bases de datos farmacológicas: clasificar lotes de SmPC en bruto para poblar campos estructurados de seguridad reproductiva en un catálogo de medicamentos.
- Validación de información de prospectos: comparar la clasificación del modelo con la información publicada del medicamento para detectar discrepancias o secciones incompletas.
- Investigación farmacoepidemiológica: generar variables de exposición (embarazo por trimestre, lactancia) a partir de textos regulatorios para estudios observacionales.
- Pipelines de extracción documental: combinar el modelo con un sistema de extracción de secciones de PDFs de fichas técnicas, usando la cabeza de clasificación como salida estructurada.
- Control de calidad de etiquetado: revisar de forma automatizada que las secciones de embarazo y lactancia de un SmPC cumplen el esquema esperado antes de su publicación.

## Benchmarks y rendimiento

Resultados reportados en la model card (exactitud frente a etiquetas de Pilly, conjunto de test de 265 registros):

| Pregunta | Zero-shot (base) | Fine-tuned (clef-flash-pilly) |
|---|---|---|
| pregnancy_1st | 80.4% | 92.5% |
| pregnancy_2nd | 81.9% | 94.3% |
| pregnancy_3rd | 78.9% | 93.6% |
| breastfeeding | 79.6% | 90.2% |
| overall | 80.2% | 92.6% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 24.1 GB, pero la model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: SGLang, `load_release_model` y `systemone`, según indica la model card del autor; compatible con `transformers` (librería declarada) y con endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| clef-flash-pilly | Ajuste LoRA multimodal para clasificación de embarazo/lactancia | no disponible | no disponible | 92.6% exactitud global vs etiquetas Pilly | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Cloudflare/clef-flash | Modelo base multimodal | no disponible | no disponible | 80.2% exactitud global zero-shot en la misma tarea | no disponible en la información proporcionada | Hugging Face |
| Otros modelos de clasificación farmacéutica | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las métricas de exactitud miden concordancia con las etiquetas generadas por Pilly (un extractor basado en LLM), no corrección verificada por expertos humanos; pueden existir errores sistemáticos heredados de Pilly.
- El conjunto de test es pequeño (265 registros) y procede de una única fuente (SmPC), lo que limita la generalización a otros formatos regulatorios o idiomas.
- El modelo está ajustado específicamente para cuatro preguntas binarias; no debe esperarse un comportamiento de razonamiento general ni de generación libre fiable fuera de esa tarea.
- No hay información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio farmacéutico.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste sobre un modelo generativo multimodal, conviene restringir la salida a la cabeza de clasificación en producción.
- Licencia Apache-2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Cloudflare/clef-flash, cuya licencia no se detalla en la información proporcionada.
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de uso en producción ni de validación independiente.
- No se debe usar como única fuente para decisiones clínicas; requiere validación frente a fuentes regulatorias oficiales y revisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/korxz/clef-flash-pilly
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
