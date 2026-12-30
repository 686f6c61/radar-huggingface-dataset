# kurnevsky/oppai-b5c192nbt

## Resumen

Oppai-rs models es una familia de redes neuronales entrenadas mediante self-play para Oppai-rs, un motor de IA para el juego de puntos (tambien conocido como dots), descrito por su autor como la primera IA sobrehumana para este juego. El modelo concreto de esta ficha es `kurnevsky/oppai-b5c192nbt`, publicado por Evgeny Kurnevsky el 29 de diciembre de 2026 en Hugging Face con un tamano de repositorio de 2,4 GB.

No se trata de un modelo de lenguaje: es un modelo de politica/valor para un juego de tablero concreto, distribuido en formato `.bpk` (burnpack, el formato nativo del framework Burn de Rust) y consumido por el binario `oppai-iced` del repositorio Oppai-rs. El sufijo `b5c192nbt` corresponde a la arquitectura de red con la que fue entrenado y debe emparejarse con el fichero de configuracion `zero-burn/configs/{ARCHITECTURE}.json` del repositorio.

El autor recomienda usar los modelos SWA (pesos promediados a lo largo del entrenamiento), que juegan mejor que los modelos crudos, y seleccionar el de mayor indice `N`. La relevancia actual es acotada: es un artefacto de investigacion para un juego especifico, sin pipeline declarado, sin descargas y con una licencia AGPL-3.0 fuertemente copyleft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para juego de puntos (etiqueta `b5c192nbt`; arquitectura exacta no disponible) |
| Parametros totales | no disponible (tamano de repo: 2,4 GB) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelo de juego, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.bpk` (burnpack, formato del framework Burn) |

## Arquitectura y entrenamiento

La model card indica que se trata de redes neuronales entrenadas por self-play para el juego de puntos, sin especificar el numero de capas, dimensiones ni parametros. El identificador de arquitectura `b5c192nbt` se corresponde con uno de los ficheros de configuracion JSON del directorio `zero-burn/configs/` del repositorio Oppai-rs; la arquitectura debe cargarse con ese fichero, segun la seccion de uso de la model card.

Los modelos SWA almacenan los pesos promediados durante el entrenamiento, lo que segun el autor produce un juego mas fuerte. No se documentan el numero de tokens, la composicion del dataset, ni si hubo etapas de RLHF o DPO; en un esquema de self-play puro esos terminos no aplican del mismo modo que en modelos de lenguaje. No se describen innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Juego de puntos (dots) competitivo: seleccion de jugadas y evaluacion de posiciones mediante inferencia de red neuronal.
- Integracion con el motor Oppai-rs via el binario `oppai-iced` y el solver `zero`.
- Seleccion de variante: modelos SWA (pesos promediados) frente a modelos no SWA, con recomendacion del autor de usar el SWA de mayor `N`.
- No consta soporte de tool calling, function calling, agentes, multi-step reasoning, vision, audio ni thinking mode.
- Capacidades multilingues: no aplicable ni documentadas.

## Casos de uso

- Bot de juego en produccion: desplegar el modelo `.bpk` cargado con el binario `oppai-iced` y el solver `zero` para servir partidas contra jugadores humanos.
- Investigacion sobre self-play: usar el modelo como punto de partida para continuar el entrenamiento y estudiar la dinamica de mejora por self-play.
- Generacion de datos de entrenamiento: emplear el modelo para autojugar y producir partidas etiquetadas para entrenar redes mas pequenas.
- Analisis de posiciones: usar la red como evaluador para estudiar aperturas, errores y estrategias del juego de puntos.
- Comparacion de arquitecturas: entrenar variantes con distintas configuraciones en `zero-burn/configs/` y comparar fuerzas de juego usando la misma infraestructura.
- Benchmarking de motores: servir como oponente de referencia en torneos automatizados y pruebas de robustez de otros motores.
- Integracion en aplicaciones de escritorio: el binario `oppai-iced` sugiere una interfaz grafica, de modo que el modelo puede usarse en herramientas locales para analisis de partidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 2,4 GB, pero no se especifica el tamano efectivo en memoria del modelo ni el tipo de precision.
- GPU recomendadas: no disponible; no se indica que se requiera GPU. El ejecutable `oppai-iced` de Oppai-rs puede ejecutarse en CPU o GPU segun el backend configurado en tiempo de compilacion, pero el autor no lo documenta.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion directa con `cargo run --release --bin oppai-iced` desde el repositorio Oppai-rs, indicando `--solver zero`, `--model model_swa_{N}.bpk` y `--model-config zero-burn/configs/{ARCHITECTURE}.json`. No consta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kurnevsky/oppai-b5c192nbt` | Red neuronal para juego de puntos (Oppai-rs) | no disponible | no disponible | AGPL-3.0 | Hugging Face, repositorio de 2,4 GB |
| Otros modelos de la familia Oppai-rs (`model_swa_{N}.bpk`) | Misma familia, distintas arquitecturas y promedios | no disponible | no disponible | AGPL-3.0 | Repositorio Oppai-rs / Hugging Face |
| Motores clasicos de juego de puntos | No disponible | no disponible | no disponible | no disponible | no disponible |

No dispongo de informacion sobre modelos comparables de otros proyectos para este juego concreto.

## Limitaciones y advertencias

- Licencia AGPL-3.0 con copyleft fuerte: cualquier derivado (continuacion del entrenamiento, fine-tuning o conversion a otro formato o arquitectura) debe mantenerse abierto bajo la misma licencia. Si se distribuye el modelo o se permite interactuar con el por red (por ejemplo, como bot o sitio web), hay que poner a disposicion de los usuarios los pesos y el codigo fuente correspondiente.
- Modelo altamente especializado: no es un modelo de lenguaje y no sirve para tareas de texto, codigo o vision.
- Documentacion minima: la model card no especifica parametros, arquitectura exacta, datos de entrenamiento ni metricas de fuerza de juego.
- Requiere emparejar correctamente el sufijo de arquitectura del nombre del repositorio con el fichero `zero-burn/configs/{ARCHITECTURE}.json`; un emparejamiento incorrecto impide la carga.
- Sin pipeline declarado, sin descargas registradas y con una unica interaccion en Hugging Face: el grado de validacion por parte de la comunidad es practicamente nulo.
- No se han publicado evaluaciones independientes de sesgos, robustez ni comportamiento frente a oponentes fuera de la distribucion de self-play.
- La fecha de publicacion (diciembre de 2026) y el autor indican que es un artefacto reciente; conviene verificar la integridad del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurnevsky/oppai-b5c192nbt
- Repositorio Oppai-rs: https://github.com/pointsgame/oppai-rs
