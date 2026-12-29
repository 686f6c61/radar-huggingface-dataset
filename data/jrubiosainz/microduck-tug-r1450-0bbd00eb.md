# jrubiosainz/microduck-tug-r1450-0bbd00eb

## Resumen

`microduck-tug-r1450-0bbd00eb` es un modelo de política de control publicado por jrubiosainz para la competición Microduck Arena (Tug of War), un entorno de simulación robótica de arrastre desarrollado por Pollen Robotics. No es un modelo de lenguaje: se trata de una política entrenada por búsqueda iterativa que genera acciones de control para un robot simulado, empaquetada en formato ONNX y registrada con la librería `microduck` y el pipeline `robotics`.

El modelo es un *remix* explícito de 20 modelos publicados por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Cada combate de rating parte del mejor resultado publicado para esa semilla y aplica una búsqueda local que modifica únicamente acciones cercanas al final del combate, manteniendo intactas las primeras 26 acciones. La media de los cinco combates de rating es de 169,839906 cm, con mejoras de hasta 0,088376 cm respecto a su fuente.

Su relevancia es acotada y específica: sirve como referencia de cómo se encadenan *fine-tunings* y búsquedas locales en un benchmark de robótica simulada. El propio autor advierte explícitamente en la model card que es un modelo de simulación y no un controlador para un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX; entorno MuJoCo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | no disponible de forma explícita; incluye texto Apache-2.0 de las fuentes de alexhegit y el resto de fuentes no declaran licencia |
| Formato de pesos | ONNX (SHA-256 de la política: `0bbd00eb4674d906d39dfc83babacf4d034b7161bcc608c57471a2fac623416a`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, dimensiones, tipo de capa o función de activación). Lo que sí se documenta es el proceso de entrenamiento: el autor parte de 20 políticas publicadas en la Microduck Arena y, para cada una de las cinco semillas de rating, inicia desde el mejor resultado publicado de esa semilla. Sobre ese punto de partida aplica una búsqueda local que cambia unas pocas acciones al final del combate, reproduce el combate con el código original de la Arena y conserva la modificación solo si la puntuación es superior. Las primeras 26 acciones de cada combate no se tocan.

