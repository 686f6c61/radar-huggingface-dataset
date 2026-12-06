# fdkevin/Qwen4-35B-A3B-W3GuW4Dn-AutoRound

## Resumen

Qwen4-35B-A3B-W3GuW4Dn-AutoRound es una cuantizacion del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El autor de esta version cuantizada es el usuario fdkevin, que aplica la receta Intel AutoRound con un preset mixto `w3gu-w4dn`: cuantizacion W3A16 con grupo de 64 para las proyecciones gate/up de los expertos, W4A16 con grupo de 128 para las proyecciones down, y capas densas y criticas en BF16.

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware de consumo y GPUs de gama profesional con VRAM limitada. Segun la model card, el formato esta disenado para que las 10.240 instancias de expertos del modelo quepan en 16 GB de VRAM de una Intel Arc A770 mediante el repack sin perdida de XeDeek, y tambien es cargable con los loaders estandar de Intel AutoRound (`auto_round:auto_gptq`).

Es relevante ahora porque demuestra una via practica de cuantizacion mixta por modulo (distintos bits y tamanos de grupo segun el rol de cada capa) manteniendo en BF16 los componentes sensibles a la precision: torre de vision, cabecera de salida, routers del MoE, atencion lineal (GDN), atencion QSA, expertos compartidos y modulos MTP. El repo ocupa 63,7 GB y declara 27.569.198.995 parametros en los safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (GDN lineal y QSA), torre de vision y MTP nativo |
| Parametros totales | 27.569.198.995 (dato de safetensors; el nombre comercial indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W3A16-G64 en gate/up, W4A16-G128 en down, BF16 en capas protegidas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, empaquetado `auto_round:auto_gptq` (sym=True, scale_dtype=float16) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 1.237 modulos clasificados para la cuantizacion, de los cuales 40 reciben W4A16-G128, 40 reciben W3A16-G64 y 1.157 se mantienen en BF16. La model card describe una arquitectura con atencion lineal GDN, atencion QSA, expertos compartidos (`mlp.shared_expert`), routers MoE, torre de vision (`model.visual.*`), modulos MTP (multi-token prediction) y componentes denominados Hyper-Connections y PLE/Engram. El modelo base es multimodal (pipeline image-text-to-text).

El proceso de cuantizacion usa la receta Intel AutoRound con ajuste SignSGD de 200 iteraciones, 128 muestras, longitud de secuencia 2.048 y tamano de lote 4. Las capas criticas para razonamiento, codigo y precision multimodal se protegen en BF16: embeddings, lm_head, vision tower, MTP, Hyper-Connections, PLE/Engram, routers MoE, atencion lineal GDN, atencion QSA y expertos compartidos. El autor no documenta en la model card el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, con torre de vision preservada en BF16.
- Razonamiento multi-paso: la presencia de modulos MTP nativos y atencion QSA sugiere soporte de decodificacion especulativa y razonamiento extendido, aunque la model card no detalla el modo thinking.
- Codigo y matematicas: la cuantizacion protege explicitamente capas asociadas a razonamiento y codigo, lo que indica que el modelo base esta orientado a estas tareas.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no esta relleno.
- Capacidad especial: empaquetado XeDeek sin perdida que permite cargar los 10.240 expertos en 16 GB de VRAM de una Intel Arc A770.

## Casos de uso

- Inferencia local en GPU de consumo con VRAM limitada: el preset `w3gu-w4dn` permite ejecutar un MoE de decenas de miles de millones de parametros en una Intel Arc A770 de 16 GB gracias al repack XeDeek, sin requerir GPUs de centro de datos.
- Despliegue en estaciones de trabajo con Intel Arc: al ser compatible con los loaders estandar de AutoRound y con el formato `auto_gptq`, se puede integrar en pipelines existentes de cuantizacion Intel sin reentrenar.
- Analisis de imagenes y documentos: el pipeline image-text-to-text con vision tower en BF16 permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados.
- Prototipado de asistentes multimodales: util para desarrolladores que quieren validar un flujo de vision-lenguaje en hardware asequible antes de escalar a versiones sin cuantizar.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo sirve como referencia reproducible (receta `tools/quantize_autoround.py`) para medir la perdida de precision de W3 frente a W4 en proyecciones gate/up frente a down.
- Investigacion sobre cuantizacion mixta por modulo: permite estudiar el impacto de mantener routers, atencion y expertos compartidos en BF16 mientras se comprimen las proyecciones de los expertos.
- Razonamiento y generacion de codigo en entornos con restricciones de memoria: las capas asociadas a codigo y razonamiento se preservan en BF16, lo que hace el modelo adecuado para tareas de programacion en equipos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 63,7 GB en safetensors; segun la model card, el repack XeDeek cabe en 16 GB de VRAM en una Intel Arc A770.
- GPU recomendadas: Intel Arc A770 (16 GB) como objetivo declarado; para cargar los safetensors sin repack se necesita mas memoria que la disponible en GPUs de consumo.
- Cabe en GPU de consumo: si, en Intel Arc A770 mediante XeDeek; en GPUs NVIDIA de consumo no esta documentado.
- Opciones de despliegue: XeDeek (`xedeek convert --from-autoround`), loaders estandar Intel AutoRound (`auto_round:auto_gptq`), transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W3GuW4Dn-AutoRound | 27,57 B (safetensors) | no disponible | W3A16/W4A16/BF16 mixta | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | BF16 sin cuantizar | Apache-2.0 | Hugging Face |
| Alternativas AutoRound de Qwen | no disponible | no disponible | W4A16 estandar | Apache-2.0 | no disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W3A16 en gate/up introduce perdida de precision respecto al modelo base; la model card no cuantifica esa perdida con benchmarks.
- El modelo tiene 0 descargas y 0 likes, por lo que no hay validacion de la comunidad sobre su calidad ni estabilidad.
- El campo de idiomas no esta relleno; se desconoce el soporte multilingue real.
- El uso del formato XeDeek requiere herramientas especificas y el comando de ejemplo de la model card usa un identificador (`qwen38-flash`) que no coincide con el nombre del repo, lo que puede provocar errores si se copia literalmente.
- Riesgo de alucinacion: no documentado en la model card, pero inherente a los modelos de lenguaje; la cuantizacion puede amplificarlo en tareas de razonamiento largo.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen4-35B-A3B.
- El repo depende de revisiones concretas del modelo base (`849378c8db0d4537b7c6731738147378729d8920`); cambios aguas arriba pueden romper la reproducibilidad.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdkevin/Qwen4-35B-A3B-W3GuW4Dn-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta Intel AutoRound: no disponible en la informacion proporcionada
- Herramienta XeDeek: no disponible en la informacion proporcionada
