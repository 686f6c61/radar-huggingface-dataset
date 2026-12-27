# jrubiosainz/microduck-tug-r208-b226a28f

## Resumen

`microduck-tug-r208-b226a28f` es una política de control para el juego de simulación Tug of War de la plataforma Microduck, desarrollada por el usuario de Hugging Face jrubiosainz. Se trata de un modelo de robótica orientado a simulación (etiqueta de pipeline `robotics`) cuyo objetivo es maximizar la puntuación en tirones de cuerda simulados dentro de la Microduck Arena. El repositorio es un "remix" que fusiona (relación de modelo base `merge`) hasta veinte políticas previas publicadas por otros autores de la comunidad.

El modelo destaca no por su escala, sino por ser un ejemplo de optimización de políticas mediante búsqueda sobre acciones ya entrenadas. La puntuación media declarada en cinco "bouts" de rating es de 169,009889 cm, con una mejora marginal atribuida a la búsqueda propia del autor (del orden de 0,000006 a 0,000495 cm por bout) sobre los mejores resultados publicados de cada semilla. La política se distribuye en formato ONNX y está pensada exclusivamente para ejecutarse en el simulador MuJoCo de la Arena.

Es relevante porque ilustra un patrón de trabajo comunitario en el que políticas pequeñas se retocan y fusionan iterativamente, con trazabilidad de créditos y verificaciones de reproducibilidad mediante replay en dos procesos Linux x86_64 independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de política (no disponible el detalle de capas); formato ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por pasos) |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible; los modelos base declaran mayoritariamente "sin licencia", salvo alexhegit (Apache-2.0) |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repo | 0,0 GB |
| Hash SHA-256 de la politica | `b226a28f5bf11e266e00a73a49372217a2a8d35108e9b2ee86c843a98eeca8d8` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red. Se sabe que es una política entrenada para la tarea Tug of War de Microduck y exportada a ONNX, ejecutable con ONNX Runtime 1.24.4 dentro del entorno de la Arena (numpy 2.4.1, MuJoCo 3.10.0). El modelo es el resultado de una fusión de veinte modelos base publicados por miembros de la comunidad (alinalabaz, DenRakEiw, rumezhak, jrubiosainz, alexhegit), con relación `merge`.

El método de mejora del autor consiste en partir del mejor bout publicado para cada una de las cinco semillas de rating y aplicar una búsqueda local sobre un pequeño conjunto de acciones cercanas al final del episodio; las primeras 26 acciones de cada bout permanecen intactas. Cada modificación se reproduce con el código propio de la Arena y se conserva únicamente si la puntuación mejora. Los bouts de copa utilizan la red de `microduck-tug-cup8-a66-g66-centre`, que a su vez deriva de una cadena de ajustes de la comunidad: `tug-cup7-tug14-search-own` (rumezhak) sobre `songkran-duck-tug14` (DenRakEiw), refinado por alinalabaz y con un ajuste menor del propio autor.

## Capacidades

- Control de una política de movimiento para el juego Tug of War en simulación Microduck.
- Ejecución en MuJoCo a través de ONNX Runtime.
- Fusión de conocimiento de múltiples políticas base de la comunidad.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 producen los mismos cinco resultados y la misma traza (véase `x86-replay-receipt.json`).
- No soporta generación de texto, visión, tool calling ni capacidades de lenguaje: es una política numérica de control.

## Casos de uso

- Entrada en la Microduck Arena: el modelo se envía como participante en la competición pública de Tug of War de la Arena y se evalúa frente al resto de políticas publicadas.
- Benchmarking comunitario de fusiones de políticas: sirve como referencia para medir cuánto añade la búsqueda local de acciones sobre bots ya existentes (mejoras de hasta 0,000495 cm por bout).
- Investigación en optimización de políticas pequeñas: el enfoque de ajustar acciones finales del episodio manteniendo intactas las primeras 26 permite estudiar el impacto de perturbaciones locales en el rendimiento global.
- Reproducción y validación científica: la traza y el recibo de replay permiten verificar de forma independiente que los resultados anunciados se obtienen con el código de la Arena.
- Docencia sobre simulación robótica: el repositorio y su trazabilidad de fuentes (`NOTICE`) ilustran un caso real de fusión de modelos y atribución de créditos.
- Referencia en la cadena de modelos Microduck: puede servir como base (`base_model`) para futuras iteraciones de la comunidad, tal como lo fueron sus predecesores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La única métrica reportada es la puntuación de los bouts de rating en centímetros:

