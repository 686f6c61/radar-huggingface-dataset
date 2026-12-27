# junjun421/Paperazzi-9B-GGUF

## Resumen

Paperazzi-9B-GGUF es un modelo de traducción especializado que convierte artículos de investigación en informática del inglés a chino tradicional (variante de Taiwán). Lo desarrolla el usuario junjun421 a partir del modelo base Qwen/Qwen3.5-9B, mediante fine-tuning con LoRA y destilación de conocimiento a nivel de secuencia. Se distribuye en formato GGUF cuantizado para su uso local con llama.cpp.

El modelo resuelve un problema muy concreto: la traducción de terminología técnica de ciencias de la computación proveniente de arXiv, manteniendo formato, números, fórmulas y citas, y utilizando vocabulario de Taiwán en lugar de idioma continental. La versión actual es la v2.0 (26 de diciembre de 2026), entrenada sobre 8.969 segmentos de artículos de arXiv con traducciones generadas por modelos de mayor tamaño.

Con 9.197.093.888 parámetros totales y una ventana de contexto configurada típicamente en 16.384 tokens en las instrucciones oficiales, el modelo está diseñado para ejecutarse en GPU de consumo (aproximadamente 6,7 GB de VRAM con la cuantización Q4_K_M). Su relevancia radica en que ofrece una alternativa local y ligera frente a APIs propietarias para la traducción de literatura científica, con una licencia Apache 2.0 permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-9B; no se detalla la arquitectura interna en la información disponible) |
| Parámetros totales | 9.197.093.888 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `-c 16384` |
| Tipos de cuantización | GGUF Q4_K_M (única cuantización publicada en la información disponible) |
| Idiomas soportados | inglés (en) y chino (zh), con orientación específica a chino tradicional de Taiwán (zh-TW) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante LoRA con rango 16 y 2 épocas. El entrenamiento utiliza destilación de conocimiento a nivel de secuencia sobre segmentos de artículos de arXiv de ciencias de la computación, emparejados con traducciones al chino tradicional de Taiwán generadas por modelos de mayor tamaño. El adaptador LoRA está fusionado en los pesos finales, por lo que no requiere carga adicional.

La versión v2.0 emplea 8.969 segmentos de entrenamiento: 4.458 del conjunto original, 828 añadidos para cubrir debilidades detectadas en la versión de 9B y 3.683 nuevos segmentos destilados. La model card indica que el modelo se entrenó en un formato sin modo de razonamiento y recomienda desactivar el pensamiento (`enable_thinking: false`) en la plantilla de chat; no se mencionan otras innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de inglés a chino tradicional de Taiwán de artículos de investigación en ciencias de la computación.
- Preservación de la estructura del texto: la model card reporta una tasa de conservación del 99,8% en números, fórmulas y citas.
- Uso coherente de terminología técnica: se reporta un 100% de coincidencia con el glosario en el conjunto de prueba reservado y ausencia de usos continentales.
- Generación conversacional (etiqueta `conversational` en los metadatos del Hub).
- Orientación a integración local mediante llama.cpp y endpoints compatibles.
- No se documentan capacidades de tool calling, uso de agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Traducción de resúmenes de arXiv: el modelo traduce abstracts de 150-250 palabras preservando números y citas, lo que permite publicar resúmenes en chino tradicional de forma automatizada antes de revisar el texto completo.
- Lectura asistida de literatura científica: integrado en una interfaz web (el repositorio GitHub adjunto permite pegar texto o subir PDF manteniendo el formato original), el modelo traduce secciones completas para investigadores taiwaneses que trabajan en inglés.
- Documentación técnica en chino tradicional: traducción de README, documentación de APIs y guías de herramientas de ciencias de la computación, adaptando la terminología al vocabulario de Taiwán en lugar de las traducciones continentales.
- Preparación de material docente: conversión de papers de referencia a chino tradicional para asignaturas universitarias de informática, con el glosario como control de terminología.
- Preprocesado de corpus bilingües: generación de pares inglés-zh-TW a partir de artículos de arXiv para entrenar o evaluar otros modelos de traducción especializados.
- Traducción de blogs técnicos y notas de versiones: procesado por lotes de texto de extensión media con llama-server (contexto de 16.384 tokens) en infraestructura local, evitando el envío de contenido a APIs externas.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Se reportan evaluaciones específicas de traducción mediante revisión ciega por pares (métrica MQM, donde menor puntuación indica menos penalizaciones por segmento, sobre 150 segmentos de validación):

