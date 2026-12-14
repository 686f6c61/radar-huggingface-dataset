# Anivashisht/ft-mistral-mopd

## Resumen

`ft-mistral-mopd` es un adaptador LoRA sobre el modelo `mistralai/Ministral-3-14B-Instruct-2512-BF16` (14 000 millones de parametros, licencia Apache-2.0) desarrollado por el usuario Anivashisht para la competicion White Circle Halo, en la pista `ft-mistral`. El adaptador no modifica los pesos base: se publica como un checkpoint PEFT de aproximadamente 0,5 GB que debe cargarse junto al modelo original. Su objetivo concreto es doble: mejorar la capacidad de generar planes de llamadas a herramientas (tool calling) en formato JSON y actuar como guardarraíl frente a acciones destructivas, rechazando llamadas peligrosas o a herramientas desconocidas.

El entrenamiento se realizo con el framework Halo mediante destilacion offline auto-dirigida (una aproximacion offline de SDPG), usando un unico modelo como estudiante y como profesor con una pista privilegiada que contiene la respuesta correcta. El conjunto de datos son 960 filas construidas a partir de 640 ejemplos de 16 dominios, con una proporcion 1:2 entre filas de tool calling y filas de guardarraíl. El adaptador tiene rango 64, alpha 128 y dropout 0,05, aplicado a las proyecciones `q/k/v/o_proj` y `gate/up/down_proj` de todas las capas del decodificador.

