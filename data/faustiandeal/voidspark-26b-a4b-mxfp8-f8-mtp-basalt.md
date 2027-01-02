# FaustianDeal/Voidspark-26B-A4B-MXFP8-F8-MTP-Basalt

## Resumen

Voidspark-26B-A4B-MXFP8-F8-MTP-Basalt es una cuantizacion y conversion de formato de runtime del modelo armstrong64/Voidspark-26B-A4B, un merge derivado de la familia Gemma 4 de Google (26B A4B), empaquetada en un unico archivo autoconcontenido de Basalt de 29,84 GB. Lo desarrolla el usuario FaustianDeal y no anade ningun fine-tune nuevo: su valor esta en exponer el modelo en precision MXFP8 (expertos en capas 0-29) con un formato F8 estandar y en integrar el asistente oficial google/gemma-4-26B-A4B-it-assistant (71 tensores) para decodificacion especulativa nativa.

La arquitectura subyacente es de tipo MoE con aproximadamente 26B de parametros totales y 4B activos por token, con soporte multimodal de entrada imagen-texto. El paquete incluye tokenizer, plantilla de chat, proyeccion de vision, cabeza de salida sin atar y drafter, de modo que no requiere componentes externos para servir.

Es relevante ahora porque demuestra un caso practico de codificacion MXFP8 optimizada para GPUs Blackwell combinada con decodificacion especulativa (MTP): las mediciones del autor sobre una RTX PRO 6000 Blackwell pasan de una mediana de 250 tokens/s sin drafting a 358 tokens/s con `--spec 4` o `--spec 8`, manteniendo identicas las cinco generaciones evaluadas. Ademas, el modelo apunta explicitamente a roleplay, escritura creativa y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Gemma 4 26B A4B (transformer con mezcla de expertos), multimodal imagen-texto |
| Parametros totales | ~26B (segun nombre del modelo y base) |
| Parametros activos | ~4B (segun nombre del modelo y base) |
| Longitud de contexto | No fijada por el modelo en la informacion disponible; la configuracion de ejemplo usa 16.384 tokens y un smoke test de produccion llego a 120K por slot |
| Tipos de cuantizacion | MXFP8 (expertos en capas 0-29) y formato F8 estandar del convertidor Basalt |
| Idiomas soportados | no disponible |
| Licencia | other (upstream-terms, ver NOTICE.md) |
| Formato de pesos | Basalt (archivo unico .basalt), no GGUF ni checkpoint de Transformers |
| Tamano del repositorio | 29,8 GB (archivo unico de 29,84 GB / 27,80 GiB) |
| Libreria | Basalt v0.11.0 |
| Modelos base | armstrong64/Voidspark-26B-A4B y google/gemma-4-26B-A4B-it-assistant |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado ni afinado en esta ficha: es una conversion de cuantizacion y de formato de runtime. El punto de partida es el merge Voidspark-26B-A4B de armstrong64 (revision 62e09f5bceecdda51095af83614f743fc1093a1c), que a su vez se apoya en la familia Gemma 4 26B A4B de Google, una arquitectura MoE de ~26B parametros totales y ~4B activos por token con capacidad multimodal. Sobre los expertos de las capas 0-29 se aplica cuantizacion MXFP8 y el formato F8 estandar del convertidor de Basalt (revision 6ae1653385908b137dac1141dbb6c9d424832596); la cabeza de salida sin atar se conserva en formato separado.

