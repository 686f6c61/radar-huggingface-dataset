# naughtyrabbit/Qwen3-4B-Ocyroe-b16

## Resumen

Qwen3-4B-Ocyroe-b16 es un modelo borrador (draft model) para decodificacion especulativa basada en arboles, disenado especificamente para acelerar la inferencia de Qwen/Qwen3-4B. Lo desarrolla el usuario naughtyrabbit dentro del proyecto Ocyroe, presentado en el articulo arXiv:2612.26162 ("Ocyroe: Learning and Verifying Draft Trees for Long-Horizon Speculative Decoding"). No es un modelo de proposito general, sino un componente auxiliar que propone multiples tokens candidatos en forma de arbol que el modelo objetivo verifica en paralelo.

El modelo parte de una inicializacion Huang2020/Qwen3-4B-Domino-b16 y se destila a partir de distribuciones objetivo suaves sobre trayectorias de pensamiento completas (49.960 trayectorias de entrenamiento y 1.995 de validacion), con supervision conjunta sobre la cabeza de tokens base y una cabeza condicional GRU. Con 588,25 millones de parametros en BF16 (1,18 GB), ofrece una aceleracion de hasta 2,89x frente a decodificacion autorregresiva en MATH-500 sobre una H100, con una longitud aceptada media de 6,41 tokens.

