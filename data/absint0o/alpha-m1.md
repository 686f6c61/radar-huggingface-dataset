# absint0o/alpha-m1

## Resumen

Alpha M1 es una familia de dos modelos compactos de tool calling para dispositivos, desarrollada por WSP Labs a partir de Needle 3 de Cactus Compute. Sigue la nomenclatura de WSP Labs: Alpha designa la línea compacta on-device, M el dominio de control de máquinas y 1 la generación. El modelo está orientado a function calling y control de dispositivos IoT en entornos con recursos limitados.

La particularidad técnica es que los pesos no se reentrenaron: se editaron 25 escalares FP16 de la cabeza de confianza (0,0000207% de los parámetros del modelo de 20 capas) con cero pasos de gradiente. Los pesos empaquetados en 2 y 4 bits, el tokenizador y el diseño de archivos son idénticos byte a byte al archivo base, y el tamaño de fichero no cambia. Lo que varía es la calibración: el modelo base a menudo genera la llamada correcta pero reporta una confianza demasiado baja, por lo que la puerta de confianza del runtime la suprime; Alpha M1 eleva esa confianza sin alterar las llamadas.

El resultado es relevante porque demuestra que una edición quirúrgica en espacio de pesos sobre un modelo cuantizado puede mejorar de forma medible la tasa de llamadas aceptadas en producción, con un coste de cómputo nulo y sin degradar el comportamiento base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de Needle 3, Cactus Compute) |
| Parámetros totales | 121M (variante 20L) / 98M (variante 16L) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits y 4 bits empaquetados (formato `.cact`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.cact` (librería `cactus-compute`) |

Variantes publicadas:

| Fichero | Profundidad | Parámetros | Bytes | SHA-256 (Alpha M1) |
|---|---|---|---|---|
| `alpha-m1-20l.cact` | 20L | 121M | 35.335.380 | `879c5a606f298549f60406b09c7d4eeaa1f384dea47289a9a75bc4d5a86bf1d4` |
| `alpha-m1-16l.cact` | 16L | 98M | 28.942.164 | `6aef29228d364032f0c4851ac20c9619c11c3f33d2ab5813f559ffe811048164` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Needle 3 de Cactus Compute; la model card no detalla capas, atención ni mecanismo de entrenamiento del modelo base, por lo que esos datos figuran como no disponibles. Lo que sí se documenta es el procedimiento de edición: Needle 3 almacena la mayor parte de los pesos como bloques cuantizados con codebook, de modo que las ediciones aditivas pequeñas desaparecen al redondear de nuevo al codebook. Alpha M1 modifica únicamente 25 escalares FP16 de precisión exacta (50 bytes) en la cabeza de confianza, resueltos en forma cerrada.

El solver emplea exclusivamente datos sintéticos de calibración verificados contra un índice de hashes sellado, y una candidata solo se acepta si supera una comprobación de no regresión sobre datos retenidos. No hubo pasos de gradiente ni reentrenamiento. El protocolo de evaluación es emparejado ítem por ítem, con el mismo runner y `reset()` antes de cada consulta, test exacto de McNemar sobre pares discordantes e intervalos de Wilson al 95%; no se aplica corrección por multiplicidad entre profundidades, suites y puertas.

## Capacidades

- Generación de texto en inglés orientada a tool calling y function calling.
- Emisión de llamadas a funciones estructuradas con argumentos tipados (por ejemplo, `set_light_level` con zona y porcentaje).
- Reporte de una puntuación de confianza por llamada, consumible por una puerta de confianza en el runtime.
- Soporte de llamadas suprimidas: el runtime devuelve en `suppressed_calls` las llamadas descartadas por la puerta, permitiendo relectura y filtrado propio.
- Control de máquinas y dispositivos IoT (dominio M de la nomenclatura WSP Labs).
- Ejecución on-device y edge con pesos cuantizados a 2 y 4 bits.
- Soporte multilingüe: no disponible (solo inglés declarado).
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Control doméstico por voz o texto: el modelo traduce instrucciones como "Dim the cellar lights to 45 percent" en llamadas `set_light_level` con argumentos validados, adecuado por su tamaño de 98-121M y su formato cuantizado para ejecutarse en el propio dispositivo.
- Pasarela de automatización del hogar: integrar el modelo en un hub local que expone herramientas de luces, persianas y termostatos, aplicando una puerta de confianza de 0,40 para reducir falsos positivos antes de ejecutar la acción.
- Asistentes de movilidad y acciones móviles: la suite Mobile Actions muestra mejoras de +8,95 pp a puerta 0,10, lo que lo hace apto para lanzar acciones de aplicación desde el terminal sin depender de la nube.
- Extracción de parámetros en diálogos: las suites DSTC8 y SNIPS evalúan extracción de slots; el modelo sirve para poblar formularios o entidades a partir de turnos de conversación, con micro-F1 que mejora entre un 28,8% y un 110,2% relativo según puerta.
- Automatización industrial y telemetría: el dominio de control de máquinas y el simulador IoT permiten mapear órdenes a comandos de actuador en entornos de planta con conectividad intermitente.
- Enrutado de herramientas en agentes: como primer nivel de un pipeline de function calling, el modelo decide qué función invocar y con qué argumentos antes de derivar a un modelo mayor, reduciendo coste y latencia.
- Evaluación de calibración en producción: el par de variantes 20L/16L permite comparar profundidad frente a tasa de aceptación bajo la misma puerta de confianza, útil para dimensionar el presupuesto de cómputo en el dispositivo.

## Benchmarks y rendimiento

Alpha M1 20L (121M), puerta 0,10 (por defecto):

| Suite | n | Base | Alpha M1 | Delta | Ganancias / pérdidas | p (una cola) |
|---|---|---|---|---|---|---|
| Cactus Official Envs | 192 | 77,6% | 77,1% | -0,52 pp | 2 / 3 | 0,8125 |
| Mobile Actions | 961 | 39,2% | 48,2% | +8,95 pp | 86 / 0 | 1,3e-26 |
| DroidCall | 200 | 33,0% | 34,0% | +1,00 pp | 2 / 0 | 0,25 |
| BFCL v4 | 1000 | 42,8% | 44,6% | +1,80 pp | 36 / 18 | 0,0099 |
| DSTC8 (extracción) | 1813 | 6,9% | 8,1% | +1,21 pp | 22 / 0 | 2,4e-07 |
| SNIPS (extracción) | 1400 | 4,2% | 4,6% | +0,43 pp | 6 / 0 | 0,0156 |
| Simulador IoT | 110 | 19,1% | 19,1% | +0,00 pp | 1 / 1 | 0,75 |

Alpha M1 20L (121M), puerta 0,40 (producción):

| Suite | n | Base | Alpha M1 | Delta | Ganancias / pérdidas | p (una cola) |
|---|---|---|---|---|---|---|
| Cactus Official Envs | 192 | 57,8% | 65,6% | +7,81 pp | 22 / 7 | 0,0041 |
| Mobile Actions | 961 | 16,3% | 19,6% | +3,23 pp | 57 / 26 | 4,4e-04 |
| DroidCall | 200 | 23,5% | 22,0% | -1,50 pp | 5 / 8 | 0,8666 |
| BFCL v4 | 1000 | 36,2% | 37,5% | +1,30 pp | 20 / 7 | 0,0096 |
| DSTC8 (extracción) | 1813 | 2,5% | 5,2% | +2,70 pp | 51 / 2 | 1,6e-13 |
| SNIPS (extracción) | 1400 | 1,2% | 1,5% | +0,29 pp | 8 / 4 | 0,1938 |
| Simulador IoT | 110 | 10,0% | 11,8% | +1,82 pp | 2 / 0 | 0,25 |

Micro-F1 de extracción:

| Puerta | Suite | F1 base | F1 Alpha M1 | Relativo |
|---|---|---|---|---|
| 0,1 | DSTC8 (extracción) | 0,1505 | 0,1937 | +28,8% |
| 0,1 | SNIPS (extracción) | 0,1169 | 0,1524 | +30,4% |
| 0,4 | DSTC8 (extracción) | 0,0448 | 0,0942 | +110,2% |
| 0,4 | SNIPS (extracción) | 0,0235 | 0,0346 | +47,3% |

La precisión AST de BFCL v4 a puerta 0,10 sube un 25,5% relativo (de 20,5% a 25,8%). Los resultados de la variante 16L (98M) a puerta 0,40 están truncados en la model card disponible: la tabla solo muestra la cabecera y la fila de DSTC8/SNIPS sin valores completos, por lo que no se reproducen.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de 20L ocupa 35.335.380 bytes (unos 33,7 MiB) y el de 16L 28.942.164 bytes (unos 27,6 MiB) en pesos empaquetados a 2 y 4 bits; los requisitos reales de memoria dependen del runtime `cactus-compute`, no detallados.
- GPU recomendadas: no disponible; el diseño es on-device y edge, sin GPU de datacenter asociada.
- Cabe en GPU de consumo: sí, por tamaño de fichero; cualquier GPU con al menos decenas de MiB libres podría alojar los pesos, aunque no se documenta soporte específico.
- Opciones de despliegue: librería `cactus-compute` con la clase `cactus.Needle`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Alpha M1 20L | 121M | no disponible | Apache 2.0 | Tool calling on-device | Hugging Face, `cactus-compute` |
| Alpha M1 16L | 98M | no disponible | Apache 2.0 | Tool calling on-device | Hugging Face, `cactus-compute` |
| Needle 3 (base) | no disponible (20L/16L) | no disponible | no disponible | Tool calling on-device | Hugging Face, Cactus Compute |

No se dispone de datos de benchmarks ni de especificaciones de terceros para comparar con alternativas de la misma categoría; la única comparación documentada es frente a Needle 3, que actúa como línea base en todas las tablas de resultados.

## Limitaciones y advertencias

- Solo inglés declarado; no hay soporte multilingüe documentado.
- La mejora se concentra en la calibración de confianza, no en la calidad intrínseca de las llamadas: en DroidCall a puerta 0,40 el resultado empeora (-1,50 pp) y en Cactus Official Envs a puerta 0,10 baja ligeramente (-0,52 pp).
- La model card advierte de que no se aplica corrección por multiplicidad entre profundidades, suites y puertas, por lo que los valores p limítrofes deben interpretarse con cautela.
- El archivo de 20L se evaluó una sola vez; el de 16L se evaluó una vez tras fijar sus puertas únicamente con datos sintéticos.
- Las tasas absolutas de extracción son bajas (micro-F1 entre 0,0235 y 0,1937), lo que limita su uso autónomo en tareas de extracción.
- La edición se resolvió con datos sintéticos verificados contra un índice de hashes sellado; no hay evidencia publicada de generalización fuera de las siete suites evaluadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- Riesgo de alucinación en llamadas a funciones no evaluado en la información disponible; el uso en producción depende de la puerta de confianza y de la validación de argumentos por parte del sistema anfitrión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/absint0o/alpha-m1
- Informe interactivo de WSP Labs: https://wsplabs.org/#/models/alpha-m1
- Modelo base Needle 3: https://huggingface.co/Cactus-Compute/needle3
- Librería de ejecución: `pip install cactus-compute` (librería `cactus-compute`)
