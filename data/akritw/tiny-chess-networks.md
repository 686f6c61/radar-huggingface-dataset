# akritw/tiny-chess-networks

## Resumen

Tiny Chess Networks Without Explicit Search es una coleccion de cinco redes neuronales pequenas entrenadas para jugar al ajedrez sin busqueda explicita (es decir, evaluando posiciones directamente con la red, sin minimax ni MCTS). Las publica el desarrollador akritw bajo licencia Apache 2.0 en el repositorio `akritw/tiny-chess-networks` de Hugging Face, con el codigo asociado en GitHub y una demo en navegador.

La coleccion cubre un rango de tamanos muy amplio, desde una red de 5.000 pesos no nulos (14.198 pesos totales) hasta una de 978.570 pesos no nulos (5.065.770 totales), con Elo de round-robin entre 1.307 y 2.017 (anclado con Lc0 T82 en 2.292). Todas las variantes se distribuyen en formato ONNX en fp16, con tamanos que van de 0,08 MiB a 9,89 MiB.

Su relevancia practica reside en que demuestran cuanto rendimiento de ajedrez se puede obtener con redes extremadamente compactas y sin arbol de busqueda, lo que las hace aptas para inferencia en navegador, dispositivos embebidos o entornos con presupuesto de computo minimo. El modelo mas grande del conjunto se acerca a los 2.000 puntos de Elo, un nivel de jugador aficionado competente, con menos de 10 MiB de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para ajedrez con cinco grupos de caracteristicas de reglas (`chess-marks`); sin busqueda explicita |
| Parametros totales | 14.198 (`5k`), 31.230 (`8k`), 83.726 (`16k`), 609.152 (`123k`), 5.065.770 (`979k`) |
| Parametros activos | No aplica (no es MoE); pesos no nulos: 5.000 / 8.499 / 16.498 / 123.204 / 978.570 |
| Longitud de contexto | No disponible (modelo de evaluacion de posiciones de ajedrez, no de texto) |
| Tipos de cuantizacion | ONNX en fp16 (tamanos publicados); el repositorio incluye checkpoints `.pt` |
| Idiomas soportados | No disponible (dominio ajedrez, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fp16) y PyTorch (`.pt`), con `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

El conjunto aplica el paradigma de "alpha-zero sin busqueda": la red recibe una representacion de la posicion del tablero y produce una evaluacion directamente, sin que el sistema ejecute ningun arbol de busqueda en tiempo de inferencia. La model card menciona cinco grupos de caracteristicas de reglas (`chess-marks`), lo que sugiere una codificacion estructurada de la posicion en lugar de un transformer generico de texto. No se detalla en la informacion disponible el tipo exacto de capas (MLP, convolucional o atencion), la profundidad ni si existen cabezas separadas de politica y valor. La nomenclatura de las cinco variantes (`5k`, `8k`, `16k`, `123k`, `979k`) corresponde al numero de pesos no nulos, lo que indica entrenamiento con poda o enmascaramiento de pesos.

El entrenamiento se realizo por destilacion ("teacher distillation") de la red BT4 de Leela Chess Zero, cuyo peso ascendente no declara licencia. No se dispone de datos sobre el numero de posiciones de entrenamiento, la composition del dataset, el uso de RLHF/DPO (no aplicable al dominio) ni hiperparametros como tasa de aprendizaje o numero de epocas. El Elo de round-robin se calcula con Lc0 T82 anclado en 2.292 puntos.

## Capacidades

- Evaluacion de posiciones de ajedrez y seleccion de jugada sin busqueda explicita.
- Cinco niveles de capacidad intercambiables segun presupuesto de computo: Elo de round-robin de 1.307 (`5k`) a 2.017 (`979k`).
- Inferencia via ONNX Runtime en fp16, con pesos de 0,08 MiB a 9,89 MiB.
- Ejecucion en navegador (demo publica en `chess.akritw.com`).
- Comparacion head-to-head entre checkpoints mediante la utilidad `match` del repositorio (parametros `--games`, `--opening-moves`, `--seed`).
- Verificacion de integridad mediante `SHA256SUMS.txt` para todos los ficheros `.pt`, `.onnx` y `.json`.
- No dispone de capacidades linguisticas, de generacion de texto, de codigo ni de vision.

## Casos de uso

- Motores de ajedrez en navegador: la variante `979k` (9,89 MiB en fp16) puede cargarse en una pagina web y evaluar posiciones sin servidor, gracias a que no requiere busqueda ni backend de computo.
- Demo interactiva y juguetes de aprendizaje: la variante `5k` (0,08 MiB) permite incrustar un rival de nivel principiante (Elo 1.307) en aplicaciones educationales con coste de descarga despreciable.
- Dispositivos embebidos y microcontroladores: las variantes `5k` a `16k` caben en memoria de kilobytes y se pueden ejecutar con ONNX Runtime en placas o telefonos sin acelerador grafico.
- Evaluacion de posiciones en pipelines de analisis de partidas: usar la red como evaluador estatico (sin busqueda) para anotar rapido grandes volumenes de posiciones en bases PGN.
- Estudio comparativo de escalado de redes: el conjunto permite entrenar y comparar cinco tamanos con el mismo pipeline, util para investigacion sobre poda de pesos y destilacion.
- Generacion de datos de entrenamiento o etiquetado debil: la variante `979k` puede servir de profesor barato para posiciones que no requieren el nivel de un motor de busqueda.
- Benchmark de runtime de inferencia: comparar latencias y throughput de ONNX Runtime fp16 entre plataformas con cinco cargas de trabajo de distinto tamano.

## Benchmarks y rendimiento

Datos publicados en la model card (Elo de round-robin con Lc0 T82 anclado en 2.292):

| Tier | Pesos no nulos | Pesos totales | Elo round-robin | Tamano ONNX fp16 |
|---|---:|---:|---:|---:|
| `5k` | 5.000 | 14.198 | 1.307 | 0,08 MiB |
| `8k` | 8.499 | 31.230 | 1.371 | 0,11 MiB |
| `16k` | 16.498 | 83.726 | 1.440 | 0,21 MiB |
| `123k` | 123.204 | 609.152 | 1.774 | 1,32 MiB |
| `979k` | 978.570 | 5.065.770 | 2.017 | 9,89 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es el Elo de round-robin interno, anclado contra Lc0 T82.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 20 MiB para la variante `979k` en fp16 (9,89 MiB de pesos mas buffers de activacion); por debajo de 1 MiB para `5k` a `16k`. No se requiere GPU.
- GPU recomendadas: no se requiere ninguna; cualquier CPU moderna ejecuta las cinco variantes, y las variantes pequenas funcionan incluso en WebAssembly/ONNX Runtime Web.
- Cabe en GPU consumer: si, en cualquier GPU (incluso iGPU) y tambien en CPU y navegador.
- Opciones de despliegue: ONNX Runtime (formato ONNX fp16 publicado), PyTorch para los checkpoints `.pt`, y el codigo del repositorio GitHub con `uv sync` para ejecutar partidas `match`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con tamanos de 0,08-9,89 MiB se espera inferencia en el orden de sub-milisegundo a milisegundos por posicion en CPU, pero el dato no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiny Chess Networks `979k` (este modelo) | 5.065.770 totales / 978.570 no nulos | No aplica (evaluacion de posiciones) | Elo round-robin 2.017 (Lc0 T82 en 2.292) | Apache 2.0 | ONNX fp16 y `.pt`, demo web |
| Leela Chess Zero BT4 (profesor de destilacion) | No disponible en la informacion | No aplica | Nivel de motor de juego (referencia T82 con 2.292 de ancla) | Sin licencia declarada segun la model card | Pesos upstream en Lc0 |
| Leela Chess Zero T82 (ancla Elo) | No disponible en la informacion | No aplica | 2.292 (ancla del round-robin) | No disponible | Motor Lc0 |
| Otras redes neurales de ajedrez sin busqueda | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de la misma categoria en parametros, contexto y rendimiento mas alla del marco de referencia del autor (Lc0 BT4 y T82).

## Limitaciones y advertencias

- No realiza busqueda explicita: la calidad de juego esta limitada a la evaluacion estatica de la red; no debe compararse con motores de busqueda de nivel similar en Elo.
- Capacidad ajedrecistica moderada: el mejor tier (`979k`) alcanza 2.017 de Elo de round-robin interno, lejos de motores de nivel maestro.
- Riesgo de sesgo hacia el estilo de juego del profesor BT4 de Lc0, incluida la distribucion de estilos y posiciones de la que proviene la destilacion.
- Riesgo de alucinacion en el sentido de jugadas suboptimas o ilegales en posiciones raras si la salida no se valida con un generador de movimientos legales; la model card no especifica el mecanismo de seleccion de jugada legal.
- Licencia del modelo: Apache 2.0 para pesos y metadatos, pero los pesos BT4 del profesor no declaran licencia, lo que conviene revisar antes de uso comercial; el repositorio incluye `THIRD_PARTY_NOTICES.txt`.
- Sin soporte linguistico: no es adecuado para tareas de texto, codigo, vision ni conversacion.
- Informacion de entrenamiento incompleta: no se publican dataset, numero de posiciones, hiperparametros ni curvas de entrenamiento.
- Metricas limitadas: solo hay Elo de round-robin interno, sin benchmarks publicos independientes ni mediciones de latencia.

## Enlaces

- Hugging Face: https://huggingface.co/akritw/tiny-chess-networks
- Codigo en GitHub: https://github.com/AkritW/tiny-chess-networks
- Demo en navegador: https://chess.akritw.com
- Licencia Apache 2.0: https://huggingface.co/akritw/tiny-chess-networks/blob/main/LICENSE
- Avisos de terceros: https://huggingface.co/akritw/tiny-chess-networks/blob/main/THIRD_PARTY_NOTICES.txt
- Checksums: https://huggingface.co/akritw/tiny-chess-networks/blob/main/SHA256SUMS.txt
