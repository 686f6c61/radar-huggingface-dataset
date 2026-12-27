# DenRakEiw/microduck-git-pull-force-v17y-169007

## Resumen

`microduck-git-pull-force-v17y-169007` es una política de control para el robot microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es una política de aprendizaje por refuerzo que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, empaquetada en un fichero ONNX con el normalizador de observaciones integrado. El modelo base declarado es `jrubiosainz/microduck-tug-r103-e527372e`, sobre el que se aplica un ajuste fino.

La política combina dos componentes en un mismo fichero: una red de "Cup network" de Tug of War entrenada por self-play y promediado de checkpoints propios, y cinco "bouts" de rating implementados como cintas de acciones fijas, resultado de un remezclado iterativo entre búsquedas locales de varios autores (`jrubiosainz`, `alinalabaz` y DenRakEiw). Las métricas citadas en la model card son distancias en centímetros: 169,00717 cm para el componente principal y valores por semilla entre 168,55797 cm y 169,46882 cm.

Su relevancia es acotada pero clara dentro del ecosistema microduck: es un ejemplo de política perpetua (funciona hasta que se le indique lo contrario) lista para cargarse en una ranura del daemon mediante `robotctl policy load`. La model card advierte explícitamente de que se trata de una simulación y no está destinada a un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL; red neuronal exportada a ONNX con normalizador de observaciones integrado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política reactiva de 61-D de observación y 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

No se detalla la arquitectura de la red en la información disponible. La model card indica que la política contiene dos partes en un mismo fichero: una red de Cup de Tug of War entrenada por self-play y obtenida promediando checkpoints propios, y cinco bouts de rating codificados como cintas de acciones fijas. La observación tiene 61 dimensiones y la salida son 14 acciones a 50 Hz; el normalizador está embebido en `policy.onnx`, por lo que se alimentan observaciones en bruto. Se describe como una política "perpetua": se ejecuta de forma continua hasta recibir una orden de parada.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el modelo se exportó desde un checkout con cambios sin confirmar. Los bouts provienen de una cadena de búsquedas locales encadenadas entre los autores `jrubiosainz`, `alinalabaz` y DenRakEiw, con mejoras incrementales de magnitud muy pequeña (diferencias en centímetros del orden de 10^-5 a 10^-4). No se menciona uso de RLHF, DPO ni datos supervisados externos, ni se aportan detalles sobre número de tokens o composición de dataset.

## Capacidades

- Control de locomoción del robot microduck mediante política perpetua a 50 Hz (61-D de observación, 14 acciones).
- Componente de Cup de Tug of War entrenado por self-play que juega todos los asaltos de copa.
- Ejecución de cinco bouts de rating como cintas de acciones fijas, con distancias entre 168,55797 cm y 169,46882 cm según la semilla.
- Carga directa en una ranura de política del daemon microduck con `robotctl policy load`.
- Internamente normaliza la observación, de modo que la entrada al modelo son observaciones sin procesar.
- No dispone de capacidad de generación de texto, razonamiento lingüístico, tool calling, visión ni audio: no es un modelo de lenguaje.

## Casos de uso

- Simulación de combates Tug of War: la política puede cargarse en el simulador de microduck para reproducir los bouts de rating y el comportamiento de la Cup network, útil para comparar políticas propias frente a una referencia con métricas en centímetros.
- Evaluación comparativa en el banco de pruebas: sirve como baseline reciente frente a otros checkpoints de la familia `microduck-tug-r*` y `git-pull-force-v17*`, ya que expone métricas de distancia por semilla.
- Investigación en aprendizaje por refuerzo con self-play: la cadena de generaciones documentada en la model card permite estudiar cómo pequeñas búsquedas locales incrementales desplazan la métrica entre iteraciones.
- Validación de pipeline de carga de políticas: útil para probar el flujo `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17y-169007` y el esquema 2 de `manifest.json` en el daemon.
- Referencia en experimentos de curricula de bouts: al separar red autónoma y cintas fijas en un solo fichero, permite aislar el efecto de cada componente en simulaciones controladas.
- Docencia y divulgación en robótica de bajo coste: el proyecto microduck es un robot de código abierto de Pollen Robotics y esta política sirve como ejemplo aplicado de RL en simulación, siempre con la advertencia de que no es apta para hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son las distancias de los bouts en centímetros por semilla:

