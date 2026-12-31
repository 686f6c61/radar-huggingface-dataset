# Banebeetle/bar-standin-unit-policy

## Resumen

BAR stand-in unit policy es un conjunto de dos modelos de aprendizaje por imitación (behavior cloning) desarrollados por el usuario Banebeetle para emitir órdenes a las unidades de un equipo en Beyond All Reason (BAR), un juego de estrategia en tiempo real. Los modelos fueron entrenados para imitar a BARb, el bot integrado del juego, y se distribuyen como pesos PyTorch en formato safetensors con licencia MIT.

No se trata de un modelo de lenguaje ni de un modelo fundacional: son redes neuronales pequeñas (1,75 M y 1,69 M de parámetros) que reciben el estado de una partida y eligen una orden concreta para una unidad. La arquitectura es un transformer de 3 capas con anchura 192 y 4 cabezas de atención que procesa hasta 384 unidades por estado y emite cabezas de clasificación para el tipo de orden, la unidad objetivo, un desplazamiento de posición, el orientado, un radio y 5 bits de opciones.

Su relevancia es acotada y de carácter docente: el propio autor los describe como modelos de reemplazo (stand-ins) creados para un proyecto de clase, con el fin de disponer de una política con la que probar un arnés de evaluación en bucle cerrado. El contexto es de un único estado de juego (sin memoria de estados anteriores) y no se proporcionan datos de benchmarks estándar de IA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 3 capas, anchura 192, 4 cabezas de atención (clase `UnitPolicy`) |
| Parámetros totales | 1.753.828 (builder, checkpoint `unit-barb-econ-v9`) y 1.690.271 (army, checkpoint `unit-barb-army-v6a`) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Un único estado de juego, sin estados anteriores ni memoria; hasta 384 unidades por estado |
| Tipos de cuantización | No disponible (pesos en float32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas de orden están en inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

Datos adicionales de los checkpoints:

| Parámetro | Builder | Army |
|---|---|---|
| Checkpoint | `unit-barb-econ-v9` | `unit-barb-army-v6a` |
| Unidades a las que da órdenes | Comandante, constructores y fábricas | Resto de unidades |
| Tipos de orden | 182 | 17 |
| Ejemplos de entrenamiento | 361.263 | 1.868.134 |

## Arquitectura y entrenamiento

La arquitectura es idéntica en ambos modelos: cada unidad de un estado de juego se convierte en un vector y un transformer de 3 capas (anchura 192, 4 cabezas) permite que las unidades atiendan entre sí; después, unas cabezas de clasificación seleccionan una orden para una unidad actuante. La orden se compone de tipo de orden, unidad objetivo, desplazamiento de posición (dx y luego dz), orientado, radio y 5 bits de opciones. Las entradas por unidad son: tipo, primera y última orden de su cola, salud, progreso de construcción, longitud de la cola, si es propia o no, y su desplazamiento respecto a la unidad actuante (máximo 384 unidades). Las entradas por estado son: cifras de metal y energía, tiempo de juego, posición en el mapa de la unidad actuante, su posición respecto al punto de inicio del equipo y cuántas unidades propias terminadas existen de cada tipo. Quedan fuera de la entrada el mapa (terreno, yacimientos de metal), los restos y la cola de construcción de las fábricas.

El entrenamiento es behavior cloning: suma de las pérdidas de entropía cruzada de las cabezas, durante 12.000 pasos con lote de 256, AdamW (tasa de aprendizaje 0,0003 con planificación one-cycle, weight decay 0,05), dropout 0,2, autocast en bfloat16, semilla 0, sobre una NVIDIA RTX 3090 compartida con otro programa. Duró 4.855 s (builder) y 3.297 s (army), reteniendo el paso con menor pérdida de validación, que en ambos casos fue el último. Los datos proceden de 321 partidas grabadas del bot integrado BARb (perfil por defecto) jugando como Armada en el equipo 0 del mapa Supreme Isthmus v2.1 con límite de 20 minutos, frente a SimpleAI (157 partidas), BARb perfil `easy` (146) y BARb contra sí mismo (18), en el motor Recoil 2026.09.02. Se grabó cada 15 fotogramas (0,5 segundos de juego). La partición es por partida completa: 313 de entrenamiento, 6 de validación y 2 de prueba. Las etiquetas del modelo builder son las órdenes propias de BARb a unidades que construyen; las del modelo army son ejemplos construidos sintéticamente: cada 5 segundos de juego, "FIGHT al lugar donde esta unidad estaba realmente 20 segundos después", sin usar las órdenes de movimiento propias de BARb. No hay partidas humanas.

Precisión en validación en el paso seleccionado: el tipo de orden principal del modelo builder coincide con el grabado en el 60,2 % de los ejemplos (38,7 % en órdenes de construcción); el del modelo army coincide en el 93,6 % (la mayoría de sus ejemplos son la orden FIGHT construida). El código y la model card fueron escritos con asistencia de IA (Claude Code).

## Capacidades

- Generación de órdenes de juego en Beyond All Reason: elige tipo de orden, unidad objetivo, posición, orientado, radio y opciones para una unidad y un estado de juego dados.
- Dos especializaciones complementarias: el modelo builder gestiona comandante, constructores y fábricas (182 tipos de orden); el modelo army gestiona el resto de unidades (17 tipos de orden).
- Salida directamente consumible por el motor: los campos `command_id`, `params` y `options` corresponden a lo que espera `Spring.GiveOrderToUnit`.
- Procesamiento de hasta 384 unidades por estado mediante atención entre unidades.
- Sin capacidad de memoria o contexto multi-estado: solo un estado por decisión.
- Sin capacidades multilingües, de visión, de audio, de tool calling ni de razonamiento agente más allá de emitir una orden por llamada.
- No es un modelo de texto ni de propósito general.

## Casos de uso

- Arnés de evaluación en bucle cerrado para BAR: permite disponer de una política que juegue partidas completas y generar señales de recompensa o métricas de victoria en un entorno controlado, que es precisamente el uso previsto por el autor.
- Línea base de investigación en políticas para BAR: comparar futuros modelos de control de unidades contra una referencia entrenada por imitación de BARb con arquitectura y datos documentados.
- Docencia de behavior cloning en juegos: ejecutar `example.py` y `choose_order()` para ilustrar el ciclo observación-orden-acción con datos reales del motor (por ejemplo, con `sample_requests.json`).
- Pruebas de integración de servidores de política: el repositorio propone un servidor que entrega una orden a una unidad cada 0,5 segundos de juego, útil para validar la interconexión con el motor o con herramientas de observación de partidas.
- Experimentación con reglas heurísticas sobre una política neuronal: el archivo `best_setup.json` documenta reglas escritas a mano que mejoran el resultado de los modelos en partidas completas; sirve como caso de estudio de políticas híbridas.
- Reentrenamiento o ajuste con datos propios: la documentación de entradas y la estructura de `vocab.json` (identificadores de comandos por tipo de orden, restricciones de tipo de unidad y lado del objetivo) permiten replicar o adaptar el pipeline con otro conjunto de partidas.
- Validación de la traducción de identificadores de unidad entre versiones del juego: el archivo `unit_defs.json` asocia el número de tipo de unidad al nombre para el commit de BAR `3510e77f98a4d1408de64e73e5656f3ebd7a13eb`, lo que facilita probar contra otras versiones traduciendo por nombre.

## Benchmarks y rendimiento

Resultados en partidas completas, medidos con los modelos más reglas escritas a mano (a través de un servidor de política que da una orden a una unidad cada 0,5 segundos de juego), no con `choose_order()` aislado. Mismo mapa y asiento que los datos de entrenamiento, partida pausada en cada decisión y órdenes dadas desde un widget de espectador con modo dios activado:

| Configuración | Partidas | Ganadas | Perdidas | Sin vencedor a 20 min |
|---|---|---|---|---|
| Ambos modelos, todas las reglas de `best_setup.json` | 72 | 30 | 3 | 39 |
| ... contra SimpleAI | 36 | 23 | 1 | 12 |
| ... contra BARb `easy` | 36 | 7 | 2 | 27 |
| Los mismos modelos sin las dos últimas reglas | 72 | 15 | 9 | 48 |

Referencia de BARb registrado en la grabación: 117 ganadas de 157 contra SimpleAI y 60 de 146 contra BARb `easy`.

Métricas de validación (paso seleccionado):

| Modelo | Métrica | Valor |
|---|---|---|
| Builder | Tipo de orden principal igual al grabado | 60,2 % (38,7 % en órdenes de construcción) |
| Army | Tipo de orden principal igual al grabado | 93,6 % (la mayoría son órdenes FIGHT construidas) |

No se han publicado resultados de benchmarks en la información disponible para métricas estándar (MMLU, HumanEval, GSM8K u otras), dado que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la documentación. Los tamaños de parámetros (1,75 M y 1,69 M en float32) implican, por cálculo a partir de los pesos, del orden de 7 MB por modelo, cantidad muy inferior a la de cualquier GPU de consumo actual.
- GPU recomendadas: no se indican. El entrenamiento se hizo en una única NVIDIA RTX 3090 compartida con otro programa, lo que es consistente con requisitos modestos de inferencia.
- GPU de consumo: por el tamaño de los pesos, los modelos caben en prácticamente cualquier GPU de consumo y además funcionan en CPU, aunque la información disponible no detalla los requisitos de memoria en inferencia.
- Dependencias de despliegue: `torch`, `numpy` y `safetensors` (`pip install torch numpy safetensors`) y el módulo `standin_policy.py` del repositorio. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles. El protocolo empleado en las partidas de evaluación da una orden por unidad cada 0,5 segundos de juego.
- Entorno de ejecución: se ejecuta integrado en Beyond All Reason (motor Recoil 2026.09.02 en los datos), recibiendo observaciones con el formato de `sample_requests.json` y emitiendo órdenes compatibles con `Spring.GiveOrderToUnit`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia interna del propio repositorio puede compararse con BARb, el bot integrado del juego que se usó como fuente de demostraciones y referencia de resultados:

| Modelo | Parámetros | Contexto | Rendimiento en partidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BAR stand-in unit policy (builder + army) | 1,75 M + 1,69 M | Un estado de juego, hasta 384 unidades | 30 ganadas, 3 perdidas, 39 sin vencedor en 72 partidas (con reglas); 23/1/12 contra SimpleAI y 7/2/27 contra BARb `easy` | MIT | Pesos safetensors en el repositorio de Hugging Face |
| BARb (bot integrado de BAR) | No disponible | No disponible | 117 ganadas de 157 contra SimpleAI; 60 de 146 contra BARb `easy` | No disponible (integrado en el juego) | Incluido en Beyond All Reason |

Otros modelos comparables: no disponible.

## Limitaciones y advertencias

- Los propios modelos son estudios de clase, no jugadores fuertes: el autor indica explícitamente que no están pensados para partidas clasificatorias ni para multijugador público.
- El rendimiento real en partidas completas requiere reglas escritas a mano; sin las dos últimas reglas de `best_setup.json` el número de victorias baja de 30 a 15 y el de partidas sin vencedor sube de 39 a 48 (sobre 72 partidas en ambos casos).
- Contexto de un solo estado: no hay memoria de la partida, lo que impide secuencias de órdenes dependientes de decisiones previas no reflejadas en la observación.
- Se omiten entradas relevantes: mapa (terreno, yacimientos de metal), restos y cola de construcción de las fábricas, lo que limita la calidad de las decisiones de construcción y economía.
- Entrenamiento muy restringido: único mapa (Supreme Isthmus v2.1), único asiento y equipo, una facción (Armada), límite de 20 minutos y sin partidas humanas; la generalización a otros mapas, facciones o versiones del motor no está demostrada.
- Las etiquetas del modelo army son construidas ("FIGHT al lugar donde la unidad estaría 20 segundos después"), no órdenes reales de BARb; el alto porcentaje de validación (93,6 %) refleja en parte la frecuencia de esa orden construida.
- Dependencia del commit de BAR `3510e77f98a4d1408de64e73e5656f3ebd7a13eb` para `unit_defs.json`: con otra versión del juego hay que traducir los tipos de unidad por nombre antes de usar los modelos.
- Riesgo de alucinación: no es aplicable en el sentido habitual de modelos de lenguaje, pero el modelo puede emitir órdenes no válidas o inadecuadas; `vocab.json` registra restricciones de tipos de orden por tipo de unidad y lado permitido del objetivo.
- Licencia MIT para pesos y código del repositorio: permite uso comercial sin condiciones relevantes para este caso, pero el aviso del autor sobre su carácter de modelo de estudio conviene tenerlo presente en evaluaciones.
- El código y la model card se escribieron con asistencia de IA (Claude Code), lo que conviene verificar antes de confiar en detalles de implementación.
- No hay datos de benchmarks estándar ni de cuantizaciones; para reproducción hay que atenerse a `train.json`, `config.json` y al script de extracción de órdenes.
- Los datos de entrenamiento (grabaciones) no forman parte del repositorio, lo que impide replicar el entrenamiento a partir de los archivos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/Banebeetle/bar-standin-unit-policy
- Beyond All Reason (sitio oficial): https://www.beyondallreason.info/
- Referencia al commit de BAR de `unit_defs.json`: `3510e77f98a4d1408de64e73e5656f3ebd7a13eb`
- Otros enlaces (papers, blogs, repositorios, demos): no disponible.
