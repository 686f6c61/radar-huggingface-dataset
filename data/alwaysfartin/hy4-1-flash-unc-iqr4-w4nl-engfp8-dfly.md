# AlwaysFartin/Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly

## Resumen
Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly es un checkpoint cuantizado del modelo Tencent Hy4.1-flash, un VLM MoE de 220.000 millones de parametros totales y unos 12.000 millones activos, derivado de la variante "abliterated" de mazinb. El autor, AlwaysFartin, lo empaqueta en el contenedor propietario de Radiance (`.rad`) con el objetivo de que el modelo completo, texto y vision, arranque y sirva en una unica GPU de consumo de 16 GiB (medido en una AMD RX 907 XT, gfx1201) apoyandose en unos 105 GiB de RAM de host.

La relevancia de esta ficha es de tipo practico e infraestructural: demuestra una receta concreta de cuantizacion por capas (expertos en u4 trellis y w4nl, atencion en i8 GPTQ, tablas de engram en fp8_e4m3, vision tower en bf16) con ventana completa de 262.144 tokens y un plugin de compatibilidad de decodificacion especulativa DFly que corrige incompatibilidades de forma del drafter introducidas por el finetune abliterated. No es un modelo nuevo de laboratorio, sino un artefacto de despliegue reproducible con numeros medidos de throughput, VRAM y tiempos de arranque.

