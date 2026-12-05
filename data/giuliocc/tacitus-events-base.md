# Giuliocc/tacitus-events-base

## Resumen

TACITUS Events Baseline v0.2.0 es un modelo de clasificación de tokens (token-classification) desarrollado por Giuliocc dentro del proyecto TACITUS, orientado a la extracción de eventos y sus participantes en textos en inglés. No es un transformer generativo al uso, sino un modelo lineal compacto con características hasheadas (feature-hashed linear model) y pesos de 16 bits, diseñado explícitamente para inferencia en CPU y en el navegador. Su tarea es identificar disparadores de eventos (event triggers) y, mediante un segundo componente, los participantes y roles asociados a cada evento.

El modelo se entrena sobre el corpus MAVEN-ARG (un dataset de extracción de argumentos de eventos) y se distribuye como un artefacto ligero (`model.json`) que se ejecuta con un runtime propio en JavaScript (`inference.js`). Su relevancia radica en el enfoque: en lugar de un modelo grande, apuesta por un detector lineal muy pequeño que puede ejecutarse localmente en el navegador sin GPU, sacrificando precisión a cambio de portabilidad y privacidad.

La versión documentada incluye un detector de disparadores (v0.2) con un micro-F1 de span exacto de 0,655 sobre 970 disparadores de test, y un ranker de participantes (v0.3) que mejora sustancialmente la identificación de roles respecto al clasificador de tokens anterior. El modelo está en fase temprana (0 descargas, 0 likes) y su licencia no está declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal con características hasheadas (feature-hashed linear model); no es un transformer |
| Parametros totales | no disponible (pesos en int16 con escalas por fila; tamano no declarado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como ventana fija; el componente de roles usa una ventana de ±90 tokens alrededor del disparador |
| Tipos de cuantizacion | Pesos nativos de 16 bits (int16 little-endian con signo, row-major, con escalas y sesgo por fila) |
| Idiomas soportados | Inglés (en) |
| Licencia | no disponible |
| Formato de pesos | `model.json` (formato propio int16); runtime `inference.js` en JavaScript |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura de transformer ni de red neuronal profunda convencional. Se trata de un clasificador lineal con características hasheadas, con pesos almacenados en formato int16 de 16 bits y escalas por fila, pensado para ejecutarse en CPU y en el navegador mediante un runtime JavaScript propio. El detector de disparadores se entrenó con 112.016 ejemplos o instancias de token por pasada de optimización.

El componente de participantes (v0.3) es un ranker de spans en CPU que puntúa spans contiguos de hasta ocho tokens alrededor de cada disparador concreto, usando el tipo de evento, los límites del span, el contexto local y la distancia al disparador. Se entrenó con 231.306 instancias de span del split de entrenamiento auditado de MAVEN-ARG. Los roles permitidos se derivan de las anotaciones no vacías observadas. El umbral seleccionado en desarrollo es 0,15 y hasta tres spans no solapados por rol. Las puntuaciones ordenan propuestas y no tienen interpretación como probabilidad calibrada. El particionado de test se extrae del fichero de desarrollo anotado de MAVEN-ARG antes del entrenamiento, ya que el test oficial etiquetado de MAVEN-ARG no está disponible.

## Capacidades

- Detección de disparadores de eventos (event triggers) en texto en inglés mediante clasificación de tokens.
- Extracción de participantes y asignación de roles por evento mediante un ranker de spans (v0.3).
- Restricción de roles de salida a los observados por tipo de evento.
- Ejecución en navegador y en CPU sin GPU, con runtime JavaScript (`inference.js`) y CLI offline en Node 20 o superior (`role_cli.cjs`).
- Procesamiento de peticiones JSON por stdin en modo CLI, con offsets en puntos de código Unicode (base cero, fin exclusivo).
- Límite de puntuación de participantes a 18 disparadores por pasaje en el CLI.
- Modo de disparador conocido: permite pasar un objeto `trigger` con `start`, `end` y `event_type` para inspeccionar participantes de una ocurrencia concreta.
- No soporta generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Análisis de documentos administrativos y civic tech: el modelo puede detectar eventos (solicitudes, publicaciones, aprobaciones) en pasajes de organismos públicos y extraer sus participantes, ejecutándose localmente en el navegador del usuario sin enviar datos a un servidor.
- Extracción de eventos en pipelines de periodismo de datos: integrado como paso de preprocesado para estructurar noticias en inglés en eventos y roles, con revisión humana posterior dado el bajo recall de participantes.
- Prototipado rápido de sistemas de información de eventos: al ser un artefacto ligero en `model.json` con runtime JS, permite iterar en el navegador sin infraestructura de GPU.
- Herramientas de privacidad por diseño: al ejecutarse en CPU y en el navegador (Source Lab), permite analizar pasajes sensibles sin salir del cliente, útil en entornos con requisitos de confidencialidad.
- Anotación asistida de corpus: el CLI offline puede proponer disparadores y spans candidatos para que anotadores humanos los validen, acelerando el etiquetado de datos de eventos.
- Evaluación comparativa de enfoques ligeros: sirve como baseline de referencia para medir cuánto se pierde (o se gana en portabilidad) frente a modelos transformer grandes en extracción de eventos.
- Filtrado y enrutado de documentos: detección de presencia de eventos de un tipo concreto para decidir si un pasaje pasa a un modelo mayor o a revisión humana.

## Benchmarks y rendimiento

Resultados declarados en la model card (F1 de span exacto). No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K, ya que el modelo no es generativo.

| Metrica | v0.2 token model F1 | v0.3 span ranker F1 |
|---|---:|---:|
| MAVEN-ARG internal holdout, gold triggers | 0,095 | 0,138 |
| MAVEN-ARG internal holdout, detected triggers | 0,072 | 0,096 |
| Fictional civic pilot, gold triggers | 0,118 | 0,348 |
| Fictional civic pilot, detected triggers | 0,105 | 0,294 |
| GOV.UK civic pilot, gold triggers | 0,123 | 0,174 |
| GOV.UK civic pilot, detected triggers | 0,080 | 0,115 |

Datos adicionales declarados:

| Metrica | Valor |
|---|---|
| Test exact span micro-F1 (disparadores) | 0,655 sobre 970 event triggers |
| Precisión de participantes en MAVEN-ARG con disparadores detectados | ~8 % |
| Candidatos distantes selectivos (recall holdout) | 11,14 % → 12,64 % |
| Candidatos distantes selectivos (precisión) | 8,39 % → 7,99 % |
| Candidatos distantes selectivos (F1) | 0,0957 → 0,0979 |
| Experimento de ventana amplia (spans gold disponibles) | 39,0 % → 60,5 % |
| Experimento de ventana amplia (F1 participantes con disparadores detectados) | 0,096 → 0,087 |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU y en el navegador; no requiere GPU.
- VRAM estimada: no aplica (inferencia en CPU/navegador); el tamano exacto del artefacto `model.json` no está declarado.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: sí, incluido navegador y Node 20 o superior para el CLI.
- Opciones de despliegue: runtime JavaScript propio (`inference.js`), CLI offline (`role_cli.cjs`), y el Space TACITUS Source Lab en Hugging Face.
- Latencia y throughput: no disponibles; el CLI limita la puntuación de participantes a 18 disparadores por pasaje, lo que sugiere un coste por disparador acotado pero no cuantificado.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otros modelos de extracción de eventos, y el enfoque (modelo lineal hasheado int16 para navegador) no tiene equivalentes directos documentados en la información disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TACITUS Events Baseline v0.2.0 | no disponible (lineal int16) | ventana ±90 tokens para roles | token-classification / extracción de eventos | no disponible | Hugging Face + Space |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Precisión de participantes muy baja: ~8 % en MAVEN-ARG con disparadores detectados; los spans propuestos deben verificarse contra el pasaje.
- El estado de aserción del evento es desconocido (no distingue afirmaciones, negaciones o informes).
- El test oficial etiquetado de MAVEN-ARG no está disponible; la partición de test se extrae del fichero de desarrollo anotado, lo que limita la comparabilidad con otros trabajos.
- Los benchmarks civic (Fictional civic pilot y GOV.UK) son pequeños y están anotados de forma provisional.
- Las puntuaciones del ranker no son probabilidades calibradas; el umbral de 0,15 se seleccionó en desarrollo.
- Solo soporta inglés.
- Riesgo de falsos positivos en informes, negaciones y eventos repetidos, según advierte el propio autor.
- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de usarlo en producción.
- Modelo en fase muy temprana (0 descargas, 0 likes) y versión de baseline; la API y los artefactos pueden cambiar.
- No es un modelo generativo: no sirve para resumen, respuesta a preguntas ni generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/tacitus-events-base
- Space TACITUS Source Lab: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab
- Código del toolkit (dentro del Space): https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/tree/main/toolkit
- Repositorio GitHub del toolkit: https://github.com/sargonxg/TCGC_TACITUS-Conflict-Grammar-Corpus_BENCHMARK/tree/main/source-toolkit
- Dataset de eventos y auditoría de splits: https://huggingface.co/datasets/Giuliocc/tacitus-events-data
- Benchmark civic: https://huggingface.co/datasets/Giuliocc/tacitus-civic-benchmark
- Runner portable: https://huggingface.co/spaces/Giuliocc/tacitus-source-lab/blob/main/toolkit/PORTABLE.md