| Rating bout | Puntuacion (cm) | Origen de la base y aportacion |
|---|---|---|
| Seed 1 | 169,07125 | `DenRakEiw/git-pull-force-v17zn-169009` (169,07105 cm); busqueda suma 0,000203 cm |
| Seed 2 | 169,12695 | `DenRakEiw/git-pull-force-v17zp-169009` (169,12695 cm); mismo score, 2 valores de accion ajustados |
| Seed 3 | 168,82381 | `alinalabaz/tug-rating-v23` (168,82331 cm); busqueda suma 0,000495 cm |
| Seed 4 | 169,46942 | `DenRakEiw/git-pull-force-v17zm-169009` (169,46935 cm); busqueda suma 0,000072 cm |
| Seed 5 | 168,55801 | `alinalabaz/tug-rating-v49` (168,55801 cm); busqueda suma 0,000006 cm |
| Media | 169,009889 | — |

## Requisitos de hardware

- Es una política pequeña en ONNX ejecutable en CPU; no se publica el tamaño de pesos (el repo ocupa 0,0 GB), por lo que el requisito de memoria es mínimo.
- Verificado en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 en el runner 5 de la Arena.
- No requiere GPU; puede ejecutarse en CPU y, presumiblemente, en GPU consumer sin restricciones, aunque no se documentan requisitos específicos.
- Opciones de despliegue: ONNX Runtime dentro de MuJoCo; la infraestructura de evaluación es la del space `pollen-robotics/microduck-arena`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion / rol | Licencia |
|---|---|---|---|
| `jrubiosainz/microduck-tug-r208-b226a28f` (este) | Politica ONNX fusionada | Media rating 169,009889 cm | no disponible (fuentes sin licencia salvo Apache-2.0) |
| `DenRakEiw/microduck-git-pull-force-v17zn-169009` | Politica base | 169,07105 cm (seed 1) | no disponible |
| `alinalabaz/microduck-tug-rating-v23` | Politica base | 168,82331 cm (seed 3) | no disponible |
| `alinalabaz/microduck-tug-rating-v49` | Politica base | 168,55801 cm (seed 5) | no disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Politica de copa (base) | Usada en bouts de copa | no disponible |

La diferencia entre este modelo y sus fuentes es marginal (fracciones de milímetro), lo que sugiere que se trata de un ejercicio de refinamiento fino más que de una mejora estructural.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- Mejoras muy pequeñas: las ganancias declaradas son del orden de 0,000006 a 0,000495 cm, cerca del ruido numérico; no debe interpretarse como un salto de rendimiento significativo.
- Licencias: la mayoría de los modelos base no declaran licencia; solo alexhegit es Apache-2.0. Los créditos y fuentes figuran en `NOTICE`, pero el autor reconoce que no pidió permiso a los autores originales.
- Sesgos y riesgo de sobreajuste: la búsqueda local puede sobreajustarse a las cinco semillas concretas de rating y no generalizar a otras condiciones de la Arena.
- Sin documentación de arquitectura interna, hiperparámetros ni datos de entrenamiento; el repositorio pesa 0,0 GB en la ficha, lo que dificulta inspeccionar los pesos.
- No aplica a tareas de lenguaje, visión ni razonamiento: no debe usarse como modelo conversacional.
- Cualquier autor que objete puede abrir una discusión en el repositorio según indica la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r208-b226a28f
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base destacados:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zn-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v23
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v49
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
