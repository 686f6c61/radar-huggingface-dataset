# HopitAI/hopper-g

## Resumen

Hopper (G) es un adaptador LoRA sobre el modelo Qwen3.5-4B desarrollado por HopitAI, diseñado para responder preguntas de decisión tipadas en un único pase forward. En lugar de generar texto razonado, el adaptador lee la probabilidad asignada a cada letra de opción y aplica un mapa de calibración específico por tipo de decisión. Es la variante de propósito general de Hopper, un proyecto que sirve el adaptador junto con código propio alojado en GitHub.

La versión actual es Hopper (G) 1.3 (revisión `8b4cd7c`, etiqueta `g-1.3.0`), publicada el 28 de septiembre de 2026. Se entrenó continuando desde Hopper (G) 1.2 con 6.400 nuevos ítems de decisión generados por código, cubriendo aritmética con fechas, políticas largas con excepciones y precedencia, búsquedas en múltiples tablas, ambigüedad, probabilidad, listas de verificación de seguridad y juicio, y trampas de instrucciones inyectadas.

El modelo es relevante porque aborda una tarea concreta —clasificación de decisiones con calibración— con un enfoque de un solo pase, sin cadena de razonamiento generada. Su licencia es exclusivamente de investigación y demostración, lo que limita su uso en producción comercial. El tamaño del repositorio es de 0,3 GB y acumula 45 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (base Qwen3.5-4B) |
| Parametros totales | 4B (modelo base); adaptador LoRA de tamaño no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés |
| Licencia | research-and-demo (other) |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-4B, un transformer decoder de 4.000 millones de parámetros. La innovación principal no está en la arquitectura del modelo base, sino en la estrategia de inferencia: Hopper lee la probabilidad de cada letra de opción en un único pase forward y aplica un mapa de calibración por tipo de decisión. No genera razonamiento intermedio ni cadenas de pensamiento; su salida es una distribución de probabilidad sobre las opciones presentadas.

El entrenamiento de la versión 1.3 partió del adaptador de Hopper (G) 1.2 y añadió 6.400 ítems de decisión generados por código, con cada respuesta calculada y verificada programáticamente. Los datos cubren aritmética con fechas, políticas largas con excepciones y precedencia, búsquedas en múltiples tablas, ambigüedad, probabilidad, listas de verificación de seguridad y juicio, compensaciones, pares de paráfrasis y trampas de instrucciones inyectadas. Se mantuvieron datos de entrenamiento anteriores bajo la misma restricción de retención que en 1.2. El autor indica que los datos de entrenamiento de Hopper 1.0 incluían pasajes de RACE (solo investigación no comercial) y material generado con LLM.

## Capacidades

