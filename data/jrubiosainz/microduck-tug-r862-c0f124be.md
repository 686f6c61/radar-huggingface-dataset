# jrubiosainz/microduck-tug-r862-c0f124be

## Resumen

`jrubiosainz/microduck-tug-r862-c0f124be` es una política neuronal para la modalidad Tug of War de la Microduck Arena, un espacio de simulación gestionado por Pollen Robotics en el que agentes entrenados compiten en tareas robóticas dentro de MuJoCo. Lo publica el usuario jrubiosainz el 28 de diciembre de 2026 y se distribuye con la librería `microduck` y pesos en formato ONNX. El modelo ejecuta exclusivamente en simulación: la propia model card advierte de que no sirve como controlador para un robot físico.

Se trata de un remix construido por fusión (`base_model_relation: merge`) de veinte políticas previas de la comunidad, entre ellas `alinalabaz/microduck-tug-rating-v123`, `jrubiosainz/microduck-tug-r853-a9e29771`, `DenRakEiw/microduck-git-pull-force-v17-169005` y `rumezhak/microduck-tug-cup7-tug14-search-own`. Sobre esa base, el autor aplica una búsqueda local que ajusta un puñado de acciones al final de cada combate de rating y las conserva solo si la puntuación en el código oficial de la Arena mejora.

Su relevancia es acotada pero concreta: documenta de forma verificable una mejora marginal sobre las mejores políticas publicadas por semilla (media de 169,639043 cm en las cinco semillas de rating) e incluye un recibo de repetición reproducible en dos procesos independientes de Linux x86_64 con NumPy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para simulación robótica (región de acciones en MuJoCo); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible (horizonte de 26 acciones iniciales intactas; longitud total del episodio no indicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de control robótico, sin entrada de texto) |
| Licencia | no disponible (las fuentes declaran en su mayoría ausencia de licencia; solo alexhegit/microduck-tug-rocm es Apache-2.0) |
| Formato de pesos | ONNX |

Otros metadatos relevantes: pipeline declarado `robotics`, librería `microduck`, SHA-256 de la política `c0f124beba5b7f118f6a1dbc170e6612184bbfcc5e1319a72b787be76ad087c1` y tamaño del repositorio informado de 0,0 GB en el momento de la consulta.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna (capas, dimensiones, mecanismo de atención ni función de recompensa). Lo que sí detalla es el procedimiento de construcción: una fusión de pesos de veinte políticas comunitarias (`base_model_relation: merge`) seguida de una búsqueda local que modifica unas pocas acciones al final de cada episodio de rating. Cada episodio de rating parte de la mejor política publicada para su semilla y la búsqueda se acepta únicamente si el resultado, reproduciendo el combate con el código propio de la Arena, obtiene una puntuación mayor. Las primeras 26 acciones de cada combate permanecen sin tocar.

Los resultados de las cinco semillas de rating son: semilla 1, 169,71931 cm (parte de `alinalabaz/microduck-tug-rating-v123`, mejora de 0,000191 cm); semilla 2, 169,23400 cm (parte de `tug-rating-v66`, mejora de 0,101489 cm); semilla 3, 169,62689 cm (parte de `tug-rating-v88`, mejora de 0,689143 cm); semilla 4, 170,29333 cm (parte de `jrubiosainz/microduck-tug-r853-a9e29771`, sin cambios); semilla 5, 169,32170 cm (parte de `tug-rating-v133`, misma puntuación con 8 valores de acción ajustados). La media declarada es de 169,639043 cm. El resto de combates, en particular los de la modalidad de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez derivado de `songkran-duck-tug14` de DenRakEiw.

## Capacidades

- Control robótico en simulación: genera acciones de movimiento para la tarea Tug of War de la Microduck Arena, ejecutadas en MuJoCo.
- Política de rating optimizada: mantiene trayectorias competitivas en cinco semillas evaluadas, con puntuaciones entre 169,23400 cm y 170,29333 cm.
- Política de copa: reutiliza la red de `microduck-tug-cup8-a66-g66-centre` para el resto de combates.
- Inferencia en ONNX Runtime: la model card aporta evidencia ejecutada con ONNX Runtime 1.24.4.
- Reproducibilidad verificable: incluye `x86-replay-receipt.json` con la repetición de dos procesos Linux x86_64 independientes ejecutada por el runner 5 de la Arena.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling y agentes: no aplica; el artefacto no procesa lenguaje natural.
- Capacidades multilingües: no aplica.

## Casos de uso

- Competición en la Microduck Arena: la política se envía a la modalidad Tug of War y se evalúa frente a las rivales en el mismo entorno MuJoCo, aprovechando el ajuste específico por semilla.
- Validación de metodología de búsqueda local: útil para investigar cuánta mejora puntuacional aporta ajustar solo acciones finales respecto a la base, observable en los deltas declarados (0,000191 cm a 0,689143 cm).
- Reproducción de resultados de la comunidad: sirve como caso de estudio de política con recibo criptográfico (SHA-256) y ejecutable con versiones fijas de NumPy, MuJoCo y ONNX Runtime.
- Benchmark de fusión de políticas: permite comparar el rendimiento de una mezcla de veinte modelos frente a los modelos originales por semilla.
- Estudio de licencias en investigación colaborativa: el repositorio documenta explícitamente que la mayoría de fuentes carece de licencia, por lo que resulta útil como ejemplo de trazabilidad de créditos y avisos.
- Pruebas de integración del ecosistema `microduck`: el ONNX exportado se cablea en un pipeline de simulación propio para verificar preprocesamiento, formato de observaciones y frecuencia de actuación en MuJoCo 3.10.0.
- Docencia en IA aplicada a robótica: sirve como ejemplo pequeño de política entrenada y evaluada íntegramente en simulación, sin requisitos de GPU.

