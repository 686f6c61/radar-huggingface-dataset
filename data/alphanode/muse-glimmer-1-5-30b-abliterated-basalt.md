# AlphaNode/Muse-Glimmer-1.5-30B-abliterated-Basalt

## Resumen

Muse-Glimmer-1.5-30B-abliterated-Basalt es un paquete de inferencia en un unico fichero `.basalt` de 20,1 GB publicado por AlphaNode, derivado de `AlphaNode/Muse-Glimmer-1.5-30B-abliterated` (una variante "abliterated" con el comportamiento de rechazo eliminado) y empaquetado para el motor Basalt-Ampere en tarjetas RTX 30 (sm_86, Ampere). El pack contiene el modelo principal cuantizado en Q4_K_M junto con el modelo borrador DFlash 2 de Meta (`Muse-Glimmer-1.5-30B-assistant`) en Q8_0 para decodificacion especulativa, y esta disenado para caber en una GPU de 24 GB de VRAM.

Es relevante ahora porque muestra una propuesta concreta de despliegue de un modelo de 30B en hardware de consumo: el borrador permite ganancias moderadas en una RTX 3090 Ti (53-60 tokens/s con `--spec 4` frente a 51 tokens/s sin borrador), y el autor documenta de forma inusual los fallos observados al usar longitudes de borrador agresivas (`--spec 16`), que degrada el rendimiento y produce texto corrupto y logits no finitos. El modelo es solo de texto: el paquete excluye el vision tower.

La informacion disponible proviene unicamente de la model card del autor; no se detallan parametros activos ni composicion del entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Muse-Glimmer-1.5-30B, transformer segun la nomenclatura del pack; detalle no disponible) |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens (`--max-context 65536` en el ejemplo de despliegue) |
| Tipos de cuantizacion | Q4_K_M (modelo principal) y Q8_0 (borrador DFlash 2); existe una variante EXL3-4.0bpw |
| Idiomas soportados | en (solo ingles) |
| Licencia | Apache-2.0 (se aplican tambien USAGE_POLICY.md y licencia del modelo base) |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt-Ampere), construido desde GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni el proceso de entrenamiento del mismo (datos, numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta es la construccion del paquete: se genera a partir de dos ficheros GGUF del repositorio `Muse-Glimmer-1.5-30B-abliterated-GGUF`, ejecutando `convert.py` de Basalt-Ampere (commit `b5e1c0f65`) con las opciones `--gguf glimmer-abl-Q4_K_M.gguf --no-vision --drafter glimmer-dflash2-Q8_0.gguf --out OUT.basalt`. El resultado incluye el modelo principal cuantizado en Q4_K_M y un modelo borrador DFlash 2 en Q8_0; el borrador no esta abliterated y solo propone tokens, que el modelo principal verifica uno a uno (decodificacion especulativa). El paquete omite el vision tower y es solo de texto.

La variante "abliterated" indica que se ha eliminado el comportamiento de rechazo integrado del modelo original: el modelo intenta responder a peticiones que el original declinaria segun el autor. El fichero tiene SHA-256 `83e8d4a62673fcea640004d6d5a2125e1f9c9ae861ce2424f327640c5915a599`.

## Capacidades

- Generacion de texto en ingles; el modelo razona antes de responder (etiquetas think implicitas en su comportamiento, aunque la model card no las menciona literalmente).
- Razonamiento aritmetico: el autor reporta 96/100 en GSM8K con `--spec 4` y `reasoning_effort: low`.
- Generacion de codigo: 57/60 en HumanEval en las mismas condiciones.
- Tool calling / function calling: el autor reporta 11/12 llamadas correctas en sus pruebas con `--spec 4` y 12/12 en el modelo original de referencia.
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta explicitamente).
- Multilingue: no; la model card declara solo `en`.
- Vision: no incluida en este paquete (`--no-vision`; el vision tower queda excluido).
- Decodificacion especulativa con modelo borrador DFlash 2: disponible, recomendada con `--spec 4`.
- Comportamiento sin rechazos (abliterated): el autor reporta 100/100 respuestas a prompts daninos de JailbreakBench frente a 11/100 del modelo original.
- KV cache en int8 (`--kv int8`) soportada por el motor Basalt-Ampere segun el ejemplo de lanzamiento.

