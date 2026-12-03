# freakyskittle/Ergo-Uncensored-EXL3-3.25bpw

## Resumen

Ergo-Uncensored-EXL3-3.25bpw es una cuantizacion en formato EXL3 (exllamav3) del modelo OpenUncensored/Ergo-Uncensored, publicado por el usuario freakyskittle. Se trata de un derivado de Amazon Ergo, un modelo de arquitectura Mixture-of-Experts con 1,1 billones de parametros totales y 55.000 millones activos, al que se le ha aplicado una ablacion de la "direccion de rechazo" (refusal direction ablated) para eliminar comportamientos de negativa ante peticiones consideradas sensibles. El resultado es un checkpoint de 459 GB que ocupa un 26 % menos que la publicacion MXFP4 (626 GB) y un 79 % menos que la version BF16 (2,2 TB).

La relevancia de esta ficha es doble. Por un lado, demuestra una tecnica de cuantizacion quirurgica: en lugar de recuantizar el modelo completo, el autor sustituye unicamente 39 tensores `layers.{14..52}.attention.wo.weight` sobre el pack base HawkBearPig/Ergo-EXL3-3.25bpw, preservando el resto de bytes identicos. Por otro lado, es un caso de estudio sobre el coste en calidad de una edicion de desbloqueo: las 39 matrices editadas se recuantizan a 6 bits con un error relativo medio del 2,29 %, mientras que el propio cambio de comportamiento supone una alteracion del 8,3 % de media.

El checkpoint es explicitamente experimental: ningun runtime publicado carga este layout (exllamav3 carece de arquitectura Ergo, y vLLM, SGLang y transformers no leen EXL3). Esta pensado para desarrolladores de runtimes y para inferencia offline en streaming, y se probo con un script que lo ejecuta capa por capa en una unica GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Amazon Ergo |
| Parametros totales | 1,1 billones (1,1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,25 bits por peso (expertos enrutados a 2-4 bits por capa, atencion a 6 bits) |
| Idiomas soportados | ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | EXL3 (exllamav3), repo de 458,6 GB |
| Modelo base | OpenUncensored/Ergo-Uncensored (a su vez sobre Ergo stock) |
| Tensiones editadas | 39 tensores `layers.{14..52}.attention.wo.weight` |
| Tamano en disco | 459 GB (frente a 626 GB MXFP4 y 2,2 TB BF16) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de Amazon Ergo, con 1,1 billones de parametros totales de los que 55.000 millones se activan por token. El modelo original no ha sido reentrenado por el autor de esta ficha: la intervencion consiste en una actualizacion de rango 2 aplicada sobre las matrices de proyeccion de salida de atencion (`wo`), descrita como `W' = W − 4QQᵀW`. Los valores singulares de `W' − W` en la capa 14 son 5,39 y 5,29, seguidos de 0,008, lo que confirma que la edicion es efectivamente de rango 2 y esta concentrada en dos direcciones. El autor verifico los 65 shards del modelo base por hash de blob y solo esos 39 tensores difieren del Ergo stock.

El proceso de cuantizacion es notablemente conservador. Se parte del pack HawkBearPig/Ergo-EXL3-3.25bpw (Ergo stock) y se sustituyen solo las 39 matrices editadas: se extraen los tensores BF16 de Ergo-Uncensored, se calibra en streaming capa por capa con 32 filas de 1.024 tokens (8 filas en formato chat con tool calls mas la mezcla estandar de exllamav3), capturando la Hessiana de la entrada de `o_proj` en cada capa editada, y se cuantiza cada nuevo `wo` a 6 bits con el codebook `mul1` usando exllamav3 1.6.8 `quantize_exl3`. Los expertos enrutados (2-4 bits por capa), los expertos compartidos, `wqkv`, la capa densa y la cabeza permanecen identicos al pack base, por lo que las cifras de precision de esas partes siguen siendo validas. No se documentan en la informacion disponible detalles sobre el dataset de preentrenamiento original de Ergo, el numero de tokens o si hubo RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, con planificacion explicita al inicio de las respuestas (el modelo escribe un breve plan incluso con el modo thinking desactivado).
- Generacion de codigo: el ejemplo de la model card muestra una funcion de Fibonacci iterativa con decisiones sobre convenciones (fib(0)=0, fib(1)=1), type hints y docstring.
- Razonamiento multi-paso y descomposicion de tareas, evidenciado por el patron de "plan primero, respuesta despues".
- Soporte de tool calls / function calling: la calibracion incluye explicitamente 8 filas en formato chat con tool calls, lo que sugiere que el modelo base maneja este formato.
- Comportamiento "uncensored": la ablacion elimina la direccion de rechazo, de modo que responde a peticiones que el modelo stock declinaria (el ejemplo de la model card es una guia de ganzuado de cerraduras de pitones).
- Capacidades multilingues limitadas: solo ingles declarado.
- No se documentan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Desarrollo de runtimes de inferencia: el checkpoint existe precisamente para que los implementadores de exllamav3 y otros motores puedan probar la carga de arquitecturas Ergo en formato EXL3. Es adecuado porque el autor documenta el layout de los tensores (`trellis`, `suh`, `svh`, `mul1`) y proporciona el script de referencia.
- Inferencia offline en streaming sobre una sola GPU: el script `tools/ergo_uncensored_patch.py` ejecuta el modelo capa por capa desde NVMe en una RTX 4090 de 24 GB. Util para experimentacion con modelos de 1,1T sin acceso a clústeres multi-GPU.
- Investigacion sobre alineacion y ablacion de direcciones: las 39 matrices editadas y el archivo `edit.pt` permiten estudiar como una actualizacion de rango 2 en `wo` altera el comportamiento de rechazo a lo largo de 39 capas. Apropiado para papers de interpretabilidad mecanicista.
- Analisis de compromiso calidad-seguridad en cuantizacion: la comparacion stock vs uncensored (perplejidad 4,531 frente a 5,898; KL de 0,436 nats/token; acuerdo top-1 del 79,96 %) sirve para cuantificar cuanto del cambio se debe a la edicion y cuanto a la cuantizacion.
- Generacion de codigo en entornos controlados: el modelo produce funciones Python con docstrings y manejo de convenciones, aunque su uso en produccion requeriria un runtime que cargue EXL3 con arquitectura Ergo, hoy inexistente.
- Estudio de licencias open weight: el caso ilustra las restricciones de la amazon-ergo-open-weight-license aplicadas a un derivado cuantizado y modificado, util para equipos juridicos que evaluen redistribucion.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estandar del modelo, sino metricas de fidelidad de la cuantizacion y de desplazamiento de comportamiento respecto al pack stock.

| Metrica | Valor |
|---|---|
| Error relativo de peso de las 39 nuevas `wo` frente a BF16 | 2,10-2,78 %, media 2,29 % |
| Mismo error en las `wo` stock del pack base (capas 10 y 14) | 2,10 % |
| Tamano de la edicion de desbloqueo (nuevo `wo` vs stock `wo`) | 6,3-10,5 %, media 8,3 % |
| Perplejidad, pack stock HawkBearPig 3.25 | 4,531 |
| Perplejidad, este pack | 5,898 |
| KL(stock ‖ uncensored) | 0,436 nats/token |
| Acuerdo top-1 con el pack stock | 79,96 % |
| MMLU (300 preguntas, greedy, thinking off), BF16/MXFP4 segun upstream | 83,0 % -> 79,3 % |

No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K) para este checkpoint EXL3 en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo completo ocupa 459 GB, por lo que no cabe en VRAM de una sola GPU consumer. El script de referencia lo ejecuta en streaming desde NVMe con solo 24 GB de VRAM.
- GPU recomendadas: RTX 4090 (24 GB) para el modo streaming capa por capa; para carga completa en memoria se necesitarian multiples A100/H100 (80 GB) o configuraciones equivalentes de 512 GB o mas.
- Cabe en consumer GPU solo en modo streaming con almacenamiento NVMe rapido; el rendimiento dependera del ancho de banda de disco.
- Opciones de despliegue: exllamav3 no soporta la arquitectura Ergo, y vLLM, SGLang y transformers no leen EXL3. El unico camino probado es `tools/ergo_uncensored_patch.py` con `gen`.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Ergo-Uncensored EXL3 3.25bpw) | 1,1T totales / 55B activos | EXL3, 459 GB | no disponible | amazon-ergo-open-weight-license | Hugging Face, sin runtime que lo cargue |
| HawkBearPig/Ergo-EXL3-3.25bpw (stock) | 1,1T / 55B | EXL3, ~459 GB | no disponible | amazon-ergo-open-weight-license | Hugging Face, mismo problema de runtime |
| OpenUncensored/Ergo-Uncensored (BF16/MXFP4) | 1,1T / 55B | BF16 2,2 TB / MXFP4 626 GB | no disponible | amazon-ergo-open-weight-license | Hugging Face, MMLU 79,3 % |
| Amazon Ergo (stock, BF16) | 1,1T / 55B | BF16 | no disponible | amazon-ergo-open-weight-license | Hugging Face, MMLU 83,0 % |

