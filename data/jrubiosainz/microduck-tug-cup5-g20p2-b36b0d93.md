# jrubiosainz/microduck-tug-cup5-g20p2-b36b0d93

## Resumen

Microduck-tug-cup5-g20p2-b36b0d93 es una política de control para robótica (pipeline `robotics`) publicada por el usuario jrubiosainz en Hugging Face. No es un modelo de lenguaje: es una red neuronal ligera exportada a ONNX que actúa como política de comportamiento dentro de Microduck Arena, una competición de simulación de "tug of war" (tira y afloja) entre agentes robóticos. El artefacto completo pesa 1.045.628 bytes (aproximadamente 1 MB) y su identidad queda fijada por el hash SHA-256 de la política: `b36b0d93fcde588a5d649f11fb65f393c7b92757eff15090eb7b9c5bc90517ad`.

El modelo deriva de una política previa denominada CY02 (tug-cup4-c3r02-67b04a6a, nunca publicada) a la que se le sustituye la red de respaldo (*fallback network*) por g20p2, una red obtenida mediante búsqueda con estrategia evolutiva a partir de suraj-phanindra/microduck-tug-hc10-aifund. La innovación principal es que el grafo, la desviación típica del normalizador y todas las tablas de consulta son los de CY02, de modo que en las cinco semillas del tablero el modelo reproduce exactamente las trayectorias de CY02; la nueva red solo interviene cuando ninguna fila de la tabla coincide.

