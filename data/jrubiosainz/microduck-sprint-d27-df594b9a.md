# jrubiosainz/microduck-sprint-d27-df594b9a

## Resumen
`microduck-sprint-d27-df594b9a` es una política (policy) de control para robótica simulada publicada por el usuario de Hugging Face jrubiosainz, concebida como entrada para la Microduck Arena 2 m Sprint. No es un modelo de lenguaje ni un controlador de robot real: reproduce acciones grabadas sobre los cinco arranques oficiales de la arena y funciona como walker general.

El modelo es un remix en el que, según el propio autor, no hay nada nuevo: la técnica de carrera y el paso amplio pertenecen a dafrost22 (`rosscomp-shuffle-v1`), y las cinco ejecuciones proceden de publicaciones de otros participantes (DenRakEiw, dafrost22 y alinalabaz), replicadas sin cambios. Su interés radica en su resultado agregado en la arena (media de 0,786 s) y en que documenta un linaje de merges y reutilización de políticas ONNX, no en una innovación arquitectónica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal exportada a ONNX; librería `microduck`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nativo ONNX) |
| Idiomas soportados | no disponibles (modelo robótico, no lingüístico) |
| Licencia | no disponible (los modelos base no declaran licencia) |
| Formato de pesos | ONNX |

Otros metadatos: pipeline `robotics`, tamaño del repo 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-26. SHA-256 de la política: `df594b9a227fcd3d5d0174f8feff599c19985e48106c3dd71ab210f9e106b63a`.

## Arquitectura y entrenamiento
No se proporciona información sobre la arquitectura interna más allá de que la política se distribuye en formato ONNX y se ejecuta con la librería `microduck`. El autor indica que el modelo es un merge, con relación `base_model_relation: merge`, a partir de `DenRakEiw/microduck-quacktum-leap-v4-0785`, `dafrost22/microduck-rosscomp-shuffle-v1` y `alinalabaz/microduck-sprint-tape-v5`.

El linaje es encadenado: `rosscomp-shuffle-v1` (dafrost22) fue el punto de partida de `sprint-tape-v5` (alinalabaz), y este, a su vez, de `quacktum-leap-v4-0785` (DenRakEiw). El propio documento añade que la idea de búsqueda del vecino más cercano ("nearest-row lookup") se inspira en `a1rb4Ck/microduck-heist`. No hay datos sobre número de tokens, composición del dataset, ni fases de RLHF o DPO (no aplicables en su formulación habitual).

## Capacidades
- Efectuar el sprint de 2 m en la Microduck Arena sobre los cinco arranques oficiales, mediante reproducción de acciones grabadas.
- Selección de acción por búsqueda del vecino más cercano, según la idea atribuida a `a1rb4Ck/microduck-heist`.
- Ejecución en simulación con MuJoCo y ONNX Runtime, integrable en el runner de la arena.
- No es un walker general: no se ha entrenado ni validado para condiciones distintas de los cinco arranques oficiales.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso
- Evaluación comparativa en la Microduck Arena: ejecutar la política con el runner oficial (versión 5) y obtener tiempos reproducibles por semilla (0,780–0,790 s) para contrastarlos con otras entradas.
- Reproducción de resultados en Linux x86_64: el autor documenta tiempos idénticos en dos ejecuciones con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; sirve como referencia de reproducibilidad.
- Punto de partida para experimentos de merge: al ser un remix puro, permite estudiar cómo se combinan políticas derivadas de los tres modelos base sin introducir componentes nuevos.
- Verificación de trazabilidad y linaje de políticas: el fichero `NOTICE` fija la revisión exacta de cada fuente y el `x86-replay-receipt.json` registra la medición, útil en auditorías de procedencia.
- Baseline ligero para pipelines de simulación: al ser ONNX y de tamaño de repo 0 GB, puede cargarse en entornos de CI sin dependencias pesadas (numpy, MuJoCo, ONNX Runtime).
- Docencia o demostración de competición robótica simulada: ilustra el bucle completo de exportación a ONNX, ejecución en MuJoCo y medición de tiempos en la arena.
- Seguimiento longitudinal del récord de la arena: con 0,786 s de media, permite analizar la mejora de 20 ms atribuida a `rosscomp-shuffle-v1` frente a publicaciones anteriores.