La innovacion tecnica destacada es la integracion del asistente oficial google/gemma-4-26B-A4B-it-assistant (revision 6e5aaaf4c42b98394530b8fda2e95cadd65c151c) como drafter dentro del propio paquete, habilitando decodificacion especulativa con ventana de verificacion adaptativa hasta el limite configurado. Todos los tensores del paquete original se verificaron por checksum y sus datos y metadatos coinciden byte a byte. El paquete incluye tokenizer, plantilla de chat, proyeccion de vision y drafter, por lo que es autoconcontenido. No hay informacion disponible sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto con enfasis declarado en roleplay y escritura creativa.
- Generacion de codigo y de salida estructurada (el autor recomienda `--spec 8` para codigo).
- Entrada multimodal imagen-texto (pipeline image-text-to-text, con proyeccion de vision incluida en el paquete).
- Decodificacion especulativa integrada mediante drafter (multi-token prediction) con ventana de verificacion adaptativa; modos `--spec 0`, `--spec 4` y `--spec 8`.
- Servicio multi-slot: probado con 8 slots simultaneos y contextos de 120K por slot en FP16 KV.
- Gestion de KV cache en FP16 (`--kv fp16`) y control de contexto maximo y de requests concurrentes via CLI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y razonamiento agente multi-paso: no documentados en la informacion disponible.

## Casos de uso

- Roleplay y compania conversacional: el autor configura `--spec 4` como recomendado para roleplay, con hasta 315 tokens/s medidos en la tarea de roleplay frente a 244 tokens/s sin drafting, lo que reduce la latencia percibida en turnos largos.
- Escritura creativa y generacion de prosa: las mediciones muestran 307 tokens/s con `--spec 4` frente a 189 sin drafting en tarea de prosa; el modo `--spec 0` permite desactivar el drafting si se prioriza otra relacion de uso.
- Asistencia de programacion en local: en la tarea de codigo se alcanzan 504 tokens/s con `--spec 8`; el modelo puede servir como backend de autocompletado o generacion de parches dentro de un editor o pipeline interno.
- Explicaciones tecnicas y documentacion: la tarea "Technical" rinde 358 tokens/s con `--spec 4` y `--spec 8`, adecuada para resumir documentacion o comentar codigo en flujos interactivos.
- Generacion de salida estructurada (JSON, plantillas): la tarea "Structured output" llega a 379-382 tokens/s con drafting, util para extraccion de datos de facturas, tickets o informes con validacion posterior.
- Servicio de produccion multi-usuario: el smoke test con 8 slots, 120K de contexto FP16 por slot y `--spec 4` completo 6.144 tokens generados en 11,2 segundos (~551 tokens/s agregados) sin preemptions, lo que lo hace viable para un endpoint interno de alta concurrencia sobre una unica GPU Blackwell.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text con proyeccion de vision incluida, puede describir o responder sobre capturas, documentos escaneados o ilustraciones dentro de la misma ventana conversacional.

## Benchmarks y rendimiento

Unicos datos publicados: cinco generaciones greedy emparejadas de 768 tokens (un slot, 16K KV en FP16, vision desactivada, semilla fija) en una RTX PRO 6000 Blackwell 96 GB. Throughput de decodificacion en streaming, tokens/s:

| Tarea | Spec 0 | Spec 4 | Spec 8 |
|---|---:|---:|---:|
| Prosa | 189 | 307 | 287 |
| Roleplay | 244 | 315 | 304 |
| Codigo | 256 | 473 | 504 |
| Tecnico | 257 | 358 | 358 |
| Salida estructurada | 250 | 379 | 382 |
| **Mediana** | **250** | **358** | **358** |

