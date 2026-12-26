# DenRakEiw/microduck-quacktum-leap-v2-0787

## Resumen

`microduck-quacktum-leap-v2-0787` es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw como entrada para una competición ("Arena") de robótica simulada. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, y se distribuye en formato ONNX con el normalizador de observaciones ya integrado en el grafo, de modo que la inferencia se alimenta directamente con observaciones en bruto.

Técnicamente es un *remix* por encadenamiento de fine-tuning: parte de `dafrost22/microduck-rosscomp-shuffle-v1` (0,789 s), pasa por `alinalabaz/microduck-sprint-tape-v5` (0,788 s) y aplica una búsqueda propia sobre una réplica exacta del evaluador de la Arena. El resultado no es una política general, sino cinco "cintas de acciones" fijas, una por cada semilla oficial, reconocidas a partir de la pose de inicio. El autor indica explícitamente que son cinco ejecuciones y no seis, y que el modelo está pensado solo para simulación y no para un robot real.

Su relevancia es acotada: sirve como referencia metodológica sobre cómo se pueden sobreajustar políticas de RL a los bancos de pruebas de una competición mediante memorización de trayectorias y búsqueda sobre el evaluador, y como ejemplo de empaquetado de políticas microduck en ONNX con manifiesto de política.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalle de capas no disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política continua; vectores de observación de 61 dimensiones) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, sin modalidad de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 de manifiesto de política microduck |

Otros datos: frecuencia de operación 50 Hz, 61 entradas de observación, 14 salidas de acción. El repositorio indica un tamaño de 0,0 GB, por lo que la política es de tamaño muy reducido.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de la red (capas, activaciones ni número de parámetros). Se sabe que es una política *perpetua*: se ejecuta de forma continua hasta que se le da orden de parar, y se carga en una ranura de política del demonio `robotctl`. El normalizador de observaciones está embebido en el ONNX, de forma que el consumidor no debe normalizar previamente.