| Semilla | Distancia (cm) | Origen del bout |
|---|---|---|
| Principal (Cup network) | 169,00717 | Self-play propio, checkpoint promediado |
| Seed 1 | 169,05843 | `jrubiosainz/microduck-tug-r96-9f6e64bd` |
| Seed 2 | 169,12681 | `git-pull-force-v17v-169007` |
| Seed 3 | 168,82380 | Igual que `alinalabaz/microduck-tug-rating-v25` |
| Seed 4 | 169,46882 | Derivado de `jrubiosainz/microduck-tug-r103-e527372e` |
| Seed 5 | 168,55797 | `jrubiosainz/microduck-tug-r87-83de67fd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB (sin contenido de pesos reportado en la ficha del repo) y no se indican dimensiones de la red.
- GPU recomendadas: no disponible. La model card no menciona requisitos de GPU ni unidades de cómputo.
- Cabe en GPU de consumo: no disponible por falta de datos; al ser una política de 61-D de observación y 14 acciones a 50 Hz, el coste de inferencia es previsiblemente bajo, pero no existen métricas en la información proporcionada.
- Opciones de despliegue: exportado en ONNX y pensado para ejecutarse dentro del daemon microduck (`robotctl policy load`). No se documenta despliegue con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible. El único parámetro temporal conocido es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Categoría | Métrica reportada | Licencia | Relación |
|---|---|---|---|---|
| `microduck-git-pull-force-v17y-169007` (este) | Política RL para microduck | 169,00717 cm (principal); bouts 168,558–169,469 cm | no disponible | — |
| `jrubiosainz/microduck-tug-r103-e527372e` | Política RL para microduck | 169,46881 cm (citado) | no disponible | Modelo base, ajustado y remezclado |
| `jrubiosainz/microduck-tug-r96-9f6e64bd` | Política RL para microduck | 169,05843 cm (citado) | no disponible | Fuente del seed 1 |
| `jrubiosainz/microduck-tug-r87-83de67fd` | Política RL para microduck | 168,55797 cm (citado) | no disponible | Fuente del seed 5 |
| `alinalabaz/microduck-tug-rating-v25` | Política RL para microduck | no disponible (citado como fuente del seed 3) | no disponible | Fuente del seed 3 |

No tornan parámetros comparables, ni contexto, ni benchmarks estandarizados en la información disponible; la comparación se limita a las métricas de distancia en centímetros declaradas en la model card.

## Limitaciones y advertencias

- La propia model card advierte: "Simulation only, not for a real robot". Uso en hardware físico desaconsejado por el autor.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin contacto con el autor.
- Procedencia compleja: la política remezcla bouts de `jrubiosainz`, `alinalabaz` y GinDuck que a su vez provienen de cadenas de búsquedas locales; el autor pide que cualquier autor con objeciones abra una discusión.
- Checkpoint exportado desde un checkout con cambios sin confirmar en la rama `denrakeiw-070` (commit `6c0b5d452`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Tamaño del repositorio reportado como 0,0 GB en la ficha de Hugging Face, lo que puede indicar que los ficheros de pesos no están correctamente contabilizados o no están presentes en la instantánea indexada.
- Solo se soporta el formato y el daemon microduck; el normalizador embebido implica que alimentar observaciones ya normalizadas dará resultados erróneos.
- Data de creación y actualización muy reciente (27 de diciembre de 2026) y 0 descargas en el momento de la consulta: no existe evidencia externa de uso o validación independiente.
- No hay información sobre sesgos, alucinación ni idiomas porque no es un modelo de lenguaje generativo.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17y-169007
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r103-e527372e
- Fuente del seed 1: https://huggingface.co/jrubiosainz/microduck-tug-r96-9f6e64bd
- Fuente del seed 5: https://huggingface.co/jrubiosainz/microduck-tug-r87-83de67fd
- Fuente del seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v25
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); no se proporciona URL directa en la información disponible.