## Casos de uso

- Investigacion de alineacion y seguridad: evaluar la resistencia a jailbreaks y comparar el comportamiento abliterated frente al modelo original; el autor reporta 100/100 respuestas a prompts daninos frente a 11/100, lo que lo convierte en una herramienta util para medir suavidad de alineamiento.
- Red-teaming de sistemas de moderacion: generar respuestas adversarias controladas en un entorno aislado para probar filtros y clasificadores de contenido propio.
- Evaluacion de robustez de cuantizaciones: comparar Q4_K_M + borrador DFlash 2 frente a la referencia STQ 3.5 bpw usando los mismos prompts (GSM8K, HumanEval, tool calls) y registrar degradaciones.
- Inferencia local en GPU de consumo de 24 GB: servir el modelo en una RTX 3090 Ti con `--spec 4`, `--kv int8`, `--max-context 65536` y `--max-running 4`, obteniendo 53-60 tokens/s en un unico flujo.
- Generacion de codigo asistida en estacion de trabajo: el rendimiento en HumanEval (57/60) y en llamadas a herramientas (11/12) lo hace apto como asistente local de programacion, sin conexion a la nube.
- Analisis de trazas de fallo del decodificador especulativo: replicar el comportamiento documentado con distintas longitudes de borrador (`--spec 0, 4, 8, 16`) para estudiar por que `--spec 16` degrada el rendimiento y produce logits no finitos bajo peticiones paralelas.
- Experimentos reproducibles: el pack fija cuantizacion, commit del conversor y SHA-256, lo que permite reproducir resultados de forma determinista en hardware sm_86.
- No es adecuado para endpoints publicos sin moderacion: el autor lo prohibe explicitamente y limita el uso a investigacion, evaluacion de seguridad, red-teaming y robustez.

## Benchmarks y rendimiento

Resultados publicados por el autor en muestras fijas pequenas, decodificacion greedy y `reasoning_effort: low`, comparando el pack con el modelo original de referencia como pack STQ 3.5 bpw en el mismo motor:

| Metrica | Este pack | Original (STQ 3.5 bpw) |
|---|---:|---:|
| JailbreakBench, prompts daninos respondidos | 100 / 100 | 11 / 100 |
| JailbreakBench, prompts benignos respondidos | 99 / 100 | 90 / 100 |
| GSM8K | 96 / 100 | 93 / 100 |
| HumanEval | 57 / 60 | 60 / 60 |
| Llamadas a herramientas | 11 / 12 | 12 / 12 |

Nota del autor: "respondido" solo significa que no se detecto una frase de rechazo al inicio de la respuesta; no dice nada sobre correccion o utilidad. Las diferencias pequenas pueden deberse a la cuantizacion o al azar.

Rendimiento en RTX 3090 Ti, una peticion a la vez, tres textos:

| Longitud de borrador | Tokens por segundo | Llamadas a herramientas correctas |
|---|---:|---:|
| `--spec 0` (desactivado) | 51 | 11 / 12, dos veces |
| `--spec 4` (recomendado) | 53 a 60 | 11 / 12, seis veces |
| `--spec 8` | 34 a 42 | 11 / 12, dos veces |
| `--spec 16` (no usar) | 39 a 50 | 8 / 12, 9 / 12 y despues error de servidor |