El entrenamiento parte de `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el autor advierte de que se exportó desde un *checkout* con cambios sin confirmar. El proceso es de RL sobre simulación, pero el componente decisivo es una búsqueda propia ejecutada contra una réplica exacta del evaluador de la Arena, con el objetivo de recortar tiempos de los cinco *episodios* oficiales. La politica del modelo es explícita: cinco cintas fijas indexadas por la pose de inicio. Esto significa que las capacidades reales de generalización son nulas dentro de la tarea: solo funciona en los cinco puntos de partida conocidos, y para cualquier otra pose el autor indica que se apoya en una red anterior propia, `songkran-duck_6027`. El autor añade que el código se escribió con agentes de IA.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck en simulación: 61-D observación a 14 acciones a 50 Hz.
- Ejecución continua de la política hasta recibir orden de parada (comportamiento perpetuo, no episódico).
- Reproducción de cinco trayectorias fijas, una por cada semilla oficial de la Arena, seleccionadas por reconocimiento de la pose inicial.
- Tiempos oficiales reportados: 0,790 s, 0,790 s, 0,780 s, 0,790 s y 0,785 s; media de 0,787 s.
- Mejora sobre la política base en la semilla 3: 0,780 s frente a 0,785 s, con un margen muy ajustado en la línea de meta.
- Ninguna capacidad de lenguaje natural, visión, generación de texto, razonamiento simbólico, tool calling ni agentes.

## Casos de uso

- **Evaluación de políticas en competición simulada:** cargar `policy.onnx` en una ranura de `robotctl` y ejecutar los cinco episodios oficiales para reproducir la media de 0,787 s. Es el uso para el que se publicó.
- **Estudio de sobreajuste a evaluadores:** analizar cómo una búsqueda sobre una réplica exacta del evaluador convierte una política generalista en una tabla de cinco trayectorias memorizadas, sin ganancia notable en tiempo (de 0,788 s a 0,787 s de media).
- **Integración de referencia para el formato de manifiesto microduck:** el repositorio incluye `manifest.json` con esquema 2, útil para validar el cargador de políticas del daemon y comprobar la compatibilidad con el normalizador embebido.
- **Pruebas de regresión en pipelines de RL para microduck:** usar los cinco tiempos conocidos como *golden values* al modificar el entorno de simulación o el código de `microduck_rl`, detectando cambios que alteren el comportamiento.
- **Demostración de dependencias por encadenamiento de fine-tuning:** ilustrar la trazabilidad de un remix (base, modelo intermedio y autoría) en el contexto de modelos de robótica de código abierto y de atribución de créditos.
- **Banco de pruebas para agentes que escriben código de RL:** el autor declara que el código se desarrolló con agentes de IA, lo que lo convierte en un caso de seguimiento reproducible en ese flujo de trabajo.

## Benchmarks y rendimiento

Los únicos datos cuantitativos publicados son los tiempos de finalización de los cinco episodios de la Arena, comparados con los modelos de la cadena de linaje:

| Semilla | Tiempo del modelo | Referencia `microduck-rosscomp-shuffle-v1` | Referencia `microduck-sprint-tape-v5` |
|---|---|---|---|
| Semilla 1 | 0,790 s | no disponible por semilla | 0,790 s |
| Semilla 2 | 0,790 s | no disponible por semilla | 0,790 s |
| Semilla 3 | 0,780 s | no disponible por semilla | 0,785 s |
| Semilla 4 | 0,790 s | no disponible por semilla | 0,790 s |
| Semilla 5 | 0,785 s | no disponible por semilla | 0,785 s |
| Media | 0,787 s | 0,789 s | 0,788 s |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas equivalentes, que no aplican a una política de control robótico).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,0 GB y la política tiene entradas de 61 dimensiones y salidas de 14, por lo que el consumo debería ser de kilobytes y cabría en cualquier GPU o incluso en CPU.
- GPU recomendadas: no disponibles en la documentación. La inferencia se plantea en el propio robot o en el dispositivo que ejecuta el daemon `robotctl` a 50 Hz.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU discreta o integrada, aunque no hay confirmación oficial.
- Opciones de despliegue: `robotctl` (demonio de microduck, comando `sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v2-0787`) y ejecución mediante ONNX Runtime.
- Latencia y throughput: no disponibles. El único requisito temporal declarado es el funcionamiento a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Entradas / salidas | Tiempo en la Arena | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `microduck-quacktum-leap-v2-0787` | Política RL con cinco cintas fijas | 61-D / 14 acciones a 50 Hz | 0,787 s de media (0,780 s mejor semilla) | no disponible | Hugging Face |
| `dafrost22/microduck-rosscomp-shuffle-v1` | Política RL base | 61-D / 14 acciones a 50 Hz | 0,789 s | no disponible | Hugging Face |
| `alinalabaz/microduck-sprint-tape-v5` | Política RL intermedia, replica cuatro de las cinco cintas | 61-D / 14 acciones a 50 Hz | 0,788 s | no disponible | Hugging Face |
| `songkran-duck_6027` (del mismo autor) | Política de reserva para poses de inicio no conocidas | no disponible | no disponible | no disponible | no disponible |

Diferencias relevantes: las tres primeras comparten linaje y apenas se separan en tiempo (0,787 s frente a 0,788 s y 0,789 s). La única ventaja medible es de 5 ms en la semilla 3 frente a la política intermedia, con un margen muy pequeño en la línea de meta según el propio autor. Para poses de inicio distintas de las cinco oficiales, el modelo delega en `songkran-duck_6027`.

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que el modelo no es para un robot real.
- No generaliza: son cinco cintas de acciones fijas reconocidas por la pose inicial; fuera de esas poses se recurre a una red distinta, `songkran-duck_6027`.
- Sobreajuste al evaluador: la mejora se obtuvo con una búsqueda sobre una réplica exacta del evaluador de la Arena, lo que invalida la validez de los tiempos como medida de rendimiento general.
- Mejora marginal y frágil: la ganancia principal (semilla 3, de 0,785 s a 0,780 s) se describe con un margen muy pequeño en la línea de meta, por lo que puede no ser reproducible ante cambios mínimos de simulación.
- Trazabilidad incompleta: el autor indica que el modelo se exportó desde un *checkout* con cambios sin confirmar del repositorio `microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`).
- Licencia no disponible: no hay licencia declarada, por lo que no puede asumirse ningún permiso de uso comercial.
- Atribución y posible retirada: el autor pide que cualquier autor de los modelos encadenados abra una discusión si tiene objeciones; el modelo tiene 0 descargas y 0 *likes* en el momento de la consulta.
- Idiomas no disponibles: no es un modelo lingüístico, por lo que la ausencia de metadatos de idioma no es relevante, pero tampoco hay documentación de sesgos ni de robustez ante perturbaciones.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v2-0787
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v1
- Modelo intermedio (mencionado en la model card): `alinalabaz/microduck-sprint-tape-v5` (el autor no incluye URL directa en el texto)
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; sin URL directa en la información disponible)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa en la información disponible)