## Benchmarks y rendimiento
El único dato publicado es el rendimiento en la Microduck Arena 2 m Sprint, medido en Linux x86_64 con el runner 5 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con la misma traza y los mismos tiempos en dos ejecuciones:

| Semilla | Tiempo (s) | Origen |
|---|---:|---|
| 1 | 0.785 | `quacktum-leap-v4-0785` de DenRakEiw, sin cambios |
| 2 | 0.790 | `quacktum-leap-v4-0785` de DenRakEiw, sin cambios |
| 3 | 0.785 | `rosscomp-shuffle-v1` de dafrost22, sin cambios |
| 4 | 0.790 | `quacktum-leap-v4-0785` de DenRakEiw, sin cambios |
| 5 | 0.780 | `quacktum-leap-v4-0785` de DenRakEiw, sin cambios |
| Media | 0.786 | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no son aplicables a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño del repo es 0,0 GB y no se publican parámetros del modelo.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible (no se indica requisito de GPU; el runner documentado corre en Linux x86_64 con ONNX Runtime).
- Opciones de despliegue: ONNX Runtime (versión documentada 1.24.4) junto con MuJoCo 3.10.0 y numpy 2.4.1, a través de la librería `microduck`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; sí se documentan tiempos de finalización de carrera (media 0,786 s en la arena).

## Comparativa con modelos similares

| Modelo | Relación | Tiempo medio en arena (s) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| `jrubiosainz/microduck-sprint-d27-df594b9a` | Remix de los siguientes | 0.786 | no disponible | Hugging Face (0 descargas) |
| `DenRakEiw/microduck-quacktum-leap-v4-0785` | Modelo base incluido | 0.785 / 0.790 / 0.785 / 0.790 / 0.780 por semilla | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-shuffle-v1` | Modelo base (récord previo, −20 ms) | 0.785 (semilla 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-sprint-tape-v5` | Modelo base intermedio | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Reproduce acciones grabadas en los cinco arranques oficiales; no generaliza a otras condiciones y no es un walker general.
- Es un remix sin aportes propios: el mérito corresponde a DenRakEiw, dafrost22 y alinalabaz; la idea de búsqueda del vecino más cercano se atribuye a `a1rb4Ck/microduck-heist`.
- Licencias: los modelos fuente no declaran licencia, por lo que no se relicencia su trabajo; se cita a los Términos de Servicio de Hugging Face y el autor no pidió permiso a los autores originales. Antes de un uso comercial habría que revisar cada fuente por separado.
- Riesgo de sobrerrepresentación del resultado: los tiempos de 0,780–0,790 s corresponden a políticas de terceros replicadas sin cambios, no a mejoras de esta entrada.
- Se ha medido solo en Linux x86_64 con versiones concretas de numpy, MuJoCo y ONNX Runtime; otros entornos no están validados.
- No se especifican parámetros, arquitectura ni requisitos de hardware, lo que dificulta evaluar coste de inferencia o portabilidad.
- Sin descargas ni likes registrados y sin idiomas declarados (es un modelo robótico, no lingüístico).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-sprint-d27-df594b9a
- `DenRakEiw/microduck-quacktum-leap-v4-0785`: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v4-0785
- `dafrost22/microduck-rosscomp-shuffle-v1`: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- `alinalabaz/microduck-sprint-tape-v5`: https://huggingface.co/alinalabaz/microduck-sprint-tape-v5
- `a1rb4Ck/microduck-heist` (idea citada): https://huggingface.co/a1rb4Ck/microduck-heist
- Ficheros citados en la model card: `x86-replay-receipt.json`, `NOTICE`, `CREDITS` (en el propio repositorio del modelo).
