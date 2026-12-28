# jrubiosainz/microduck-tug-r943-2f2ce136

## Resumen

`microduck-tug-r943-2f2ce136` es una política de control para robótica simulada publicada por el usuario jrubiosainz, etiquetada como `microduck-policy` y pensada exclusivamente como entrada para la competición Tug of War de la Microduck Arena (un espacio de Hugging Face mantenido por Pollen Robotics). Se trata de un "search remix": cada combate de puntuación parte de la mejor política publicada para esa semilla por otros autores del repositorio y añade una búsqueda local sobre las acciones finales del combate.

No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card advierte que es solo simulación. La política se exporta en ONNX y se ejecuta con MuJoCo 3.10.0 y ONNX Runtime 1.24.4 sobre Linux x86_64, produciendo trayectorias de control para el escenario de tirar del microduck.

Su relevancia es acotada pero clara en el nicho de la Microduck Arena: documenta de forma reproducible una mejora marginal sobre cinco combates de evaluación, con un SHA-256 de la política (`2f2ce136...`) y un recibo de repetición determinista en dos procesos independientes. El repositorio ocupa 0.0 GB y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control en red neuronal exportada a ONNX (arquitectura interna no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es un MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (los autores de origen no declaran licencia; parte del código de terceros es Apache-2.0) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0.0 GB |
| SHA-256 de la política | `2f2ce136b63d3fed087b4f60c94b541d952b1b75fcc277a5e462dd2e1d455efd` |
| Entorno de ejecución verificado | Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4 (Arena runner 5) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red ni el procedimiento de entrenamiento original. Lo que sí detalla es el método de construcción del "remix": cada combate de puntuación (rating bout) arranca de la mejor política publicada para esa semilla concreta y se aplica una búsqueda que modifica unas pocas acciones cerca del final del combate. Cada propuesta se reproduce con el código oficial de la Arena y se conserva únicamente si mejora la distancia puntuada. Las primeras 26 acciones de cada combate quedan intactas en todos los casos.

La política deriva de una cadena de fine-tuning: `alinalabaz/microduck-tug-cup8` es un ajuste de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez se construye sobre `DenRakEiw/microduck-songkran-duck-tug14`. El autor declara 19 modelos base en relación de `merge`, incluyendo varias versiones de `alinalabaz/microduck-tug-rating-*`, `DenRakEiw/microduck-git-pull-force-*` y `alexhegit/microduck-tug-rocm`. Todos los combates que no son de puntuación (es decir, los combates de copa) usan la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Generación de acciones de control para el escenario Tug of War de la Microduck Arena en simulación MuJoCo.
- Ejecución de políticas en formato ONNX mediante ONNX Runtime.
- Comportamiento determinista y reproducible: dos procesos independientes generan los mismos cinco resultados y la misma traza.
- Búsqueda local sobre las acciones finales de un combate para mejorar la puntuación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No incluye visión, audio, modo de razonamiento ni generación de texto: es una política de control, no un modelo generativo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo se sube como entrada al espacio `pollen-robotics/microduck-arena` y se compara con otras políticas en los combates de puntuación por semilla.
- Reproducción de resultados de investigación: el `x86-replay-receipt.json` y el SHA-256 permiten verificar de forma determinista que una ejecución en MuJoCo 3.10.0 obtiene las mismas distancias.
- Punto de partida para búsqueda local: sirve como base para aplicar nuevas mejoras sobre las acciones finales de cada combate sin tocar las primeras 26.
- Referencia de comparación entre políticas: las distancias por semilla (entre 169.23 y 170.31 cm) permiten medir el efecto de cada cambio en una métrica concreta.
- Integración en pipelines de evaluación automatizada: al ser ONNX y ejecutarse con ONNX Runtime, puede cargarse en un script de CI que replique los combates y valide que no hay regresiones.
- Estudio de cadenas de fine-tuning en robótica simulada: la model card documenta explícitamente la ascendencia de la política, lo que permite analizar cómo se acumulan mejoras a lo largo de la cadena.

## Benchmarks y rendimiento

Resultados declarados por el autor en los cinco combates de puntuación (distancia en cm):

| Combate | Distancia (cm) | Origen | Aportación de la búsqueda |
|---|---|---|---|
| Seed 1 | 169.71931 | `alinalabaz/tug-rating-v123` (169.71912 cm) | +0.000197 cm |
| Seed 2 | 169.23400 | `alinalabaz/tug-rating-v66` (169.13251 cm) | +0.101489 cm |
| Seed 3 | 169.62768 | `alinalabaz/tug-rating-v145` (169.62768 cm) | sin cambios |
| Seed 4 | 170.30736 | `alinalabaz/tug-rating-v116` (169.47455 cm) | +0.832814 cm |
| Seed 5 | 169.32176 | `alinalabaz/tug-rating-v145` (169.32176 cm) | sin cambios |
| **Media** | **169.642023** | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el repositorio ocupa 0.0 GB y la arquitectura de la red no se detalla; por el tamaño del repositorio, la huella de memoria es muy reducida).
- GPU recomendadas: no disponible. El autor valida la ejecución en CPU sobre Linux x86_64 con ONNX Runtime 1.24.4.
- Compatibilidad con GPU de consumo: no disponible, aunque el tamaño del repositorio sugiere que no hay barrera de memoria relevante.
- Opciones de despliegue: ONNX Runtime 1.24.4 con MuJoCo 3.10.0 y numpy 2.4.1, tal como se especifica en el recibo de repetición.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Distancia media (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r943-2f2ce136` | Política ONNX (merge + búsqueda local) | 169.642023 | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | Política base para Seed 1 | 169.71912 (Seed 1) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política base para Seed 2 | 169.13251 (Seed 2) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | Política base para Seed 4 | 169.47455 (Seed 4) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v145` | Política base para Seeds 3 y 5 | 169.62768 (Seed 3) / 169.32176 (Seed 5) | no disponible | Hugging Face |

La comparativa se limita a las políticas de origen citadas por el propio autor, ya que no hay modelos equivalentes documentados fuera de la Microduck Arena. Las diferencias de distancia son pequeñas (del orden de décimas de centímetro), coherentes con el alcance de la búsqueda local.

## Limitaciones y advertencias

- Es una política de simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Solo es válida para la Microduck Arena y su entorno MuJoCo 3.10.0; fuera de ese escenario no hay garantía de comportamiento.
- La mejora sobre las políticas base es marginal en varios combates (0.000197 cm en Seed 1, sin cambios en Seeds 3 y 5).
- Los autores de origen (salvo `alexhegit`, Apache-2.0) no declaran licencia, y el autor no relicencia su trabajo ni pidió permiso previo: esto limita el uso comercial y требует de contacto con los autores originales en caso de objeciones.
- No se publican datos de arquitectura, número de parámetros ni composición de los entrenamientos.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe riesgo de sobreajuste a las cinco semillas evaluadas y de mala generalización a otras.
- No se declaran idiomas ni soporte multilingüe.
- La reproducibilidad está verificada solo en el entorno concreto indicado (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras versiones pueden producir trazas distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r943-2f2ce136
- Microduck Arena (espacio): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política de origen Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política de origen Seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política de origen Seeds 3 y 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Política de origen Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Cadena de fine-tuning (`rumezhak`): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Cadena de fine-tuning (`DenRakEiw`): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política con licencia Apache-2.0 (`alexhegit`): https://huggingface.co/alexhegit/microduck-tug-rocm
