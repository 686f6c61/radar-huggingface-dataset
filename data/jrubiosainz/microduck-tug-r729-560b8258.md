# jrubiosainz/microduck-tug-r729-560b8258

## Resumen

`microduck-tug-r729-560b8258` es una política de control entrenada para la competición Tug of War de Microduck Arena, un espacio de simulación gestionado por Pollen Robotics en Hugging Face. Lo publica el usuario `jrubiosainz` el 28 de diciembre de 2026 y se enmarca en la etiqueta `microduck-policy`, dentro de la categoría de robótica simulada. No es un modelo de lenguaje: es una red neuronal de control exportada a ONNX que genera acciones motoras cuadro a cuadro para un robot simulado dentro de MuJoCo.

La política es un *merge* de 19 modelos base procedentes de cuatro autores distintos (alinalabaz, DenRakEiw, rumezhak y alexhegit, además de remixes propios). Concretamente, fusiona los mejores episodios publicados de cada semilla de puntuación con una búsqueda propia que modifica únicamente las últimas acciones de cada episodio, manteniendo intactas las primeras 26. El resultado reportado es una media de 169,196086 cm en cinco episodios de puntuación (rating bouts).

Su relevancia radica en el ecosistema de competiciones de políticas robóticas simuladas, donde el modelo destaca por combinar trabajo distribuido y reproducible (verificado en dos procesos Linux x86_64 independientes) y por servir como referencia reproducible de ingeniería de *policy merging*. La licencia no está declarada de forma explícita, y las fuentes originales tampoco la especifican salvo alexhegit, cuya contribución es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para robótica simulada, exportada en ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control por paso de simulación) |
| Tipos de cuantizacion | no disponible; el artefacto principal es ONNX (verificado con ONNX Runtime 1.24.4) |
| Idiomas soportados | no aplica |
| Licencia | No declarada en el repositorio; las fuentes originales tampoco la declaran, salvo alexhegit (Apache-2.0) |
| Formato de pesos | ONNX (policy épsilon SHA-256 `560b8258...781285`) |

## Arquitectura y entrenamiento

El modelo es un *merge* de políticas entrenadas previamente en el entorno Microduck: combina el resultado de `microduck-tug-cup8-a66-g66-centre` (bout de cup, todas las partidas que no son de rating) con los mejores bouts de rating publicados por alinalabaz, DenRakEiw, rumezhak y alexhegit, más remixes propios. La relación declarada en la model card es `base_model_relation: merge`.

El procedimiento de construcción se describe con precisión: la búsqueda parte del mejor episodio publicado para cada semilla, y altera únicamente acciones cercanas al final del episodio, más concretamente las últimas acciones tras las primeras 26. Cada cambio se re-ejecuta en el código de Microduck Arena y se conserva si obtiene una puntuación mayor. Los cinco bouts registrados tienen las siguientes puntuaciones finales:

| Semilla | Puntuación (cm) | Fuente base | Mejora aportada |
|---|---|---|---|
| 1 | 169,71896 | alinalabaz `tug-rating-v88` (169,19082) | +0,528139 |
| 2 | 169,23396 | alinalabaz `tug-rating-v66` (169,13251) | +0,101453 |
| 3 | 168,93792 | alinalabaz `tug-rating-v88` (168,93774) | +0,000179 |
| 4 | 169,47412 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | +0,004768 |
| 5 | 168,61547 | alinalabaz `tug-rating-v94` (168,55829) | +0,057179 |

La media final es de 169,196086 cm. No se documentan detalles del entrenamiento base (algoritmo de RL, número de pasos, composición del dataset) más allá de las referencias a las model cards respectivas en las fuentes base.

## Capacidades

- Generación de acciones motoras en el entorno simulado Microduck Tug of War (no es un modelo de lenguaje).
- Política para episodes de "rating bout" y de "cup bout" (estos últimos delegados a la red de `microduck-tug-cup8-a66-g66-centre`).
- Ejecución sobre ONNX Runtime 1.24.4, verificada en Linux x86_64 con numpy 2.4.1 y MuJoCo 3.10.0.
- Reproducibilidad determinista: dos procesos separados en la máquina `runner 5` del Arena producen los mismos cinco resultados y la misma traza.
- Comportamiento restringido al simulador; no está diseñada para actuar sobre un robot físico, según advierte la propia model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; ninguna de esas categorías aplica.

## Casos de uso