- Clasificación de decisiones tipadas: responde preguntas de opción múltiple leyendo la probabilidad de cada letra de opción en un solo pase forward.
- Calibración por tipo de decisión: aplica un mapa de calibración específico para cada familia de decisión.
- Aritmética con fechas y cálculos verificables.
- Lectura de políticas largas con excepciones y reglas de precedencia.
- Búsquedas en múltiples tablas y resolución de consultas estructuradas.
- Manejo de ambigüedad y pares de paráfrasis.
- Evaluación de probabilidad y compensaciones (trade-offs).
- Listas de verificación de seguridad y juicio.
- Detección de trampas de instrucciones inyectadas.
- No soporta tool calling ni function calling (no documentado).
- No soporta agentes ni razonamiento multi-paso generativo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Clasificación de tickets de soporte: el modelo puede asignar una categoría o prioridad a un ticket leyendo las opciones predefinidas y devolviendo la probabilidad calibrada de cada una, lo que permite umbrales de confianza ajustados por tipo de incidencia.
- Enrutamiento de consultas en sistemas de atención al cliente: dado un conjunto de destinos posibles, Hopper selecciona el más probable en un solo pase, adecuado para pipelines de baja latencia que no requieren generación de texto.
- Verificación de políticas internas: el modelo lee políticas largas con excepciones y precedencia y responde si una acción concreta está permitida, denegada o requiere revisión, usando la calibración para marcar casos ambiguos.
- Evaluación de seguridad y cumplimiento: con listas de verificación de seguridad, el adaptador clasifica si una solicitud o contenido cumple los criterios establecidos, útil como filtro previo en pipelines de moderación.
- Resolución de consultas sobre tablas de datos: el modelo puede responder preguntas de búsqueda en múltiples tablas seleccionando la opción correcta entre candidatos, adecuado para asistentes de consulta estructurada.
- Detección de instrucciones inyectadas: entrenado con trampas de instrucciones, puede clasificar si un texto contiene un intento de manipulación, como capa de defensa en sistemas expuestos a entradas de usuario.
- Puntuación de opciones en encuestas y estudios: la lectura de probabilidades por opción permite obtener distribuciones calibradas en lugar de respuestas categóricas, útil para análisis de preferencias.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| Jev Decision Index (edición 0.2.1, 27 sep 2026) | 40,77 (#16 de 68) | Hopper (G) 1.2; el mejor de los modelos de 4B (Decider 4B: 40,70) |
| JevBench | no medido | Solicitada medición de 1.3 como fila separada (issue #112); Hopper 1.0 obtuvo 59,43 (v1.4.2.2) |
| Conjunto privado de decisión (2.700 ítems, 9 familias) | +1,7 puntos sobre 1.2 (IC 95% bootstrap: +0,5 a +2,9) | Evaluación propia del autor, no oficial; por debajo del umbral preregistrado de +3,0 |
| Comprobaciones de regresión frente a Hopper 1.0 | +2,3 puntos agrupados (cota inferior unilateral 95%: +1,9) | Lectura de documentos, numérico, paráfrasis, abstención, enrutamiento, calibración y conocimiento general; supera todos los mínimos registrados |
| Calibración en nivel difícil | 83,5 | Bajo el mapa de calibración publicado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en precisión completa requiere del orden de 8-10 GB, y en cuantización de 4 bits alrededor de 3-4 GB, aunque el adaptador LoRA añade una sobrecarga mínima.
- GPU recomendadas: no disponible. Por tamaño del modelo base, cabría esperar funcionamiento en GPUs consumer con suficiente VRAM, pero el autor no publica requisitos.
- Compatibilidad con GPU consumer: no confirmada por el autor; el tamaño del modelo base (4B) sugiere que podría caber en GPUs consumer de gama alta, pero no hay datos oficiales.
- Opciones de despliegue: el autor sirve el modelo con el código de Hopper en https://github.com/hopit-ai/hopper. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño de un solo pase forward sugiere baja latencia comparado con modelos que generan razonamiento, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hopper (G) 1.2 | 4B (base) + LoRA | no disponible | Jev Decision Index: 40,77 (#16/68) | research-and-demo | Hugging Face |
| Decider 4B | 4B | no disponible | Jev Decision Index: 40,70 | no disponible | no disponible |
| Hopper 1.0 | 4B (base) + LoRA | no disponible | JevBench: 59,43 (v1.4.2.2) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (clasificación de decisiones con calibración) en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el modelo está entrenado y evaluado en inglés, sin soporte multilingüe documentado.
- No genera razonamiento: lee opciones y devuelve probabilidades; no produce cadenas de pensamiento ni explicaciones.
- Dificultad con registros incompletos: rara vez concluye "sin coincidencia" o "no se puede determinar" cuando un registro explícitamente incompleto deja una búsqueda multi-paso sin resolver; la versión 1.3 no corrigió este problema.
- Licencia restrictiva: uso exclusivamente de investigación y demostración; no se permite uso comercial. Los datos de entrenamiento incluyen pasajes de RACE (solo investigación no comercial) y material generado con LLM.
- Rendimiento por debajo del umbral propio: la mejora de 1.3 sobre 1.2 (+1,7) queda por debajo del +3,0 preregistrado por el autor, y una ejecución con un cuarto de los datos nuevos obtuvo un resultado similar (+2,1), lo que sugiere rendimientos decrecientes.
- Sin medición en JevBench: la versión 1.3 no ha sido evaluada en JevBench, por lo que no hay predicción de su resultado en ese benchmark.
- Riesgo de alucinación: no documentado explícitamente, pero al tratarse de un modelo de clasificación calibrada, la salida es una distribución de probabilidad y no una respuesta verificada; la calibración en nivel difícil es de 83,5, lo que implica un margen de error no despreciable.
- Sesgos: no documentados en la información disponible.
- Contexto: la longitud de contexto del modelo base no se especifica en la ficha del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/HopitAI/hopper-g
- Modelo Hopper original: https://huggingface.co/HopitAI/hopper
- Repositorio de código: https://github.com/hopit-ai/hopper
- Jev Decision Index: https://huggingface.co/spaces/multimodalart/jev-decision-index
- Resultados del Decision Index: https://huggingface.co/datasets/HopitAI/hopper-g-decision-index-results
- JevBench: https://benchmarkheaven.com/jev-models
- Issue de JevBench para Hopper (G) 1.3: https://github.com/fstandhartinger/jevbench/issues/112