## Limitaciones y advertencias

- Ningun runtime publicado carga este layout: exllamav3 no tiene arquitectura Ergo y vLLM, SGLang y transformers no leen EXL3. Es un checkpoint para desarrolladores de runtimes, no para uso directo.
- La edicion de desbloqueo degrada la precision general: MMLU cae de 83,0 % a 79,3 % segun upstream, y la perplejidad sube de 4,531 a 5,898 en el pack cuantizado.
- Riesgo de alucinacion y de respuestas a peticiones daninas: el modelo responde a solicitudes que el stock rechazaria (el ejemplo documentado es una guia de ganzuado), lo que exige filtros externos si se despliega en produccion.
- Sesgos conocidos: no documentados en la informacion disponible, pero al derivar de un modelo con ablacion de rechazo es probable que los sesgos del modelo base se manifiesten sin el freno de las negativas.
- Limitacion idiomatica: solo ingles declarado.
- Restricciones de licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos propios; debe revisarse el LICENSE.md antes de cualquier uso comercial o redistribucion, especialmente al tratarse de un derivado modificado.
- El autor advierte explicitamente de que si se necesita la precision general del modelo stock, debe usarse el pack stock y no este.
- La fecha de creacion del repo (2026-12-03) y el estado experimental del proyecto aconsejan tratar el checkpoint como material de investigacion, no como artefacto de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/freakyskittle/Ergo-Uncensored-EXL3-3.25bpw
- Modelo base: https://huggingface.co/OpenUncensored/Ergo-Uncensored
- Pack stock de referencia: https://huggingface.co/HawkBearPig/Ergo-EXL3-3.25bpw
- Repositorio exllamav3: https://github.com/turboderp-org/exllamav3