Es relevante en el contexto de la evaluación reproducible de políticas robóticas: el autor documenta una réplica exacta en x86 con el evaluador oficial, ejecutada dos veces en procesos separados, con resultado idéntico bit a bit (168,9801025390625, con cinco `pit_won`). La ficha se limita a lo declarado en la model card; no hay información sobre licencia, idiomas ni benchmarks estándar de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward exportada a ONNX con normalizador de entrada y tablas de consulta (lookup tables); topología exacta no disponible |
| Parametros totales | no disponible (peso del artefacto: 1.045.628 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible; el autor declara explícitamente "No blanket licence is asserted" |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Hash de la politica | b36b0d93fcde588a5d649f11fb65f393c7b92757eff15090eb7b9c5bc90517ad |
| Modelos base | suraj-phanindra/microduck-tug-hc10-aifund, SSH111111/microduck-tug-p10, jrubiosainz/microduck-tug-cup3-p10g-3a94031b, GinDuck/microduck-tug-norris-p10c, jrubiosainz/microduck-tug-cup3-h9-29a9ef4a |

## Arquitectura y entrenamiento

La política es una red neuronal de tamaño muy reducido (el artefacto completo ronda 1 MB) exportada a ONNX, con un normalizador de entrada y un conjunto de tablas de consulta que mapean estados del tablero a acciones. La estructura del grafo, la desviación típica del normalizador y todas las tablas de consulta provienen de la política CY02. La red de respaldo g20p2 es la red de suraj-phanindra/microduck-tug-hc10-aifund modificada con once términos de ruido gaussiano relativo con semilla: el primero es el hijo con semilla H-020-53 (sigma 0,02 sobre todos los pesos y sesgos, y 0,02 de desviación típica del normalizador sobre la media de entrada, semilla 11629738896694812701); los otros diez son pasos de una búsqueda con estrategia evolutiva propia. En conjunto, el ruido supone entre el 9,9 % y el 12,0 % de rms por tensor.

El entrenamiento de g20p2 se realizó mediante búsqueda con estrategia evolutiva (carril f6b), seleccionando candidatos mediante enfrentamientos directos contra tug-hc10-aifund y entradas públicas fijadas de Tug. La receta, las comprobaciones de trasplante y las pruebas en x86 están documentadas en `G20P2-lineage.json` y `NOTICE`. La red de respaldo original es un finetune de SSH111111/microduck-tug-p10. No se dispone de datos sobre número de tokens, composición del dataset ni uso de RLHF/DPO, porque no es un modelo de lenguaje.

## Capacidades

- Control de agente en simulación de tug of war dentro de Microduck Arena.
- Reproducción determinista: en las cinco semillas del tablero reproduce bit a bit las trayectorias y puntuaciones de CY02.
- Intervención selectiva: la red g20p2 solo actúa cuando ninguna fila de las tablas de consulta coincide con el estado.
- Evaluación reproducible verificable por hash de política y por recibos de réplica (`x86-replay-receipt.json`).
- Ejecución en CPU x86 mediante el runner-5 y el evaluador oficial.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible de políticas robóticas: sirve como entrada de referencia en Microduck Arena; el hash y los recibos de réplica permiten verificar que dos ejecuciones producen resultados idénticos bit a bit.
- Investigación en estrategias evolutivas: el linaje documentado en `G20P2-lineage.json` permite estudiar cómo once pasos de ruido gaussiano con semilla sobre una red existente alteran el comportamiento en estados no cubiertos por las tablas.
- Pruebas de regresión de evaluadores: al fijar una puntuación exacta (168,9801025390625) y cinco `pit_won`, se puede usar como caso de prueba para validar cambios en el evaluador oficial o en el runner.
- Análisis de mecanismos de respaldo: útil para estudiar sistemas híbridos tabla más red, donde la red solo se activa en estados fuera de distribución.
- Docencia en sistemas de control de baja complejidad: el tamaño de 1 MB y el formato ONNX permiten desplegarlo en entornos didácticos sin infraestructura GPU.
- Comparación de linajes de políticas: al conservar los ficheros de CY02, TN1, H9, P10G, S4 y otros, permite trazar la evolución de políticas derivadas en competiciones de simulación.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de la competición en cinco semillas, comparadas con réplicas en x86 de entradas propias:

| seed | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| esta entrada | 169,04293298721313 | 169,09376978874207 | 168,7562346458435 | 169,4589078426361 | 168,54866743087769 |
| tug-cup4-c3r02-67b04a6a (réplica x86) | 169,04293298721313 | 169,09376978874207 | 168,7562346458435 | 169,4589078426361 | 168,54866743087769 |
| tug-cup4-dy02-eeb28e54 (réplica x86) | 169,04293298721313 | 169,09376978874207 | 168,7562346458435 | 169,4589078426361 | 168,54866743087769 |
| rung 2 de la escalera tn1 (tug-cup3-tn1-5d16912f) | 169,04293298721313 | 169,09376978874207 | 168,7562346458435 | 169,4589078426361 | 168,54866743087769 |

La puntuación agregada de la réplica local en x86 con el evaluador oficial, ejecutada dos veces en procesos separados, es 168,9801025390625 (`0x1.51f5d00000000p+7`) con cinco `pit_won`, idéntica bit a bit. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el artefacto pesa aproximadamente 1 MB y está pensado para ejecución en CPU.
- GPU recomendadas: no se especifican; el autor documenta réplicas en x86, lo que sugiere ejecución en CPU sin aceleración.
- Cabe en cualquier GPU consumer y en CPU convencional; no requiere memoria dedicada significativa.
- Opciones de despliegue: runner-5 con el evaluador oficial de Microduck Arena; al estar en formato ONNX, es compatible con runtimes ONNX estándar, aunque el autor solo documenta el runner oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-tug-cup5-g20p2-b36b0d93 | Política ONNX para tug of war | no disponible (1 MB) | no aplica | 168,9801025390625 en réplica x86; cinco `pit_won` | no disponible (sin licencia global) | Público en Hugging Face |
| suraj-phanindra/microduck-tug-hc10-aifund | Política base (red de respaldo) | no disponible | no aplica | no disponible | no declarada | Público en Hugging Face |
| SSH111111/microduck-tug-p10 | Política base de la que deriva hc10-aifund | no disponible | no aplica | no disponible | no declarada | Público en Hugging Face |
| GinDuck/microduck-tug-norris-p10c | Política base incluida en el linaje | no disponible | no aplica | no disponible | no declarada | Público en Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no está validado para uso en robots físicos.
- Licencia: el autor declara "No blanket licence is asserted"; ni esta entrada ni los modelos base declaran licencia en Hugging Face, lo que impide asumir derechos de uso comercial.
- Dependencia de las tablas de consulta: en las cinco semillas del tablero el modelo reproduce CY02 bit a bit; el comportamiento de la red g20p2 solo se manifiesta en estados no cubiertos, por lo que su generalización fuera de esas condiciones no está caracterizada.
- Riesgo de sobreajuste a la competición: el linaje se seleccionó mediante enfrentamientos directos contra entradas concretas, lo que puede limitar su robustez frente a oponentes no vistos.
- Reproducibilidad ligada al entorno: los resultados exactos dependen del runner-5 y del evaluador oficial en x86; otras plataformas o versiones del evaluador pueden no reproducir los mismos valores.
- Sin datos de sesgos, alucinación o limitaciones idiomáticas aplicables, al no ser un modelo de lenguaje.
- Ausencia de benchmarks estándar y de especificaciones de arquitectura detalladas (número de parámetros, capas, tipos de cuantización).

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup5-g20p2-b36b0d93
- Modelo base (red de respaldo): https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund
- Modelo base: https://huggingface.co/SSH111111/microduck-tug-p10
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup3-p10g-3a94031b
- Modelo base: https://huggingface.co/GinDuck/microduck-tug-norris-p10c
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-cup3-h9-29a9ef4a
- Copia pública de la red de respaldo: https://huggingface.co/rumezhak/microduck-tug-cup4-hc10-copy
- Ficheros internos citados en la model card: `x86-replay-receipt.json`, `G20P2-lineage.json`, `NOTICE`
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
