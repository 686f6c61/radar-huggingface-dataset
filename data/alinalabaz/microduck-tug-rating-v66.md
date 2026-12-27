# alinalabaz/microduck-tug-rating-v66

## Resumen

`alinalabaz/microduck-tug-rating-v66` es una política neuronal empaquetada en un único archivo ONNX y publicada en Hugging Face por el usuario alinalabaz el 27 de diciembre de 2026. No es un modelo de lenguaje: es un controlador entrenado para la prueba de Tug of War (tirar de la cuerda) de [Microduck Arena](https://huggingface.co/spaces/pollen-robotics/microduck-arena), un entorno de robótica en simulación de código abierto. El modelo recibe 61 observaciones y devuelve 14 acciones continuas, el formato estándar de las políticas de Microduck.

La contribución es una variante de *rating* (puntuación): el archivo combina cinco cintas de acciones en lazo abierto —una por cada semilla de la prueba de rating— con una red neuronal ajustada por refuerzo para los llamados *cup bouts*, donde el sorteo de semilla es secreto y las cintas no se activan. El modelo reporta una puntuación de 169,011325 cm y supera a `tug-rating-v65` (169,011204 cm) y a `jrubiosainz/microduck-tug-r299-4d1a9973` (169,011213 cm) en el momento de su publicación.

Es relevante para investigadores que experimentan con optimización de políticas de robótica porque ejemplifica un ciclo de innovación muy corto (versión v66 en una sola jornada) basado en *merges* y búsqueda local sobre políticas publicadas, con la red base proveniente de `rumezhak` y `DenRakEiw`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política, formato ONNX; 61 entradas (observaciones) y 14 salidas (acciones) |
| Parametros totales | no disponible (capa descrita en la model card: se ajustaron cuatro capas; ningún peso cambió más de 0,09) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política en tiempo real, sin ventana textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no multimodal de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

Se trata de una política neuronal en formato ONNX de 61 entradas y 14 salidas, con cuatro capas cuyo peso fue ajustado. El entrenamiento es por refuerzo (RL) contra el campo de competición (`cup field`), en siete ejecuciones secuenciales iniciadas desde `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Esta versión corresponde a la séptima ejecución. El normalizador de observaciones no se modificó.

El entrenamiento incluye además un componente de memoria por semilla: el modelo reconoce el ángulo articular inicial de la pose de inicio y reproduce la cinta de acciones correspondiente, dependiendo de la acción dada en el paso anterior. Para los bouts con semilla no conocida (los *cup bouts*), aplica la red neuronal ajustada desde el primer paso. Parte del rendimiento proviene de cintas grabadas de `jrubiosainz` y mejoradas con búsqueda local; las ganancias por semilla oscilan entre 0,00000 y 0,00060 cm.

## Capacidades

- Control robótico en simulación: política de acción continua en el entorno Microduck (Tug of War).
- Salida de 14 acciones a partir de 61 observaciones en cada paso.
- Despliegue y repetición de cintas de acciones para las cinco semillas de rating conocidas.
- Control reactivo mediante red neuronal entrenada por RL para las demás semillas (cup bouts).
- Reconocimiento de pose inicial a través de los ángulos articulares.
- Ejecución embebida vía ONNX (inferencia ligera).
- No dispone de capacidades de lenguaje natural, visión, tool calling ni agentes.

## Casos de uso

- Participación en Microduck Arena (Tug of War): subir el archivo ONNX como política del equipo para competir en los bouts de rating y en los cup bouts de semilla oculta.
- Investigación en optimización de políticas: usar el modelo como punto de partida o referencia para experimentos de refuerzo y búsqueda local sobre políticas ya publicadas.
- Evaluación comparativa de métodos de fusión (*merge*) de redes neuronales de control: el modelo documenta cada fuente y su aporte en centímetros, facilitando la reproducción.
- Desarrollo de benchmarks de simulación robótica: emplear las puntuaciones por semilla (169,07226; 169,13251; 168,82381; 169,47001 cm) como referencia.
- Formación y prototipado educativo: ejemplo práctico de un flujo completo de entrenamiento, *upload* y competición en un entorno simulado.
- Integración en pipelines de prueba en ONNX: validar la ejecución de un modelo de 61→14 en tiempo real para aplicaciones de control ligero.

## Benchmarks y rendimiento

La model card sí reporta resultados de la competición (puntuación en cm en Tug of War), aunque no benchmarks clásicos como MMLU o HumanEval.

| Semilla de rating | Puntuación (cm) | Fuente |
|---|---|---|
| seed 1 | 169,07226 | `jrubiosainz/microduck-tug-r296-1a69397e@4b5c42ef` + búsqueda local (+0,00002) |
| seed 2 | 169,13251 | `jrubiosainz/microduck-tug-r296-1a69397e@4b5c42ef` + búsqueda local (+0,00060) |
| seed 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0` + búsqueda local (+0,00000) |
| seed 4 | 169,47001 | `jrubiosainz/microduck-tug-r299-4d1a9973@32763327` + búsqueda local |
| **rating global** | **169,011325** | — |

Comparativa de rating global en el momento de la publicación: v66 = 169,011325 cm; `tug-rating-v65` = 169,011204 cm; `jrubiosainz/microduck-tug-r299-4d1a9973` = 169,011213 cm.

## Requisitos de hardware

- VRAM estimada: no disponible (archivo ONNX pequeño; el peso del repo en Hugging Face es de 0,0 GB, lo que sugiere un modelo de cientos de kilobytes o menos).
- GPU recomendadas: no disponible; al ser inferencia ligera, previsiblemente CPU o cualquier GPU mínima sirve.
- Cabida en GPU de consumo: probable, dado el tamaño del archivo y el número de entradas/salidas, pero no se especifica.
- Opciones de despliegue: runtime ONNX (ONNX Runtime); librería `microduck`; la model card indica que es solo para simulación y no un controlador para un robot real.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Rating global (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v66` | no disponible (61→14 ONNX) | ONNX | 169,011325 | no disponible | Si |
| `alinalabaz/microduck-tug-rating-v65` | no disponible | ONNX | 169,011204 | no disponible | Si |
| `jrubiosainz/microduck-tug-r299-4d1a9973` | no disponible | ONNX | 169,011213 | no disponible | Si |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | ONNX | no disponible | no disponible | Si |

Los tres modelos comparables pertenecen a la misma familia `microduck-tug` y comparten arquitectura de política de simulación. Las diferencias de rendimiento son del orden de 0,0001 cm, lo que indica que son variantes muy próximas obtenidas por *merge* y búsqueda local.

## Limitaciones y advertencias

- Solo para simulación: la model card advierte explícitamente que **no** es un controlador para un robot real.
- Dependencia del entorno: las cintas de acciones son en lazo abierto y sensibles a la pose inicial y a la semilla.
- Licencia no declarada: no se indica la licencia, por lo que el uso comercial está en incertidumbre.
- Rendimiento muy dependiente del campo de competición (cup field) contra el que se entrenó; puede degradarse ante nuevos oponentes o cambios del entorno.
- No dispone de especificaciones de idempotencia o seguridad física; sin documentación de robustez ante perturbaciones.
- La model card no documenta parámetros, GPU necesaria ni latencia.
- En ausencia de licencia y de datos de robustez fuera del entorno Microduck, no debe usarse en aplicaciones de control real.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/alinalabaz/microduck-tug-rating-v66)
- [Microduck Arena (Space)](https://huggingface.co/spaces/pollen-robotics/microduck-arena)
- [rumezhak/microduck-tug-cup7-tug14-search-own](https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own)
- [jrubiosainz/microduck-tug-r296-1a69397e](https://huggingface.co/jrubiosainz/microduck-tug-r296-1a69397e)
- [jrubiosainz/microduck-tug-r134-d7d8e28d](https://huggingface.co/jrubiosainz/microduck-tug-r134-d7d8e28d)
- [jrubiosainz/microduck-tug-r299-4d1a9973](https://huggingface.co/jrubiosainz/microduck-tug-r299-4d1a9973)
