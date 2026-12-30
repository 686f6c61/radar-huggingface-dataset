# aleanun89/Astrara-30B-A4B

## Resumen

Astrara-30B-A4B es un modelo lingüístico experimental publicado por el usuario aleanun89 en Hugging Face con el objetivo declarado de estudiar el entrenamiento de una red de mezcla de expertos (MoE) con recurrencia. El modelo combina 12 bloques de entrada, 12 bloques centrales recurrentes y 12 bloques de salida, con 56 expertos por bloque (6 seleccionados por token), un vocabulario de 32.768 entradas y una ventana de contexto de 4.096 tokens. Suma 30.004.079.616 parámetros totales, de los que 3.992.841.216 se activan por token en una sola pasada.

El estado de entrenamiento es mínimo: la model card advierte explícitamente de que el preentrenamiento no produce conversaciones ni programas fiables, y que su propósito es de investigación. El repositorio incluye las doce partes de la base en safetensors, el tokenizador, un motor propio determinista, datos sintéticos, dos ejemplos independientes de entrenamiento y scripts de validación. No es un modelo listo para producción ni compatible con cargadores estándar.

Su relevancia es metodológica: propone un formato de pesos factorizados (la base de 30B se almacena en 5,15 GB) que se puede reconstruir de forma determinista con el motor propio, y permite reanudar el ajuste completo y medir predicciones reproducibles con el ensayo de Python, donde la pérdida pasa de 10,8989 nats/token a 9,7308 tras el paso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con núcleo recurrente compartido |
| Parametros totales | 30.004.079.616 |
| Parametros activos | 3.992.841.216 por token (una pasada; con `--loops 2`, 48 aplicaciones de bloque) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible; los pesos base se materializan en FP32 con el motor propio |
| Idiomas soportados | es (español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 12 partes, con factores de actualización de SGD aplicados por el motor propio |
| Vocabulario | 32.768 entradas |
| Bloques | 12 de entrada + 12 centrales recurrentes + 12 de salida |
| Expertos | 56 por bloque, 6 seleccionados por token |
| Tamano del repositorio | 5,4 GB (5,15 GB en las doce partes base) |
| Descargas / likes | 0 / 0 |
| Creado | 2026-12-29 |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

La arquitectura se describe como una red de mezcla de expertos con recurrencia: 12 bloques de entrada, 12 bloques centrales recurrentes y 12 bloques de salida. Cada bloque contiene 56 expertos y el enrutamiento selecciona 6 por token. El núcleo central comparte pesos entre vueltas; con la opción `--loops 2` se ejecutan 48 aplicaciones de bloque sin cambiar el número de parámetros independientes, aunque aumentan el cómputo y, en modo de ajuste completo, el tamaño de las actualizaciones. La ventana de contexto es de 4.096 tokens y el vocabulario de 32.768 entradas.

El pretraining es mínimo: tres primeros pasos del piloto con cinco objetivos, un paso de herramientas con cuatro preguntas, otro de código con siete fragmentos y un ensayo adicional de Python con 17 posiciones supervisadas. No se documenta uso de RLHF, DPO ni ajuste por preferencias. Los SafeTensors no almacenan las matrices directamente: el motor propio regenera matrices FP32 de forma determinista con la semilla 2026 y aplica los factores de actualización de SGD en orden, conservando una rotación de un canal en la salida. Por eso la base de 30B cabe en 5,15 GB, pero materializarla en FP32 exige unos 120 GB solo para los parámetros. El repositorio incluye tres estados aplicables: herramientas (2.464.859.896 bytes añadidos sobre las doce partes), base de código (2.687.504.408 bytes sobre el anterior) y un paso de ejemplo en `ensayo/paso-00000001.safetensors` (205.334.840 bytes), además de un adaptador independiente en `ensayo-capacity/` que no debe sumarse al paso de Python.

## Capacidades

- Generación de texto a nivel de siguiente token, aunque la model card indica que aún no produce texto fiable.
- Razn Combinado de predicción local: se evalúa con el prefijo correcto y una vuelta del núcleo, no en generación libre.
- Razonamiento de código limitado: el adaptador de `ensayo-capacity/` se entrenó con una pregunta con llamada a herramienta, y el paso de Python añade una función con 17 posiciones supervisadas.
- Soporte de llamadas a herramientas: existe un estado de herramientas (archivos `Astrara-capacity, 01 a 06`), pero sin validación en producción.
- Experimentación en reanudación y ajuste: permite reanudar el ajuste completo desde el paso de Python y entrenar adaptadores.
- Multilingüe: no disponible; solo se declara español (`es`).
- Capacidades especiales: núcleo recurrente con vueltas configurables (`--loops`), regeneración determinista de matrices en FP32 y formato de pesos con factores de actualización de SGD.

## Casos de uso

- Investigación de MoE con recurrencia: el modelo permite medir cómo afectan las vueltas del núcleo (`--loops 2`) a pérdida y aciertos manteniendo fija la cantidad de parámetros independientes, algo útil para estudiar el equilibrio entre Cómputo y tamaño.
- Reproducibilidad de experimentos de entrenamiento: los archivos `SHA256SUMS` y el motor determinista con semilla 2026 permiten validar la integridad de las doce partes y reproducir el estado del modelo sin reentrenar.
- Estudio de formatos de pesos factorizados: el caso de 30B en 5,15 GB frente a unos 120 GB en FP32 sirve como referencia para investigar almacenamiento comprimido basado en factores de actualización.
- Validación de gradientes y máscaras: la opción 1 del menú prueba una red pequeña sin descargar los 30B y verifica gradientes, máscaras y reanudación, útil como banco de pruebas de infraestructura de entrenamiento.
- Medición de pérdida en conjuntos pequeños: el conjunto de evaluación de siete fuentes (una por lenguaje) y 167 posiciones sirve para comparar estados (herramientas, base de código y paso de Python) de forma exacta.
- Pruebas de adaptadores específicos: el adaptador de llamadas a herramientas, código y correcciones se puede entrenar y comparar contra la base para estudiar el efecto de un ejemplo supervisado en un MoE recurrente.
- Docencia en arquitecturas MoE: la estructura encadenada de bloques de entrada, núcleo recurrente y salida, con enrutamiento 56/6, es un caso didáctico con pesos reconstruibles y scripts incluidos.

## Benchmarks y rendimiento

Resultados reproducibles publicados en la model card (evaluación con prefijo correcto, 167 posiciones, una vuelta del núcleo):

| Estado | Pérdida media (nats por token) ↓ | Aciertos del siguiente token |
|---|---:|---:|
| Herramientas | 10,8989 | 0 de 167 |
| Base de código, doce partes | 10,4224 | 0 de 167 |
| Base más el paso de Python | 9,7308 | 8 de 167 |

Los 8 aciertos corresponden a 6 en Python y 2 en C; los otros cinco fragmentos tuvieron cero aciertos. La muestra es pequeña, comparte plantillas con el entrenamiento y mide predicciones locales. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM en el formato de repositorio: la base ocupa 5,15 GB en las doce partes safetensors; el repositorio completo ocupa 5,4 GB. El motor trabaja en CPU de forma predeterminada (el lanzador prepara un entorno de CPU).
- VRAM en FP32 materializado: unos 120 GB solo para los parámetros, según la model card.
- GPU recomendadas: no disponible; no se especifican GPU. El flujo publicado prioriza ejecución en CPU.
- GPU consumer: no se documenta soporte en RTX 4090 u otras consumer; el formato factorizado lo hace viable en almacenamiento, pero la regeneración de matrices FP32 exige del orden de 120 GB.
- Despliegue: no compatible con Transformers, LM Studio, Ollama ni llama.cpp; requiere el motor propio del repositorio, descargado con `hf download aleanun89/Astrara-30B-A4B --local-dir Astrara-30B-A4B` y ejecutando `python instalar.py`, `Inicio-Windows.cmd` o `sh Inicio-Linux.sh`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad / formato |
|---|---|---|---|---|---|
| Astrara-30B-A4B | 30.004.079.616 | 3.992.841.216 | 4.096 | Apache 2.0 | Motor propio, safetensors factorizados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos directamente comparables en la información proporcionada, dado el carácter experimental y el formato de pesos no estándar del modelo.

## Limitaciones y advertencias

- El pretraining es mínimo y el propio autor advierte de que no produce conversaciones ni programas fiables; no debe usarse en producción.
- Los Safetensors no se abren directamente en Transformers, LM Studio, Ollama ni llama.cpp; cada parte necesita el índice, el motor y las otras partes de su estado.
- La licencia Apache 2.0 cubre código, factores y ejemplos sintéticos de la entrega; los archivos de entrenamiento están separados de los de desarrollo y prueba.
- El lanzador no ejecuta el texto que genera el modelo, lo que limita las pruebas de generación autónoma.
- La evaluación se realizó con el prefijo correcto y una vuelta del núcleo, con 167 posiciones y plantillas compartidas con el entrenamiento; no establece capacidad generativa, de ejecución ni de reparación de programas.
- El adaptador de `ensayo-capacity/` es una rama independiente sobre la base de código y no se debe sumar al paso de Python.
- Solo se declara el español como idioma; no hay datos sobre sesgos, alucinación en generación libre ni comportamiento fuera del conjunto de evaluación.
- La materialización completa en FP32 requiere unos 120 GB solo para parámetros, lo que condiciona cualquier despliegue real.

## Enlaces

- Hugging Face: https://huggingface.co/aleanun89/Astrara-30B-A4B
- Guía de entrenamiento (relativa en la model card): `ENTRENAMIENTO.md`
- Resultados por lenguaje (relativo en la model card): `resultados.json`
- Sumas de la base (relativo en la model card): `SHA256SUMS`
- Licencia (relativa en la model card): `LICENSE`
- Aviso de procedencia (relativo en la model card): `NOTICE`
- Paper, blog, repositorio adicional o demo: no disponible
