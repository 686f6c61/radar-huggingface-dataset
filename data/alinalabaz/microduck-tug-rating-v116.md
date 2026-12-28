# alinalabaz/microduck-tug-rating-v116

## Resumen

`alinalabaz/microduck-tug-rating-v116` es una política de control para robots de la familia Microduck, publicada por el usuario alinalabaz en Hugging Face con la librería `microduck`. Su propósito es competir en la prueba de "Tug of War" de la Microduck Arena, un entorno de simulación asociado a Pollen Robotics. No es un modelo de lenguaje: no genera texto, no conversa ni razona, sino que actúa como un controlador entrenado por refuerzo que produce acciones de locomoción/tracción dentro de la simulación.

El modelo es un remix declarado: el autor indica que su red subyacente es la de su propia entrada anterior `tug-rating-v115`, "respuesta por respuesta", de modo que en una ronda de copa se comporta igual que aquella. La novedad de esta versión es la política de la cadena de rondas de rating (bouts): los cinco bouts del seed 1 parten del remix `tug-r721 search remix` de jrubiosainz, y el autor reporta una puntuación de rating de 169,195908 cm, ligeramente superior a `tug-rating-v115` (169,195756 cm) y al líder citado (169,195795 cm). El repo es de tamaño 0,0 GB, sin descargas ni "likes" en el momento de la consulta.

Es relevante porque documenta un ecosistema colaborativo de búsqueda de políticas para robótica simulada: múltiples autores (alinalabaz, jrubiosainz, DenRakEiw, rumezhak) encadenan búsquedas locales y publican los resultados, lo que permite reproducir la evolución de una política a otra. La ficha se limita a los datos disponibles, ya que la model card no publica arquitectura, parámetros ni benchmark alguno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para robotics; librería `microduck`, exportación en ONNX según tags) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible (no es un modelo autoregresivo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (pipeline `robotics`, no textual) |
| Licencia | No disponible |
| Formato de pesos | No disponible (la model card menciona ONNX en los tags; el repo indica tamaño 0,0 GB) |

## Arquitectura y entrenamiento

No hay datos de arquitectura en la información proporcionada. Lo que sí consta es el método de obtención: el autor declara haber obtenido la política de la ronda de copa mediante aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas ("seven runs, one after the other"), partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es una variante de `DenRakEiw/microduck-songkran-duck-tug14`. El resto de la genealogía, y de ahí la extensa lista de `base_model` (más de 100 entradas, con relación `merge`), procede de la cadena de bout ratings: los cinco bouts de esta versión parten de `jrubiosainz/microduck-tug-r721` (search remix), y cada uno ha sido mejorado por búsqueda local del autor y de DenRakEiw partiendo de las cintas publicadas del otro.

La model card cuantifica la ganancia de la búsqueda propia en el rango de 0,00000 a 0,0006 cm sobre la fuente de cada bout. No se especifican tamaños de red, número de episodios, hiperparámetros de RL, composición de datos de entrenamiento, ni si se empleó RLHF/DPO (irrelevante en este dominio). Toda la evaluación es en simulación.

## Capacidades

- Control de locomoción/tracción en la prueba "Tug of War" de la Microduck Arena, exclusivamente en simulación.
- Ejecución como política de la librería `microduck` (pipeline `robotics`).
- Participación en "cup bouts" y en "rating bouts" del entorno de arena.
- Comportamiento idéntico a `tug-rating-v115` en los cup bouts, según declara el autor.
- No consta soporte de tool calling, agentes, capacidades multilingües, visión, audio ni modo de razonamiento.
- No declarada como controlador apto para un robot real.

## Casos de uso

- Evaluación comparativa en Microduck Arena: cargar la política en la arena (Space `pollen-robotics/microduck-arena`) para medir su rating de la prueba de Tug of War frente a otras entradas; que el autor reporte 169,195908 cm la hace directamente contrastable frente a `tug-rating-v115`.
- Reproducción de la cadena de bouts: el archivo conserva el linaje completo en `base_model`, de modo que un investigador puede seguir qué política partió de qué cinta y qué ganancia aportó cada paso de búsqueda local.
- Investigación de búsqueda local sobre políticas: sirve como punto de partida (semilla) para nuevas rondas de optimización, ya que el autor describe explícitamente su ganancia por bout (0,00000–0,0006 cm) y la fuente de cada uno.
- Estudio de dinámicas de competición multiagente: el entorno de Tug of War y las rondas de rating permiten analizar estrategias de tracción contra un campo de oponentes.
- Benchmarking reproducible de políticas en simulación: al ser un remix que "juega igual" que `v115` en copa, permite verificar que las diferencias de rating provienen de la selección de bouts y no de la red.
- Formación y docencia en RL aplicado a robótica: la cadena documentada de fusiones y búsquedas (alinalabaz, jrubiosainz, DenRakEiw, rumezhak) es un ejemplo de trabajo colaborativo sobre políticas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Rating (Tug of War, prueba de rating) | 169,195908 cm |
| Rating de `tug-rating-v115` (autor) | 169,195756 cm |
| Rating de `jrubiosainz/microduck-tug-r721 search remix` (líder citado) | 169,195795 cm |
| Ganancia de búsqueda local por bout | 0,00000 a 0,0006 cm |
| Benchmarks estándar (MMLU, HumanEval, GSM8K) | No aplicable (no es un modelo de texto) |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- El repo tiene tamaño 0,0 GB en el Hub, por lo que no se dispone de datos de pesos para estimar VRAM.
- VRAM estimada: no disponible.
- GPU recomendadas: no disponible.
- Capacidad de ejecución en GPU de consumo: no disponible con los datos aportados.
- Opciones de despliegue: librería `microduck` según el campo `library_name`; el autor menciona un entorno `microduck-arena` en Hugging Face Spaces para la evaluación. No se documentan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating reportado | Linaje | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v116` | Política de control (remix) | 169,195908 cm | Red de `v115`; bouts desde `r721 search remix` | No disponible | Hugging Face: alinalabaz |
| `alinalabaz/microduck-tug-rating-v115` | Política de control | 169,195756 cm | Anterior del autor | No disponible | Hugging Face: alinalabaz |
| `jrubiosainz/microduck-tug-r721` (search remix) | Política de control (remix) | 169,195795 cm | Líder citado por el autor | No disponible | Hugging Face: jrubiosainz |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política de control | No disponible | Punto de partida de la red de este modelo | No disponible | Hugging Face: rumezhak |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only" y "Not a controller for a real robot"; no debe desplegarse en hardware físico.
- Sin licencia declarada: no consta licencia que autorice uso comercial; conviene tratar el uso con cautela.
- Sin datos de arquitectura, parámetros ni formato de pesos verificables en la información proporcionada (el repo figura con 0,0 GB).
- La mejora de rating sobre `v115` es marginal (≈ 0,00015 cm) y proviene de la selección de pasos de bout, no de cambios en la red.
- Entorno muy específico (Microduck Arena, prueba Tug of War); la política no es transferible a otras tareas.
- El linaje es una cadena larga de fusiones y búsquedas entre varios autores; sin trazabilidad completa de cada paso, la repetibilidad exacta no está garantizada más allá de lo que indica la card.
- No hay información sobre sesgos, ya que no procesa lenguaje; los riesgos de alucinación no aplican.
- Idiomas: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Microduck Arena (Space citado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de la copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la cadena de bouts: https://huggingface.co/jrubiosainz/microduck-tug-r721
- Política anterior del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v115
- Política base de la copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