No hay información sobre número de parámetros, tokens de entrenamiento, dataset, RLHF o DPO, ni sobre técnicas de decodificación. El entorno de ejecución documentado es MuJoCo 3.10.0 con ONNX Runtime 1.24.4 y numpy 2.4.1 sobre Linux x86_64. La reproducibilidad se verificó ejecutando dos procesos independientes en el runner 5 de la Arena, que arrojaron los mismos cinco resultados y la misma traza, recogida en `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para el entorno de simulación Microduck Arena (Tug of War).
- Especialización en combates de rating de cinco semillas: Seed 1 (169,77596 cm), Seed 2 (169,23400 cm), Seed 3 (170,02026 cm), Seed 4 (170,75918 cm) y Seed 5 (169,41013 cm).
- El resto de combates (incluidos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, no esta política.
- Inferencia en CPU x86_64 mediante ONNX Runtime, verificada de forma determinista entre procesos.
- No soporta texto, visión, audio, tool calling ni razonamiento multi-paso: no es un modelo lingüístico.

## Casos de uso

- Evaluación reproducible de políticas en la Microduck Arena: reproducir los cinco combates de rating con el código de la Arena y comprobar la traza contra `x86-replay-receipt.json` para auditar la puntuación publicada.
- Línea base para búsqueda local de políticas: el método de modificar solo las acciones tardías ofrece un protocolo reproducible que otros equipos pueden aplicar sobre sus propias políticas.
- Encadenamiento de *remixes* en benchmarks competitivos: el registro de fuentes (20 modelos base, cada uno con su revisión en `NOTICE`) sirve como ejemplo de trazabilidad y atribución en modelos derivados.
- Pruebas de integración de ONNX Runtime en Linux x86_64: el modelo permite validar un pipeline de inferencia determinista con versiones concretas de numpy, MuJoCo y ONNX Runtime.
- Investigación sobre búsqueda guiada por el propio simulador (*sim-in-the-loop*): el caso ilustra una optimización where se mantiene un cambio únicamente si el simulador confirma una mejora medible.
- Formación y reproducción educativa de entornos de robótica simulada: demostrar cómo una política pequeña en ONNX se integra en MuJoCo sin GPU ni hardware especial.

## Benchmarks y rendimiento

| Combate | Resultado (cm) | Fuente y diferencia |
|---|---|---|
| Seed 1 | 169,77596 | desde `alinalabaz/tug-rating-v123` (169,71912 cm); +0,056839 cm |
| Seed 2 | 169,23400 | desde `jrubiosainz/tug-r806-21fea38e` (169,23400 cm); sin cambios |
| Seed 3 | 170,02026 | desde `alinalabaz/tug-rating-v199` (170,02026 cm); sin cambios |
| Seed 4 | 170,75918 | desde `jrubiosainz/tug-r1443-1915b859` (170,75918 cm); sin cambios |
| Seed 5 | 169,41013 | desde `alinalabaz/tug-rating-v145` (169,32176 cm); +0,088376 cm |
| **Media** | **169,839906** | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU x86_64 con ONNX Runtime, según la model card.
- El tamaño del repositorio en Hugging Face es de 0,0 GB, lo que indica un artefacto de pesos muy pequeño.
- GPU recomendadas: no aplica ni se indica ninguna; no se documenta uso de GPU (aunque existen variantes ROCm en la cadena de modelos base, esta en particular no la declara).
- Despliegue: ONNX Runtime 1.24.4 sobre Linux x86_64, con numpy 2.4.1 y MuJoCo 3.10.0, probado en el runner 5 de la Arena.
- Latencia y throughput: no disponibles.
- El autor advierte que no es un controlador para un robot real; solo uso en simulación.

## Comparativa con modelos similares

| Modelo | Resultado en su semilla (cm) | Relación con este modelo | Licencia |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v123` | 169,71912 (Seed 1) | Fuente directa del combate Seed 1 | no disponible |
| `alinalabaz/microduck-tug-rating-v145` | 169,32176 (Seed 5) | Fuente directa del combate Seed 5 | no disponible |
| `alinalabaz/microduck-tug-rating-v199` | 170,02026 (Seed 3) | Fuente directa del combate Seed 3 | no disponible |
| `jrubiosainz/microduck-tug-r806-21fea38e` | 169,23400 (Seed 2) | Fuente directa del combate Seed 2 | no disponible |
| `jrubiosainz/microduck-tug-r1443-1915b859` | 170,75918 (Seed 4) | Fuente directa del combate Seed 4 | no disponible |
| `microduck-tug-cup8-a66-g66-centre` | no disponible | Red que juega el resto de combates y copas | no disponible |

En los combates Seed 2, 3 y 4 la mejora respecto a la fuente es nula: el modelo reproduce exactamente el resultado publicado. Las mejoras reales se concentran en Seed 1 (+0,056839 cm) y Seed 5 (+0,088376 cm).

## Limitaciones y advertencias

- Uso restringido a simulación: la model card afirma literalmente que no es un controlador para un robot real.
- Solo funciona en el entorno de la Microduck Arena con las versiones documentadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); no se garantiza portabilidad a otras versiones.
- Licencia no declarada para el modelo y para la mayoría de sus 20 fuentes; solo alexhegit declara Apache-2.0. El autor indica que no se ha relicenciado trabajo de terceros y que no se pidió permiso previo a los autores.
- Riesgo de atribución y de conflicto de derechos: el propio autor pide que cualquier autor afectado abra una discusión en el repositorio.
- Las mejoras reportadas son marginales (del orden de centésimas de centímetro) y solo afectan a pocas acciones al final del combate.
- No hay mediciones de sesgo, alucinación ni robustez fuera del protocolo de evaluación de la Arena; estos conceptos aplican parcialmente al ser un modelo de control y no de lenguaje.
- Cero descargas y cero *likes* en el repositorio, lo que implica ausencia de validación externa por parte de la comunidad.
- No se documentan magnitudes de arquitectura (parámetros, capas) ni el tamaño real de los pesos más allá del 0,0 GB reportado por Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1450-0bbd00eb
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente Seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Fuente Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v199
- Fuente Seed 4: https://huggingface.co/jrubiosainz/microduck-tug-r1443-1915b859
- Fuente Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v145
- Fuente de alexhegit (Apache-2.0): https://huggingface.co/alexhegit/microduck-tug-rocm
- Papers o blogs adicionales: no disponibles en la información proporcionada.