- Benchmark reproducible de políticas de control: sirve como referencia pública con puntuación documentada para comparar contra otras políticas de la misma tarea. El propio autor la usa para comparar los resultados de otros participantes.
- Investigación de *policy merging*: al exponer claramente las fuentes y las mejoras por semilla, permite estudiar cómo evoluciona el rendimiento al fusionar políticas entrenadas de forma independiente.
- Base para nuevos experimentos en Microduck Arena: un investigador puede partir de esta política y aplicar búsquedas locales (como las que aquí añaden entre 0,000179 y 0,528139 cm) sobre episodios concretos.
- Reproducción de resultados en un entorno de código abierto: ONNX + ONNX Runtime permiten re-ejecutar la política en un servidor sin GPU dedicada, verificando integridad mediante hash.
- Evaluación de estrategias en entornos simulados de arrastre (tug-of-war): útil para analizar cómo se comportan políticas neuronales en interacción física continua y en condiciones de fuerza variable.
- Validación de pipeline de CI para políticas robóticas: el hash del fichero y los receipts de replay permiten automatizar comprobaciones de integridad y de regresión numérica sobre los resultados de los cinco seeds.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (estilo MMLU, HumanEval, GSM8K: no aplican a una política robótica). Los datos de rendimiento reportados por el autor son exclusivamente las puntuaciones de Tug of War:

| Semilla | Puntuación (cm) |
|---|---|
| 1 | 169,71896 |
| 2 | 169,23396 |
| 3 | 168,93792 |
| 4 | 169,47412 |
| 5 | 168,61547 |
| Media | 169,196086 |

No hay tabla comparativa contra otros modelos publicada en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en CPU mediante ONNX Runtime (no se menciona uso de GPU en la documentación).
- GPU recomendadas: no se especifican; el runner empleado por el autor es Linux x86_64 con `numpy 2.4.1`, `MuJoCo 3.10.0` y `ONNX Runtime 1.24.4`.
- ¿Cabe en GPU consumer? No consta; el despliegue observado es en CPU.
- Opciones de despliegue: ONNX Runtime (verificado en la documentación); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponible; los cinco episodios se ejecutan sobre el runner del Arena sin cifras explícitas de tiempo por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad | Puntuación (cm) | Notas |
|---|---|---|---|---|---|
| `microduck-tug-r729-560b8258` (este) | ONNX, merge de 19 fuentes | No declarada | Hugging Face, descargas = 0 | 169,196086 (media) | Añade búsqueda sobre los mejores bouts publicados |
| `alinalabaz/microduck-tug-rating-v88` | Política ONNX | No declarada | Hugging Face | 169,19082 (seed 1) / 168,93774 (seed 3) | Fuente de los bouts más fuertes del merge |
| `alinalabaz/microduck-tug-rating-v94` | Política ONNX | No declarada | Hugging Face | 168,55829 (seed 5) | Fuente del bout de menor puntuación |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX | No declarada | Hugging Face | 169,46935 (seed 4) | Fuente del bout de seed 4 |
| `microduck-tug-cup8-a66-g66-centre` | Política ONNX | No declarada | Hugging Face | No disponible en esta ficha | Base para episodios de cup |

No se dispone de suficientes métricas para comparar rendimiento fuera de Tug of War ni el tamaño en parámetros de cada política.

## Limitaciones y advertencias

- **Simulación exclusivamente**: el autor avisa explícitamente de que no es un controlador para un robot real. Usarlo en hardware físico no está contemplado ni validado.
- **Búsqueda local sobre episodios**: la mejora se limita a modificaciones al final de cada bout; las primeras 26 acciones son idénticas a las políticas fuente. El rendimiento fuera de esos cinco seeds no está documentado.
- **Licencias no declaradas**: las fuentes de las que depende (alinalabaz, DenRakEiw, rumezhak, GinDuck) no declaran licencia. El autor indica que no se ha relicenciado nada y que no se contactó a las fuentes antes de publicar; solo alexhegit es Apache-2.0. Antes de reutilizar en un producto hay que consultar con los autores originales vía issues.
- **Sin datos de entrenamiento**: no se detalla el procedimiento, hiperparámetros ni longitud de entrenamiento de las políticas base. La reproducibilidad del merge depende de los receipts y de las model cards base.
- **Licencia del propio repositorio**: no disponible. El campo de licencia en la ficha de Hugging Face está vacío.
- **Descargas y popularidad**: 0 descargas y 0 likes en el momento de la ficha; no hay contrastación de la comunidad.
- **Alucinación**: no aplica a una política de control; su comportamiento se mide por puntuación física, no por contenido textual.
- **Idioma**: no aplica.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r729-560b8258
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base de cup: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente seed 1 y 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Fuente seed 2: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Fuente seed 4: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Fuente seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Fuente remix de la base cup: https://huggingface.co/alinalabaz/microduck-tug-cup8
- Remixes propios previos: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 , https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
- Fuente base de la cadena `cup`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente original (songkran): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Contribución Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
