# Berk/prefslate-311m-en

## Resumen
PrefSlate 311M (en) es un modelo especializado en extracción de preferencias desarrollado por el autor Berk, disponible en Hugging Face bajo el identificador `Berk/prefslate-311m-en`. No es un generador de texto: recibe un texto en inglés, una lista o un registro y devuelve cuáles de un conjunto fijo de 106 gustos y disgustos aparecen, con una puntuación de confianza y las palabras exactas que justifican cada detección. Está pensado para personalización, sistemas de recomendación y explicabilidad.

El modelo parte del checkpoint `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM, afinado para una tarea de clasificación por etiquetas (token-classification) sobre 106 cabezas independientes, una por preferencia. Se distribuye en ONNX en precisión de 8 bits con un peso de 346 MB en disco y un repositorio de 0,7 GB, y acepta textos de hasta 8.192 tokens.

Su relevancia actual reside en que combina un modelo base denso con una salida estructurada y auditable (polaridad, confianza y fragmento textual), lo que permite integrar detección de preferencias en pipelines sin recurrir a modelos generativos. Es una vista previa de investigación (research preview), con versiones de 97M y 311M parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (base: IBM Granite Embedding 311M Multilingual R2, tokenizer derivado de Gemma 3) |
| Parametros totales | 311M en el modelo base |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 (pesos almacenados en 8 bits, 346 MB) |
| Idiomas soportados | Ingles (modelo base multilingue) |
| Licencia | Apache-2.0 with Gemma Terms of Use (campo `license: other`, `apache-2.0-and-gemma-terms`) |
| Formato de pesos | ONNX (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento
El modelo es un encoder transformer denso derivado del `granite-embedding-311m-multilingual-r2` de IBM. Sobre la representación contextual del encoder se añaden 106 cabezas independientes de clasificación por token, una por cada preferencia del catálogo fijo, de modo que la salida final indica polaridad (gusto o disgusto), confianza y el Span textual que la sustenta. El clasificador requiere un umbral de 0,95 en la puntuación de las palabras (configurado en `prefslate.json`), frente al 0,8 de la primera versión.

Los datos de entrenamiento combinan textos generados con plantillas por el propio proyecto y autodescripciones de PersonaChat (Zhang et al., 2018), extraídas de ParlAI y ampliadas con etiquetas. No hay información de número de tokens totales, composición exacta ni de etapas de RLHF o DPO. La segunda versión (diciembre de 2026) refuerza el entrenamiento en negaciones y en gustos expresados sin nombrar el tema, y la primera versión sigue accesible en el historial del repositorio.

## Capacidades
- Extracción de hasta 106 preferencias fijas de tipo gusto/disgusto en textos en inglés.
- Salida estructurada con polaridad, confianza y las palabras exactas que respaldan cada preferencia (explicabilidad).
- Procesamiento de textos, listas y registros de hasta 8.192 tokens.
- Clasificación por token (token-classification), sin generación de texto.
- Posibilidad de reentrenar cabezas individuales para nuevas listas de preferencias si se aportan textos de ejemplo.
- No dispone de tool calling, function calling, agentes, visión, audio ni multi-step reasoning.

## Casos de uso
- Personalización de recomendaciones: el modelo detecta los gustos y disgustos del usuario en una reseña o historial y devuelve etiquetas con fragmento textual, lo que permite alimentar un motor de recomendación con explicaciones auditables.
- Sistemas de escucha de clientes: procesar transcripciones o correos de hasta 8.192 tokens para etiquetar preferencias sobre productos, viajes o comidas, manteniendo las frases que justifican cada etiqueta.
- Investigación de mercados: clasificar textos abiertos de encuestas (autodescripciones similares a PersonaChat) para segmentar perfiles por gustos y aversiones sin generar texto libre.
- Filtrado de contenido personalizado: aplicar el modelo a listas o registros (formatos de entrada declarados) para marcar elementos incompatibles con las preferencias declaradas del usuario.
- Análisis de sesgos y explicabilidad: como la salida incluye las palabras exactas, permite revisar por qué un sistema etiquetó una preferencia, útil en equipos de cumplimiento y análisis de datos sintéticos.
- Generación de conjuntos de entrenamiento auditables: usar las detecciones como anotaciones automáticas con confianza y span, y filtrar por umbral (0,95) para construir datasets de clasificación supervisada.
- Investigación académica sobreextracción de preferencias: comparar negociaciones y negaciones, o evaluar la sensibilidad del modelo con textos sintéticos similares.

## Benchmarks y rendimiento
Los datos publicados en la model card comparan la versión 311M con un baseline de coincidencia de palabras clave, sobre textos de 100 personas reales nunca vistas (etiquetas producidas por dos modelos de IA de distintos fabricantes; solo se cuentan las etiquetas coincidentes):

| Version | Right | Found | F1 |
| --- | --- | --- | --- |
| PrefSlate 311M (gustos) | 84% | 86% | 0,85 |
| Keyword matching (gustos) | 86% | 80% | 0,83 |

Resultados adicionales declarados:
- Frases sintéticas parecidas generadas por el proyecto (más de 1.000 textos a partir de solo 36 frases distintas): F1 de 0,96 frente a 0,43 en coincidencia de palabras clave.
- 1.000 textos generados con negaciones (76 formulaciones escritas por otro modelo de IA): confunde gusto con disgusto en el 12% de los casos, frente al 37% de la coincidencia de palabras clave; la primera versión lo hacía en el 19%.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el peso en disco es de 346 MB en INT8; el uso de memoria crece con el cuadrado de la longitud del texto, por lo que textos muy largos (hasta 8.192 tokens) requieren varios GB de memoria.
- GPU recomendadas: no disponible (la model card no especifica GPU de referencia). Por tamaño, un modelo de 311M en 8 bits cabe con holgura en cualquier GPU consumer moderna.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060/4090 y similares, con margen dependiendo de la longitud de la entrada.
- Opciones de despliegue: ONNX Runtime (dependencia principal), con scripts incluidos (`prefslate.py`); compatible con tokenizers de Hugging Face y descarga mediante `huggingface_hub`. No se documenta soporte vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| PrefSlate 311M (en) | 311M | 8.192 tokens | Extraccion de 106 preferencias | Apache-2.0 + Gemma Terms | HF `Berk/prefslate-311m-en` |
| PrefSlate 97M (en) | 97M (aprox. 3 veces menor y más rápido) | no disponible | Extraccion de 106 preferencias | no disponible | HF `Berk/prefslate-97m-en` |
| Granite Embedding 311M Multilingual R2 | 311M | no disponible | Embeddings multilingües | Apache-2.0 | HF `ibm-granite/granite-embedding-311m-multilingual-r2` |
| Keyword matching (baseline) | n/a | n/a | Coincidencia léxica | n/a | Baseline de comparación del propio proyecto |

## Limitaciones y advertencias
- Solo inglés, aunque el modelo base es multilingüe.
- Catalogo fijo de 106 preferencias; la mayoría de las pruebas en texto real se centran en comidas, viajes y autodescripciones.
- Confunde frases parecidas y puede interpretar enfermedad o precio como disgusto.
- Las negaciones dobles mejoran pero no están resueltas.
- La confianza no está calibrada: un 80% no implica un 80% de acierto real.
- Los textos reales de la evaluación incluían solo 22 disgustos, insuficientes para juzgar esa clase; no se ha ejecutado una prueba final separada.
- Las puntuaciones corresponden al modelo antes del almacenamiento en 8 bits, excepto las de textos reales.
- Licencia con condiciones: el tokenizer deriva de Gemma 3 y su uso queda sujeto a los Gemma Terms of Use; revisar el archivo NOTICE para el uso comercial.
- No se recomienda para decisiones sobre crédito, empleo, vivienda, seguros o salud, ni para perfilar personas sin su conocimiento.
- Es una vista previa de investigación, con solo 15 descargas y 0 likes en el momento de la ficha.

## Enlaces
- Hugging Face: https://huggingface.co/Berk/prefslate-311m-en
- Versión 97M: https://huggingface.co/Berk/prefslate-97m-en
- Demo en navegador: https://berkgokden.com/prefslate-demo/
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- NOTICE de licencia: https://huggingface.co/Berk/prefslate-311m-en/blob/main/NOTICE
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Paper de PersonaChat: https://arxiv.org/abs/1801.07243
- Repositorio ParlAI: https://github.com/facebookresearch/ParlAI