Su relevancia actual radica en que la decodificacion especulativa se ha convertido en una tecnica estandar para reducir la latencia de modelos grandes en produccion, y este borrador esta optimizado para trafico mixto (modo thinking y no-thinking) con una ventana de contexto larga en trayectorias de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3 de 5 capas con doble cabeza DominoTree (cabeza base + cabeza condicional GRU, `gru_hidden_dim=1024`, `emb_dim=256`) |
| Parametros totales | 588,25 millones (588.250.368 segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, 1,18 GB; repositorio de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un borrador de 5 capas basado en el backbone de Qwen3, equipado con la doble cabeza DominoTree: una cabeza estandar de prediccion de tokens y una cabeza condicional basada en GRU que modela la probabilidad de que una rama concreta del arbol de borradores sea aceptada. Se inicializa desde Huang2020/Qwen3-4B-Domino-b16 y se entrena con el metodo Ocyroe, que aprende y verifica arboles de borradores para decodificacion especulativa de horizonte largo.

El entrenamiento utiliza destilacion sobre distribuciones objetivo suaves a lo largo de trayectorias de pensamiento completas, con 49.960 trayectorias de entrenamiento y 1.995 de validacion, y supervision conjunta sobre ambas cabezas. El checkpoint seleccionado corresponde al paso 31.250, con `val_advance=6.01` y `val_kl=1.22`. La configuracion por defecto emplea `block_size=16` y un arbol de 32 nodos, aunque se recomienda un arbol de 16 nodos en escenarios de alta concurrencia (C=8). Al estar entrenado sobre trayectorias de pensamiento, el borrador cubre tambien patrones de respuesta corta, por lo que se recomienda para trafico mixto: conserva el 96% de la aceleracion del borrador dedicado a modo no-thinking en MATH-500.

## Capacidades

- Generacion de arboles de borradores para decodificacion especulativa sobre Qwen3-4B (no es un modelo de generacion autonoma).
- Propuesta de multiples tokens candidatos por paso con verificacion paralela por el modelo objetivo.
- Soporte de modo thinking y trafico mixto thinking/no-thinking.
- Integracion con SGLang para despliegue de decodificacion especulativa.
- Compatibilidad con el framework Ocyroe (scripts de evaluacion y configuracion TOML).
- No dispone de tool calling, capacidades de agente ni multimodalidad propias: esas funciones residen en el modelo objetivo Qwen3-4B.

## Casos de uso

- Aceleracion de inferencia en produccion de Qwen3-4B: desplegar el borrador junto al modelo objetivo en SGLang para reducir la latencia de generacion entre 2x y 2,9x segun el benchmark, manteniendo la distribucion de salida del modelo objetivo.
- Razonamiento matematico de alto volumen: en cargas de MATH-500, AIME 2024/2025 el borrador alcanza 560-644 tok/s con longitud aceptada de 6,08-6,41 tokens, adecuado para servicios de resolucion de problemas con muchos usuarios concurrentes.
- Generacion de codigo asistida: con LiveCodeBench v6 a 536,3 tok/s (2,53x frente a autorregresivo) y SWE-bench replay a 435,3 tok/s, es util en asistentes de programacion que necesitan respuestas largas y rapidas.
- Servicio de chat con trafico mixto: al conservar el 96% de la aceleracion del borrador no-thinking en MATH-500, permite un unico despliegue para peticiones con y sin modo thinking, simplificando la infraestructura.
- Evaluacion de pipelines de decodificacion especulativa: sirve como referencia reproducible para comparar metodos de draft-tree (por ejemplo, frente a DSpark) usando los scripts de Ocyroe.
- Despliegue en entornos con concurrencia alta: con arbol de 16 nodos y C=8 se reduce el coste de verificacion por peticion, adecuado para clusters con GPUs H100 compartidas.

## Benchmarks y rendimiento

Evaluacion en una unica H100, modo thinking, T=1,0, C=1:

| Benchmark | Throughput (tok/s) | Aceleracion vs. AR | Aceleracion vs. DSpark | Longitud aceptada (τ) |
|---|---:|---:|---:|---:|
| MATH-500 | 644,3 | 2,89x | 1,19x | 6,41 |
| AIME 2024 | 564,4 | 2,71x | 1,21x | 6,08 |
| AIME 2025 | 560,6 | 2,75x | 1,20x | 6,15 |
| GPQA-Diamond | 460,3 | 2,09x | 1,01x | 4,73 |
| LiveCodeBench v6 | 536,3 | 2,53x | 1,19x | 5,69 |
| SWE-bench (replay) | 435,3 | 2,18x | 1,69x | 4,88 |

Comparativa dentro de la familia Ocyroe (MATH-500, H100, T=1):

| Modelo | Objetivo | Modo | Parametros | Rendimiento |
|---|---|---|---:|---|
| Qwen3-4B-Ocyroe-b16 | Qwen/Qwen3-4B | Thinking (recomendado para trafico mixto) | 588M | 644,3 tok/s (2,89x AR, τ=6,41) |
| Qwen3-4B-Ocyroe-NonThinking-b16 | Qwen/Qwen3-4B | Non-thinking | 588M | 909,2 tok/s (3,92x AR, τ=8,67) |
| Qwen3-8B-Ocyroe-b16 | Qwen/Qwen3-8B | Thinking | 1,10B | 524,0 tok/s (3,58x AR, τ=6,46) |
| Qwen3-14B-Ocyroe-b16 | Qwen/Qwen3-14B | Thinking | 1,84B | 361,5 tok/s (4,12x AR, τ=6,48) |

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 1,2 GB en BF16 (588,25M parametros); no se han publicado cifras para cuantizaciones inferiores.
- GPU recomendadas: los benchmarks se han medido en una unica NVIDIA H100; no hay datos publicados para A100, RTX 4090 u otras.
- Cabe en GPU de consumo: si, por tamano (1,2 GB en BF16), aunque no se han publicado mediciones de rendimiento en GPU consumer.
- Opciones de despliegue: SGLang (integracion indicada en las etiquetas y en la documentacion de Ocyroe) junto al modelo objetivo Qwen3-4B; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 644,3 tok/s en MATH-500 con H100, T=1,0, C=1; el resto de cifras en la tabla de benchmarks. No hay datos de latencia por peticion ni de throughput a otras concurrencias.

## Comparativa con modelos similares

| Modelo | Objetivo | Parametros | Contexto | Rendimiento MATH-500 (H100, T=1) | Licencia |
|---|---|---:|---|---|---|
| Qwen3-4B-Ocyroe-b16 | Qwen/Qwen3-4B | 588M | No disponible | 644,3 tok/s (2,89x AR) | Apache-2.0 |
| Qwen3-4B-Ocyroe-NonThinking-b16 | Qwen/Qwen3-4B | 588M | No disponible | 909,2 tok/s (3,92x AR) | Apache-2.0 |
| Qwen3-8B-Ocyroe-b16 | Qwen/Qwen3-8B | 1,10B | No disponible | 524,0 tok/s (3,58x AR) | Apache-2.0 |
| Qwen3-14B-Ocyroe-b16 | Qwen/Qwen3-14B | 1,84B | No disponible | 361,5 tok/s (4,12x AR) | Apache-2.0 |

DSpark se menciona como metodo de referencia en los benchmarks, pero no se dispone de sus especificaciones en la informacion proporcionada. No hay datos de otros borradores comparables (por ejemplo, EAGLE o Medusa) en la model card.

## Limitaciones y advertencias

- Es un modelo borrador: no debe usarse como modelo de generacion independiente; su salida solo tiene sentido verificada por Qwen3-4B.
- El rendimiento depende del modelo objetivo y del framework: las cifras publicadas son para Qwen3-4B en SGLang sobre H100 con T=1,0 y C=1; otros entornos pueden variar.
- En GPQA-Diamond la aceleracion frente a DSpark es de solo 1,01x, por lo que la ventaja sobre ese metodo es marginal en tareas de razonamiento cientifico.
- El borrador esta entrenado sobre trayectorias de pensamiento; en trafico puramente no-thinking rinde por debajo del borrador dedicado (909,2 tok/s frente a 644,3 tok/s en MATH-500).
- No se han publicado datos sobre sesgos, tasas de alucinacion, idiomas soportados ni longitud de contexto.
- Requiere el codigo y la configuracion del proyecto Ocyroe; no se documenta un uso autonomo fuera de ese framework.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-b16
- Articulo: https://arxiv.org/abs/2612.26162
- Codigo y documentacion: https://github.com/hzeng2000/Ocyroe
- Coleccion Ocyroe: https://huggingface.co/collections/naughtyrabbit/ocyroe-6b222710b5da0b60e4f001a9
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Inicializacion: https://huggingface.co/Huang2020/Qwen3-4B-Domino-b16
- Variante no-thinking: https://huggingface.co/naughtyrabbit/Qwen3-4B-Ocyroe-NonThinking-b16
- Variante para Qwen3-8B: https://huggingface.co/naughtyrabbit/Qwen3-8B-Ocyroe-b16
- Variante para Qwen3-14B: https://huggingface.co/naughtyrabbit/Qwen3-14B-Ocyroe-b16