## Benchmarks y rendimiento

Sí hay datos, aunque específicos de la tarea Tug of War (distancia en centímetros) y no de benchmarks de propósito general.

| Semilla | Puntuacion (cm) | Politica de partida | Mejora anadida |
|---|---|---|---|
| Seed 1 | 169,71931 | `alinalabaz/microduck-tug-rating-v123` (169,71912 cm) | 0,000191 cm |
| Seed 2 | 169,23400 | `alinalabaz/microduck-tug-rating-v66` (169,13251 cm) | 0,101489 cm |
| Seed 3 | 169,62689 | `alinalabaz/microduck-tug-rating-v88` (168,93774 cm) | 0,689143 cm |
| Seed 4 | 170,29333 | `jrubiosainz/microduck-tug-r853-a9e29771` (170,29333 cm) | sin cambios |
| Seed 5 | 169,32170 | `alinalabaz/microduck-tug-rating-v133` (169,32170 cm) | misma puntuacion, 8 valores de accion ajustados |
| Media | 169,639043 | — | — |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni equivalentes, que tampoco aplican a este tipo de artefacto.

## Requisitos de hardware

- VRAM: no disponible; el artefacto es una política ONNX de tamaño no indicado, orientada a simulación y no a un LLM.
- Perfil de ejecución predominante: CPU; la Plataforma de la Arena ejecuta el episodio en MuJoCo con NumPy y ONNX Runtime sobre Linux x86_64, según la evidencia (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).
- GPU recomendadas: no disponibles; no se documenta aceleración por GPU. El nombre del modelo (`r862`) y las etiquetas no confirman requisitos de VRAM. Existen políticas del linaje con etiqueta ROCm (por ejemplo `microduck-tug-cup7-rocm`), pero no se indican cifras.
- Cabe en consumer GPU: presumiblemente sí por ser una política ONNX de simulación, aunque no hay confirmación documentada.
- Opciones de despliegue: ONNX Runtime (versión validada 1.24.4), con MuJoCo 3.10.0 como simulador y NumPy 2.4.1. Para reproducción fiable, fijar esas versiones.
- Latencia y throughput: no disponibles. Se sabe que cada evaluación recorre episodios completos cuya longitud no se indica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r862-c0f124be` | no disponible | horizonte de acciones no especificado | 169,639043 cm de media (5 semillas) | no disponible | público en HF |
| `alinalabaz/microduck-tug-rating-v123` | no disponible | no disponible | 169,71912 cm (seed 1, fuente en la card) | declara no tener licencia | público en HF |
| `alinalabaz/microduck-tug-rating-v88` | no disponible | no disponible | 168,93774 cm (seed 3, fuente en la card) | declara no tener licencia | público en HF |
| `jrubiosainz/microduck-tug-r853-a9e29771` | no disponible | no disponible | 170,29333 cm (seed 4, fuente en la card) | no disponible | público en HF |
| `alexhegit/microduck-tug-rocm` | no disponible | no disponible | no disponible | Apache-2.0 | público en HF |

Otras alternativas del linaje: `DenRakEiw/microduck-git-pull-force-v16-169004`, `v17-169005`, `DenRakEiw/microduck-songkran-duck-tug14` y `rumezhak/microduck-tug-cup7-tug14-search-own`, todas presentes como `base_model` en este repositorio y sin cifras de rendimiento publicadas en la información disponible.

## Limitaciones y advertencias

- Uso restringido a simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Base de licencias débil: la mayoría de las políticas de origen no declaran licencia; el repositorio no re-licencia el trabajo de terceros y reconoce que no se pidió permiso a los autores. Solo `alexhegit` está bajo Apache-2.0.
- Riesgo de alucinación: no aplica en el sentido habitual (no hay salida en lenguaje natural), pero sí de sobreajuste a las semillas de la Arena: el resultado solo está demostrado en las cinco semillas indicadas.
- Ajuste marginal: tres de las cinco mejoras son inferiores a 0,11 cm y una no aporta cambio; no hay evidencia de generalización a semillas nuevas.
- Condiciones de reproducción específicas: la evidencia se ejecutó en el runner 5 de la Arena con versiones fijas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otros entornos pueden dar diferencias.
- Tamaño del repositorio informado como 0,0 GB: conviene verificar que los pesos y el recibo de repetición (`x86-replay-receipt.json`) se descargan correctamente antes de usar el modelo.
- Sin datos de idioma, cuantización, arquitectura ni licencia explícita: no conviene asumir disponibilidad comercial sin contacto previo con el autor.
- Cualquier autor de las políticas de origen puede abrir una discusión y solicitar cambios, según el propio aviso de la card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r862-c0f124be
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `jrubiosainz/microduck-tug-r853-a9e29771`: https://huggingface.co/jrubiosainz/microduck-tug-r853-a9e29771
- Política base `alinalabaz/microduck-tug-rating-v123`: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base Apache-2.0 `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Recibo de repetición `x86-replay-receipt.json`: https://huggingface.co/jrubiosainz/microduck-tug-r862-c0f124be/blob/main/x86-replay-receipt.json
- Aviso de licencias `NOTICE`: https://huggingface.co/jrubiosainz/microduck-tug-r862-c0f124be/blob/main/NOTICE
