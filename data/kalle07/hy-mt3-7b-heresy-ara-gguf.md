# kalle07/Hy-MT3-7B-heresy-ara-GGUF

## Resumen

Hy-MT3-7B-heresy-ara-GGUF es una versión "decensored" (abliterated) del modelo de traducción tencent/Hy-MT3-7B, publicada por el usuario kalle07 en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que la hace apta para inferencia local con llama.cpp y derivados (Ollama, LM Studio, etc.). El modelo conserva la arquitectura y los pesos del original de Tencent (7.504.568.320 parámetros, aproximadamente 7,5 mil millones), pero se le ha aplicado una ablación de direcciones de rechazo mediante la herramienta Heretic v2.1.0 con el método Arbitrary-Rank Ablation (ARA).

El problema que aborda es el de los rechazos del modelo original ante determinados contenidos: según la model card, la versión original rechaza 99 de cada 100 peticiones en una evaluación de contenido sensible, mientras que esta versión rechaza solo 3 de cada 100, con una divergencia KL de 0,013 respecto al original. Esto la hace útil para traducción de material que el modelo base declinaría procesar, como textos de psicología clínica, criminología o contenido para adultos.

Es relevante porque combina una tarea especializada (traducción multilingüe) con un ajuste de alineación agresivo, y porque el formato GGUF facilita su despliegue en hardware de consumo. La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de información sobre los idiomas soportados en la ficha de Hugging Face (aparecen como "no disponibles").

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de tencent/Hy-MT3-7B) |
| Parámetros totales | 7.504.568.320 |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (el repo contiene archivos GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | tencent/Hy-MT3-7B |
| Método de modificación | Heretic v2.1.0 con Arbitrary-Rank Ablation (ARA) |
| Tamaño del repositorio | 14,3 GB |
| Descargas | 1.736 |
| Likes | 2 |
| Pipeline | translation |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base tencent/Hy-MT3-7B en la información proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de tokens de entrenamiento, la composición del dataset o si hubo fases de RLHF o DPO. El recuento de parámetros (7.504.568.320) es compatible con un modelo denso de aproximadamente 7,5 mil millones de parámetros, coherente con la nomenclatura "7B" del nombre.

La innovación técnica destacable de esta variante no está en el preentrenamiento, sino en el postprocesado de alineación: se ha aplicado una ablación de direcciones en el espacio de activaciones mediante Heretic v2.1.0 con el método Arbitrary-Rank Ablation (ARA). Según el autor, este procedimiento reduce los rechazos de 99/100 a 3/100 en su evaluación interna, manteniendo una divergencia KL de 0,013 frente al modelo original, lo que indica que la distribución de salida se preserva en gran medida. No se detalla qué capas, rangos ni hiperparámetros concretos se ablacionaron.

## Capacidades

- Traducción de texto entre idiomas, heredada del modelo base Hy-MT3-7B; la model card menciona explícitamente la traducción de contenido de psicología, criminología y pornografía.
- Generación de texto conversacional (etiqueta "conversational" en la ficha de Hugging Face).
- Menor tasa de rechazo ante contenido sensible: 3/100 frente a 99/100 del original según la evaluación del autor.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que permite su despliegue en infraestructuras de inferencia compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la ficha no lista idiomas concretos; solo se indica que la tarea es traducción.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Traducción de documentación clínica y psicológica: el modelo está ajustado para no rechazar terminología sensible, lo que permite traducir informes, manuales y material académico con vocabulario explícito sin interrupciones por filtros de seguridad.
- Traducción de textos criminológicos y forenses: informes policiales, transcripciones judiciales o literatura criminológica contienen descripciones de violencia que el modelo base podría declinar; esta variante las procesa.
- Localización de contenido para adultos: editoriales y plataformas de contenido para mayores de edad pueden traducir guiones, sinopsis y material promocional sin bloqueos del modelo.
- Traducción literaria con lenguaje explícito: novelas, guiones y obras con diálogo soez o escenas explícitas se traducen sin rechazos ni sustituciones automáticas.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp u Ollama en equipos sin GPU dedicada o con GPU de consumo, útil para traductores que trabajan con material confidencial sin enviar datos a la nube.
- Investigación sobre alineación y ablación: sirve como caso de estudio para comparar el comportamiento del modelo original frente a la versión ablacionada, midiendo tasas de rechazo y divergencia KL en distintos dominios.
- Pipelines de traducción por lotes: integrable en scripts que procesen grandes volúmenes de documentos con requisitos de contenido no filtrado, siempre que se respete la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación aportado por el autor es la tasa de rechazo (3/100 en la versión ablacionada frente a 99/100 en el original) y la divergencia KL de 0,013 respecto al modelo base. No se aportan métricas de calidad de traducción (BLEU, COMET, chrF) ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión, ya que no se detallan los niveles de cuantización del repositorio. Como referencia orientativa para un modelo de 7,5 mil millones de parámetros en GGUF, las cuantizaciones de 4 bits suelen ocupar en torno a 4-5 GB y las de 8 bits en torno a 8 GB, pero estos valores no están confirmados en la información proporcionada.
- El repositorio completo ocupa 14,3 GB, lo que sugiere que contiene varias cuantizaciones o alguna de alta precisión.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, un modelo de 7,5 mil millones de parámetros en 4 bits cabe en GPU de consumo con 8 GB o más de VRAM (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070), pero no se confirma en la ficha.
- Opciones de despliegue: llama.cpp y cualquier runtime compatible con GGUF (Ollama, LM Studio, servidores compatibles con endpoints según la etiqueta del repo). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| kalle07/Hy-MT3-7B-heresy-ara-GGUF | 7.504.568.320 | no disponible | GGUF | Apache 2.0 | Versión ablacionada del modelo de traducción de Tencent |
| tencent/Hy-MT3-7B | no disponible | no disponible | no disponible | no disponible | Modelo base original, con filtros de rechazo intactos |
| Otras variantes abliterated del mismo base | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

No se dispone de datos suficientes para comparar rendimiento de traducción con alternativas como NLLB, SeamlessM4T o MADLAD-400, ya que la información proporcionada no incluye benchmarks ni especificaciones del modelo base más allá del recuento de parámetros.

## Limitaciones y advertencias

- La ablación de rechazos elimina filtros de seguridad: el modelo puede generar o traducir contenido dañino, explícito o ilegal sin restricciones, lo que traslada toda la responsabilidad de moderación al sistema que lo integra.
- Riesgo de degradación sutil: aunque el autor reporta una divergencia KL de 0,013, la ablación puede afectar a la calidad en dominios no evaluados; no hay benchmarks de traducción publicados que lo confirmen.
- Idiomas soportados no documentados: la ficha no lista qué lenguas cubre el modelo, lo que impide garantizar cobertura para un par lingüístico concreto sin pruebas previas.
- Longitud de contexto desconocida: no se puede planificar el procesamiento de documentos largos sin verificar experimentalmente el límite real.
- Riesgo de alucinación: inherente a los modelos generativos; en traducción puede manifestarse como adiciones, omisiones o invenciones de contenido, especialmente en pasajes ambiguos.
- Sesgos: no documentados en la información proporcionada; el modelo base de Tencent puede arrastrar sesgos culturales y lingüísticos de sus datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original de Tencent y las implicaciones legales de distribuir una versión ablacionada.
- Procedencia y mantenimiento: publicado por un usuario individual (kalle07), con 2 likes y 1.736 descargas; no hay garantía de soporte, actualizaciones ni auditoría independiente.
- Fecha de creación atípica (2026-11-28) en los metadatos: conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kalle07/Hy-MT3-7B-heresy-ara-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Heretic (herramienta de ablación): https://github.com/p-e-w/heretic
