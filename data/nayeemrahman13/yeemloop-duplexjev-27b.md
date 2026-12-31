# nayeemrahman13/YeemLoop-DuplexJev-27B

## Resumen

YeemLoop-DuplexJev-27B es un adaptador LoRA de decisión publicado por el usuario nayeemrahman13 sobre el modelo base `adventists-ai/DuplexJev-27B` (Apache-2.0). No es un modelo de generacion de texto: es un adaptador ligero de unos 71 MiB con 18,72 millones de parametros entrenables, disenado para emitir decisiones calibradas en una sola pasada hacia adelante bajo el contrato DECA Bench (texto y audio a 16 kHz, con salidas del tipo `noul`, `choice` y `score`, sin generar tokens y con comportamiento deterministico).

Tecnicamente introduce una recurrencia con compuerta por token al estilo de GLM-5.4 sobre las capas hibridas 16 a 40 del modelo base, combinada con atencion en profundidad por bloques (Block AttnRes) en 6 grupos y un front-end de audio con LoRA no mutante sobre el codificador Qwen3ASREncoder y su proyector. El adaptador se entrena con destilacion verificada de cadenas de razonamiento (CoT) de Qwen3-32B.

Su relevancia es acotada pero concreta: propone un patron de evaluacion determinista y sin generacion para tareas de decision multimodal (texto mas audio), en un contexto donde los benchmarks publicos son escasos y el autor reporta resultados internos con verificacion de determinismo (0/20 cambios en 3 repeticiones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido del modelo base (Gated DeltaNet + full_attention) con adaptador LoRA de bucle recurrente y Block AttnRes |
| Parametros totales | No disponible para el modelo base; el adaptador contiene 18,72 M parametros entrenables (~71 MiB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (no se declara lista de idiomas en la model card) |
| Licencia | Apache-2.0 (adaptador y modelo base) |
| Formato de pesos | Pesos de adaptador LoRA en formato transformers (peso total del repo: 0,1 GB) |

## Arquitectura y entrenamiento

El adaptador envuelve las capas hibridas 16 a 40 del modelo base, organizadas en 6 grupos de 3x Gated DeltaNet mas 1x full_attention. Sobre ellas aplica LoRA con rango 16 y alpha 32, compartido por pesos, junto con una actualizacion por token de rango 8 inicializada a cero y compuertas de anclaje sobre el estado inicial `h_0`. La recurrencia se entrena de forma uniforme con `K` en {1, 2, 3, 4} y `K=3` como valor por defecto. Ademas se anade una atencion en profundidad sobre los 6 grupos hibridos, con softmax sobre la norma RMS y escalado residual `beta` inicializado a cero.

El front-end de audio clona el grafo de `Qwen3ASREncoder` y su proyector sin mutar el modelo base, aplicando LoRA de rango 16 en el proyector y en las 12 capas superiores del codificador, y un prompt de audio para multiples hablantes. El entrenamiento se realiza durante 1 epoca (295 pasos, sin fugas de datos en los conjuntos bloqueados y de desarrollo) con una funcion de contraste contrafactual (`worst_pair`) y objetivos suaves de cadena de razonamiento verificados de `Qwen/Qwen3-32B`. Con los adaptadores desactivados, el modelo conserva paridad exacta con el base (`0,00e+00` de diferencia en texto y audio).

## Capacidades

- Decision calibrada en una sola pasada hacia adelante, sin generacion de tokens, con salidas de tipo `noul`, `choice` y `score` segun el contrato DECA Bench.
- Entrada multimodal de texto y audio a 16 kHz, con soporte para audio con multiples hablantes o voces de fondo mediante prompt especifico.
- Evaluacion determinista: la model card reporta 0/20 cambios en la comprobacion de determinismo con 3 intentos y 0,00e+00 de diferencia maxima de probabilidad.
- Recurrencia configurable con `K` en {1, 2, 3, 4} y valor por defecto 3, lo que permite intercambiar coste computacional y calidad.
- Destilacion de cadenas de razonamiento de Qwen3-32B integrada como objetivo de entrenamiento, no como modo de generacion visible.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el adaptador no genera texto libre).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: gating por token, anclaje de estado `h_0`, atencion en profundidad por bloques y front-end de audio con LoRA.

## Casos de uso

- Enrutamiento de decisiones sobre conversaciones telefonicas: el adaptador recibe el estado, la pregunta y el audio a 16 kHz y devuelve una etiqueta o puntuacion, por lo que encaja en sistemas de triaje o clasificacion de llamadas donde no se quiere pagar el coste de generar texto.
- Deteccion de condiciones de contorno en grabaciones con varios hablantes: el prompt de audio y el LoRA sobre las 12 capas superiores del codificador se orientan a audio con nuisances, y la model card reporta un 93,33% en audio real con acentos y solapamientos (AppTek, n=60).
- Comparacion A/B determinista: al no generar tokens y mantener paridad identica con el modelo base al desactivar los adaptadores, el adaptador sirve como evaluador reproducible en experimentos donde las respuestas deben ser estables entre ejecuciones.
- Sistemas de moderacion o revision con entrada de audio y texto: la salida `score` calibrada permite fijar umbrales sin necesidad de modelo generativo adicional.
- Validacion de pipelines de decision: el contrato DECA Bench junto con la comprobacion de determinismo con 3 intentos lo hace util como paso de control en integracion continua de modelos de decision.
- Investigacion sobre recurrencia profunda en modelos hibridos: los experimentos con `K` en {1, 2, 3, 4} permiten medir el efecto de iterar el bloque sobre la calibracion de la decision.
- Prototipado de evaluadores privados de tipo DECA: el codigo de carga (`load_yeemloop.py`) permite ejecutar el adaptador contra el modelo base en revision fija y reproducir la suite de 5 pilares.

## Benchmarks y rendimiento

Los datos son de la suite interna de 5 pilares del autor (H200, bf16, latencia p50 sincronizada, 3 intentos de determinismo). No proceden de un leaderboard publico independiente.

| Metrica | Resultado |
|---|---|
| Compuesto de 5 pilares (`K=3`) | 82,48% |
| `deca-realistic` texto (n=180) | 98,33% |
| `deca-realistic` audio (n=64) | 89,06% (`records_override_audio` 100%) |
| Regla OOD (`0,5 * (sh_trul + a2_rule)`) | 79,69% |
| Audio real externo (`0,5 * (ADB-128 + BBA-128)`) | 51,98% |
| Audio real con acento y solapamiento AppTek (n=60) | 93,33% |
| NLL medio (12 suites) | 0,4344 |
| DECA-9 publico (n=9, comprobacion de sanity) | 8/9 (88,9%) |
| Latencia p50 en H200 (`K=3`), texto / audio / AppTek | 333,9 ms / 416,3 ms / 232,0 ms |

No se han publicado comparativas con MMLU, HumanEval, GSM8K ni otros benchmarks generativos, ya que el modelo no genera texto.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 71 MiB, pero necesita el modelo base `adventists-ai/DuplexJev-27B` cargado para ejecutarse.
- VRAM estimada para inferencia: no disponible. Con 27B en el nombre del modelo base y ejecucion en bf16, se puede inferir que hacen falta decenas de GB de VRAM, pero la model card no publica mediciones ni cuantizaciones soportadas.
- GPU recomendadas: el autor evalua en H200 con bf16. No se reportan resultados en A100, H100 ni GPUs de consumo.
- Cabe en GPU de consumo: no disponible. No hay datos de cuantizacion ni de despliegue en RTX 4090 u otras.
- Opciones de despliegue: carga mediante el script `load_yeemloop.py` del repositorio y la libreria `transformers`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia p50 en H200 con `K=3` de 333,9 ms para texto, 416,3 ms para audio y 232,0 ms para AppTek. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YeemLoop-DuplexJev-27B | Base 27B (nombre) + 18,72 M entrenables en adaptador | No disponible | Decision calibrada texto + audio | Apache-2.0 | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| adventists-ai/DuplexJev-27B | No disponible | No disponible | Modelo base multimodal | Apache-2.0 | Hugging Face |
| Qwen3-32B | 32B | No disponible | Generacion de texto y razonamiento | No disponible en esta ficha | Hugging Face; usado como profesor para destilar CoT |
| Modelos de clasificacion de audio / decision (DECA Bench) | No disponible | No disponible | Decision texto + audio | No disponible | Bluejay mantiene el leaderboard privado DECA |

No se dispone de otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, codigo ni conversaciones. Solo emite decisiones, elecciones y puntuaciones bajo un contrato especifico.
- Rendimiento degradado en audio real externo: 51,98% en la combinacion de ADB-128 y BBA-128, muy por debajo del 89,06% en `deca-realistic` audio.
- El resultado publico DECA-9 (8/9) es solo una comprobacion de sanity con 9 preguntas; el leaderboard privado DECA de 300 preguntas de texto y 90 de audio lo mide Bluejay y no se reporta aqui.
- La lista de idiomas soportados no se declara, por lo que no hay garantia de cobertura multilingue ni de calidad fuera del ingles.
- No se documenta longitud de contexto, cuantizaciones soportadas ni comportamiento con entradas de audio distintas de 16 kHz.
- Riesgo de dependencia de la revision exacta del modelo base: la model card fija el commit `6ab434d9ec7708280ff7b0ca1d4212201686f962`; usar otra revision puede romper la paridad y los resultados.
- Licencia Apache-2.0 en adaptador y base, lo que permite uso comercial, pero no se declara nada sobre el dataset de entrenamiento ni sobre derechos del audio utilizado en la destilacion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y codigo de carga fuera de la libreria estandar, lo que implica bajo soporte de la comunidad.
- Sesgos conocidos: no disponibles. No hay evaluacion de sesgos ni de robustez mas alla de la suite interna del autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/nayeemrahman13/YeemLoop-DuplexJev-27B
- Modelo base: https://huggingface.co/adventists-ai/DuplexJev-27B
- Repositorio de codigo y registros experimentales: https://github.com/nayeemrahman13/looped-decision-models
- DECA Bench: https://github.com/bluejay-ai-dev/deca-bench
