# kurnevsky/oppai-b10c256nbt

## Resumen

`oppai-b10c256nbt` es un modelo de red neuronal desarrollado por kurnevsky (Evgeny Kurnevsky) para Oppai-rs, un motor de IA open source para el juego de puntos (points, tambien conocido como dots). El modelo esta entrenado mediante self-play, sin datos humanos etiquetados, y se ha publicado en Hugging Face bajo licencia AGPL-3.0.

El identificador del repositorio indica la arquitectura del modelo: la parte tras `oppai-` (`b10c256nbt`) corresponde al fichero de configuracion `zero-burn/configs/{ARCHITECTURE}.json` que debe cargarse junto con el binario `oppai-iced` del repositorio Oppai-rs. El tamano del repositorio es de 0,6 GB, lo que sugiere un modelo compacto de un solo archivo de pesos; no se especifican el numero de parametros, la ventana de contexto ni los datos de entrenamiento.

La relevancia de este modelo radica en su integracion directa en un ecosistema de motor de juego open source (Rust, Cargo) y en su licencia copyleft que exige abrir los derivados, incluidos los modelos obtenidos por fine-tuning o conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para el juego de puntos (identificador de arquitectura: `b10c256nbt`; no se detalla el tipo interno) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de pesos propietario `.bpk`) |
| Idiomas soportados | no disponible (modelo de juego, no de lenguaje natural) |
| Licencia | AGPL-3.0 (o posterior, a eleccion) |
| Formato de pesos | `.bpk` (formato propio de Oppai-rs / Burn) |

## Arquitectura y entrenamiento

El modelo forma parte de la familia Oppai-rs y se entrena por self-play, tal como indica la model card, sin indicar el numero de partidas, tokens de entrenamiento ni la composicion del dataset. La arquitectura concreta no se describe en detalle en la informacion disponible; el sufijo del repositorio (`b10c256nbt`) actua como identificador de configuracion que determina el fichero JSON de arquitectura (`zero-burn/configs/{ARCHITECTURE}.json`).

La model card recomienda seleccionar el modelo "SWA" mas reciente (`model_swa_{N}.bpk` con el mayor `N`). Los modelos SWA mantienen pesos promediados a lo largo del entrenamiento, lo que, segun el autor, mejora la fuerza de juego. No se documentan innovaciones adicionales como decodificacion especulativa ni mecanismos de atencion especificos.

## Capacidades

- Jugar al juego de puntos (points / dots) de forma autonoma, con nivel "superhumano" segun la model card.
- Integracion con el motor Oppai-rs mediante el binario `oppai-iced` y el solver `zero`.
- Carga de configuracion de red separada (fichero JSON de arquitectura).
- Pesos promediados (SWA) para mayor solidez de juego.
- No se documentan capacidades de lenguaje, vision, tool calling ni agentes; el modelo es especifico de juego.

## Casos de uso

- Motor de juego local: ejecutar `oppai-iced` con `--solver zero`, `--model model_swa_{N}.bpk` y `--model-config zero-burn/configs/b10c256nbt.json` para que el modelo juegue partidas de puntos en un entorno de escritorio.
- Bots de servidor: desplegar el modelo como bot que responda a partidas de usuarios a traves de una interfaz de red, cumpliendo con la obligacion AGPL de ofrecer las fuentes a los usuarios del servicio.
- Investigacion en self-play: usar el modelo como linea base para experimentos de entrenamiento continuado, ya que el autor indica explicitamente que el fine-tuning y la continuacion del entrenamiento son usos previstos por la licencia.
- Evaluacion de solvers: comparar el comportamiento del solver `zero` con el modelo cargado frente a otras configuraciones del mismo motor.
- Desarrollo de variantes de arquitectura: servir de punto de partida para convertir los pesos `.bpk` a otro formato o arquitectura, manteniendo la apertura de los derivados.
- Docencia y demostracion: ilustrar un caso completo de IA de tablero entrenada por self-play en un stack Rust, reproducible con `cargo run --release`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que son "modelos de IA superhumana para el juego de puntos", sin cifras, Elo ni comparativas.

## Requisitos de hardware

- Repositorio de pesos de aproximadamente 0,6 GB, lo que indica un modelo pequeno; el modelo deberia caber en GPU de consumo (gama RTX 3090/4090 o inferior) y probablemente tambien en CPU.
- No se especifica VRAM exacta ni GPU recomendadas.
- El despliegue previsto es mediante el binario `oppai-iced` de Oppai-rs (Rust, `cargo run --release`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

No se han proporcionado modelos comparables identificados en la informacion disponible. Como referencia de la misma categoria (motores de IA para juegos de tablero entrenados por self-play), podrian citarse motores genericos como AlphaZero y sus derivados, pero no se dispone de datos de los mismos en esta ficha para una comparacion rigurosa: no disponible.

## Limitaciones y advertencias

- No se documentan sesgos ni evaluaciones de robustez; la informacion disponible es minima.
- El riesgo de "alucinacion" no aplica en el sentido de lenguaje natural, pero si puede haber errores de juego; no hay analisis publicado de fallos.
- La arquitectura y el numero de parametros no estan documentados; hay que inferirlos del sufijo del repositorio y del fichero JSON de configuracion.
- La licencia AGPL-3.0 es copyleft y fuerte: cualquier uso en red que permita a usuarios interactuar con el modelo o con derivados obliga a publicar los pesos y el codigo fuente correspondiente bajo AGPL. Esto incluye bots y webs.
- El uso del modelo depende del binario y del formato `.bpk` de Oppai-rs; la portabilidad a otros motores exige conversion, que a su vez activa las obligaciones de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kurnevsky/oppai-b10c256nbt
- Repositorio Oppai-rs: https://github.com/pointsgame/oppai-rs
- No se encontraron papers, blog posts ni demos adicionales en la informacion proporcionada.
