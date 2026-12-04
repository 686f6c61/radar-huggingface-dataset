# auRose94/flint-v1.1-waeq

## Resumen

Flint-1.1-waeq es una versión cuantizada del modelo Flint-1.1 de RecursiveSI, un transformer de mezcla de expertos (MoE) de 39.800 millones de parámetros con 47 capas MoE y 256 expertos enrutados por capa, de los cuales 6 se activan por token. Lo relevante aquí no es el modelo en sí, sino el método de compresión: en lugar de almacenar matrices de pesos como números, cada página de 512 pesos se codifica como una pequeña curva monótona (spline PCHIP de 8 nudos) más coordenadas empaquetadas en bits, y cada grupo de capas incorpora además una trayectoria continua de profundidad. Esta técnica, denominada waeq (weights-as-equations), permite reducir el checkpoint BF16 de 74,11 GiB a 19,71 GiB (4 bits) o 28,98 GiB (6 bits).

El modelo es relevante como prueba de concepto de un paradigma de compresión alternativo a GPTQ o AWQ: no usa datos de calibración ni compensación de error, y aun así el archivo de 6 bits mide prácticamente igual que la fuente (+0,0014 nats de diferencia, perplejidad ×1,001). Los 36.096 tensores de expertos, que suponen el 95% del modelo, se almacenan con el mismo códec que el resto de matrices y el cargador los sintetiza en tiempo de ejecución.

