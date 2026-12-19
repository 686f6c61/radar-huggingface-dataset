# freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2

## Resumen

Muse-Glimmer-1.5-30B-iq4r-v4-df2 es una conversion cuantizada e independiente del modelo base `meta-models/Muse-Glimmer-1.5-30B` de Meta, empaquetada en el formato nativo `.rad` del runtime Radiance. La conversion, realizada por el usuario freqmodn, aplica la receta de cuantizacion IQ4R-V4 de Radiance sobre el trunk del modelo y sobre el drafter DFlash2 (extraido de `meta-models/Muse-Glimmer-1.5-30B-assistant`), e incluye decodificacion especulativa integrada mediante ese drafter.

El contenedor conserva la arquitectura original `museglimmer` de 52 capas de trunk, dimension oculta de 6656, 32 cabezas de atencion, 2 cabezas KV y una torre de vision en BF16, con un contexto de entrenamiento de 1M tokens. El objetivo declarado es ejecutar el modelo de 30B en una unica GPU de 32 GB (en concreto una AMD Radeon AI PRO R9700) con un peso total de 24,40 GiB en disco y un rendimiento medido de aproximadamente 75-149 tok/s en decodificacion y 3500 tok/s en prefill.

Es relevante porque demuestra un flujo de cuantizacion extremo (trellis codes de 16 bits con rotacion Hadamard FWHT-128 y calibracion GPTQ) que permite servir un modelo de 30B con contexto de 131.072 tokens en hardware de consumo profesional de gama alta, algo que con pesos BF16 seria inviable en una sola tarjeta de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `museglimmer` (52 capas de trunk, hidden 6656, 32 cabezas de atencion, 2 cabezas KV) con torre de vision BF16 y drafter DFlash2 acoplado |
| Parametros totales | 30B (segun nombre del modelo base; no se detalla recuento exacto en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1M tokens en entrenamiento; 131.072 tokens configurados en el ejemplo de serving (`max-model-len: 131072`) |
| Tipos de cuantizacion | IQ4R-V4 de Radiance: trellis U4/U5 con codigos de 16 bits (tcq=16, tcq_code=mad), rotacion Hadamard FWHT-128, GPTQ-fit en MLP; drafter en U4/U3; pesos no cuantizados (embeddings, head, normas, torre de vision) en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance 2.9.0), 1.261 tensores (395 cuantizados, 866 en forma original) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con dimension oculta 6656, 32 cabezas de atencion y solo 2 cabezas KV (GQA muy agresivo), lo que reduce drasticamente el coste del KV cache. Incluye una torre de vision en BF16, por lo que el modelo base es multimodal (texto + vision/video), aunque la conversion solo ha sido probada con texto. El contexto de entrenamiento declarado es de 1M tokens.

La cuantizacion emplea la receta IQ4R-V4 de Radiance: rotacion Hadamard de ancho 128 (`transform=fwht128`) para aplanar outliers, codigos trellis de 16 bits con cuantizacion MAD calculada, y lectura en `i8a8h`. Las proyecciones `attn_q`, `attn_k`, `attn_v` y `attn_gate` usan trellis U4 (con `tcq_rows=1024` y 128 para K/V); `attn_output` usa U5 con `group=128` y escala dinamica; `ffn_gate_up` y `ffn_down` usan U4 con ajuste GPTQ contra Hessianas de calibracion de las 52 capas. El drafter DFlash2 usa U4 para `dflash.fc` y proyecciones de atencion, y U3 para las MLP de `dflash.blk.*`. La calibracion se hizo con 341.624 tokens (195 documentos) de un corpus renderizado con la plantilla de chat de Muse Glimmer 1.5, compuesto por 137 conversaciones de tool/reasoning de `hermes_reasoning_tool_use` y extractos de prosa. No se usaron Hessianas para atencion ni para el drafter (fallback a redondeo al vecino mas cercano).

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa integrada mediante el drafter DFlash2 (aceptacion observada de 30/35 borradores en una prueba de chat).
- Razonamiento aritmetico basico verificado en smoke test (`17*23` respondido como `391`).
- Generacion y edicion de codigo: probado con la herramienta Pi, con la salvedad de que algunas ediciones de fichero requieren repetirse porque la primera version contiene texto antiguo incorrecto.
- Capacidades multimodales (vision/video) anunciadas por el contenedor al conservar la torre de vision, pero no ejercitadas en las pruebas del autor.
- Soporte de tool calling y conversaciones multi-turno inferido del corpus de calibracion (conversaciones de tool/reasoning) y de la plantilla de chat adaptada, aunque no se documenta una evaluacion especifica.
- Contexto largo de hasta 131.072 tokens en la configuracion de serving, con KV cache cuantizado en i8.
- Idiomas: no disponible (la model card no documenta cobertura linguistica).

## Casos de uso

- Serving de un modelo de 30B en una unica GPU de 32 GB: el contenedor ocupa 24,25 GiB de pesos en una Radeon AI PRO R9700 con unos 7 GiB de margen, lo que permite desplegar un modelo de esta escala sin paralelismo de tensor (`tp: 1`) en hardware de consumo profesional.
- Asistencia de programacion en local con contexto largo: la ventana de 131.072 tokens permite cargar repositorios o ficheros extensos; el autor lo probo con Pi para edicion de codigo, con la advertencia de que algunas ediciones deben repetirse.
- Generacion de texto de alta velocidad en inferencia interactiva: con 93,8-148,7 tok/s de decodificacion y 3500 tok/s de prefill, es adecuado para chat interactivo y continuaciones en tiempo real.
- Pipelines de razonamiento con tool calling: el corpus de calibracion incluye conversaciones de uso de herramientas y razonamiento, y el modelo base esta disenado para ese tipo de interacciones.
- Procesamiento de documentos largos en un solo paso: el KV cache i8 y la ventana de 131K tokens permiten analizar contratos, informes o transcripciones extensas sin troceado.
- Evaluacion e investigacion de tecnicas de cuantizacion extrema: el repositorio incluye la receta, el corpus de calibracion y los ficheros Hessiana RADGRAM2, lo que lo convierte en una referencia reproducible para estudiar IQ4R-V4 y decodificacion especulativa con DFlash2.
- Despliegue multimodal potencial (vision/video): la torre de vision se conserva en BF16, por lo que el contenedor podria servir entradas visuales, aunque esta capacidad no ha sido verificada por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son del smoke test en una Radeon AI PRO R9700 (32 GB, Radiance 2.9.0, `tp: 1`, KV cache i8, `max-model-len: 131072`, DFlash2 adaptativo):

