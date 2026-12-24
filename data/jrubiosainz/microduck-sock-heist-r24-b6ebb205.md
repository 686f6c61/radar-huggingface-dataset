# jrubiosainz/microduck-sock-heist-r24-b6ebb205

## Resumen

microduck-sock-heist-r24-b6ebb205 es una política para robótica simulada publicada en Hugging Face por el usuario jrubiosainz dentro del ecosistema microduck (entorno de simulación tipo arena para tareas de locomoción). No es un modelo generativo de lenguaje, sino una política de control (pipeline `robotics`, librería `microduck`) exportada a ONNX que resuelve la tarea "Sock Heist" de 6 metros en el Arena v5.

La política se construye como una composición de "tapes" de acciones grabadas: parte de las acciones registradas de la entrada de DenRakEiw (`microduck-songkran-duck-sock-heist-4690`, revisión a3344bcc), y optimiza 77 filas de control de piernas en el segundo tramo verde de la semilla 1 mediante solapamiento de seguimiento de zancada. Las semillas 2-5, la cabeza, todas las ventanas rojas y los últimos diez controles permanecen sin cambios respecto al modelo base.

El resultado es una política de búsqueda exacta sobre tapes grabados ("no network: exact-lookup over recorded tapes, no fallback") que obtiene 4,689 s de media en la evaluación completa de Arena v5 con cinco finalizaciones y `command_vx` de 0,2. Su relevancia es limitada y muy específica: es un artefacto de investigación sobre optimización de políticas por composición de acciones, sin capacidades de generalización declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control basada en tabla de búsqueda exacta sobre tapes de acciones grabadas; grafo original CA3 (correspondencia por distancia L1 sobre acción de 14 dimensiones); exportada como grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control por paso; 5 claves iniciales de acción cero usan la observación 19 para distinguir arranques) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara no reclamar ni conceder licencia sobre material upstream) |
| Formato de pesos | ONNX (`policy.onnx`, con `policy.onnx.build.json` para hashes de tape float32 y de prefijos) |

## Arquitectura y entrenamiento

La política no se entrena con gradient descent convencional. Se compone a partir de las acciones grabadas de `DenRakEiw/microduck-songkran-duck-sock-heist-4690` (commit a3344bcce043a3c595a1a305aa47a3c54abfd9fe), cuyo tiempo de referencia era 4,690 s. Sobre esa base se optimizan 77 filas de control de piernas correspondientes al segundo tramo verde de la semilla 1, usando solapamiento de seguimiento de zancada. Las semillas 2-5, la cabeza, todas las ventanas rojas y los últimos diez controles no se modifican.

La inferencia es una búsqueda exacta en una tabla ("exact-lookup over recorded tapes, no fallback"): el grafo original CA3 empareja la acción de 14 dimensiones por distancia L1, y las cinco claves iniciales de acción cero usan la observación 19 para distinguir los puntos de arranque. La política ignora las entradas de comando (`command_vx`). El repositorio incluye `policy.onnx.build.json` con los hashes del tape float32 y de los prefijos, y un recibo de reproducción en Linux x86-64 (`x86-replay-receipt.json`) que confirma 4,689 s de media, cinco finalizaciones y `command_vx` de 0,2 en procesos separados.

La idea de "fila más cercana" se atribuye a `a1rb4Ck/microduck-heist`, sin reutilizar código ni grafo de ese proyecto. El autor reconoce la autoría completa de los tapes upstream y no reivindica licencia sobre ellos.

## Capacidades

- Control de locomoción en el entorno simulado microduck Arena v5 para la tarea Sock Heist de 6 metros.
- Búsqueda exacta sobre cinco tapes grabados (semillas 1 a 5), con tiempos por semilla: 4,555 s, 5,020 s, 4,565 s, 4,575 s y 4,730 s.
- Distinción de cinco arranques mediante la observación 19 con acción inicial cero.
- Correspondencia de acción de 14 dimensiones por distancia L1 en el grafo CA3 original.
- Exportación a ONNX para despliegue en replays Linux x86-64.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües.
- No generaliza a semillas no vistas: la evaluación es explícitamente in-sample con las mismas cinco semillas usadas en la composición.

## Casos de uso

