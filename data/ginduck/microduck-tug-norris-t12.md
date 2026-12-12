# GinDuck/microduck-tug-norris-t12

## Resumen

Tug Norris es una política de control robótico para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario GinDuck en Hugging Face. No es un modelo de lenguaje: es una política de refuerzo (reinforcement learning) exportada a ONNX que genera una marcha (gait) perpetua para el robot, es decir, una secuencia de acciones que se ejecuta de forma continua hasta que se detiene explícitamente. El modelo se carga en una ranura de política del demonio de control del robot mediante el comando `robotctl policy load`.

Técnicamente, la política consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado dentro del propio fichero `policy.onnx`, de modo que la entrada debe ser la observación en bruto. El modelo es un fine-tune (mezcla de pesos) del modelo base `DenRakEiw/microduck-songkran-duck-tug13`, concretamente una combinación del 90 % de los pesos de tug13 y el 10 % de tug12, ponderada mediante una tabla de rating derivada de la tabla pública cup7 de jrubiosainz.

Su relevancia es acotada y muy específica: forma parte del ecosistema de competiciones de marcha (Arena) del microduck, y su interés principal es como ejemplo de empaquetado de políticas RL para robótica de bajo coste con despliegue en ONNX y un manifiesto de política versionado. No hay información pública sobre arquitectura de red, número de parámetros ni datos de entrenamiento más allá del repositorio y la rama utilizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política RL exportada a ONNX) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (observación de 61 dimensiones) |
| Tipos de cuantización | no disponible (exportación ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Frecuencia de control | 50 Hz |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Modelo base | DenRakEiw/microduck-songkran-duck-tug13 (fine-tune) |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura de la red neuronal subyacente (capas, tamaño, tipo de encoder). Lo que sí se documenta es el pipeline de entrenamiento: el modelo se entrenó con el repositorio `pollen-robotics/microduck_rl`, en la rama `talent-3`, commit `debcfcae0`, y se exportó desde una copia de trabajo con cambios sin confirmar, lo que implica que el artefacto publicado no es reproducible de forma exacta a partir del commit indicado.

La política resultante no se entrenó desde cero: es una mezcla de pesos de dos políticas previas (tug13 al 90 % y tug12 al 10 %), seleccionada mediante una tabla de rating basada en la tabla pública cup7 de jrubiosainz, con semilla 2 y mejora posterior por parte de GinDuck. El normalizador de observaciones está integrado en el grafo ONNX, una decisión de ingeniería que simplifica el despliegue porque el consumidor no necesita replicar la normalización fuera del modelo. No se especifican el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO, que en este contexto no aplican.

## Capacidades

- Generación de una marcha (gait) perpetua para el robot microduck: la política se ejecuta de forma continua hasta que se detiene.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones, adecuado para el bucle de control de tiempo real del robot.
- Carga directa en una ranura de política del demonio de control mediante `robotctl policy load <slot> GinDuck/microduck-tug-norris-t12`.
- Inferencia con observaciones en bruto: el normalizador va incluido en `policy.onnx`, sin preprocesado externo.
- Compatibilidad con el manifiesto de política esquema 2 de microduck (`docs/policy-manifest.md` en el repositorio del demonio).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Competiciones de marcha del microduck: la política está pensada para participar en las carreras de la Arena, donde se evalúa la velocidad y estabilidad de la marcha frente a otras políticas cargadas en el mismo robot.
- Demostración de locomoción en robótica educativa: permite a estudiantes y docentes cargar una marcha funcional en un microduck sin entrenar desde cero, usando un único comando y un fichero ONNX autocontenido.
- Evaluación comparativa de políticas: al ser una mezcla ponderada de dos políticas previas, sirve como referencia para medir el efecto de combinar pesos sobre el rendimiento en la tabla de ratings.
- Integración en el bucle de control del demonio: el formato ONNX y el manifiesto esquema 2 permiten desplegar la política en el robot físico o en simuladores que respeten la misma interfaz de observación y acción.
- Base para fine-tuning posterior: al estar vinculada al repositorio `microduck_rl`, puede usarse como punto de partida para entrenar variantes con el mismo pipeline de RL.
- Pruebas de robustez de la marcha: la ejecución perpetua permite someter al robot a perturbaciones y medir la recuperación del gait en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una selección basada en la tabla de ratings cup7 y una mejora con semilla 2, sin cifras de rendimiento, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se publican parámetros ni tamaño del fichero ONNX.
- GPU recomendadas: no disponibles; al tratarse de una política de control a 50 Hz con observaciones de 61 dimensiones, la inferencia es previsiblemente ligera y podría ejecutarse en CPU, aunque no hay datos que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada; por la naturaleza del modelo es probable que quepa en cualquier GPU de consumo, pero no se aporta evidencia.
- Opciones de despliegue: el demonio de control de microduck con `robotctl` y el runtime ONNX asociado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-tug-norris-t12 | Política RL (ONNX) | 61 / 14 | 50 Hz | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug13 | Política RL (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| tug12 (referenciado en la model card) | Política RL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento, parámetros ni contexto para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que no se puede confirmar el uso comercial ni la redistribución de los pesos.
- El modelo se exportó desde una copia de trabajo con cambios sin confirmar sobre el commit `debcfcae0`, lo que impide reproducir el artefacto exacto a partir del repositorio.
- Es una política específica para el robot microduck: no es transferible a otras plataformas sin reentrenamiento ni adaptación de la interfaz de observación y acción.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje; esos riesgos no aplican, pero tampoco hay evaluación de robustez publicada.
- El rendimiento en la Arena depende de la tabla de ratings cup7 y de la semilla 2; no se documentan métricas absolutas de velocidad, estabilidad o tasa de caídas.
- La ejecución es perpetua hasta que se detiene, lo que exige supervisión del bucle de control para evitar comportamientos no deseados en el robot físico.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-t12
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
