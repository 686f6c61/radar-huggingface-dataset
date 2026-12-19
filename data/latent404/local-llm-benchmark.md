# latent404/Local-LLM-Benchmark

## Resumen

Local LLM Benchmark v0.2.0 es un repositorio de evaluación reproducible publicado por el usuario latent404 en Hugging Face bajo licencia Apache 2.0. No se trata de un modelo de lenguaje, sino de un conjunto de scripts en Python (3.10 o superior, sin dependencias de terceros) destinados a medir el rendimiento de modelos ejecutados localmente mediante Ollama. El repositorio incluye un script principal (`benchmark.py`) que lanza cien preguntas con plantillas repetidas, aplica comprobaciones estrictas de coincidencia exacta y guarda los resultados en directorios con marca de tiempo en formato CSV y JSON.

El proyecto es relevante porque cubre una necesidad práctica habitual entre desarrolladores que despliegan modelos en local: comparar de forma sistemática la calidad de las respuestas, la latencia y el consumo de memoria de distintos modelos y cuantizaciones sobre el mismo hardware. La versión 0.2.0 documenta un resultado inicial para Qwen3-8B en cuantización Q4_K_M, con 82 de 100 comprobaciones estrictas superadas.

No se distribuyen pesos del modelo en este repositorio, y la información disponible no describe arquitectura, parámetros ni contexto, ya que el objeto del proyecto es la metodología de evaluación y no un modelo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un benchmark, no un modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el benchmark evalúa modelos externos en Ollama, por ejemplo Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (no se distribuyen pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado ni una arquitectura de red neuronal. Se compone de un script en Python (`benchmark.py`) que orquesta la ejecución de modelos servidos por Ollama y evalúa sus respuestas mediante un conjunto de cien preguntas con plantillas repetidas. El sistema de puntuación aplica comprobaciones estrictas de coincidencia exacta, además de comprobaciones Unicode limitadas a detectar caracteres cirílicos y respuestas vacías, y un bloque de veinte preguntas factuales sencillas.

La ejecución se controla mediante parámetros de línea de comandos como `--model qwen3:8b`, `--seed 42` y `--smoke` para una comprobación de una sola pregunta. Los resultados se almacenan en directorios con marca de tiempo en CSV y JSON. La monitorización de memoria de GPU es opcional y depende de `nvidia-smi`, con muestreo a nivel de dispositivo y no por modelo. No se documenta ningún proceso de entrenamiento, ajuste fino ni técnica de optimización de inferencia propia.

## Capacidades

- Evaluación reproducible de modelos locales servidos por Ollama mediante un script sin dependencias de terceros.
- Lanzamiento de cien preguntas con plantillas repetidas y puntuación por coincidencia exacta.
- Comprobaciones Unicode limitadas (detección de caracteres cirílicos y respuestas vacías).
- Bloque de veinte preguntas factuales sencillas.
- Registro de resultados en CSV y JSON en directorios con marca de tiempo.
- Modo `--smoke` para verificación rápida con una única pregunta.
- Muestreo opcional de memoria de GPU mediante `nvidia-smi` a nivel de dispositivo.
- Control de reproducibilidad mediante semilla (`--seed`).
- No incluye capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo.

## Casos de uso

- Comparación de cuantizaciones sobre el mismo hardware: ejecutar el benchmark con distintas variantes de un modelo (por ejemplo, Q4_K_M frente a Q5_K_M) y comparar las tasas de acierto y la latencia registradas en los ficheros JSON.
- Selección de modelo para despliegue local: usar los resultados de calidad y consumo de memoria para decidir qué modelo cabe en una GPU concreta antes de integrarlo en una aplicación.
- Integración en pipelines de CI: ejecutar `benchmark.py --smoke` como comprobación rápida tras actualizar Ollama o cambiar de versión de un modelo, detectando regresiones evidentes.
- Monitorización de rendimiento en estaciones de trabajo: registrar el uso de memoria de GPU con `nvidia-smi` durante la inferencia para dimensionar el hardware necesario.
- Investigación reproducible: fijar la semilla con `--seed` para que distintos equipos obtengan resultados comparables con el mismo conjunto de preguntas.
- Evaluación de modelos multilingües: las comprobaciones Unicode permiten detectar respuestas vacías o con caracteres cirílicos inesperados en modelos que deberían responder en otro idioma.
- Documentación de resultados internos: los ficheros CSV y JSON con marca de tiempo sirven como registro histórico de pruebas para comparar versiones de modelos a lo largo del tiempo.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es el siguiente:

| Modelo | Cuantizacion | Resultado |
|---|---|---|
| Qwen3-8B | Q4_K_M | 82/100 comprobaciones estrictas superadas |

El autor indica que el detalle completo está en `results.json`. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repositorio no requiere GPU para ejecutarse: es un script en Python 3.10 o superior sin dependencias de terceros.
- Requiere tener instalado Ollama y un modelo compatible descargado previamente.
- El muestreo de memoria de GPU es opcional y necesita `nvidia-smi` disponible en el sistema.
- No se especifican GPU recomendadas, VRAM mínima ni modelos de tarjeta concretos en la información disponible.
- No se documentan latencia ni throughput estimados; el autor advierte que las salidas cortas producen estimaciones de throughput ruidosas y que la duración de carga puede reflejar un modelo ya caliente en memoria.
- Opciones de despliegue: Ollama como servidor de inferencia; el benchmark se ejecuta como script independiente en línea de comandos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros benchmarks o herramientas comparables, ni datos de rendimiento de modelos alternativos más allá del resultado citado para Qwen3-8B Q4_K_M.

## Limitaciones y advertencias

- Cien preguntas con plantillas repetidas no son representativas de la inteligencia general, según advierte el propio autor.
- La puntuación por coincidencia exacta puede rechazar respuestas equivalentes formuladas de otra manera.
- Las comprobaciones Unicode solo detectan caracteres cirílicos y respuestas vacías; no establecen la corrección factual de las respuestas.
- Las comprobaciones factuales cubren únicamente veinte preguntas sencillas.
- La memoria de GPU se muestrea a nivel de dispositivo, no por modelo, por lo que puede incluir consumo de otros procesos.
- Las salidas cortas generan estimaciones de throughput con ruido.
- La duración de carga puede reflejar un modelo ya cargado en memoria (caché caliente), distorsionando las mediciones.
- No se distribuyen pesos de modelo en el repositorio.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio no es un modelo y no ofrece garantías sobre los resultados de evaluación.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/latent404/Local-LLM-Benchmark