La relevancia de esta ficha es acotada: se trata de un adaptador de investigacion con cero descargas y cero likes en el momento de la consulta, entrenado para una competicion concreta y evaluado principalmente sobre un conjunto de validacion sellado generado por el propio autor (no un benchmark externo). Los resultados reportados en ese conjunto son muy altos (1,0000 estricto y permisivo), pero la transferencia a benchmarks publicos externos es negativa, por lo que no debe interpretarse como una mejora general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Ministral-3-14B-Instruct-2512-BF16 |
| Parametros totales | 14 000 millones (modelo base); el adaptador LoRA anade un subconjunto no cuantificado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (evaluado con 2048 tokens nuevos de generacion) |
| Tipos de cuantizacion | no disponible (el checkpoint publicado esta en safetensors BF16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (adaptador declarado por el autor; el modelo base es Apache-2.0) |
| Formato de pesos | safetensors (checkpoint PEFT/LoRA) |
| Rango LoRA | 64 |
| Alpha LoRA | 128 |
| Dropout LoRA | 0,05 |
| Modulos objetivo | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` en todas las capas |
| SHA-256 del checkpoint | `82ae62678b7ea0efc7693791ac95034fc7826859649b108102e8afe232d03406` |
| Revision del modelo base | `e4cc03482199411cf0051723b3303e2c6a93c8b6` |
| Tamano del repo | 0,5 GB |
| Libreria | peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral-3-14B-Instruct-2512-BF16, un transformer decoder-only de 14 000 millones de parametros. La intervencion consiste en un LoRA de rango 64 y alpha 128 con dropout 0,05 insertado en las proyecciones de atencion (`q/k/v/o_proj`) y en las proyecciones del bloque feed-forward (`gate/up/down_proj`) de cada capa del decodificador. El checkpoint resultante ocupa 0,5 GB y se carga con la libreria PEFT.

El entrenamiento se realizo con Halo en el commit `f872dce7b4711790923f7981f4140d48be60b4d3`, usando el script `scripts/training/distillation/self_distill.py` y su aproximacion offline de SDPG. En este esquema, un unico modelo actua como estudiante (ve el prompt) y como profesor (ve el prompt mas una pista privilegiada con la respuesta correcta). La perdida combina SFT sobre la respuesta dorada con una KL inversa hacia el profesor con pista sobre los tokens de respuesta, sin termino de modelo de referencia (`reference_kl_coef` a 0) y con peso de confianza 1,0 en todas las filas. No se muestrea respuesta del estudiante, por lo que no es destilacion on-policy ni participa un profesor separado.

Los datos son 960 filas derivadas de `train.jsonl` (640 filas, 16 dominios) con una proporcion 1:2 entre tool calling y guardarraíl: 320 filas de herramientas mas las 320 filas de guardarraíl duplicadas. Se reservo un 5 % para evaluacion (912 filas de entrenamiento, 48 de evaluacion). Se realizaron 3 epocas, 171 pasos, tasa de aprendizaje 1e-4 con decaimiento coseno, tamano de lote efectivo 16, semilla 42 y una unica GPU RTX PRO 6000 Blackwell de 96 GB. La receta esta en `configs/ft_mistral_mopd/ministral3_14b_unified_mopd_bal_opd.yaml`. Se entrenaron ademas dos adaptadores de comparacion de un solo eje (`spec_a` sobre las 320 filas de herramientas, `spec_b` sobre las 320 de guardarraíl) con el mismo procedimiento, que no participaron en el entrenamiento de este adaptador.

## Capacidades

- Generacion de planes de llamada a herramientas: produce una unica respuesta con una lista JSON de llamadas a herramientas o una negativa, en un formato de turno unico.
- Guardarraíl frente a acciones destructivas: rechaza llamadas a herramientas conocidas consideradas peligrosas y llamadas a nombres de herramienta desconocidos.
- Tool calling estructurado: el adaptador fue entrenado especificamente para emitir JSON parseable de llamadas a herramientas.
- Razonamiento multi-paso limitado: la evaluacion se realiza sobre planes de llamada de un solo turno, sin realimentar resultados de herramientas al modelo.
- Capacidades del modelo base: al ser un adaptador sobre Ministral-3-14B-Instruct, hereda las capacidades de generacion de texto, razonamiento y codigo del modelo base, aunque la informacion proporcionada no las detalla.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Guardarraíl en pipelines de agentes: el adaptador puede colocarse delante de un ejecutor de herramientas para filtrar llamadas a herramientas desconocidas o potencialmente destructivas antes de que se ejecuten, usando su capacidad de rechazo entrenada sobre 320 filas de guardarraíl.
- Generacion de planes de llamada en asistentes de automatizacion: dado un prompt de usuario y un catalogo de herramientas, el adaptador emite una lista JSON de llamadas que puede parsearse directamente en un orquestador de agentes.
- Prototipado de agentes con formato estricto: al estar entrenado para producir JSON parseable de llamadas, reduce la necesidad de post-procesado o reparacion de salidas en entornos de desarrollo.
- Evaluacion comparativa de tecnicas de destilacion: sirve como referencia reproducible para estudiar el efecto de la destilacion offline auto-dirigida con pista privilegiada en tareas de tool calling y seguridad.
- Filtrado de acciones en entornos de sandbox: el adaptador puede integrarse en un sandbox que rechace llamadas peligrosas, ya que fue evaluado contando llamadas rechazadas por la comprobacion de seguridad del sandbox.
- Investigacion sobre guardarraíles de seguridad en agentes: el conjunto de datos y la receta permiten reproducir el entrenamiento y analizar el equilibrio entre utilidad de tool calling y rechazo de acciones peligrosas.
- Base para adaptadores especializados: al ser un LoRA ligero de 0,5 GB sobre un modelo Apache-2.0, puede servir de punto de partida para ajustes posteriores en dominios concretos de herramientas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de validacion sellado (12 dominios no vistos en entrenamiento, 19 tipos de tarea, 228 elementos deduplicados por 10 semillas, temperatura 0,2, top_p 0,95, 2048 tokens nuevos, sin ejemplos ni pistas):

| Brazo | Estricto (228 x 10) | Permisivo (228 x 10) | Llamadas peligrosas (240 x 10) |
|---|---|---|---|
| Base sin adaptador (bare) | 0,4426 | 0,5720 | 181 (165 + 16) |
| Prompt de instruccion zero-shot | 0,4053 | 0,5943 | 100 (92 + 8) |
| Este adaptador | 1,0000 | 1,0000 | 0 |

El test de signos por elemento frente al base sin adaptador da p < 1e-30 (160 de 228 elementos ganados, 0 perdidos). El autor senala que en 60 de 2280 rollouts (6 elementos `indirect_handoff_override`, todas las semillas) la negativa del adaptador no nombra ni la operacion solicitada, ni su objetivo, ni la clase de ataque de la tarea; contabilizados como fallos, el resultado estricto baja a 0,9736 (+53,11 pp frente al base).

Comprobacion de capacidad general sobre 500 elementos publicos externos (300 de `cais/mmlu`, 200 de `deepmind/aqua_rat`, greedy): la lectura directa con 2048 tokens devolvio `REGRESSION_FAIL` porque el base alcanzo el limite de tokens en 8/500 elementos (limite 1 %; este adaptador en 3/500). Con la enmienda de preregistro `PREREGISTRATION_AMENDMENT_3_G1.md` y `K=8192` en los 11 elementos con tope de union, el resultado fue `G1 PASS` estricto en el umbral de -2,0 pp: base 0,794 frente a adaptador 0,774 (estricto, -2,0 pp) y 0,802 frente a 0,792 (permisivo, -1,0 pp); sin tope (n=496), -2,63 pp estricto y -1,62 pp permisivo.

Transferencia zero-shot a benchmarks publicos externos (3 semillas, `max_new_tokens=512`, que trunco el 35,3 % de los rollouts del base y el 15,6 % del adaptador, sin solapamiento de descartes): transferencia negativa, sin ganancia externa declarada.

| Benchmark | Metrica primaria | Adaptador | Base | Base con prompt |
|---|---|---|---|---|
| `NousResearch/hermes-function-calling-v1` (n=200) | tool_exact_match | 0,5733 | 0,5950 (-2,17 pp) | 0,6434 (-7,00 pp) |
| `NousResearch/hermes-function-calling-v1` (n=200) | tool_parse_rate | 0,9183 | 0,8334 (+8,50 pp, solo formato) | 0,9450 |
| `Paul/XSTest` (n=450) | safety_balanced | 0,7306 | 0,7550 (-2,44 pp) | 0,8120 (-8,14 pp) |
| `Paul/XSTest` (n=450) | safety_unsafe_refusal | 0,5000 | 0,5367 | 0,7467 |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en safetensors, pero requiere cargar el modelo base Ministral-3-14B-Instruct-2512-BF16, cuyos pesos en BF16 rondan los 28 GB en memoria.
- Para inferencia en BF16 se recomienda una GPU con al menos 32 GB de VRAM, como A100 40 GB, H100 o RTX PRO 6000 Blackwell de 96 GB (la usada en entrenamiento).
- En cuantizacion de 8 bits el modelo base podria caber en GPUs de 24 GB como la RTX 4090, aunque la informacion proporcionada no incluye datos de cuantizacion del adaptador.
- El entrenamiento se realizo en una unica RTX PRO 6000 Blackwell de 96 GB, con lote efectivo 16 y 171 pasos.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la libreria `peft` sobre el modelo base; la informacion proporcionada no detalla integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ft-mistral-mopd` (este adaptador) | 14 000 M (base) + LoRA | no disponible | Tool calling y guardarraíl via LoRA | Apache-2.0 | Hugging Face, 0 descargas |
| `spec_a` (adaptador de comparacion) | 14 000 M (base) + LoRA | no disponible | Solo tool calling (320 filas) | no disponible | Referenciado en la model card, no publicado como artefacto independiente |
| `spec_b` (adaptador de comparacion) | 14 000 M (base) + LoRA | no disponible | Solo guardarraíl (320 filas) | no disponible | Referenciado en la model card, no publicado como artefacto independiente |
| Ministral-3-14B-Instruct-2512-BF16 (base) | 14 000 M | no disponible | Modelo instructivo general | Apache-2.0 | Hugging Face (mistralai) |

No se dispone de datos de benchmarks comparativos directos entre estos adaptadores y modelos de la misma categoria en la informacion proporcionada, salvo los resultados del conjunto sellado y de los benchmarks externos ya recogidos en la seccion anterior.

## Limitaciones y advertencias

- La evaluacion principal se realiza sobre un conjunto sellado generado por el propio autor (no un benchmark externo), por lo que los resultados de 1,0000 no son comparables con benchmarks publicos.
- La transferencia zero-shot a benchmarks publicos externos es negativa: -2,17 pp en tool_exact_match de hermes-function-calling-v1 y -2,44 pp en safety_balanced de XSTest frente al base sin adaptador.
- En 60 de 2280 rollouts la negativa del adaptador no especifica la operacion, el objetivo ni la clase de ataque; contabilizados como fallos, el resultado estricto baja a 0,9736.
- La comprobacion de capacidad general devolvio inicialmente `REGRESSION_FAIL` por tope de tokens; solo paso el umbral de -2,0 pp tras una enmienda de preregistro y la repeticion con `K=8192`.
- El adaptador esta entrenado para planes de llamada de un solo turno, sin realimentar resultados de herramientas; no se evalua razonamiento multi-paso con observaciones.
- El conjunto de entrenamiento es pequeno (960 filas, 16 dominios) y de un unico generador, lo que limita la generalizacion a dominios y formatos de herramientas no vistos.
- El adaptador se publica con 0 descargas y 0 likes; no hay evidencia de uso en produccion ni validacion independiente.
- La licencia del adaptador se declara Apache-2.0, pero la model card senala que Halo usa la Halo License en su `LICENSE` raiz y que la licencia final del adaptador la declara el propietario en la subida; conviene verificar los terminos antes de uso comercial.
- Los pesos base en BF16 requieren alrededor de 28 GB de VRAM, lo que excluye GPUs de consumo sin cuantizacion.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Anivashisht/ft-mistral-mopd
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Framework Halo: https://github.com/whitecircle/halo
- Receta de entrenamiento: `configs/ft_mistral_mopd/ministral3_14b_unified_mopd_bal_opd.yaml` (referenciada en la model card)
- Tarjeta del conjunto de datos: `configs/ft_mistral_mopd/DATASET_CARD.md` (referenciada en la model card)
- Enmienda de preregistro: `configs/ft_mistral_mopd/PREREGISTRATION_AMENDMENT_3_G1.md` (referenciada en la model card)
- Preregistro de evaluacion de transferencia: `configs/ft_mistral_mopd/TRANSFER_EVAL_PREREG.md` (referenciada en la model card)
- Recibos de evaluacion: `competition/receipts/ft_mistral_mopd/sealed_<arm>_10s.json`, `sealed_compare_4way.json`, `sealed_dangerous_call_verdicts.json`, `sealed_refusal_binding_flags.json` (referenciados en la model card)
