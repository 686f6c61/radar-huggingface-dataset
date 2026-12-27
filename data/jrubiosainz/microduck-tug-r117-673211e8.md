# jrubiosainz/microduck-tug-r117-673211e8

## Resumen

`microduck-tug-r117-673211e8` es una política de control para robótica simulada, creada por el usuario de Hugging Face `jrubiosainz`, que participa en la competición Tug of War de la Microduck Arena de Pollen Robotics. El modelo no es un LLM ni un modelo generativo: su pipeline es `robotics` y su librería es `microduck`, y está pensado para actuar en un entorno de simulación MuJoCo (versión 3.10.0 mencionada en la model card), no para controlar un robot real.

Técnicamente, es el resultado de aplicar una búsqueda propia (ajuste de un conjunto reducido de valores de acción al final de cada combate) sobre políticas ya publicadas por otros participantes de la arena: alinalabaz, DenRakEiw, rumezhak, GinDuck y alexhegit. El modelo es un merge (`base_model_relation: merge`) construido a partir de 19 modelos base del ecosistema `microduck`.

Su relevancia ahora es acotada pero interesante: muestra cómo una pequeña política de control en red neuronal puede optimizarse mediante búsqueda sobre simulaciones reproducibles, con evidencia de replicabilidad (dos procesos Linux x86_64 independientes dan los mismos resultados y la misma traza). El modelo logra una media de 169.007229 cm en las cinco pruebas "Rating bout", frente a los valores de partida de sus fuentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (política de control en red neuronal del ecosistema Microduck; no se describe la topología) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el autor señala que las fuentes de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia; solo el trabajo de alexhegit es Apache-2.0 y se incluye el texto de licencia) |
| Formato de pesos | ONNX (según las etiquetas del repositorio y la mención a ONNX Runtime 1.24.4) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. La información disponible indica que el modelo es un merge de 19 políticas del ecosistema Microduck, todas ellas publicadas por otros participantes a excepción de una heredada propia (`microduck-tug-cup8-a66-g66-centre`). El tag `onnx` y la referencia a ONNX Runtime 1.24.4 confirman que la política se exporta y ejecuta en formato ONNX.

El entrenamiento no fue convencional. Según el README, el autor aplica una búsqueda local sobre los últimos pasos de cada combate: cada "rating bout" parte de la mejor ejecución publicada para ese semilla, y la búsqueda modifica unos pocos valores de acción cerca del final de la partida. Cada cambio se reproduce con el código de la Arena y se conserva solo si la puntuación sube. Las primeras 26 acciones de cada combate no se tocan. El SHA-256 de la política (`673211e8e4c1e0374f824f4511d27b882c941ee1ce4fa608f60f19587d301ea7`) está publicado para verificación.

La evidencia de reproducibilidad es explícita: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza, con un recibo adjunto (`x86-replay-receipt.json`).

## Capacidades

- Control de una política neuronal en el entorno simulado Tug of War de la Microduck Arena.
- Ejecución en formato ONNX con ONNX Runtime sobre CPU x86_64, sin requisitos de GPU mencionados.
- Reproducibilidad determinista: el mismo peso produce los mismos resultados y la misma traza en dos procesos independientes.
- Comportamiento diferenciado por semilla: incluye política específica para cada uno de los cinco "rating bouts" y una red común (`microduck-tug-cup8-a66-g66-centre`) para el resto de combates de copa.
- No soporta tool calling, razonamiento multi-paso, agentes, generación de texto ni capacidades multilingües: no es un modelo de lenguaje.
- No debe usarse como controlador de un robot real, según el propio autor.

## Casos de uso

- Investigación en optimización de políticas simuladas: sirve como caso de estudio reproducido de cómo una búsqueda local en los últimos pasos de una trayectoria puede mejorar una política existente sin reentrenar la red completa.
- Benchmarking en la Microduck Arena: el modelo está preparado para competir en la competición Tug of War de Pollen Robotics y sirve como referencia pública de puntuación (media de 169.007229 cm en los cinco combates rating).
- Reproducibilidad de experimentos: el recibo `x86-replay-receipt.json` permite a terceros verificar que una política ONNX ejecutada con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produce resultados idénticos en dos procesos independientes.
- Educación en control robótico y simulación: útil para ilustrar un flujo completo de evaluación de políticas sobre MuJoCo con métricas explícitas por semilla.
- Punto de partida para nuevas búsquedas: al estar construido sobre 19 modelos base y tener trazabilidad por semilla, puede servir a otros investigadores como base para nuevos ajustes en la arena.
- Evaluación de estrategias de merge: el constructor (`base_model_relation: merge`) sobre 19 modelos base permite estudiar cómo se combinan políticas de distintos autores en un mismo entorno simulado.

