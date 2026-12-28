# jrubiosainz/microduck-tug-r825-0fff2ee5

## Resumen

`jrubiosainz/microduck-tug-r825-0fff2ee5` es una política de control para robótica simulada, publicada por el usuario jrubiosainz en el ecosistema Microduck y pensada exclusivamente como participante en la competición Tug of War de la Microduck Arena. No es un modelo de lenguaje: se trata de una política entrenada para controlar un robot simulado en MuJoCo, exportada en formato ONNX y consumida mediante la librería `microduck`.

El modelo es un remix construido por fusión (`base_model_relation: merge`) de veinte políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Cada una de las cinco rondas de rating parte de la mejor puntuación publicada para esa semilla y aplica una búsqueda local sobre las acciones finales de la ronda, conservando el cambio solo si mejora la puntuación al reproducirla con el código de la Arena.

Su relevancia es acotada pero clara: documenta un resultado medio de 169,337631 cm en las cinco rondas de rating, con evidencia reproducible (hash SHA-256 de la política y recibo de repetición en dos procesos Linux x86_64 independientes). Es un artefacto de investigación en optimización de políticas para entornos simulados, no un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control en red neuronal exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible (el autor declara que las fuentes no especifican licencia salvo el trabajo de alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, número de parámetros ni función de activación). Lo que sí se documenta es el proceso de construcción: el modelo es un merge de veinte políticas base y aplica una búsqueda sobre las acciones cercanas al final de cada ronda de rating, dejando intactas las primeras 26 acciones de cada ronda. La validación se realiza reproduciendo la ronda con el código propio de la Arena y aceptando la modificación únicamente si la puntuación mejora.

El entrenamiento original de las políticas fuente no está detallado en esta ficha; se remite a las model cards de cada repositorio base. El artefacto se evalúa en el entorno de simulación de la Arena (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1 sobre Linux x86_64, runner 5).

## Capacidades

- Control de un robot simulado en la prueba Tug of War de la Microduck Arena.
- Ejecución de políticas en formato ONNX mediante la librería `microduck`.
- Reproducibilidad verificada: dos procesos independientes producen los mismos cinco resultados y la misma traza.
- Resultados por semilla: 169,71931 cm (seed 1), 169,23400 cm (seed 2), 168,93792 cm (seed 3), 169,47539 cm (seed 4) y 169,32154 cm (seed 5).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No es un controlador para un robot real; uso exclusivamente en simulación.

## Casos de uso

- Participación en la Microduck Arena Tug of War: el modelo está preparado para presentarse como entrada en la competición y obtener una puntuación media de 169,337631 cm en las cinco semillas de rating.
- Investigación en optimización de políticas por búsqueda local: sirve como ejemplo reproducible de cómo una búsqueda sobre las últimas acciones mejora una política base sin reentrenarla.
- Reproducción de experimentos: el hash SHA-256 y el recibo `x86-replay-receipt.json` permiten verificar que una ejecución coincide bit a bit con la publicada.
- Benchmarking de políticas de control en simulación: puede usarse como referencia de puntuación frente a otras entradas de la Arena.
- Estudio de fusiones de modelos (`merge`) en el dominio de políticas robóticas, dado que el modelo combina veinte fuentes con relación de merge declarada.
- Docencia sobre verificación de artefactos de IA: el repositorio ilustra buenas prácticas de trazabilidad (hash, recibo de repetición, créditos con revisión exacta en `NOTICE`).

## Benchmarks y rendimiento

| Semilla | Puntuación (cm) | Origen de la ronda base | Mejora aportada por esta búsqueda |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm) | +0,000191 cm |
| Seed 2 | 169,23400 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,101489 cm |
| Seed 3 | 168,93792 | jrubiosainz `tug-r613-89c70ab5` (168,93792 cm) | sin cambios |
| Seed 4 | 169,47539 | alinalabaz `tug-rating-v126` (169,47539 cm) | sin cambios |
| Seed 5 | 169,32154 | alinalabaz `tug-rating-v129` (169,32154 cm) | sin cambios |
| Media | 169,337631 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del repositorio es de 0,0 GB y no se especifican pesos ni parámetros).
- GPU recomendadas: no disponible; el modelo se ejecuta en CPU x86_64 con ONNX Runtime 1.24.4 y numpy 2.4.1 según la evidencia publicada.
- Compatibilidad con GPU de consumo: no confirmada; el entorno de referencia es CPU Linux x86_64 (runner 5).
- Opciones de despliegue: ONNX Runtime; librería `microduck`; integración con la Microduck Arena (MuJoCo 3.10.0).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación de referencia (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r825-0fff2ee5` | Política ONNX (merge + búsqueda) | 169,337631 (media) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base | 169,71912 (seed 1) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX (fine-tuning) | no disponible | no disponible | Hugging Face |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencias heterogéneas: las fuentes no declaran licencia salvo el trabajo de alexhegit (Apache-2.0); el autor no relicencia el resto y no pidió permiso previo a los demás autores. Cualquier uso comercial requiere revisar cada fuente.
- La mejora sobre las rondas base es mínima en tres de las cinco semillas (0,000191 cm en seed 1; sin cambios en seeds 3, 4 y 5).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes; las filas de idiomas y contexto no aplican.
- Riesgo de alucinación: no aplica en su forma habitual, pero la política puede comportarse de forma impredecible fuera de las condiciones de la Arena (semillas no probadas o entornos distintos).
- Sesgos conocidos: no disponibles.
- La primera porción de cada ronda (primeras 26 acciones) no fue modificada por la búsqueda; el margen de mejora está limitado por diseño.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r825-0fff2ee5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base `jrubiosainz/microduck-tug-r613-89c70ab5`: https://huggingface.co/jrubiosainz/microduck-tug-r613-89c70ab5
- Política base `alinalabaz/microduck-tug-rating-v126`: https://huggingface.co/alinalabaz/microduck-tug-rating-v126
- Política base `alinalabaz/microduck-tug-rating-v129`: https://huggingface.co/alinalabaz/microduck-tug-r129 (no confirmado; consulte la model card del repositorio)
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de prueba: `x86-replay-receipt.json` en el repositorio del modelo
- Hash de la política: SHA-256 `0fff2ee519d8d1e0d9ce22ef2fac9ba1b13e7fcbf31042bd778d3856dd907d0d`