| Evaluador | v1.0 | v2.0 | Preferencia v2.0 : v1.0 : empate |
|---|---|---|---|
| Claude | 2,18 | 1,69 | 63 : 35 : 52 |
| Codex | 3,07 | 2,90 | 62 : 44 : 44 |

La model card advierte de que, aunque ambos evaluadores prefieren v2.0, los intervalos de confianza al 95% cruzan cero, por lo que la mejora debe considerarse modesta. Para v1.0 sobre el conjunto de prueba reservado se reporta: 0 errores graves en revisión ciega, 99,8% de conservación de números, fórmulas y citas, 100% de coincidencia con el glosario y 0 usos continentales.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 6,7 GB con la cuantización Q4_K_M (tamaño del archivo: 5,8 GB), medido en una RTX 5070 Ti.
- GPU recomendadas: en la model card se reporta ejecución en RTX 5070 Ti; no se proporcionan recomendaciones para A100, H100 u otras GPU profesionales.
- GPU de consumo: cabe en GPU de consumo con al menos 8 GB de VRAM (6,7 GB medidos con Q4_K_M y carga completa de capas con `-ngl 99`).
- Despliegue: llama.cpp (`llama-server`), con la plantilla de chat Jinja y `enable_thinking: false`; la interfaz web del repositorio GitHub es la opción recomendada por el autor.
- Rendimiento: aproximadamente 124 tokens por segundo en RTX 5070 Ti con 6,7 GB de VRAM (dato reportado para v2.0, mismo tamaño que v1.0).
- No se documentan estimaciones para vLLM, TGI ni Ollama en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Paperazzi-9B-GGUF (este modelo) | 9.197.093.888 | no disponible (ejemplo con 16.384) | en, zh (zh-TW) | Apache 2.0 | GGUF | Traducción especializada de papers de ciencias de la computación; datos de evaluación MQM propios |
| Qwen/Qwen3.5-9B (base) | mismo que el modelo derivado | no disponible | no disponible | Apache 2.0 | safetensors y derivados | Modelo generalista del que parte Paperazzi; sin ajuste específico de traducción zh-TW |
| Otros modelos GGUF de 9B | no disponible | no disponible | no disponible | no disponible | GGUF | Sin datos comparables en la información proporcionada |

No se dispone de datos de benchmarks estándar ni de evaluaciones comparativas con modelos de traducción alternativos (por ejemplo, NLLB o MADLAD-400) en la información proporcionada, por lo que la comparativa queda limitada a características estructurales.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos explícitos; la model card menciona errores por polisemia (por ejemplo, "bank" en el contexto de un paper de envenenamiento de datos traducido como "banco").
- Riesgo de alucinación: no cuantificado; se reporta 0 errores graves en revisión ciega sobre el conjunto de prueba reservado de v1.0, pero no se describe este dato para v2.0.
- Errores en relaciones lógicas: la model card advierte de que las relaciones de ámbito, negación y comparación pueden traducirse incorrectamente; recomienda contrastar con el original en párrafos importantes.
- Dominio restringido: solo entrenado con papers de ciencias de la computación; la calidad en otras áreas no se ha evaluado.
- Idioma: orientado exclusivamente a inglés → chino tradicional de Taiwán; no se evalúa la dirección inversa ni otros idiomas.
- Restricciones de licencia: Apache 2.0 heredada de Qwen3.5-9B; uso comercial permitido dentro de los términos de dicha licencia.
- Recomendación de uso: emplear junto con glosario y formato de prompt específicos para obtener los mejores resultados; desactivar el modo de razonamiento (`enable_thinking: false`).
- Advertencia de producción: los intervalos de confianza de las mejoras de v2.0 cruzan cero; conviene validar con corpus propio antes de despliegues automatizados a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/junjun421/Paperazzi-9B-GGUF
- Archivo de la versión v1.0: https://huggingface.co/junjun421/Paperazzi-9B-GGUF/tree/v1.0
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Interfaz web y repositorio en GitHub: https://github.com/JunJun0421/Paperazzi
- No se proporcionan enlaces a papers, blogs ni demos adicionales en la información disponible.
