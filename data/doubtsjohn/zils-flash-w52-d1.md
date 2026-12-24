# doubtsjohn/zils-flash-w52-d1

## Resumen
`zils-flash-w52-d1` es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario doubtsjohn en Hugging Face con licencia Apache-2.0. Se presenta como un "decision body" para Zils (`d3-flash`), es decir, una variante derivada orientada a tareas de decisión dentro del ecosistema Zils. El repositorio tiene 8.392.695.024 parámetros en pesos completos según los metadatos del Hub, con un tamaño de repositorio de 16,8 GB en formato safetensors.

La relevancia de este modelo es limitada y circunstancial: se trata de una publicación personal con 0 descargas y 0 likes, creada y actualizada el 24 de diciembre de 2026, y la model card apenas contiene una línea descriptiva. No obstante, sigue la estela de la familia Qwen3.5, por lo que sus capacidades heredadas del modelo base (razonamiento, código, tool calling) son el principal punto de evaluación.

Al estar construido sobre Qwen3.5-9B, hereda la arquitectura, ventana de contexto y cobertura idiomática del modelo base, aunque el autor no documenta ningún detalle sobre el proceso de ajuste, los datos utilizados ni los cambios introducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B; detalles concretos no disponibles) |
| Parametros totales | 8.392.695.024 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (la del modelo base Qwen3.5-9B no se especifica en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (no declarados en la model card; el modelo base Qwen3.5 soporta multiples idiomas segun su documentacion, no incluida aqui) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (con custom_code; requiere `trust_remote_code`) |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 8,4 mil millones de parametros. El repositorio incluye el tag `custom_code`, lo que indica que la carga del modelo requiere codigo personalizado (`trust_remote_code=True`) y que la arquitectura puede contener modificaciones respecto al checkpoint base estandar. No se dispone de informacion sobre la arquitectura interna exacta, el numero de capas, las dimensiones de atencion ni si se emplea alguna tecnica especial como atencion lineal o decodificacion especulativa.

No hay datos publicados sobre el entrenamiento: se desconoce el numero de tokens utilizados en el fine-tune, la composicion del dataset, si hubo RLHF, DPO u otras etapas de alineacion, y que tipo de tarea de "decision" se preparo para el sistema Zils (`d3-flash`). El tag `w52-d1` sugiere un identificador de version o de configuracion interna del autor, pero no se documenta su significado.

## Capacidades
- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen3.5-9B, aunque no se documentan resultados especificos tras el ajuste.
- Codigo y matematicas: no disponibles como capacidades verificadas en este fine-tune; el modelo base las cubre, pero el ajuste puede haber alterado su comportamiento.
- Soporte de tool calling y function calling: no disponible (no documentado para esta variante).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponibles (los idiomas no se declaran en la model card).
- Modo de razonamiento con etiquetas think: no disponible (no mencionado en la model card).
- Vision o audio: no disponible.

## Casos de uso
- Evaluacion de fine-tunes de Qwen3.5: el modelo puede servir como referencia experimental para comparar el efecto de un ajuste especifico frente al modelo base Qwen3.5-9B en tareas de decision.
- Investigacion sobre el ecosistema Zils: util para estudiar como se estructura el "decision body" `d3-flash` y que cambios introduce respecto al checkpoint original.
- Experimentos de carga con codigo personalizado: permite validar flujos de despliegue con `trust_remote_code=True` y safetensors en entornos de investigacion.
- Reproduccion de pipelines de fine-tune: al estar basado en un modelo de 8,4 mil millones de parametros, sirve como banco de pruebas para tecnicas de ajuste con licencia Apache-2.0 sin restricciones comerciales.
- Generacion de texto en prototipos internos: puede utilizarse en pruebas de laboratorio siempre que se valide su calidad frente al modelo base, ya que no hay benchmarks publicados.
- Base para nuevos ajustes derivados: su licencia Apache-2.0 permite redistribuir y modificar el modelo en proyectos propios, algo util si el autor o el equipo necesita una variante personalizada.
- Comparacion de comportamiento conversacional: aunque no se documenta su pipeline, puede emplearse en pruebas de generacion de texto tras integrarlo manualmente en un servidor de inferencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: en torno a 16,8 GB solo de pesos (el tamaño del repositorio es de 16,8 GB), por lo que se necesitan aproximadamente 18-20 GB de VRAM contando buffers y cache KV.
- VRAM en cuantizacion de 8 bits: aproximadamente 8,4 GB de pesos, con overhead adicional; no se publican versiones cuantizadas oficiales.
- VRAM en cuantizacion de 4 bits (si se generara con herramientas como llama.cpp o GPTQ): aproximadamente 4,5-5 GB de pesos, aunque el formato safetensors con `custom_code` puede complicar la conversion a GGUF.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para fp16 sin cuantizar.
- GPUs de consumo: cabe en una RTX 3090/4090 (24 GB) en fp16 ajustado; en GPUs de 12-16 GB requeriria cuantizacion, no disponible en el repositorio.
- Opciones de despliegue: vLLM y TGI pueden requerir soporte para `trust_remote_code`; llama.cpp/Ollama no tienen variante GGUF publicada. El despliegue con Transformers de Hugging Face es la via mas directa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `doubtsjohn/zils-flash-w52-d1` | 8.392.695.024 | no disponible | Apache-2.0 | Hugging Face (0 descargas) | Fine-tune de Qwen3.5-9B, `custom_code` |
| Qwen/Qwen3.5-9B | ~9B (segun el modelo base) | no disponible | No disponible en esta informacion | Hugging Face (modelo base) | Checkpoint original sin ajustar |
| Otros fine-tunes de Qwen3.5-9B | no disponible | no disponible | variable | Hugging Face | No se proporcionan datos de modelos comparables concretos |

No se dispone de informacion suficiente para comparar el rendimiento con alternativas de la misma categoria mas alla del modelo base.

## Limitaciones y advertencias
- La model card es practicamente vacia: no hay descripcion de la tarea de decision, del dataset de ajuste ni de los cambios introducidos sobre Qwen3.5-9B.
- Cero descargas y cero likes: no hay evidencia publica de uso, validacion ni evaluacion por la comunidad.
- Requiere `trust_remote_code=True` por el tag `custom_code`, lo que implica ejecutar codigo no auditado del autor; conviene revisar el codigo del repositorio antes de cargarlo en produccion.
- No hay benchmarks publicados; el rendimiento real en razonamiento, codigo o matematicas es desconocido y no puede asumirse igual al del modelo base.
- No se declaran idiomas soportados, lo que impide confirmar un buen desempeno en castellano u otros idiomas.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en GPUs de consumo.
- Riesgo de alucinacion no evaluado: al ser un ajuste fino sin documentacion, no hay datos sobre tasas de error o sesgos.
- Aunque la licencia Apache-2.0 permite uso comercial, el comportamiento del modelo en produccion no esta validado y las obligaciones de atribucion de Apache-2.0 deben cumplirse.
- La fecha de publicacion y actualizacion (24 de diciembre de 2026) es muy reciente, por lo que puede haber cambios o retirada del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/doubtsjohn/zils-flash-w52-d1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