- Reproducción de referencia en Arena v5: usar `policy.onnx` junto con `x86-replay-receipt.json` para verificar en Linux x86-64 que la política reproduce los 4,689 s de media y las cinco finalizaciones declaradas, como línea base reproducible en experimentos de comparación de políticas.
- Estudio de composición de tapes: analizar cómo la optimización de 77 filas de control de piernas en el segundo tramo verde de la semilla 1 reduce el tiempo de 4,690 s a tiempos por semilla entre 4,555 s y 5,020 s, como caso de estudio metodológico sobre edición selectiva de políticas.
- Benchmark interno de búsqueda por vecino más cercano: evaluar el impacto de la correspondencia L1 sobre acciones de 14 dimensiones y del uso de la observación 19 para desambiguar arranques, en un entorno controlado con cinco semillas fijas.
- Validación de pipelines de exportación ONNX para robótica simulada: comprobar que el grafo exportado, los hashes de `policy.onnx.build.json` y el replay coinciden entre procesos independientes.
- Docencia sobre limitaciones de evaluación in-sample: emplear la ficha y el modelo como ejemplo explícito de política que no debe interpretarse como walker general, dado que las semillas de evaluación son las mismas que las de composición.
- Integración como donante de tapes: reutilizar filas concretas (por ejemplo, las de las semillas 2-5, la cabeza o las ventanas rojas, no modificadas) en composiciones posteriores, citando la revisión y el commit del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---:|---|
| Tiempo medio Arena v5 (5 semillas) | 4,689 s | Replay Linux x86-64 en procesos separados; in-sample |
| Finalizaciones | 5 de 5 | In-sample |
| command_vx | 0,2 | La política ignora las entradas de comando |
| Semilla 1 | 4,555 s | Donante: microduck-songkran-duck-sock-heist-4690@a3344bc |
| Semilla 2 | 5,020 s | Donante: microduck-songkran-duck-sock-heist-4690@a3344bc |
| Semilla 3 | 4,565 s | Donante: microduck-songkran-duck-sock-heist-4690@a3344bc |
| Semilla 4 | 4,575 s | Donante: microduck-songkran-duck-sock-heist-4690@a3344bc |
| Semilla 5 | 4,730 s | Donante: microduck-songkran-duck-sock-heist-4690@a3344bc |
| Modelo base (referencia) | 4,690 s | DenRakEiw/microduck-songkran-duck-sock-heist-4690 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni métricas equivalentes, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. No hay datos de tamaño de parámetros ni de consumo de memoria; el tamaño del repositorio en Hugging Face figura como 0.0 GB.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Despliegue: la model card indica replays en Linux x86-64 y exportación ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles. El dato de rendimiento disponible es el tiempo de tarea por semilla (4,555 s a 5,020 s), no latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Tiempo medio Arena v5 | Evaluacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| microduck-sock-heist-r24-b6ebb205 | Composicion de tapes, busqueda exacta | 4,689 s | In-sample (5 semillas) | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-sock-heist-4690 | Modelo base (donante de los tapes) | 4,690 s (referencia del autor) | no disponible | no disponible | Hugging Face |
| a1rb4Ck/microduck-heist | Idea de fila mas cercana | no disponible | no disponible | no disponible | Referenciado en la card; no se reutiliza codigo ni grafo |

## Limitaciones y advertencias

- Evaluación in-sample: las mismas cinco semillas se usaron para la composición y para la evaluación. El autor lo declara explícitamente y advierte de que no es un walker general ni una prueba sobre semillas no vistas.
- Sin generalización: la política es una búsqueda exacta en tabla, sin red neuronal de respaldo ("no fallback"); fuera de los tapes grabados no hay comportamiento definido.
- Ignora las entradas de comando (`command_vx`), por lo que no puede seguir consignas de velocidad o dirección.
- Solo simulación: la model card indica "Simulation only"; no hay validación en hardware físico.
- Licencia no disponible: el autor no reivindica ni concede licencia sobre el material upstream, lo que deja el uso comercial sin marco claro.
- Sin datos de parámetros, cuantizaciones ni consumo de memoria, lo que impide estimar requisitos de hardware con rigor.
- Riesgo de alucinación no aplica, pero sí existe riesgo de sobreinterpretar el 4,689 s como rendimiento general cuando es un resultado in-sample sobre cinco semillas fijas.
- El repositorio aparece con tamaño 0.0 GB y sin descargas ni likes; conviene verificar la integridad de los artefactos (ONNX, hashes y recibo de replay) antes de reutilizarlos.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-sock-heist-r24-b6ebb205
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4690
- Revisión del modelo base citada: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4690/tree/a3344bcce043a3c595a1a305aa47a3c54abfd9fe
- Proyecto referenciado por la idea de fila más cercana: https://huggingface.co/a1rb4Ck/microduck-heist
- Artefactos citados en la model card: `policy.onnx`, `policy.onnx.build.json`, `x86-replay-receipt.json`, `CREDITS`, `NOTICE` (en el repositorio del modelo)
