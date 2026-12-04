# hogwarts-lab/hogwarts-r2-v4

## Resumen

hogwarts-r2-v4 es un modelo de lenguaje publicado por el usuario hogwarts-lab en Hugging Face bajo licencia Apache 2.0. Segun los metadatos del repositorio, cuenta con 31.273.088.876 parametros (aproximadamente 31.270 millones) almacenados en formato safetensors, con un tamano de repositorio de 62,6 GB, lo que es coherente con pesos en precision bf16/fp16. El tag `gemma4` sugiere que deriva de la familia Gemma 4 de Google, aunque no se dispone de documentacion oficial que lo confirme.

El modelo esta publicado con acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de descargarlo. No se ha publicado informacion sobre arquitectura detallada, datos de entrenamiento, idiomas soportados ni resultados de benchmarks en la informacion disponible. El numero de descargas (8) y de likes (0) indica que se trata de una publicacion muy reciente y con escasa traccion en la comunidad.

La relevancia de esta ficha es limitada por la ausencia de model card sustantiva: los datos disponibles permiten caracterizar el formato y el tamano del modelo, pero no su rendimiento ni sus capacidades reales. Cualquier evaluacion en produccion deberia hacerse con cautela y verificacion empirica propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (tag `gemma4` sugiere base Gemma 4) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo en la informacion disponible. El tag `gemma4` en el repositorio apunta a una posible derivacion o fine-tuning sobre la familia Gemma 4 de Google, pero no hay model card, paper ni blog que lo confirme. Tampoco se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o similares.

El unico dato tecnico verificable es el recuento de parametros (31,3 B) y el tamano del repositorio (62,6 GB), compatibles con pesos en bf16. Cualquier afirmacion sobre innovaciones tecnicas (atencion lineal, decodificacion especulativa, mezcla de expertos) seria especulativa y no se incluye.

## Capacidades

- Generacion de texto: capacidad esperable por el formato y tamano, pero no documentada.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dado que no se documentan capacidades especificas, los casos de uso son genericos para un modelo denso de ~31 B y deben validarse empiricamente antes de adoptarlos:

- Fine-tuning supervisado sobre dominio propio: el tamano de 31 B permite ajustar el modelo con LoRA o QLoRA en una o varias GPU de 80 GB, partiendo de los pesos safetensors publicados.
- Generacion de texto asistida en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en productos comerciales sin obligaciones de atribucion copyleft.
- Experimentacion academica: util como base para estudios comparativos de modelos de la familia Gemma 4, siempre que se verifiquen sus capacidades reales.
- Despliegue en infraestructura propia: al publicarse en safetensors, puede servirse con vLLM o TGI en GPUs de 80 GB (A100/H100) en bf16, o cuantizado para GPUs menores.
- Prototipado de asistentes conversacionales: util para validar pipelines de inferencia antes de comprometerse con un modelo mayor o con soporte documentado.
- Evaluacion interna de calidad: recomendable ejecutar benchmarks propios (MMLU, HumanEval, GSM8K) antes de cualquier uso en produccion, dado que no hay resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 62,6 GB solo para pesos, mas overhead de KV cache y activaciones; en la practica requiere 80 GB o mas por instancia.
- VRAM estimada en cuantizacion 8 bits: del orden de 32-35 GB, viable en una A100 40 GB o en dos RTX 4090.
- VRAM estimada en cuantizacion 4 bits: del orden de 17-20 GB, viable en una RTX 4090 (24 GB) o RTX 3090.
- GPU recomendadas: A100 80 GB, H100 80 GB para bf16; RTX 4090/3090 para cuantizaciones de 4-8 bits.
- Despliegue: vLLM o TGI para safetensors en bf16; llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas en el repositorio).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parametros y licencia. Las alternativas indicadas son referencias genericas de la misma categoria de tamano (~30 B):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hogwarts-r2-v4 | ~31,3 B | no disponible | Apache 2.0 | gated en Hugging Face |
| Gemma 2 27B | 27 B | 8K | Gemma license | publica |
| Qwen2.5 32B | 32,5 B | 128K | Apache 2.0 (variantes) | publica |
| Yi 34B | 34 B | 4K-200K segun variante | Apache 2.0 | publica |

La comparativa de rendimiento no esta disponible por falta de benchmarks publicados del modelo.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentacion sobre arquitectura, datos de entrenamiento, idiomas ni evaluaciones; el uso en produccion requiere validacion propia.
- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face, lo que puede limitar la automatizacion de descargas.
- Riesgo de alucinacion: no cuantificado; sin benchmarks no puede estimarse su fiabilidad.
- Sesgos: desconocidos, al no documentarse la composicion del dataset.
- Idiomas: no declarados; no debe asumirse soporte multilingue sin pruebas.
- Licencia: Apache 2.0 permite uso comercial, pero el caracter gated y la falta de documentacion aconsejan revision legal y tecnica previa.
- Traccion minima: 8 descargas y 0 likes en la fecha de publicacion; no hay evidencia de uso en comunidad ni de mantenimiento.
- Nombre del repositorio: la denominacion "hogwarts" no guarda relacion con el contenido tecnico y puede generar confusión en busquedas.

## Enlaces

- Hugging Face: https://huggingface.co/hogwarts-lab/hogwarts-r2-v4
- No se han encontrado papers, blogs, repositorios de codigo ni demos asociados al modelo en la busqueda web realizada. Los resultados de busqueda sobre "Hogwarts" corresponden a la franquicia de Harry Potter y no son relevantes para este modelo.