Tasa de aceptacion del drafting: 65,2 % con `--spec 4` y 65,8 % con `--spec 8`. Los cinco textos generados fueron identicos en los tres modos. Prueba de humo de produccion con 8 slots, 120K de contexto FP16 por slot y `--spec 4`: 6.144 tokens generados en 11,2 s (~551 tokens/s agregados), 50,5 % de aceptacion de draft, sin preemptions y con las ocho peticiones completadas.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra del autor; el archivo de pesos ocupa 29,84 GB (27,80 GiB) y el repo completo 29,8 GB, por lo que el peso de los parametros ya exige del orden de 30 GB, a lo que se suman el drafter, la proyeccion de vision y la KV cache.
- KV cache: 16K en FP16 por slot en la configuracion de ejemplo; el smoke test uso 120K por slot con 8 slots, lo que implica una huella de memoria muy superior.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB es la unica plataforma sobre la que el autor ha probado el paquete (en Windows). No hay datos sobre otras GPU.
- Cabe en consumer GPU: no disponible; no se documentan pruebas en RTX 4090, 5090 u otras tarjetas de consumo.
- Opciones de despliegue: Basalt v0.11.0 (`basalt serve ... --spec 4 --kv fp16 --max-context 16384 --max-running 1`). Al ser un formato propietario `.basalt`, no es directamente compatible con GGUF, llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible.
- Latencia y throughput: mediana de 250 tokens/s (spec 0), 358 tokens/s (spec 4 y spec 8) en un slot en la RTX PRO 6000 Blackwell; hasta 504 tokens/s en codigo con spec 8 y ~551 tokens/s agregados en el test de 8 slots.

## Comparativa con modelos similares

No hay datos comparativos publicados en la informacion disponible frente a otras alternativas de la misma categoria. La tabla siguiente recoge solo los datos verificables del propio paquete y de sus modelos base/inspiradores:

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Voidspark-26B-A4B-MXFP8-F8-MTP-Basalt | ~26B totales / ~4B activos (MoE) | configurable; ejemplo 16K, test hasta 120K | Basalt (MXFP8 + F8) | other (upstream-terms) | mediana 358 tok/s (spec 4/8) en RTX PRO 6000 Blackwell |
| armstrong64/Voidspark-26B-A4B | ~26B totales / ~4B activos (MoE) | no disponible | checkpoint original (no especificado) | no disponible | no disponible |
| google/gemma-4-26B-A4B-it-assistant | drafter/asistente del base | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantizacion y conversion de formato, no un fine-tune nuevo: cualquier limitacion del merge armstrong64/Voidspark-26B-A4B y de la familia Gemma 4 se hereda integra.
- Licencia "other" con terminos upstream (upstream-terms): es obligatorio revisar NOTICE.md y las licencias de los repositorios de origen antes de cualquier uso comercial; no se puede asumir uso comercial libre.
- El paquete es exclusivo del runtime Basalt: no se puede cargar en vLLM, llama.cpp, Ollama, TGI ni en un checkpoint de Transformers sin reconversion.
- El rendimiento publicado corresponde a una sola GPU (RTX PRO 6000 Blackwell, 96 GB) y a un entorno Windows con Basalt v0.99.0; las cifras pueden no trasladarse a otras GPU o versiones del runtime.
- Los benchmarks publicados miden throughput, no calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares.
- La prueba de rendimiento se ejecuto compartiendo la GPU con otro modelo en vivo y dos muestras registraron trafico publico de peticiones, segun el propio autor; ademas no es una comparativa A/B de concurrencia.
- El throughput multi-stream es dependiente de la carga; el smoke test de 8 slots no constituye una comparacion formal.
- La identidad de los textos entre modos spec se verifico en cinco generaciones greedy con semilla fija, pero no se garantiza en todos los modos de muestreo o runtimes.
- Riesgo de alucinacion, sesgos y cobertura idiomatica: no documentados en la informacion disponible.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, sin senales de comunidad ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FaustianDeal/Voidspark-26B-A4B-MXFP8-F8-MTP-Basalt
- Modelo base (merge): https://huggingface.co/armstrong64/Voidspark-26B-A4B
- Revision del modelo base: https://huggingface.co/armstrong64/Voidspark-26B-A4B/tree/62e09f5bceecdda51095af83614f743fc1093a1c
- Asistente oficial para speculative decoding: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Revision del asistente: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant/tree/6e5aaaf4c42b98394530b8fda2e95cadd65c151c
- Aviso legal y licencias: https://huggingface.co/FaustianDeal/Voidspark-26B-A4B-MXFP8-F8-MTP-Basalt/blob/main/NOTICE.md
- Runtime Basalt: https://github.com/jesdga95/basalt
