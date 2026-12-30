# Berk/prefslate-97m-en

## Resumen

PrefSlate 97M, en su version en ingles (`prefslate-97m-en`), es un modelo de extraccion de preferencias desarrollado por Berk que identifica que gustos y disgustos de una lista fija de 106 preferencias aparecen en un texto, lista o registro en ingles. No genera texto: devuelve para cada preferencia detectada su polaridad (gusto o disgusto), una puntuacion de confianza y las palabras concretas que la sustentan, lo que lo hace interpretable por diseno. Es la version pequena (aproximadamente tres veces menor y mas rapida) de PrefSlate 311M.

El modelo deriva de `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM (familia Granite Embedding, arquitectura ModernBERT) mediante ajuste fino y se distribuye en formato ONNX cuantizado a 8 bits (115 MB), con Apache 2.0. Su relevancia actual radica en que ofrece una alternativa ligera y local a la extraccion de preferencias basada en LLM generativos: no alucina contenido nuevo, expone evidencia textual y puede ejecutarse en CPU o en dispositivos modestos, lo que encaja en sistemas de personalizacion, recomendacion y analisis de opiniones con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (base ModernBERT, derivado de Granite Embedding 97M Multilingual R2) con cabezas independientes por preferencia (token-classification) |
| Parametros totales | 97M en el modelo base, almacenados en 8 bits (115 MB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 8.192 tokens, con consumo de memoria cuadratico respecto a la longitud |
| Tipos de cuantizacion | Int8 (almacenamiento en 8 bits) |
| Idiomas soportados | Ingles (en); el modelo base es multilingue pero el ajuste se limita al ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Tarea / pipeline | Token-classification (extraccion de preferencias) |
| Tamano del repositorio | 0,2 GB |
| Versiones | Segunda version (diciembre de 2026); la primera sigue en el historial del repositorio |

## Arquitectura y entrenamiento

El modelo parte de `granite-embedding-97m-multilingual-r2`, un encoder de 97M de parametros de la familia Granite Embedding de IBM, cuya arquitectura se basa en ModernBERT y cuyo tokenizador deriva de GPT-OSS, ambos bajo Apache 2.0. Sobre esa base se aplica un ajuste fino con cabezas especificas: cada una de las 106 preferencias tiene su propia cabeza pequena, lo que permite reentrenar el modelo para nuevas listas de preferencias aportando textos de ejemplo. La salida por cada preferencia detectada incluye polaridad, confianza y las palabras que justifican la deteccion. Todo el pipeline de inferencia (onnxruntime, tokenizers, numpy, huggingface_hub) esta empaquetado en el repositorio.

Los datos de entrenamiento combinan textos generados por plantillas especificas del proyecto con autodescripciones de PersonaChat (Zhang et al., 2018, CC BY 4.0), obtenidas de ParlAI, a las que se anadieron etiquetas. La segunda version (diciembre de 2026) se entreno con mas negaciones y con gustos expresados sin nombrar el tema; ademas, el umbral de puntuacion por palabra subio de 0,8 a 0,95 (almacenado en `prefslate.json`). No se menciona uso de RLHF ni DPO. La model card indica que todos los pesos de la base pueden haber cambiado durante el ajuste.

## Capacidades

- Extraccion de preferencias sobre textos, listas o registros en ingles para 106 gustos y disgustos fijos definidos en `preferences.json`.
- Clasificacion de polaridad (gusto o disgusto) con puntuacion de confianza y palabras de soporte (explicabilidad).
- Deteccion de negaciones y gustos expresados de forma implicita (sin nombrar el tema), mejorada en la segunda version.
- Procesamiento de entradas de hasta 8.192 tokens.
- Capacidad de reentrenamiento: cada preferencia tiene su propia cabeza, por lo que se pueden anadir o definir listas de preferencias nuevas con textos de ejemplo.
- No genera texto ni razonamiento conversacional; no dispone de tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Personalizacion de contenidos y recomendaciones: extraer de las autodescripciones o conversaciones de un usuario que gustos y disgustos expresados (comida, viajes, ocio) existen, devolviendo ademas la evidencia textual, para ajustar recomendaciones sin almacenar texto generado por un LLM.
- Analisis de opiniones y resenas: procesar resenas en ingles de restaurantes, hoteles o productos para detectar actitudes hacia temas concretos de la lista de 106 preferencias, con trazabilidad sobre las palabras que justifican cada deteccion.
- Investigacion en ciencias sociales y analisis cualitativo: clasificar automaticamente apariciones de preferencias en corpus de texto (entrevistas, foros, autodescripciones de PersonaChat) manteniendo la evidencia textual para revision humana.
- Sistemas de recomendacion ligeros en produccion: integrar el modelo ONNX int8 en un pipeline de bajo coste para filtrar o etiquetar perfiles de usuario en una lista cerrada de preferencias, ejecutandolo en CPU sin dependencias de GPU.
- Analisis de conversaciones de agentes de chat: monitorizar las preferencias declaradas por los usuarios en sesiones de asistencia y enrutarlas a modulos de personalizacion o a agentes especializados.
- Extraccion en entornos con restricciones de privacidad: al ejecutarse localmente con 115 MB en 8 bits y sin generacion de texto, permite procesar datos de usuarios en dispositivos o servidores propios cumpliendo requisitos de minimizacion de datos.
- Filtrado previo de contenido para sistemas de perfilado: identificar gustos y disgustos como senal de entrada para modelos posteriores de recomendacion o segmentacion de audiencias.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre textos de 100 personas reales nunca utilizados en entrenamiento (etiquetados por dos modelos de IA de fabricantes distintos, contando solo las etiquetas en las que ambos coincidieron, sin revision humana de etiquetas):

| Metodo | Precision (Right) | Cobertura (Found) | F1 |
|---|---|---|---|
| PrefSlate 97M | 85% | 84% | 0,84 |
| Keyword matching | 86% | 80% | 0,83 |

Resultados adicionales sobre datos sinteticos del proyecto:

| Test | PrefSlate 97M | Keyword matching |
|---|---|---|
| Frases generadas con palabras parecidas (mas de 1.000 textos a partir de 36 frases), F1 en gustos | 0,92 | 0,43 |
| 1.000 textos generados con negaciones (76 formulaciones), confusion gusto/disgusto | 28% | 37% |

Notas de la model card: los textos reales contienen solo 22 casos de disgusto, demasiado pocos para evaluar; no se ha realizado una prueba final separada; las puntuaciones se refieren al modelo antes de su almacenamiento en 8 bits, salvo las de los textos reales. La primera version del modelo confundia gusto/disgusto en el 44% de los casos con negaciones.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo ocupa 115 MB en 8 bits; ejecutable en CPU. La memoria crece de forma cuadratica con la longitud de entrada, y textos largos (hasta 8.192 tokens) pueden requerir varios GB.
- GPU recomendadas: no aplica en sentido estricto al ser un modelo de 97M en ONNX int8; puede ejecutarse en CPU o en cualquier GPU consumer (RTX 4090 incluida, sin necesidad de VRAM dedicada significativa), asi como en Apple Silicon y entornos sin GPU.
- Cabe en GPU consumer: si, con holgura; incluso en dispositivos con poca RAM si se procesan textos cortos.
- Opciones de despliegue: paquete propio del repositorio con `onnxruntime`, `tokenizers`, `numpy` y `huggingface_hub`; descarga con `hf download`; demo en navegador en https://berkgokden.com/prefslate-demo/. No se menciona soporte para vLLM, Ollama, TGI ni llama.cpp, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad | Resultados publicados |
|---|---|---|---|---|---|---|
| PrefSlate 97M (este) | 97M (int8, 115 MB) | 8.192 tokens | Extraccion de 106 preferencias con evidencia | Apache 2.0 | HF, demo web | F1 0,84 en textos reales; 0,92 en gustos sinteticos |
| PrefSlate 311M | 311M | No disponible | Extraccion de preferencias (version por defecto) | No disponible | HF | No disponible |
| Keyword matching (baseline) | No aplica | No aplica | Coincidencia de palabras clave | No aplica | Implementacion propia | F1 0,83 en textos reales; 0,43 en gustos sinteticos con palabras parecidas |
| Extraccion de preferencias con LLM generativos | No disponible | No disponible | Extraccion de preferencias con generacion de texto | Variable | Variable | No disponible |

La model card indica que el modelo pequeno es aproximadamente tres veces menor y mas rapido que PrefSlate 311M, pero no aporta datos de comparativa directa de este modelo frente al 311M.

## Limitaciones y advertencias

- Solo ingles, aunque el modelo base conoce mas idiomas.
- Limitado a las 106 preferencias de `preferences.json`; la mayoria de las pruebas con textos reales giran en torno a comidas, viajes y autodescripciones.
- Puede confundir palabras parecidas y leer enfermedad o precio como disgusto.
- Las dobles negaciones siguen siendo un reto para este tamano: "Not liking coffee? Impossible for me" se interpreta como disgusto.
- La confianza no esta calibrada: 80% no implica acierto del 80% de las veces.
- No recomendado para decisiones sobre creditos, empleo, vivienda, seguros o salud, ni para perfilar personas sin su conocimiento.
- Los datos de evaluacion con personas reales se etiquetaron por dos modelos de IA sin revision humana, con solo 22 casos de disgusto; no se ha ejecutado una prueba final separada.
- Las puntuaciones de los tests sinteticos corresponden al modelo antes de su cuantizacion a 8 bits.
- El consumo de memoria crece cuadraticamente con la longitud de entrada; textos largos pueden requerir varios GB.

## Enlaces

- Hugging Face: https://huggingface.co/Berk/prefslate-97m-en
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Version 311M: https://huggingface.co/Berk/prefslate-311m-en
- Demo en navegador: https://berkgokden.com/prefslate-demo/
- PersonaChat (paper): https://arxiv.org/abs/1801.07243
- ParlAI (repositorio): https://github.com/facebookresearch/ParlAI
- Contacto del autor: berk@primaxiom.ai
