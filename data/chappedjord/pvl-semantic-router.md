# chappedjord/pvl-semantic-router

## Resumen

pvl-semantic-router es un modelo de embeddings derivado de sentence-transformers/all-MiniLM-L6-v2, publicado por el autor chappedjord bajo el paraguas de un protocolo denominado Preventative Value Labs (PVL). No es un modelo generativo: se trata de un encoder de frases de 22,7 millones de parametros que produce embeddings de 384 dimensiones y que se distribuye acompanado de un motor de enrutamiento en Python (pvl_router.py) y de una base de datos vectorial de supuestas invariantes de especificacion.

El proposito declarado es actuar como router semantico previo a la inferencia en GPU: clasifica y descompone la consulta entrante en cuatro aspectos (intencion, sintoma, superficie y cura), la compara por similitud coseno contra una base de 12.193 entradas de reglas de seguridad de memoria en C/C++, flags de compilador e invariantes EVM, e inyecta la especificacion coincidente en el contexto de un modelo generativo al que llama Cranberry-12B. La model card presenta esto como un mecanismo de ahorro energetico y de mejora de la verificacion formal en tareas de codigo.

La relevancia practica es limitada: el modelo base es MiniLM-L6-v2, un encoder bien conocido y ampliamente usado para similitud semantica, pero el valor anadido del repositorio (la base de invariantes, el router y el modelo Cranberry-12B) no es verificable con la informacion disponible, y la propia model card califica el motor y las especificaciones como software propietario. El repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (MiniLM-L6-v2, 6 capas) |
| Parametros totales | 22,7 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (MiniLM-L6-v2 soporta hasta 256 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 (pesos MiniLM); motor PVL e invariantes declarados propietarios |
| Formato de pesos | safetensors (model.safetensors), mas artefactos PyTorch (.pt) para la base vectorial |

## Arquitectura y entrenamiento

El modelo es un fine-tune de sentence-transformers/all-MiniLM-L6-v2, un encoder Transformer de 6 capas y 384 dimensiones de salida, disenado originalmente para similitud semantica y busqueda densa. La model card no documenta ningun proceso de entrenamiento adicional: no se especifican tokens de entrenamiento, composicion del dataset, ni si hubo fine-tuning supervisado, contrastivo o RLHF. El repositorio incluye los pesos del transformer (86,7 MB) junto con un tokenizador WordPiece y ficheros de configuracion estandar de Hugging Face.

El componente diferencial no es el transformer sino el ecosistema que lo acompana: una base vectorial precalculada de 12.193 entradas (db_embeddings.pt, 35,6 MB), un conjunto de embeddings de dominio especializado y un script de enrutamiento (pvl_router.py) que implementa la clase PVLTaskRouter y un inspector de toolchain (ASan, GCC, Clang). La model card describe tecnicas como prefill de invariantes en la KV-cache y reduccion de bucles autoregresivos, pero no aporta detalles de implementacion, papers ni resultados reproducibles que permitan validarlas.

## Capacidades

- Extraccion de embeddings de frases en ingles con 384 dimensiones, heredada de MiniLM-L6-v2.
- Similitud semantica y recuperacion densa por similitud coseno.
- Enrutamiento de tareas en cuatro aspectos (intencion, sintoma, superficie, cura) segun la model card.
- Coincidencia contra una base de invariantes de seguridad de memoria en C/C++, flags de compilador e invariantes EVM.
- Inspeccion de toolchain declarada (ASan, GCC, Clang) mediante el script incluido.
- Integracion declarada con un modelo generativo externo (Cranberry-12B) para inyeccion de contexto.
- No soporta generacion de texto, tool calling nativo, vision, audio ni razonamiento multi-paso por si mismo.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Clasificacion previa de consultas en un pipeline de codigo: usar los embeddings para decidir si una consulta entrante corresponde a un problema de memoria, de compilacion o de contrato inteligente antes de invocar un modelo mayor, reduciendo el coste de inferencia en GPU.
- Recuperacion de reglas de seguridad en C/C++: dado un fragmento de codigo o un mensaje de error, recuperar por similitud coseno las invariantes de memoria relevantes de la base de 12.193 entradas y presentarlas como contexto a un revisor humano o a un modelo generativo.
- Deduplicacion y agrupacion de incidencias: agrupar reportes de bugs o tickets por similitud semantica en un sistema de gestion de incidencias, aprovechando la ligereza del encoder en CPU.
- Filtrado de consultas en un asistente de codigo: descartar o redirigir consultas fuera de dominio antes de activar un modelo grande, con un coste energetico declarado inferior a 0,001 julios por operacion.
- Busqueda semantica en documentacion tecnica: indexar documentacion de compiladores o de EVM y recuperar fragmentos relevantes mediante embeddings de 384 dimensiones.
- Experimentacion con enrutamiento semantico en CPU: servir como banco de pruebas para arquitecturas de router de bajo consumo en entornos sin GPU, dado el tamano reducido del modelo (86,7 MB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el sistema completo permite a Cranberry-12B resolver 128 de 128 problemas de LiveBench/Coding en una RTX 3060, pero no se aportan tablas, metodologia ni resultados del router de forma aislada, por lo que la afirmacion no es verificable.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (22,7 millones de parametros); en la practica cabe en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobradamente suficiente.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: sentence-transformers con PyTorch, transformers, y potencialmente ONNX u otras rutas de exportacion no documentadas. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un encoder de este tipo.
- Latencia y throughput: la model card declara enrutamiento sub-milisegundo en CPU con un consumo de 15-30 W, pero no se aportan mediciones reproducibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pvl-semantic-router | 22,7 M | no disponible | en | apache-2.0 (pesos) | Hugging Face, 0 descargas |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | en | apache-2.0 | Hugging Face, ampliamente usado |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | 22,7 M | 128 tokens | en | apache-2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | 33 M | 512 tokens | en | MIT | Hugging Face |

El modelo comparte arquitectura y pesos base con MiniLM-L6-v2; la diferencia esta en los artefactos adicionales (base de invariantes y router), cuyo rendimiento no se puede comparar con datos publicos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings.
- La base de invariantes y el motor de enrutamiento se declaran propietarios en la model card, lo que puede restringir el uso comercial aunque los pesos del transformer sean apache-2.0.
- Las afirmaciones de rendimiento (100% en LiveBench/Coding, ahorro energetico, reembolso de julios) no estan respaldadas por datos publicos ni por un paper.
- El repositorio tiene cero descargas y cero likes, sin evidencia de comunidad ni validacion externa.
- Riesgo de alucinacion no aplica al encoder, pero si al sistema completo si se usa la base de invariantes como fuente de verdad sin verificacion humana.
- La longitud de contexto efectiva no esta documentada; MiniLM-L6-v2 esta limitado a 256 tokens, lo que restringe consultas largas.
- El modelo Cranberry-12B al que se hace referencia no aparece identificado con un repositorio verificable en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chappedjord/pvl-semantic-router
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
