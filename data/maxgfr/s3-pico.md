# maxgfr/s3-pico

## Resumen

s3-pico es un modelo de decisión minúsculo (251 KB) publicado por maxgfr como parte del proyecto skycmd, un motor de inferencia escrito íntegramente en Rust. No es un modelo de lenguaje generativo al uso: recibe el estado de un juego en formato texto, formula preguntas tipadas (elección entre opciones, puntuación o abstención) y devuelve una respuesta en un único paso hacia delante. Su propósito es demostrar que una red ternaria de menos de 200.000 parámetros puede jugar cuatro juegos en el navegador con reglas codificadas que mantienen un veto de seguridad sobre sus decisiones.

La arquitectura combina un bloque de estado con pesos compartidos que se aplica hasta cuatro veces, con una salida anticipada tras cada pasada, de modo que el modelo decide dinámicamente cuánto cómputo emplear. Los pesos son ternarios y se entrenaron con quantisation-aware training (QAT). El modelo solo funciona dentro del motor skycmd (navegador, Node, Python, CLI o servidor) y se distribuye en formato GGUF con la etiqueta `skycmd-s2`.

Es relevante como pieza de investigación y tutorial sobre modelos de decisión ultraligeros, salidas anticipadas y despliegue en WASM, no como herramienta de clasificación de texto libre: el propio autor advierte que obtiene 0.382 en `typed_decisions_bench`, por debajo de la clase mayoritaria (0.398). La model card indica explícitamente que se publicó sin gate de pre-registro.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Bloque de estado con pesos compartidos, aplicado hasta 4 veces con salida anticipada tras cada pasada; pesos ternarios entrenados con QAT |
| Parámetros totales | 193.793 (dato de safetensors); la model card declara 445.345 parámetros ternarios |
| Parámetros activos | No aplica (no es MoE); usa entre 1.05 y 1.73 de sus 4 bucles de media |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Pesos ternarios (formato nativo del modelo); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`s3-pico.gguf`, 251.104 bytes, etiqueta `skycmd-s2`) |

## Arquitectura y entrenamiento

El formato s3 codifica una vez la pregunta y las opciones como un flujo estático que se cachea. El estado se representa con un token por cada par `key value`, sumando el valor al embedding de la clave. Un único bloque de estado con pesos compartidos se repite hasta cuatro veces, con una salida anticipada después de cada pasada; las opciones nunca atienden entre sí. Los pesos son ternarios y se entrenaron con QAT. El modelo responde preguntas tipadas (`choice`, `score`, `noul`) en un paso hacia delante cada una.

El entrenamiento se hizo desde cero en Rust (mlx-rs) sobre Apple Silicon e incluyó preentrenamiento numérico con masked language modelling, entrenamiento de decisión sobre objetivos suaves con supervisión profunda sobre las salidas, QAT ternario, dropout de bucles, rondas de DAgger sobre los juegos y calibración en bucle cerrado del umbral de salida. Los datos provienen de conjuntos de decisiones tipadas, BoolQ, MNLI, ARC, CommonsenseQA y Banking77 convertidos a preguntas tipadas, SimpleStories, TinyStories y FineWeb para el preentrenamiento, y estados de juego etiquetados por oráculos exactos. Parte de los datos se generó con GLM-5.3-Flash (pesos abiertos, licencia MIT).

## Capacidades

- Clasificación de decisiones tipadas: responde preguntas de elección entre opciones, puntuación y abstención (`noul`) sobre un estado de juego en texto.
- Juego en bucle cerrado en cuatro escenarios: Flappy Drone, Rescue Run, Obstacle Dodge y un shooter tipo Doom.
- Salida anticipada adaptativa: consume entre 1.05 y 1.73 de sus 4 bucles de media según la dificultad de la decisión.
- Ejecución en navegador vía WASM, además de Node, Python, CLI y servidor a través del motor skycmd.
- Integración con reglas codificadas que actúan como veto de seguridad sobre sus decisiones (14 vetos registrados en Obstacle Dodge).
- No soporta tool calling, agentes multi-paso, visión, audio ni razonamiento en lenguaje natural; no es un clasificador de texto libre.

## Casos de uso