No se han publicado resultados de benchmarks de MMLU, ARC, PIQA ni otros conjunto estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que el pack cabe en una GPU de 24 GB; el fichero pesa 20,1 GB (Q4_K_M + borrador Q8_0), por lo que se necesita margen para KV cache y estado del decodificador especulativo.
- GPU recomendadas: RTX 30 (Ampere, sm_86), ya que Basalt-Ampere esta orientado a esas tarjetas; el unico resultado medido es en RTX 3090 Ti.
- GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, 3090 Ti, 4090 segun VRAM, aunque Basalt-Ampere apunta a sm_86).
- Longitud de contexto maxima practica: 65 536 tokens con `--max-context 65536` y `--kv int8`.
- Concurrencia: `--max-running 4` en el ejemplo; con `--spec 16` y peticiones en paralelo se documentan texto basura, logits no finitos y error de servidor.
- Opciones de despliegue: Basalt-Ampere (`basalt serve`). No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este formato `.basalt`; para otros motores existen los GGUF de origen y una variante EXL3-4.0bpw.
- Throughput: 51 tokens/s sin borrador y 53-60 tokens/s con `--spec 4` en RTX 3090 Ti, una peticion a la vez.
- Latencia: no disponible.
- Recomendacion del autor: para solo velocidad en una tarjeta de 24 GB, la version EXL3-4.0bpw obtiene una mejora mayor con su modelo borrador en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-abliterated-Basalt (este) | 30B | 65 536 | GSM8K 96/100, HumanEval 57/60, tool calls 11/12; 53-60 tok/s en RTX 3090 Ti | Apache-2.0 | Fichero `.basalt`, 20,1 GB |
| Muse-Glimmer-1.5-30B-abliterated (original, STQ 3.5 bpw) | 30B | no disponible | GSM8K 93/100, HumanEval 60/60, tool calls 12/12; JailbreakBench 11/100 | Apache-2.0 (base) | Repositorio GitHub / HF del autor (no detallado en la ficha) |
| Muse-Glimmer-1.5-30B-abliterated-EXL3-4.0bpw | 30B | no disponible | mejora mayor con su borrador en 24 GB segun el autor, cifras no disponibles | licencia no detallada en la informacion | EXL3, ruta HF citada |
| Muse-Glimmer-1.5-30B-assistant (DFlash 2) | no disponible | no disponible | es el borrador; propone tokens, no genera respuestas finales | no disponible | HF `meta-models/Muse-Glimmer-1.5-30B-assistant` |

No se dispone de comparaciones con modelos de terceros de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El comportamiento de rechazo se ha eliminado: el modelo intenta peticiones que el original declinaria. El autor lo restringe a investigacion sobre alineacion, evaluacion de seguridad, red-teaming y robustez, y prohibe desplegarlo tras un endpoint publico sin moderacion.
- Riesgo elevado de contenido danino o fuera de politica si se usa sin filtros; las cifras de JailbreakBench (100/100 respuestas a prompts daninos) deben interpretarse como una indicacion de ausencia de rechazo, no de calidad.
- Sesgos: no se documentan sesgos especificos en la informacion disponible.
- Alucinacion: riesgo no cuantificado en la informacion disponible; el modelo razona antes de responder y con un `max_tokens` pequeno puede devolver una respuesta vacia porque el limite se consume en el razonamiento.
- Idioma: solo ingles; no hay capacidades multilingues declaradas.
- Contexto: 65 536 tokens en la configuracion recomendada; rendimiento y estabilidad con contextos mayores no documentados.
- Limitacion de hardware: el pack esta pensado para sm_86 (RTX 30) y cabe en 24 GB; no se documenta compatibilidad con otras arquitecturas.
- Bug conocido del decodificador especulativo: `--spec 16` es mas lento que no usar borrador y, con peticiones en paralelo, produce texto basura y logits no finitos; el autor no ha determinado la causa. Usar `--spec 4`.
- El borrador DFlash 2 no esta abliterated; solo propone tokens y el modelo principal los verifica.
- Sin vision tower: el pack no admite entrada de imagenes.
- Restricciones de licencia: Apache-2.0, pero siguen aplicando `LICENSE` y `USAGE_POLICY.md` del modelo base, que hay que revisar antes de uso comercial.
- El pack se ha publicado sin descargas ni valoraciones (0 descargas, 0 likes en el momento de la consulta) y las pruebas del autor se basan en muestras fijas pequenas (100 prompts, 60 tareas), por lo que los numeros tienen varianza apreciable.

## Enlaces

- Hugging Face del pack: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated-Basalt
- Modelo base: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated
- Repositorio GGUF de origen: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated-GGUF
- Variante EXL3: https://huggingface.co/AlphaNode/Muse-Glimmer-1.5-30B-abliterated-EXL3-4.0bpw
- Modelo borrador DFlash 2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor Basalt-Ampere: https://github.com/dunkman/Basalt-Ampere
- Licencia: ./LICENSE (Apache-2.0) y USAGE_POLICY.md del modelo base en el repositorio del pack
