# naughtyrabbit/Qwen3-8B-Ocyroe-b16

## Resumen

Qwen3-8B-Ocyroe-b16 es un modelo borrador (*draft model*) para decodificacion especulativa basada en arboles, disenado para acelerar la inferencia de `Qwen/Qwen3-8B`. Lo desarrolla el usuario naughtyrabbit en el marco del proyecto Ocyroe (*Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding*, arXiv:2612.26162). No es un modelo de proposito general: su funcion es proponer secuencias candidatas que el modelo objetivo Qwen3-8B verifica en paralelo, de modo que se aceptan varios tokens por paso de verificacion.

El modelo emplea un backbone Qwen3 de 5 capas con una cabeza dual DominoTree (cabeza base mas cabeza condicional GRU con `gru_hidden_dim=1024` y `emb_dim=256`), con un presupuesto de bloque de 16 y un arbol por defecto de 32 nodos. Se inicializa desde `Huang2020/Qwen3-8B-Domino-b16` y se destila a partir de distribuciones objetivo suaves sobre trayectorias de razonamiento completas (49.950 trayectorias de entrenamiento y 1.998 de validacion). Con 1,10 mil millones de parametros en BF16 (2,21 GB), encaja en una unica GPU y se integra con SGLang.

Su relevancia actual es practica: la decodificacion especulativa con arboles es una de las tecnicas mas efectivas para reducir la latencia de modelos grandes en modo *thinking*, y este borrador reporta aceleraciones de entre 2,6x y 4,2x frente a decodificacion autorregresiva sobre Qwen3-8B en una H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 de 5 capas con cabeza dual DominoTree (cabeza base + cabeza condicional GRU) |
| Parametros totales | 1.104.561.408 (1,10B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, 2,21 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa construido sobre un backbone Qwen3 reducido a 5 capas. Sobre ese backbone monta la cabeza dual DominoTree: una cabeza base que predice la distribucion de tokens y una cabeza condicional basada en GRU (`gru_hidden_dim=1024`, `emb_dim=256`) que modela la probabilidad de aceptacion condicionada por la trayectoria del arbol. El bloque de borrador es de 16 tokens y el arbol por defecto tiene 32 nodos, parametros que controlan el compromiso entre profundidad de especulacion y coste de verificacion.

El entrenamiento se basa en destilacion desde distribuciones objetivo suaves sobre trayectorias de razonamiento completas: 49.950 trayectorias de entrenamiento y 1.998 de validacion, con supervision conjunta sobre la cabeza base y la cabeza condicional GRU. El modelo se inicializa desde `Huang2020/Qwen3-8B-Domino-b16` y el checkpoint seleccionado es el paso 35.250, con `val_advance=6.08` y `val_kl=1.23`. No se detalla en la informacion disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre `Qwen/Qwen3-8B` en modo *thinking*.
- Construccion de arboles de borrador con presupuesto configurable (bloque de 16, arbol de 32 nodos por defecto).
- Verificacion conjunta de multiples candidatos por paso mediante la cabeza dual (base + GRU condicional).
- Integracion con SGLang para servir el modelo objetivo con el borrador.
- Soporte de decodificacion de largo horizonte en tareas de razonamiento, matematicas y codigo.
- No es un modelo de chat ni de generacion de texto independiente: no se le debe usar como modelo principal.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de Qwen3-8B en modo *thinking* con baja latencia: el borrador propone arboles de 32 nodos que Qwen3-8B verifica en paralelo, logrando 524 tok/s en MATH-500 (3,58x frente a autorregresivo) en una H100.
- Razonamiento matematico de largo horizonte: en AIME 2024 y AIME 2025 reporta 4,19x y 3,96x de aceleracion respectivamente, adecuado para pipelines de evaluacion o generacion de soluciones paso a paso.
- Generacion de codigo asistida: con LiveCodeBench v6 a 423 tok/s (2,97x) y SWE-bench replay a 360,8 tok/s (2,63x), encaja en entornos de autocompletado o agentes de codigo que necesitan reducir el tiempo por respuesta.
- Evaluacion cientifica con GPQA-Diamond: 392,7 tok/s (2,78x) permite ejecutar baterias de preguntas de nivel posgrado con menor coste por consulta.
- Despliegue en produccion con SGLang: al integrarse mediante el repositorio Ocyroe y el script `scripts/evaluate.py`, se puede servir Qwen3-8B con el borrador en configuraciones de una o varias GPU.
- Reduccion de coste en inferencia por lotes: al aceptar de media entre 4,8 y 6,5 tokens por paso de verificacion (tau), se reduce el numero de pasos del modelo objetivo y, con ello, el coste computacional por token generado.
- Prototipado de investigacion en decodificacion especulativa: el modelo sirve como referencia reproducible para comparar estrategias de arbol (DSpark, Domino) sobre un objetivo fijo.

## Benchmarks y rendimiento

Evaluacion en una unica H100, modo *thinking*, temperatura 1,0, concurrencia 1:

| Benchmark | Throughput (tok/s) | Speedup vs. AR | Speedup vs. DSpark | Longitud aceptada (tau) |
|---|---:|---:|---:|---:|
| MATH-500 | 524,0 | 3,58x | 1,32x | 6,46 |
| AIME 2024 | 475,0 | 4,19x | 1,41x | 6,14 |
| AIME 2025 | 464,9 | 3,96x | 1,32x | 6,10 |
| GPQA-Diamond | 392,7 | 2,78x | 1,15x | 4,84 |
| LiveCodeBench v6 | 423,0 | 2,97x | 1,25x | 5,39 |
| SWE-bench (replay) | 360,8 | 2,63x | 1,23x | 4,86 |

No se han publicado resultados de benchmarks de calidad del modelo objetivo (MMLU, HumanEval, GSM8K) en la informacion disponible; las metricas anteriores miden rendimiento de decodificacion especulativa, no exactitud.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 2,2 GB en BF16 para los 1,10B parametros, mas el coste del arbol de 32 nodos y los estados del GRU.
- El modelo objetivo Qwen3-8B requiere su propia huella de memoria (no detallada en la informacion disponible); en BF16 son del orden de 16 GB de pesos, por lo que el conjunto borrador + objetivo necesita una GPU con al menos 24 GB en la practica.
- GPU recomendadas: H100 (configuracion de evaluacion reportada); cualquier GPU con VRAM suficiente para el objetivo y el borrador deberia ser funcional, aunque no se publican cifras para otras.
- Cabe en GPU de consumo: si, siempre que la GPU tenga VRAM para alojar tambien Qwen3-8B; el borrador por si solo ocupa unos 2,2 GB.
- Opciones de despliegue: SGLang (integracion documentada en el repositorio Ocyroe); no se mencionan vLLM, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: 524 tok/s en MATH-500 y 360,8 tok/s en SWE-bench replay sobre una H100 en modo *thinking* con temperatura 1,0.

## Comparativa con modelos similares

| Modelo | Objetivo | Modo | Parametros | MATH-500 (H100, T=1) | Licencia |
|---|---|---|---:|---|---|
| Qwen3-4B-Ocyroe-b16 | Qwen/Qwen3-4B | Thinking | 588M | 644,3 tok/s (2,89x AR, tau=6,41) | Apache-2.0 |
| Qwen3-4B-Ocyroe-NonThinking-b16 | Qwen/Qwen3-4B | Non-thinking | 588M | 909,2 tok/s (3,92x AR, tau=8,67) | Apache-2.0 |
| Qwen3-8B-Ocyroe-b16 (este) | Qwen/Qwen3-8B | Thinking | 1,10B | 524,0 tok/s (3,58x AR, tau=6,46) | Apache-2.0 |
| Qwen3-14B-Ocyroe-b16 | Qwen/Qwen3-14B | Thinking | 1,84B | 361,5 tok/s (4,12x AR, tau=6,48) | Apache-2.0 |

Los cuatro modelos pertenecen a la misma familia Ocyroe y comparten metodologia; la comparacion con alternativas de otros autores (por ejemplo, borradores DSpark o Domino) solo aparece como referencia de speedup relativo en los benchmarks, sin datos de parametros ni licencia en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: solo tiene sentido acoplado a `Qwen/Qwen3-8B`; usarlo de forma independiente produce salidas sin garantia de calidad.
- La aceleracion depende de la tasa de aceptacion del arbol; en tareas con tau bajo (GPQA-Diamond, tau=4,84) el beneficio es menor (2,78x frente a 4,19x en AIME 2024).
- Los datos de rendimiento se han medido en una unica H100 con concurrencia 1 y temperatura 1,0; el comportamiento con lotes grandes o en otras GPU no esta documentado.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del borrador.
- Licencia Apache-2.0: permite uso comercial, pero debe respetarse tambien la licencia del modelo objetivo Qwen3-8B.
- El modelo se inicializa desde un checkpoint de terceros (`Huang2020/Qwen3-8B-Domino-b16`), por lo que su comportamiento hereda las caracteristicas de ese punto de partida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion reciente (creado el 16 de diciembre de 2026) sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/naughtyrabbit/Qwen3-8B-Ocyroe-b16
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint de inicializacion: https://huggingface.co/Huang2020/Qwen3-8B-Domino-b16
- Codigo y documentacion: https://github.com/hzeng2000/Ocyroe
- Paper: https://arxiv.org/abs/2612.26162
- Coleccion Ocyroe: https://huggingface.co/collections/naughtyrabbit/ocyroe-6b222710b5da0b60e4f001a9
- Qwen3-4B-Ocyroe-b16: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-b16
- Qwen3-4B-Ocyroe-NonThinking-b16: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-NonThinking-b16
- Qwen3-14B-Ocyroe-b16: https://huggingface.co/naughtyrabbit/Qwen3-14B-Ocyroe-b16