Su utilidad publica es doble: por un lado, permite ejecutar un VLM de 220 B con vision y contexto largo en hardware no directo (16 GiB); por otro, documenta de forma exhaustiva los obstaculos reales del pipeline (pool de host no paginable, plugin de arquitectura, constantes de engram en tiempo de declaracion). El repo ocupa 153,8 GB, tiene 0 descargas y 0 likes en el momento de redactar, y fue creado el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con capa de atencion y compartida (`hc_attn_layer`), torre de vision y modulos DFly de correccion oculta; base Tencent Hy4.1-flash |
| Parametros totales | 220 B |
| Parametros activos | ~12 B (MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados gate_up: u4 trellis (reutilizado); expertos enrutados down: w4nl; atencion, expertos compartidos y tronco: i8 GPTQ sin calibrar; tablas de engram: rtn fp8_e4m3; LM head y embeddings: i8; drafter DFly: i8; torre de vision: bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | tencent-hy-license (`license: other`) |
| Formato de pesos | Contenedor Radiance `.rad` (fichero `Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly-T2.rad`, 141,66 GiB, 43.649 tensores); derivado de safetensors del finetune |
| Tamano del repo | 153,8 GB |
| Libreria | radiance (>= 2.13 con plugin DFly-compat) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer de mezcla de expertos (MoE) de 220 B con aproximadamente 12 B de parametros activos, equipado con torre de vision y un modulo de decodificacion especulativa DFly que incluye una cabeza de confianza y modulos de correccion oculta. El finetune de origen (mazinb/Hy4.1-flash-Abliterated) modifica unicamente la ruta de atencion en las capas 0 a 42 (`model.layers.*.{self_attn,hc_attn_layer}`), de modo que la superficie de edicion del abliterated corresponde a 642 tensores de atencion; el resto del plano de expertos procede intacto del donante `wimmmm/Hy4.1-flash-Radiance` mediante `rad-convert --reuse`. Este checkpoint se reconstruye ex novo: el autor no reubica el modelo, sino que reempaqueta las capas por cuantizacion y aplica scripts de build propios.

Dos decisiones tecnicas son destacables. Primera, la requantizacion selectiva: los expertos enrutados se copian a nivel de byte desde el donante, mientras que los tensores de atencion se requantizan desde la fuente editada por mazinb, de forma que el efecto "uncensored" sobrevive al proceso de cuantizacion. Segunda, la gestion del conflicto con el drafter: el checkpoint post-edicion trae una cabeza `[1,3200]` en lugar de la `[1,3072]` que exige `hyv4flash.so` en Radiance 2.13, por lo que se requiere un plugin DFly-compat (fuente en `codeberg.org/fixnum/radiance` @ `e2ec056ef5cc`) parcheado para leer variables de entorno `RADIANCE_ENGRAM_*` como respaldo en tiempo de declaracion.

Sobre los datos de entrenamiento no se aporta informacion: no hay numero de tokens, composicion del dataset ni detalle de RLHF o DPO en el material disponible. Si se documenta que el proceso de build incluye un script (`hy41-strip.py`) que elimina 91 tensores de tronco `dfly_layers.*` del shard 132, y un generador/empacador de constantes hash de engram (`hy41-engram-gen.py`, `hy41-engram-pack.py`).

## Capacidades
- Generacion de texto en ventana larga de hasta 262.144 tokens, con KV cache medida en 2,19 GiB.
- Razonamiento: el modelo razona por defecto (modo thinking activado de serie); la plantilla de chat incrustada ignora `enable_thinking: false` a nivel de servidor, por lo que debe controlarse por peticion.
- Vision: torre de vision incluida en bf16 (333 pesos `v.*`, 0,87 GiB), con hasta 16.384 parches de imagen (`mm-max-patches`). Reconocimiento de hechos plantados medido 6/6; el encoder no se reejecuta en turnos de seguimiento.
- Procesamiento multimodal con `HYV4FlashProcessor` y plantilla de chat incrustada de 17.234 bytes.
- MoE con ~12 B de parametros activos, lo que permite throughput de usuario final en una GPU de 16 GiB (23,7-24,2 t/s con imagenes, 23,1 t/s solo texto).
- Decodificacion especulativa DFly empaquetada (tasa de aceptacion medida 0,47) pero desactivada por defecto.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no disponible como capacidad declarada; se menciona reanudacion de trafico repetido/agente desde checkpoint (`checkpoint-interval: 4096`) con 0,36 s hasta el primer token.
- Idiomas soportados: no disponible.

## Casos de uso
- Asistente con documentos largos en una sola GPU de consumo: la ventana de 262.144 tokens con KV de 2,19 GiB permite cargar libros tecnicos, expedientes o bases de codigo en memoria de contexto sin troceado, manteniendo el modelo completo en una RX 907 XT de 16 GiB y ~105 GiB de RAM de host.
- Analisis de imagenes con seguimiento conversacional: el encoder de vision se ejecuta una sola vez por imagen y las preguntas posteriores no repiten el coste de vision; adecuado para inspeccion de diagramas, capturas de interfaz o documentos escaneados.
- Investigacion de seguridad y robustez (red-teaming): al ser una variante abliterated con 0 restricciones de rechazo en las capas de atencion editadas, sirve para estudiar comportamiento sin censura frente a la version base; debe evaluarse con las cautelas que se indican mas abajo.
- Despliegue efimero y experimentacion en hardware no directo (sin A100/H100): el diseno permite arrancar en 30-50 s con VRAM pico de 16,95/17,10 GiB, util para demos, pruebas de integracion o prototipos en estaciones con RX 907 XT.
- Trabajo sobre codigo y tareas tecnicas de contexto largo: con 262.144 tokens se pueden pasar repositorios completos y mantener la conversacion sin recisiones de ventana; el throughput de ~24 t/s hace viable el uso interactivo, no por lotes masivos.
- Sistemas de resume o extraccion sobre trafico repetido: la reanudacion desde checkpoint (0,36 s hasta el primer token) encaja en pipelines que reenvian la misma estructura de prompt con cambios menores (p. ej. informes periodicos, clasificacion de correos con plantilla fija).
- Vision aplicada a verificacion documental: deteccion y lectura de hechos plantados en imagenes (6/6 en la prueba del autor) como preproceso de extraccion antes de consultar el contexto textual largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas medidas publicadas son de rendimiento de inferencia en una AMD RX 907 XT sola en tarjeta:

| Metrica | Valor medido |
|---|---|
| Decodificacion (con imagenes) | 23,7-24,2 t/s |
| Decodificacion (solo texto) | 23,1 t/s |
| Prefill en frio | 1,4-2,1k t/s |
| Tiempo hasta primer token tras checkpoint | 0,36 s |
| Arranque | 30-50 s |
| Ventana servida | 262.144 tokens, KV 2,19 GiB |
| VRAM pico | ~16,95 / 17,10 GiB en arranque |
| Vision | reconocimiento de hechos plantados 6/6; encoder sin reejecucion en seguimientos |
| Lectura de arranque desde NVMe | ~65 GiB a ~4,5 GB/s |
| Plano de expertos | 73,5 GiB, debe cubrirse con pool de host fijado |

## Requisitos de hardware
- VRAM: 16 GiB. Medido en AMD RX 907 XT (gfx1201), con pico de 16,95/17,10 GiB en arranque. Cualquier tarjeta de 16 GiB soportada por Radiance deberia seguir la misma politica de arranque.
- RAM de host: ~105 GiB (configuracion probada con `host-pool-mib: 108544` y `host-headroom-mib: 2048` en una maquina de 124 GiB). El plano de expertos ocupa 73,5 GiB y no puede usar el nivel de fichero; el motor rechaza el arranque si no puede fijar la memoria, por lo que en maquinas menores hay que recortar el pool, no la ventana.
- Almacenamiento: NVMe imprescindible; las tablas de engram (60,24 GiB) se transmiten desde el modelo y el arranque lee ~65 GiB a ~4,5 GB/s.
- Colocacion de la torre de vision: en RAM (`vision-tower-placement: ram`), reservando 890 MiB fijados de host sin tocar el KV.
- Motor: Radiance >= 2.13 con el plugin DFly-compat; la imagen oficial `radiance:latest` tal cual no carga este checkpoint. El binario precompilado `plugin/hyv4flash.so` (sha256 prefijo `ffce2d8037b8d538`) va en `/opt/radiance/share/radiance/architectures/hyv4flash.so` o se recompila con `build/hy41-plugin.sh`.
- Ajustes probados: `num-speculative-tokens: 0` (el drafter reduce a la mitad la velocidad de decodificacion con tasa de aceptacion 0,47), `mm-max-patches: 16384`, `max-num-batched-tokens: 2048`, `checkpoint-interval: 4096`.
- Opciones alternativas de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; este artefacto depende exclusivamente del runtime Radiance.
- No cabe en GPU de consumo de 8, 12 ni 16 GiB sin el esquema de niveles de Radiance descrito; en consumer GPU la unica referencia medida es la RX 907 XT de 16 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion / formato | Licencia | Rendimiento / notas |
|---|---|---|---|---|---|---|
| AlwaysFartin/Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly (este) | 220 B | ~12 B | 262.144 | `.rad` con u4 trellis, w4nl, i8 GPTQ, fp8_e4m3, bf16 (vision) | tencent-hy-license | 23,7-24,2 t/s en RX 907 XT; requiere plugin DFly-compat y ~105 GiB de host |
| mazinb/Hy4.1-flash-Abliterated | 220 B | ~12 B | 262.144 (segun base) | safetensors (410 GiB) | licencia del base (no detallada en la informacion) | Checkpoint fuente del finetune abliterated; no apto para 16 GiB sin cuantizar |
| wimmmm/Hy4.1-flash-Radiance | 220 B | ~12 B | no disponible | `.rad` (205 GiB), donante del plano de expertos | no disponible | Donante upstream del plano de expertos; no incluye la edicion abliterated ni el empaquetado para 16 GiB |
| tencent/Hy4.1-flash | 220 B | ~12 B | no disponible | no disponible | tencent-hy-license | Modelo base oficial; sin modificaciones abliterated |

## Limitaciones y advertencias
- Licencia: `tencent-hy-license` (marcada como `other`), heredera de las condiciones del base. No se han detallado en la informacion disponible las restricciones comerciales, por lo que deben revisarse en el enlace oficial antes de cualquier uso en produccion.
- Los modelos "abliterated" eliminan mecanismos de rechazo en la ruta de atencion; son inadecuados para productos orientados al usuario sin una capa adicional de moderacion y filtrado, y pueden amplificar sesgos y contenido sensible.
- Riesgo de alucinacion: no hay datos de evaluacion publicados sobre tasas de alucinacion con cuantizacion mixta; los expertos en u4/w4nl e i8 GPTQ sin calibrar pueden degradar ligeramente la fidelidad frente al base en bf16.
- Diagnostico particular en este checkpoint: el modo thinking esta activo por defecto y la plantilla incrustada ignora `enable_thinking: false` a nivel de servidor; es obligatorio pasar `chat_template_kwargs` por peticion o `content` permanecera vacio hasta la fase de respuesta.
- La decodificacion especulativa DFly esta presente pero degrada el rendimiento (tasa de aceptacion 0,47, reduce la velocidad a la mitad); no debe activarse sin re-medir.
- Dependencia fragil de engine: hace falta Radiance >= 2.13, un plugin DFly-compat compilado desde fuente y un parche de variables de entorno `RADIANCE_ENGRAM_*`; sin ello el checkpoint no declara, y sin fijar 73,5 GiB de pool de host, el motor rechaza el arranque.
- Compatibilidad de hardware limitada: la unica validacion medida es AMD RX 907 XT (gfx1201); no hay garantia de comportamiento equivalente en otras GPU de 16 GiB.
- Repo practicamente sin traccion (0 descargas, 0 likes) y pesos de 153,8 GB que conviene verificar por hash; el propio autor advierte de que, tras el script de extraccion, las comprobaciones de hash contra Hugging Face ya no coinciden.
- Idiomas soportados no disponibles; no hay evaluacion multilingue publicada para esta cuantizacion concreta.

## Enlaces
- Hugging Face (este checkpoint): https://huggingface.co/AlwaysFartin/Hy4.1-Flash-Unc-IQR4-W4NL-ENGFP8-DFly
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Finetune abliterated de origen: https://huggingface.co/mazinb/Hy4.1-flash-Abliterated
- Donante del plano de expertos: https://huggingface.co/wimmmm/Hy4.1-flash-Radiance
- Runtime Radiance: https://huggingface.co/stilldeadcode/radiance
- Fuente del plugin DFly-compat (codigo fuente): codeberg.org/fixnum/radiance @ `e2ec056ef5cc`
- Licencia: https://huggingface.co/tencent/Hy4.1-flash (enlace de licencia referido en la model card)