- Demostración educativa de modelos ternarios y salidas anticipadas: el modelo sirve para ilustrar en un tutorial cómo un bloque compartido con pesos ternarios y salida anticipada resuelve tareas de decisión con 251 KB, ejecutándose en el navegador.
- Juego automatizado en el navegador: el Space de demostración permite verlo jugar a Flappy Drone (200/200 tuberías, 0 colisiones) o tomar los controles, con latencia de 49,6 µs por fotograma en WASM.
- Prototipado de políticas de decisión con veto: en escenarios donde reglas codificadas deben prevalecer, el modelo actúa como asesor y las reglas bloquean acciones inseguras, como en Obstacle Dodge con un 87 % igual al oráculo.
- Evaluación de motores de inferencia ultraligeros: sirve para medir latencia (27,5 µs por pregunta en nativo con `sky-bench` en Apple M5) y comparar implementaciones en Rust, WASM o servidor.
- Investigación sobre calibración de umbrales de salida: el modelo permite estudiar cómo se calibra el umbral de salida jugando y cómo afecta al número medio de bucles consumidos.
- Docencia sobre cuantización ternaria y QAT: el repositorio y el informe técnico documentan el pipeline completo desde el preentrenamiento hasta el despliegue en GGUF.

## Benchmarks y rendimiento

Resultados en bucle cerrado sobre `sky-arena`, 30 episodios por juego, semilla 7:

| Juego | Resultado |
|---|---|
| Flappy Drone | 200 / 200 tuberías, 0 colisiones |
| Rescue Run | 100 % |
| Obstacle Dodge | 87 % (= oráculo), 14 vetos de reflejo |
| Doom-like | 100 % de niveles, bajas = oráculo |

Sobre cinco semillas (7, 11, 13, 17, 19; 30 episodios cada una) usa entre 1.05 y 1.73 de sus 4 bucles de media, y su puntuación en Doom es 3.29 frente a 3.34 del oráculo. En `typed_decisions_bench` obtiene 0.382, por debajo de la clase mayoritaria (0.398). Latencia en Apple M5: 27,5 µs por pregunta en nativo y 49,6 µs por fotograma de Flappy en WASM (dos preguntas más el paso de física).

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (251.104 bytes); no requiere GPU dedicada.
- GPU recomendadas: no aplica; el modelo está pensado para CPU y para ejecución en navegador vía WASM.
- Cabe en cualquier GPU de consumo y en dispositivos sin GPU; las mediciones publicadas se hicieron en un Apple M5.
- Opciones de despliegue: exclusivamente el motor skycmd (`sky-serve`, CLI, Node, Python, navegador). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,5 µs por pregunta en nativo y 49,6 µs por fotograma en WASM; no se publica throughput agregado.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de decisión ternaria con salida anticipada y despliegue en WASM.

## Limitaciones y advertencias

- Publicado sin gate de pre-registro: los números están medidos y publicados, pero no se fijó un criterio de aceptación antes de la prueba.
- No es un clasificador de texto libre: 0.382 en `typed_decisions_bench`, por debajo de la clase mayoritaria (0.398).
- Solo funciona dentro del motor skycmd; no es portable a otros runners de GGUF.
- Solo soporta inglés.
- No es software de vuelo: los escenarios de dron son demostraciones y el modelo solo asesora, con reglas codificadas que siempre mantienen el veto.
- Depende de un oráculo y de reglas externas para operar de forma segura; sin ese veto, sus decisiones no deben considerarse fiables.
- Discrepancia en el recuento de parámetros: 193.793 según safetensors frente a 445.345 declarados en la model card; conviene verificar cuál corresponde a los pesos ternarios efectivos.
- Licencia Apache 2.0, que permite uso comercial, pero el alcance práctico del modelo queda limitado a los escenarios descritos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maxgfr/s3-pico
- Demo en Spaces: https://huggingface.co/spaces/maxgfr/s3-pico
- Space con todos los demos: https://huggingface.co/spaces/maxgfr/skycmd
- Código fuente: https://github.com/maxgfr/skycmd
- Tutorial, capítulo 21: https://maxgfr.github.io/skycmd/tutorial/21-s3-recursive-tiny
- Página de resultados: https://maxgfr.github.io/skycmd/results/
- Benchmarks: https://github.com/maxgfr/skycmd/blob/main/BENCH.md#skycmd-s3-s3-pico-value-fused-looped-ternary
- Informe técnico: https://maxgfr.github.io/skycmd/paper/
- Guía de instalación: https://maxgfr.github.io/skycmd/install/
- Uso en proyectos reales: https://maxgfr.github.io/skycmd/use/
- Licencias de datos: https://github.com/maxgfr/skycmd/blob/main/DATA_LICENSES.md
- Dataset skycmd-decisions: https://huggingface.co/datasets/maxgfr/skycmd-decisions
- Dataset skycmd-games: https://huggingface.co/datasets/maxgfr/skycmd-games
- Dataset skycmd-numeric: https://huggingface.co/datasets/maxgfr/skycmd-numeric
- Dataset skycmd-text: https://huggingface.co/datasets/maxgfr/skycmd-text
- Dataset skycmd-trajectories: https://huggingface.co/datasets/maxgfr/skycmd-trajectories
