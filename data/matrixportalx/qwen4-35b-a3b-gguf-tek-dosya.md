# matrixportalx/Qwen4-35B-A3B-GGUF-tek-dosya

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen y distribuido bajo licencia Apache 2.0. La designacion "35B-A3B" indica aproximadamente 35 mil millones de parametros totales con unos 3 mil millones activos por token, aunque el dato real reportado en safetensors asciende a 56.376.690.560 parametros totales, una discrepancia que conviene verificar contra el repositorio original. El modelo esta pensado para generacion de texto conversacional y razonamiento con un coste de inferencia reducido gracias a la activacion dispersa.

El repositorio analizado no es el modelo original, sino una cuantizacion GGUF de terceros publicada por el usuario matrixportalx. Concretamente, empaqueta la cuantizacion UD-IQ1_M de Unsloth en un unico fichero GGUF, fusionando las dos partes en que se distribuia el original (modelo principal y tabla n-gram/engram) para que aplicaciones cliente puedan abrirlo con un unico descriptor de fichero. Segun la model card, las capas y los metadatos no se han modificado salvo la eliminacion de las claves de particionado.

La relevancia de esta ficha es doble: por un lado documenta un modelo MoE de la familia Qwen4 orientado a despliegue local; por otro, advierte de que se trata de un espejo de cuantizacion de muy baja precision (1 bit efectivo aproximado) con cero descargas y sin benchmarks publicados, por lo que su uso en produccion exige validacion propia. Requiere una version de llama.cpp con soporte del tokenizer qwen4 (upstream 74e7f446 o posterior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 56.376.690.560 (dato de safetensors); la denominacion comercial indica ~35B |
| Parametros activos | ~3B (segun la denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ1_M (Unsloth Dynamic, ~1 bit efectivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico); safetensors en el modelo original |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna mas alla de su naturaleza Mixture-of-Experts. Por la convencion de nomenclatura de Qwen, "A3B" implica que de los parametros totales solo se activan aproximadamente 3 mil millones por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano total. La model card menciona una tabla n-gram/engram empaquetada junto al modelo principal en el repositorio de origen, un componente auxiliar que no se describe en detalle.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica transformacion documentada en este repositorio es la fusion de las dos partes GGUF en un unico fichero sin alterar pesos ni metadatos, salvo la supresion de las claves split.*.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento y generacion de codigo: capacidades esperables en la familia Qwen4, aunque no verificadas en esta cuantizacion concreta.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles; la model card esta redactada en turco pero no declara idiomas soportados por el modelo.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Despliegue local en equipos con VRAM limitada: al tratarse de una cuantizacion de ~1 bit con un fichero de 22,3 GB, permite ejecutar un modelo MoE de gran numero de parametros en hardware de consumo de gama alta, a costa de una perdida de calidad que debe medirse.
- Prototipado rapido de asistentes conversacionales: la etiqueta "conversational" y el formato GGUF facilitan pruebas en llama.cpp u Ollama antes de comprometerse con el modelo completo en safetensors.
- Evaluacion comparativa de cuantizaciones: util para investigadores que quieran medir la degradacion de un modelo MoE al pasar a IQ1_M frente a cuantizaciones mayores del mismo modelo.
- Pipelines offline o air-gapped: el empaquetado en un unico fichero simplifica la distribucion en entornos sin acceso a red y con gestores de ficheros estrictos.
- Integracion en aplicaciones de escritorio: la fusion en un solo GGUF responde a la necesidad de clientes que abren el modelo mediante un unico descriptor, lo que encaja en apps de inferencia local.
- Experimentacion educativa con arquitecturas MoE: permite observar el comportamiento de un MoE de activacion dispersa en hardware modesto sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones de MMLU, HumanEval, GSM8K ni de ningun otro conjunto, y al ser una cuantizacion de 1 bit los resultados del modelo original no serian directamente trasladables.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 22-24 GB para cargar el fichero GGUF UD-IQ1_M de 22,3 GB, mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 3090/4090 (24 GB) para carga completa; A100 40/80 GB o H100 para mayor contexto y throughput; configuraciones multi-GPU para ventanas de contexto largas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas; en tarjetas de 16 GB requeriria offload parcial a CPU/RAM.
- Opciones de despliegue: llama.cpp (obligatorio, con soporte del tokenizer qwen4 en la version upstream 74e7f446 o posterior), Ollama y frontends basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa para este caso.
- Latencia y throughput: no disponibles; al activar solo ~3B parametros por token se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, UD-IQ1_M) | 56,4B / ~3B | no disponible | Apache 2.0 | GGUF unico | Cuantizacion de 1 bit, sin benchmarks, 0 descargas |
| Qwen4-35B-A3B (unsloth/Qwen4-35B-A3B-GGUF) | 56,4B / ~3B | no disponible | Apache 2.0 | GGUF en 2 partes | Fuente directa de esta cuantizacion |
| Modelo denso de ~30-35B (generico) | ~35B / 35B | variable | variable | safetensors/GGUF | Mayor coste por token al no ser MoE |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas concretas; la comparativa se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Cuantizacion de muy baja precision (UD-IQ1_M, ~1 bit efectivo): se espera una degradacion notable de calidad, coherencia y fidelidad factual frente al modelo original; no hay evaluaciones que la cuantifiquen.
- Repositorio espejo de terceros con 0 descargas y 0 likes: no ha sido validado por la comunidad ni por el autor original.
- Requiere una build especifica de llama.cpp con soporte del tokenizer qwen4; versiones antiguas fallaran al cargar el modelo.
- Idiomas soportados no declarados; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la cuantizacion agresiva.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantizacion de terceros conviene conservar el aviso de licencia y verificar la procedencia de los pesos originales.
- La discrepancia entre la denominacion "35B" y los 56,4B reales de safetensors debe aclararse antes de dimensionar infraestructura.
- No apto para produccion sin una evaluacion propia de calidad en la tarea objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/matrixportalx/Qwen4-35B-A3B-GGUF-tek-dosya
- Repositorio fuente de la cuantizacion: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Perfil del autor: https://huggingface.co/matrixportalx
- llama.cpp (soporte tokenizer qwen4, commit upstream 74e7f446): no disponible como enlace directo en la informacion proporcionada