La contrapartida es que el ahorro es de almacenamiento y de huella en carga, no de memoria por token: los pesos se materializan por capa al ejecutar, de modo que un carga completa en bf16 con caché de pesos alcanzó 72 GiB de memoria residente. El archivo requiere el runtime Python de waeq y no es compatible con vLLM, llama.cpp ni transformers por sí solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (47 capas MoE, 256 expertos enrutados por capa, 6 activos por token) |
| Parametros totales | 39.800 millones |
| Parametros activos | no disponible (6 de 256 expertos por token; el número exacto de parámetros activos no se indica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,25 bits/param (archivo de 4 bits) y 6,25 bits/param (archivo de 6 bits); códec spline_quantile con curva PCHIP monótona de 8 nudos por página de 512 pesos y trayectoria de profundidad por grupo de capas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .waeq (archivo propio del runtime waeq); no es safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente, Flint-1.1, es un transformer de mezcla de expertos con 47 capas MoE, 256 expertos enrutados por capa y 6 expertos activos por token, lo que suma 39.800 millones de parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del archivo cuantizado no los detalla.

La innovación técnica de esta ficha es el códec waeq: cada página de 512 pesos se representa como una curva cuantílica monótona PCHIP de 8 nudos más coordenadas empaquetadas en bits, y cada grupo de capas añade una trayectoria continua de profundidad. El archivo contiene 779 grupos de trayectoria y 248 tensores independientes. Los 36.096 tensores de expertos (95% del modelo) se codifican con el mismo esquema y el cargador los sintetiza y apila en los dos parámetros con los que opera el modelo. No se empleó calibración ni compensación de error tipo GPTQ/AWQ: solo redondeo al más cercano. Cada archivo incluye el SHA-256 del payload en su manifiesto, verificable con `waeq inspect FILE --verify`.

## Capacidades

- Generación de texto autoregresiva en modo causal, con decodificación greedy o por muestreo.
- Razonamiento y respuesta a instrucciones heredados del modelo base Flint-1.1 (no se detallan capacidades específicas en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas no se especifican.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- El archivo incluye el tokenizador (generation_config.json, tokenizer.json, tokenizer_config.json), pero no la plantilla de chat de Flint; para formatear conversaciones hay que pasar `tokenizer_path` con una copia local del tokenizador del checkpoint fuente.

## Casos de uso

- Archivado y distribución de modelos grandes con poco espacio: el archivo de 6 bits ocupa 28,98 GiB frente a 74,11 GiB del BF16 (2,56× menos), lo que facilita almacenar y transferir el modelo en entornos con cuotas de disco ajustadas.
- Evaluación de técnicas de cuantización sin calibración: sirve como referencia reproducible para comparar códecs basados en splines frente a GPTQ/AWQ, ya que publica métricas pareadas por token (dNLL, coseno de logits, acuerdo top-1) contra la fuente BF16.
- Inferencia en CPU para prototipos: con el runtime waeq y `residency="disk_stream"` el modelo corre en CPU en bf16 a 6,5 tokens/s en un equipo de 32 núcleos, suficiente para pruebas de humo y validación de pipelines sin GPU.
- Desarrollo y depuración de runtimes de cuantización: el código de ejemplo (`EquationCausalLM.from_waeq` con `workers=16` y caché de pesos) permite validar la ruta de síntesis en GPU, que cuenta con test unitario pero aún sin cifras de rendimiento.
- Verificación de integridad de artefactos: los SHA-256 del manifiesto y el comando `waeq verify` permiten comprobar que un archivo descargado coincide con el checkpoint fuente local antes de desplegarlo.
- Investigación sobre representación de pesos: el esquema de curvas PCHIP por página y trayectorias de profundidad es un banco de pruebas para estudiar cuánta información retiene una representación paramétrica frente al almacenamiento explícito de números.

## Benchmarks y rendimiento

Evaluación teacher-forced sobre 8 pasajes fijos (978 tokens con este tokenizador), pareada por token contra la fuente bf16, en CPU y con redondeo al más cercano. La perplejidad no es comparable entre modelos porque los tokenizadores difieren.

| Metrica | BF16 | waeq 4 bits | waeq 6 bits |
|---|---:|---:|---:|
| Tamano | 74,11 GiB | 19,71 GiB | 28,98 GiB |
| Bits por parametro | 16 | 4,25 | 6,25 |
| Reduccion vs BF16 | 1x | 3,76x | 2,56x |
| Perplejidad | 9,7694 | 10,4914 | 9,7832 |
| Ratio de perplejidad | 1,000x | 1,074x | 1,001x |
| dNLL vs fuente | — | +0,0713 ± 0,0607 | +0,0014 ± 0,0306 |
| Coseno de logits | — | 0,9968 | 0,9990 |
| Acuerdo top-1 | — | 70,7% | 85,1% |

El coste de 4 bits (+0,0713 nats) es del orden del reportado para Qwen3.5-9B denso (+0,080 ± 0,020) y Qwen2.5-32B (+0,066 ± 0,015), aunque medido con menor precisión (978 tokens). La comparación pareada 6 bits frente a 4 bits da −0,070 ± 0,062 nats. En una continuación greedy de ejemplo, la salida de 4 bits degrada hacia repeticiones y meta-comentarios, mientras que la de 6 bits mantiene una respuesta más coherente.

## Requisitos de hardware

- VRAM/RAM para inferencia: el almacenamiento es de 19,71 GiB (4 bits) o 28,98 GiB (6 bits), pero los pesos se materializan por capa en tiempo de ejecución; en bf16 con caché de pesos una carga completa alcanzó 72 GiB de memoria residente, con el payload en streaming desde disco.
- GPU recomendadas: no hay cifras publicadas; la validación es solo en CPU y la ruta de síntesis en GPU tiene test unitario pero no benchmarks. Por la huella de 72 GiB, un despliegue completo en GPU requeriría aceleradores de 80 GB (A100, H100) o partición por capas.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB en una carga completa; el modo `residency="disk_stream"` permite ejecutar en CPU.
- Opciones de despliegue: exclusivamente el runtime Python de waeq (`pip install "waeq @ git+https://github.com/auRose94/waeq.git@v0.6.0"`), con `EquationCausalLM` y `residency="disk_stream"`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,5 tokens/s en CPU bf16 de 32 núcleos en una máquina ociosa; la carga del archivo de 4 bits tarda 3 min 24 s en un proceso y 39 s con `workers=16` (Linux). Sin datos de GPU.
- Requiere transformers 5.25.1 o posterior para incluir Flint (5.15 no lo incluye).

## Comparativa con modelos similares

No se dispone de comparativas directas con otros archivos cuantizados del mismo modelo base en la información proporcionada. Como referencia de coste de cuantización, la model card cita:

| Modelo | Metodo | dNLL vs fuente | Notas |
|---|---|---:|---|
| Flint-1.1-waeq 6 bits | waeq PCHIP | +0,0014 ± 0,0306 | 39,8B MoE, Apache 2.0 |
| Flint-1.1-waeq 4 bits | waeq PCHIP | +0,0713 ± 0,0607 | 39,8B MoE, Apache 2.0 |
| Qwen3.5-9B (denso) | cuantización citada | +0,080 ± 0,020 | referencia de la model card |
| Qwen2.5-32B (denso) | cuantización citada | +0,066 ± 0,015 | referencia de la model card |

No se dispone de datos de parámetros, contexto, rendimiento ni licencia de las alternativas más allá de lo citado; para una comparativa completa con otros formatos del mismo Flint-1.1, la información es no disponible.

## Limitaciones y advertencias

- Solo redondeo al más cercano: no hay compensación de error estilo GPTQ/AWQ ni datos de calibración, lo que limita la calidad alcanzable frente a métodos calibrados.
- Validación únicamente en CPU: la ruta de síntesis en GPU no tiene benchmarks publicados; el rendimiento en aceleradores es desconocido.
- Los pesos se materializan por capa en ejecución: se ahorra almacenamiento y huella en carga, no ancho de banda de memoria ni RAM por token.
- El conjunto de evaluación es pequeño y fijo (978 tokens) y no es un benchmark de tareas; diferencias por debajo de dos errores estándar deben leerse como "sin diferencia medida".
- El archivo solo funciona con el runtime Python de waeq; no es un fichero para vLLM, llama.cpp ni transformers por sí solo.
- No incluye la plantilla de chat de Flint: hay que aportar el tokenizador del checkpoint fuente para formatear conversaciones.
- Idiomas soportados, sesgos y riesgo de alucinación del modelo base no se detallan en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero al ser obra derivada de Flint-1.1 conviene revisar las condiciones del modelo base.
- El archivo de 4 bits muestra un acuerdo top-1 del 70,7% frente al 85,1% del de 6 bits; para producción se recomienda el de 6 bits salvo que el espacio sea crítico.

## Enlaces

- Repositorio del modelo: https://huggingface.co/auRose94/flint-v1.1-waeq
- Modelo base: https://huggingface.co/RecursiveSI/flint-v1.1
- Repositorio del runtime waeq: https://github.com/auRose94/waeq
- Versión del runtime usada: https://github.com/auRose94/waeq.git@v0.6.0
