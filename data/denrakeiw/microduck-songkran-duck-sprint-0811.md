# DenRakEiw/microduck-songkran-duck-sprint-0811

## Resumen

`microduck-songkran-duck-sprint-0811` es una política de locomoción para el robot cuadrúpedo microduck, publicada por el usuario DenRakEiw como entrada para la "Arena" de la competición de sprint del ecosistema microduck. El modelo es un fine-tune (más bien un "remix" de políticas existentes) sobre `rumezhak/microduck-sprint-composite-v6`, y su propósito declarado es solo la simulación: la propia model card indica explícitamente que no está pensada para un robot real.

La política es perpetua: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, hasta que se le indica lo contrario. Se exporta como `policy.onnx` con el normalizador de observaciones ya embebido, y se carga en un slot del demonio `robotctl`. El interés de este modelo es más anecdótico que técnico: documenta una estrategia de selección por semilla (cinco "tapes" fijas, una por semilla oficial) y una búsqueda CMA-ES propia para una de las semillas, con tiempos de 0,810–0,820 s y media de 0,811 s.

No hay información sobre número de parámetros, arquitectura interna ni licencia; la ficha se limita a lo que la model card y los metadatos permiten afirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (detalles internos no disponibles); formato de exportación ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política reactiva: 61-D observación → 14 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades textuales) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` según esquema 2 del manifiesto de políticas microduck |

Datos adicionales de la model card: librería `microduck`, pipeline `robotics`, frecuencia de control de 50 Hz, entrada de 61 dimensiones, salida de 14 acciones. Tamaño del repositorio en Hugging Face: 0.0 GB.

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (capas, tamaño, tipo de MLP o Transformer). Se sabe que el modelo se exporta a ONNX como una política perpetua y que el normalizador de observaciones está integrado en el propio grafo, de modo que se le pasan observaciones en crudo. La salida son 14 acciones a 50 Hz orientadas a la locomoción tipo sprint del microduck.

El entrenamiento se enmarca en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La política base es `rumezhak/microduck-sprint-composite-v6`. Gran parte del comportamiento es una combinación de otras políticas: la semilla 5 reproduce intacta `rumezhak/microduck-sprint-composite-v6`; la semilla 2 reproduce `jrubiosainz/microduck-sprint-d18`; las semillas 1 y 4 reproducen `alinalabaz/microduck-sprint-tape-v4` (que a su vez tomaba datos de `rumezhak/microduck-sprint-composite-v3` y de `Daviw/microduck-sprint-2m-remix`). Solo la semilla 3 procede de una búsqueda propia mediante CMA-ES por etapas, que persiguió la ejecución de la semilla 3 de `sprint-composite-v6` y luego la mejoró parcialmente.

Resultados declarados por semilla: 0,810 s, 0,810 s, 0,820 s, 0,810 s y 0,805 s, con una media de 0,811 s. El autor indica que tenía una versión posterior de la semilla 3 con 0,815 s, pero no la usó porque, con ella, los cinco tiempos coincidían con los de `sprint-composite-v6` y la Arena lo clasificaría como copia. Para cualquier otra pose de inicio distinta de las cinco oficiales, la política recurre a una red anterior del autor, `songkran-duck_6027`, que camina en lugar de esprintar.

## Capacidades

- Control de locomoción tipo sprint del robot microduck en simulación, con observación de 61 dimensiones y acción de 14 dimensiones a 50 Hz.
- Política perpetua: se ejecuta de forma continua hasta que se le envía una orden de parada o cambio.
- Reconocimiento de la pose de inicio: selecciona una de las cinco secuencias de acción fijas ("tapes") según la semilla oficial detectada al arranque.
- Fallback a una política anterior (`songkran-duck_6027`) cuando la pose de inicio no corresponde a ninguna de las cinco semillas oficiales.
- Normalización de observaciones embebida en el ONNX, sin preprocesado externo.
- Integración con el ecosistema `robotctl` mediante `manifest.json` de esquema 2.
- No tiene capacidades de generación de texto, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- **Evaluación de políticas en la Arena de microduck**: el modelo se presenta como entrada de competición con tiempos por semilla de 0,805–0,820 s; sirve para comparar estrategias de búsqueda (CMA-ES) frente a políticas existentes en el mismo banco de pruebas.
- **Reproducción de resultados en simulación**: los cinco comportamientos son esencialmente reproducciones deterministas de políticas ya publicadas, lo que permite verificar que el pipeline de carga y exportación ONNX en `robotctl` funciona correctamente.
- **Carga y prueba en el demonio `robotctl`**: con `sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sprint-0811` se puede validar el formato de manifiesto de esquema 2 y el flujo de políticas perpetuas en un entorno controlado.
- **Estudio de técnicas de evolución de políticas**: la parte original (semilla 3, búsqueda CMA-ES por etapas que persigue una trayectoria de referencia y la mejora) es un ejemplo documentado de cómo optimizar una política de locomoción partiendo de un comportamiento existente.
- **Referencia metodológica para remixes**: la model card explica con detalle qué política hereda cada semilla, lo que resulta útil para autores que quieran construir nuevas variantes sin duplicar trabajo ni ser marcados como copia por la Arena.
- **Investigación sobre reconocimiento de estado inicial**: el mecanismo de selección de tape en función de la pose de arranque es un caso de estudio de control híbrido entre una política reactiva y una biblioteca de trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento son los tiempos de sprint declarados por el autor en la Arena de microduck:

| Semilla | Tiempo (s) | Origen del comportamiento |
|---|---|---|
| 1 | 0,810 | `alinalabaz/microduck-sprint-tape-v4` |
| 2 | 0,810 | `jrubiosainz/microduck-sprint-d18` |
| 3 | 0,820 | Búsqueda CMA-ES propia sobre `rumezhak/microduck-sprint-composite-v6` |
| 4 | 0,810 | `alinalabaz/microduck-sprint-tape-v4` |
| 5 | 0,805 | `rumezhak/microduck-sprint-composite-v6` |
| Media | 0,811 | — |

## Requisitos de hardware

- VRAM no disponible: la model card no indica tamaño de la red ni del fichero ONNX; el repositorio en Hugging Face ocupa 0.0 GB según los metadatos, lo que sugiere un artefacto de muy pequeño tamaño.
- GPU recomendadas: no disponible. Al tratarse de una política de control a 50 Hz con observación de 61 dimensiones y acción de 14, lo habitual en este tipo de políticas es que quepa con holgura en CPU, pero no hay dato confirmado.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por dimensión de entrada y salida, no se espera que sea un requisito restrictivo.
- Opciones de despliegue: ejecución mediante el demonio `robotctl` del ecosistema microduck (`sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sprint-0811`), con `policy.onnx` y `manifest.json` de esquema 2. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. La frecuencia de control es de 50 Hz, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Origen | Contexto / dimensionalidad | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-songkran-duck-sprint-0811` | Remix sobre `sprint-composite-v6` | 61-D observación, 14 acciones, 50 Hz | Media 0,811 s (0,805–0,820 s) | no disponible | Hugging Face |
| `rumezhak/microduck-sprint-composite-v6` | Política base | Misma interfaz microduck | 0,815 s en semilla 3 según este modelo; resto de tiempos no disponible | no disponible | Hugging Face |
| `jrubiosainz/microduck-sprint-d18` | Política de sprint | Misma interfaz microduck | No disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-sprint-tape-v4` | Política de sprint basada en tapes | Misma interfaz microduck | No disponible | no disponible | Hugging Face |

El modelo se distingue de sus comparables principalmente por ser una combinación de ellos con una semilla 3 optimizada de forma propia, no por una arquitectura o unos fundamentos de entrenamiento distintos.

## Limitaciones y advertencias

- La model card advierte literalmente que es "simulation only, not for a real robot": no debe cargarse en un robot físico sin validación previa.
- Es un remix mayoritario: el comportamiento de las semillas 1, 2, 4 y 5 reproduce sin cambios políticas de terceros, y solo la semilla 3 es fruto de la búsqueda del autor. Cualquier mérito de rendimiento corresponde en gran medida a los modelos originales.
- El rendimiento real depende de la semilla: en la semilla 3 el modelo es más lento (0,820 s) que su política base (0,815 s).
- Fuera de las cinco poses de inicio oficiales, el comportamiento no es sprint, sino una red anterior del autor (`songkran-duck_6027`), lo que puede confundir en pruebas con poses distintas.
- No hay licencia declarada en el repositorio, lo que deja sin definir las condiciones de uso comercial y de redistribución. Además, el modelo deriva de políticas de otros autores que pueden tener sus propias restricciones; el autor pide que se abra una discusión si alguno de ellos objeta.
- No se documentan sesgos ni riesgos de alucinación por aplicación (no es un modelo de lenguaje), pero sí una limitación de trazabilidad: se exportó desde un checkout con cambios sin confirmar (commit `6c0b5d452`), lo que dificulta reproducir exactamente el entrenamiento.
- La documentación no incluye el número de parámetros, la arquitectura ni el coste de inferencia, lo que complica evaluar la calidad del entrenamiento frente a soluciones manuales.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sprint-0811
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`) — enlace directo no disponible
- Modelo base: https://huggingface.co/rumezhak/microduck-sprint-composite-v6
- Referencias citadas en la model card: `jrubiosainz/microduck-sprint-d18`, `alinalabaz/microduck-sprint-tape-v4`, `rumezhak/microduck-sprint-composite-v3`, `Daviw/microduck-sprint-2m-remix` — enlaces directos no disponibles en la información proporcionada
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio — enlace directo no disponible