| Prueba | Resultado |
|---|---|
| Memoria de pesos cargada | 24,25 GiB en una tarjeta (unos 7 GiB libres) |
| `/v1/completions` (continuacion, 16 tokens) | Continuacion correcta, 93,8 tok/s de decodificacion |
| `/v1/chat/completions` (`17*23`) | Respuesta `391`, 37 tokens de salida a 148,7 tok/s, 30/35 borradores DFlash2 aceptados |
| Prefill (declarado por el autor) | ~3500 tok/s |
| Decodificacion (declarado por el autor) | ~75 tok/s con KV cache de 100 ktok |
| KL / perplejidad frente a BF16 | No realizado |

## Requisitos de hardware

- VRAM estimada para inferencia: 24,25 GiB de pesos en disco/carga (24,40 GiB el fichero `.rad`), mas el KV cache i8 para hasta 131.072 tokens; el autor reporta unos 7 GiB de margen en una tarjeta de 32 GB.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB), unica tarjeta validada por el autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas de 32 GB o mas (la R9700 es el caso validado); no cabe en tarjetas de 24 GB con los pesos a 24,25 GiB sin reducir contexto o cuantizar mas.
- Opciones de despliegue: Radiance 2.9.0 con `radiance --config radiance-iq4r-v4.yaml` (TP1, KV cache i8, DFlash2 adaptativo, plantilla de chat `muse15.jinja` como override). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput estimados: ~75 tok/s de decodificacion con 100 ktok de KV cache, 93,8-148,7 tok/s en las pruebas de smoke test y ~3500 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-iq4r-v4-df2 (este) | 30B | 131.072 (1M en entrenamiento) | `.rad` (Radiance) | Apache-2.0 | Cuantizacion IQ4R-V4 + DFlash2, 24,40 GiB |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B | 1M en entrenamiento | BF16 (formato original) | Apache-2.0 | Pesos sin cuantizar; requiere mucha mas VRAM |
| `gostar77/muse-glimmer-30b-iq4r-v4-radiance` | 30B | no disponible | `.rad` | no disponible | Receta de conversion de origen para este contenedor |
| `Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance` | 30B | no disponible | `.rad` | Apache-2.0 | Variante U5 con DFlash2; origen de la plantilla `muse15.jinja` |
| `bartowski/Muse-Glimmer-1.5-30B-GGUF` | 30B | no disponible | GGUF | Apache-2.0 (metadatos del repo) | Alternativa GGUF para llama.cpp; origen del corpus de calibracion |

## Limitaciones y advertencias

- Es una conversion independiente, no un lanzamiento oficial de Meta; el autor no ha realizado evaluacion de KL, perplejidad ni comparacion de tareas frente al modelo BF16.
- La plantilla de chat original de Meta falla al compilar en Radiance 2.9.0; es obligatorio usar el override `muse15.jinja`, sin el cual `/v1/chat/completions` no funciona correctamente.
- Solo se ha probado con texto; las capacidades de vision y video anunciadas por el contenedor no han sido ejercitadas.
- En edicion de codigo con Pi, algunas ediciones de fichero requieren repetirse porque la primera version contiene texto antiguo incorrecto.
- La calibracion no incluyo Hessianas de atencion ni del drafter, por lo que esas proyecciones usan redondeo al vecino mas cercano en lugar de ajuste GPTQ.
- El formato `.rad` esta ligado al runtime Radiance 2.9.0; no es directamente compatible con vLLM, llama.cpp u otros servidores sin conversion adicional.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al tratarse de una cuantizacion de 4-5 bits, cabe esperar degradacion adicional frente al modelo base, aunque no se cuantifica.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de los modelos base y del corpus de calibracion (tambien Apache-2.0 segun la model card).
- Los ficheros Hessiana RADGRAM2 (`calib/grams/`, 86 GiB) son artefactos de construccion y no son necesarios para la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/freqmodn/Muse-Glimmer-1.5-30B-iq4r-v4-df2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- Drafter DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant (revision `f8417c127ef82fd30337acd210ea2a89c9f9f65c`)
- Receta de conversion de origen: https://huggingface.co/gostar77/muse-glimmer-30b-iq4r-v4-radiance
- Variante U5 con DFlash2 (origen de `muse15.jinja`): https://huggingface.co/Tangenius/Muse-Glimmer-1.5-30B-U5-DFlash2-Radiance (revision `ddd7b612a25cdc6b9e672ab7f6c731075c66cfd0`)
- Repositorio GGUF de Bartowski (origen del corpus de calibracion): https://huggingface.co/bartowski/Muse-Glimmer-1.5-30B-GGUF (revision `3c3ccdaf7ac7a143554f67852ad2979e7ceb3733`)
- Dataset de calibracion: https://huggingface.co/datasets/interstellarninja/hermes_reasoning_tool_use (revision `c27e454925db6295b160d20ad8a756aa75bfdb77`)