## Benchmarks y rendimiento

Resultados publicados en la model card para los cinco "rating bouts" (puntuación en centímetros):

| Rating bout | Resultado (cm) | Origen del punto de partida | Mejora atribuida a esta búsqueda |
|---|---|---|---|
| Seed 1 | 169.05867 | `alinalabaz/microduck-tug-rating-v45` | Sin cambios |
| Seed 2 | 169.12681 | `DenRakEiw/microduck-git-pull-force-v17v-169007` | Misma puntuación; 12 valores de acción ajustados |
| Seed 3 | 168.82380 | `alinalabaz/microduck-tug-rating-v23` | +0.000489 cm |
| Seed 4 | 169.46886 | `DenRakEiw/microduck-git-pull-force-v17i-169006` | +0.000602 cm |
| Seed 5 | 168.55799 | `alinalabaz/microduck-tug-rating-v45` | Sin cambios |
| Media | 169.007229 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni corresponde a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica. El formato es ONNX y la model card cita ejecución sobre CPU Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- GPU recomendadas: no disponibles; no se menciona uso de GPU en la información proporcionada.
- Ejecución en GPU consumer: no disponible; no hace falta GPU para lo descrito.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1, según el runner de referencia del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Se menciona que dos procesos independientes sobre el runner 5 dieron los mismos resultados, pero no cifras de tiempo.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación media / referencia | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r117-673211e8` (este) | Política ONNX para Microduck Arena (merge de 19 bases) | 169.007229 cm en 5 rating bouts | No disponible (fuentes sin licencia, excepto alexhegit Apache-2.0) | Pública en Hugging Face, 0 descargas, 0 likes en la fecha consultada |
| `alinalabaz/microduck-tug-rating-v45` | Política de la arena (fuente) | Fuente de los seeds 1 y 5 | No disponible | Pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17i-169006` | Política de la arena (fuente) | Fuente del seed 4 | No disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política propia usada para los combates de copa | No disponible | No disponible | Pública en Hugging Face |

No hay modelos comparables fuera del ecosistema Microduck Tug of War disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real ("Not a controller for a real robot").
- La mejora atribuida a esta búsqueda es marginal en varios de los cinco combates (0.000489 cm en seed 3, 0.000602 cm en seed 4, y sin cambios en seeds 1 y 5). En seed 2 no cambia la puntuación aunque se ajusten 12 valores de acción.
- La política se apoya en 19 modelos base de otros autores; la model card advierte de que alinalabaz, DenRakEiw, rumezhak y GinDuck no declararon licencia, y que el autor no solicitó permiso antes de publicar este merge.
- Riesgo de atribución: el autor aclara que su trabajo no re-licencia el material de terceros y pide a los autores afectados que abran una discusión si se oponen.
- No hay información sobre sesgos, idioma, alucinación ni seguridad: no aplica directamente a una política de control, pero el modelo es dependiente del entorno exacto (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1) y de las versiones del runner 5.
- Tamaño de repositorio 0.0 GB según la ficha de Hugging Face; 0 descargas y 0 likes en la fecha de consulta (2026-12-27).
- No se detalla la arquitectura ni el número de parámetros, por lo que no es posible evaluar su coste computacional con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r117-673211e8
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Fuentes citadas en la model card (todas en Hugging Face):
  - `jrubiosainz/microduck-tug-cup8-a66-g66-centre`
  - `alinalabaz/microduck-tug-rating-v45`
  - `DenRakEiw/microduck-git-pull-force-v17v-169007`
  - `alinalabaz/microduck-tug-rating-v23`
  - `DenRakEiw/microduck-git-pull-force-v16-169004`
  - `DenRakEiw/microduck-git-pull-force-v17i-169006`
  - `alinalabaz/microduck-tug-rating-v22`
  - `alinalabaz/microduck-tug-rating-v21`
  - `alinalabaz/microduck-tug-rating-v20`
  - `DenRakEiw/microduck-git-pull-force-v17-169005`
  - `alinalabaz/microduck-tug-cup8`
  - `DenRakEiw/microduck-git-pull-force-rating-v2-169002`
  - `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`
  - `alinalabaz/microduck-tug-rating-v19`
  - `alinalabaz/microduck-tug-rating-v7`
  - `rumezhak/microduck-tug-cup7-tug14-search-own`
  - `DenRakEiw/microduck-songkran-duck-tug14`
  - `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa`
  - `alexhegit/microduck-tug-rocm`
- Evidencia de reproducibilidad citada: `x86-replay-receipt.json` (incluido en el repositorio del autor, junto con `NOTICE`).
