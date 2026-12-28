# jrubiosainz/microduck-tug-r613-89c70ab5

## Resumen

`jrubiosainz/microduck-tug-r613-89c70ab5` es una política de control entrenada para la modalidad Tug of War de la Microduck Arena, un entorno de simulación de robótica alojado en Hugging Face Spaces por Pollen Robotics. El modelo no es un modelo de lenguaje ni un controlador para un robot físico: es una política neuronal exportada en ONNX que genera acciones de control en un entorno simulado con MuJoCo.

La política es un remix ("merge") construido a partir de 19 modelos base publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). El autor aplica una búsqueda local sobre las últimas acciones de cada combate de rating y conserva los cambios únicamente cuando la puntuación mejora al reproducir la traza con el código de la Arena. El resultado declarado es una media de 169,179794 cm en cinco semillas de rating.

Su relevancia es acotada pero concreta: sirve como referencia reproducible de una política de competición en un benchmark de robótica simulada, con trazas verificadas y hash SHA-256 del fichero de política, lo que permite auditar exactamente qué se evaluó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (los modelos base declaran en su mayoría "sin licencia"; solo alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (ONNX Runtime 1.24.4 en la evaluación) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (número de capas, dimensión de las activaciones, tipo de capa de salida). Lo que sí se documenta es el proceso de construcción: la política parte de 19 checkpoints previos combinados mediante `base_model_relation: merge`, e incorpora una búsqueda propia que modifica un subconjunto de acciones cerca del final de cada combate de rating. Las primeras 26 acciones de cada combate se dejan intactas.

El procedimiento de validación es explícito: cada cambio se reproduce con el código de la Arena (entorno MuJoCo 3.10.0) y se conserva solo si la métrica de distancia en centímetros aumenta. El autor reporta que dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, con recibo en `x86-replay-receipt.json`. No se documentan datos de entrenamiento, número de episodios ni uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Generación de acciones de control para la tarea Tug of War en el entorno Microduck Arena (simulación MuJoCo).
- Ejecución de políticas en formato ONNX mediante ONNX Runtime, con inferencia reproducible en CPU x86_64.
- Reproducibilidad verificable: hash SHA-256 de la política (`89c70ab566e5d0edabb6829ddc034ea642dca948ddd379214ed45598dfafd0b4`) y recibo de replay.
- Cobertura de cinco semillas de rating con resultados individuales declarados.
- No soporta tool calling, ni razonamiento multi-paso, ni capacidades multilingües, ni visión o audio.
- No es un controlador para robot real; la model card lo restringe explícitamente a simulación.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo puede registrarse como entrada de la competición Tug of War y compararse con otras políticas publicadas usando el mismo runner y las mismas semillas.
- Reproducción de resultados de investigación: al incluir hash de la política y recibo de replay, sirve para verificar de forma independiente que una puntuación concreta (media de 169,179794 cm) es reproducible en el entorno declarado.
- Línea base para búsqueda local de políticas: el método descrito (modificar las últimas acciones y conservar solo las mejoras) puede reutilizarse como plantilla para optimizar otras políticas del mismo entorno.
- Estudio de combinación de modelos (merges) en robótica simulada: el repositorio documenta 19 fuentes con revisión exacta en `NOTICE`, lo que permite analizar el efecto de fusionar checkpoints de distintos autores.
- Docencia y formación en evaluación reproducible: el caso ilustra buenas prácticas de trazabilidad (hash, runner, versiones de dependencias) en un benchmark pequeño y ejecutable en CPU.
- Integración en pipelines de CI para entornos de simulación: al ser ONNX y ejecutarse con ONNX Runtime, puede lanzarse en un job de integración continua para detectar regresiones de política tras cambios en el entorno.

## Benchmarks y rendimiento

Resultados declarados por el autor en cinco semillas de rating (distancia en centímetros):

| Semilla | Resultado (cm) | Punto de partida | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169,71382 | `alinalabaz/tug-rating-v88` (169,19082 cm) | 0,523001 cm |
| Seed 2 | 169,21842 | `alinalabaz/tug-rating-v66` (169,13251 cm) | 0,085908 cm |
| Seed 3 | 168,93792 | `alinalabaz/tug-rating-v88` (168,93774 cm) | 0,000179 cm |
| Seed 4 | 169,47051 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm) | 0,001156 cm |
| Seed 5 | 168,55830 | `alinalabaz/tug-rating-v94` (168,55829 cm) | 0,000012 cm |
| Media | 169,179794 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB según Hugging Face, lo que sugiere un artefacto ONNX muy pequeño, pero no se publica el tamaño exacto del fichero de pesos.
- GPU recomendadas: no se especifican. La evaluación documentada se realizó en CPU x86_64 (runner 5 de la Arena) con ONNX Runtime 1.24.4.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación explícita en la model card.
- Opciones de despliegue: ONNX Runtime (versión documentada 1.24.4) y el código de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El entorno de referencia usa numpy 2.4.1 y MuJoCo 3.10.0, sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r613-89c70ab5` | Política ONNX (merge + búsqueda local) | Media 169,179794 cm en 5 semillas | no disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política ONNX | 169,19082 cm (Seed 1) y 168,93774 cm (Seed 3) | no disponible | Público en Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Política ONNX | 168,55829 cm (Seed 5) | no disponible | Público en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX | 169,46935 cm (Seed 4) | no disponible | Público en Hugging Face |

La comparación es directa porque todos los modelos citados compiten en la misma tarea y el propio autor documenta los puntos de partida exactos. La mejora de esta política frente a sus fuentes es pequeña en términos absolutos (entre 0,000012 cm y 0,523001 cm por semilla).

## Limitaciones y advertencias

- Restricción de uso explícita: la model card indica "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencias de los modelos base: la mayoría de las fuentes declaran no tener licencia; solo el trabajo de alexhegit es Apache-2.0. El autor indica que no relicencia el trabajo de terceros y que no pidió permiso previo a los autores; si algún autor objeta, pide abrir una discusión en el repositorio.
- Licencia del propio modelo: no disponible, lo que impide determinar condiciones de uso comercial con certeza.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo de texto), pero sí existe riesgo de sobreajuste a las semillas de rating evaluadas: las mejoras se obtienen modificando acciones cerca del final de cada combate y solo se validan en esas cinco semillas.
- Limitación de generalización: el método de búsqueda local sobre las últimas acciones puede no transferir a otros escenarios, semillas no vistas o variantes del entorno.
- Dependencia de versiones: la reproducibilidad declarada está ligada a numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; cambios de versión pueden alterar los resultados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validación externa más allá del recibo del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la Seed 1 y Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente de la Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente de la Seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente de la Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Fuente de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Fuente de rumezhak: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de DenRakEiw: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
