# dicksondickson/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-oQ8e-mtp

## Resumen
Uni-Merge-Qwen3.5-4B-DomainMix-16in1-oQ8e-mtp es una cuantizacion de 8 bits del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1, generado por el usuario dicksondickson y publicado en Hugging Face. El checkpoint original es un merge de dominio sobre la familia Qwen 3.5 de 4B parametros, orientado a tareas generales y multilingues; esta version traslada ese modelo al ecosistema de inferencia en Apple Silicon.

La cuantizacion se ha realizado con oMLX 0.8.9 (libreria mlx) activando imatrix y dejando los tensores importantes en bf16, lo que indica que esta pensada para Apple M3 y chips posteriores. Es relevante ahora porque permite ejecutar un modelo de 4B parametros con contexto y capacidades de la familia Qwen 3.5 en Macs con memoria unificada, reduciendo el peso del repo a 5,3 GB.

No hay informacion publicada sobre datos de entrenamiento, longitud de contexto exacta ni benchmarks en la informacion disponible; conviene tratar los apartados marcados como "no disponible" como tales y no extrapolarlos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia Qwen, transformer decoder-only, basada en el modelo base) |
| Parametros totales | No disponible de forma verificada (el nombre del modelo base indica 4B, sin comprobar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (oQ8e) con imatrix, tensores importantes en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, libreria mlx (oMLX) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del checkpoint inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1. Por los metadatos de la familia (qwen, qwen3.5) se trata de una arquitectura transformer de la saga Qwen 3.5, pero no se han publicado en la informacion disponible detalles sobre cabezales de atencion, capas, dimension oculta ni dimension de embeddings.

La cuantizacion se ha llevado a cabo con oMLX 0.8.9 (libreria mlx) usando imatrix y manteniendo ciertos tensores en bf16 para preservar calidad en Apple M3 y posteriores. No hay informacion sobre el proceso de entrenamiento del modelo base: numero de tokens, composicion del dataset, refinamiento con RLHF/DPO ni tecnicas especificas de decodificacion (por ejemplo, decodificacion especulativa) mas alla del sufijo "mtp" del nombre, cuyo significado no se documenta en la model card.

## Capacidades
- Generacion de texto en la familia Qwen 3.5 (capacidades heredadas del modelo base, sin detalle publicado).
- Ejecucion en Apple Silicon mediante oMLX (formato mlx, pesos safetensors).
- Inferencia con cuantizacion de 8 bits e imatrix, orientada a reducir huella de memoria en Mac.
- Cualquier capacidad especifica (razonamiento, codigo, matematicas, vision, tool calling, agentes, multiidioma) debe considerarse no disponible y validarse empíricamente contra el modelo base.

## Casos de uso
- Despliegue local en portatiles Mac (M3 o posterior): cargar el checkpoint con oMLX desde llama.cpp/oMLX para tareas de inferencia personal sin depender de la nube, aprovechando la cuantizacion de 8 bits y el soporte nativo de mlx.
- Prototipado rapido en escritorio: usar el modelo con una interfaz oMLX local para experimentar con prompts y validar el merge de dominio 16in1 antes de pasar a un servidor.
- Evaluacion comparativa de cuantizaciones: usar este checkpoint frente al modelo base bf16 para medir la perdida de calidad introducida por oQ8e con imatrix en tareas de texto.
- Asistentes personales en Mac: ejecutar generacion de texto en local con un modelo de 4B que cabe en memoria unificada de equipos Apple de gama alta, manteniendo la privacidad de los datos.
- Generacion de codigo asistida en entorno local: integrar el modelo en un IDE sobre Mac para autocompletado o resumen de codigo, siempre que se valide con casos reales su capacidad en tareas de programacion (no publicada).
- Estudio de merges de dominio: emplear este checkpoint como referencia para investigar el impacto de la mezcla 16in1 del autor inclusionAI y de la cuantizacion especifica.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: no disponible de forma verificada; el repo ocupa 5,3 GB en disco y los tensores importantes se mantienen en bf16, por lo que se requiere al menos esa cantidad de memoria unificada (mas overhead de runtime de oMLX).
- GPU recomendadas: Apple Silicon M3 o posterior (requisito explicito de la model card para los tensores bf16). No hay informacion sobre GPU NVIDIA u otras.
- Cabe en consumer GPU: orientado a Apple Silicon; no se documenta soporte para CUDA en esta cuantizacion.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) como runtime recomendado por el autor; el formato mlx no es compatible con vLLM, TGI ni llama.cpp sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-oQ8e-mtp (este) | 4B (segun nombre) | no disponible | mlx / safetensors (8 bits) | MIT | Cuantizacion oQ8e con imatrix para Apple M3+ |
| inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1 (base) | 4B (segun nombre) | no disponible | safetensors | MIT (segun este repo) | Modelo base sin cuantizar |
| Qwen 3.5 (familia oficial) | no disponible | no disponible | safetensors | no disponible en esta ficha | Familia original; comparacion pendiente de datos |

## Limitaciones y advertencias
- Cuantizacion de 8 bits con imatrix: introducira cierta degradacion respecto al modelo base bf16; no hay benchmarks publicados que cuantifiquen la perdida.
- Requisito de hardware restringido: los tensores bf16 estan pensados para Apple M3 o posterior; en chips anteriores o GPUs no Apple puede no funcionar correctamente.
- Formato mlx: no es directamente portable a vLLM, TGI, llama.cpp ni Ollama sin conversion, lo que limita el despliegue en servidores convencionales.
- Modelo small (4B): se espera menor capacidad de razonamiento y menos robustez en tareas complejas que modelos mas grandes; no hay validacion empirica publicada.
- Sin datos sobre sesgos, idiomas soportados, contexto real ni alucinacion. No asumir la longitud de contexto del nombre ni capacidades multilingues sin verificar.
- Licencia MIT declarada, permisiva para uso comercial, pero heredada del modelo base; verificar siempre los terminos del repositorio base inclusionAI.
- Comunidad reducida: 0 descargas y 1 like en el momento de la consulta; el modelo no ha sido validado ampliamente.
- El significado del sufijo "mtp" no se explica en la model card; no asumirlo como decodificacion especulativa.

## Enlaces
- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen3.5-4B-DomainMix-16in1-oQ8e-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-DomainMix-16in1
- Repositorio oMLX: https://github.com/jundot/omlx
