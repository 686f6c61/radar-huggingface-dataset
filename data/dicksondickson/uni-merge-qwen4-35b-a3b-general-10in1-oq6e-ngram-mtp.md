# dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ6e-ngram-mtp

## Resumen

`dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ6e-ngram-mtp` es una cuantizacion de 6 bits del modelo `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`, publicada por el usuario dicksondickson. El checkpoint original es un merge de modelos basados en la familia Qwen4 con arquitectura MoE (la nomenclatura "A3B" indica aproximadamente 3.000 millones de parametros activos), y esta version lo adapta al ecosistema MLX de Apple mediante la herramienta oMLX 0.8.9 con imatrix activado.

El valor practico de esta publicacion es que pone a disposicion un modelo MoE de gran tamano (aproximadamente 35.000 millones de parametros totales segun la nomenclatura, aunque la cifra no esta verificada) en un formato cuantizado que reduce el peso del repositorio (71,8 GB) y permite su ejecucion en silicio Apple con MLX. Los tensores considerados criticos se mantienen en bf16 para preservar precision, lo que esta orientado a chips Apple M3 y posteriores.

El modelo se publica bajo licencia MIT y no cuenta con descargas ni likes en el momento de la consulta, lo que sitúa esta ficha como referencia tecnica inicial para evaluar su idoneidad en un flujo de trabajo concreto: inferencia local en Mac con MLX. Existen indicios en el nombre del checkpoint de soporte de ngram y MTP (multi-token prediction), aunque el autor no documenta detalles adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (etiqueta `qwen4_moe`), formato MLX; detalles internos no disponibles |
| Parametros totales | aproximadamente 35,5B segun la nomenclatura "35B" (cifra sin verificar; el autor no publica el recuento) |
| Parametros activos | aproximadamente 3B segun la nomenclatura "A3B" (cifra sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (oQe / oQ6e) con imatrix; tensores importantes en bf16 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El checkpoint es una mezcla (merge) de modelos derivada de `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1`. Por la nomenclatura y las etiquetas (`qwen4`, `qwen4_moe`, `inclusionAI`), se trata de una arquitectura Mixture of Experts de la familia Qwen4, con unos 35.500 millones de parametros totales y aproximadamente 3.000 millones activos por token; ni la model card ni la informacion proporcionada detallan el numero de expertos, la dimension oculta ni la estrategia de enrutamiento.

No se dispone de datos de entrenamiento del merge (numero de tokens, composicion del dataset, si hubo RLHF, DPO o SFT). Tampoco se documenta la metodologia de merge empleada (por ejemplo, weight averaging o mezcla de checkpoints). El proceso de cuantizacion si esta descrito: realizada con oMLX 0.8.9, con imatrix habilitado, en 6 bits, dejando ciertos tensores sensibles en bf16. El sufijo `ngram-mtp` del nombre sugiere soporte de decodificacion ngram y multi-token prediction, pero no hay documentacion al respecto.

## Capacidades

- Generacion de texto en un modelo MoE de tamano grande cuantizado a 6 bits, sin datos publicados sobre la calidad tras la cuantizacion.
- Capacidad de razonamiento general y en tareas "General", inferida del nombre `General-10in1` del modelo base, sin evaluaciones publicadas.
- Posible soporte de decodificacion acelerada mediante ngram y multi-token prediction (MTP), segun la nomenclatura del checkpoint; sin documentar.
- Soporte de tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: los idiomas no estan especificados.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac con silicio Apple: el checkpoint esta en formato MLX y usa bf16 en los tensores criticos, por lo que es adecuado para ejecutar el modelo con oMLX en chips M3 o posteriores, evitando GPUs NVIDIA.
- Prototipado de aplicaciones LLM en un equipo de desarrollo con Mac: MLX permite cargar los pesos directamente y experimentar con un MoE de gran tamano sin infraestructura en la nube.
- Evaluacion de calidad tras cuantizacion a 6 bits: util para medir la degradacion respecto al base `inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1` en las tareas que el equipo necesite.
- Integracion en pipelines de generacion de texto en local con requisitos de privacidad: al ejecutarse en el propio Mac, los datos no salen del dispositivo, lo que sirve para casos con informacion sensible (siempre que el modelo no este pensado para llamadas a herramientas externas).
- Experimentacion con decodificacion acelerada: el sufijo ngram-mtp permite probar tecnicas de especulacion o multi-token prediction dentro de oMLX si la version lo soporta.
- Base para re-cuantizaciones o merges adicionales: al estar en safetensors y 6 bits, el checkpoint puede servir como punto de partida para experimentos de cuantizacion a 4 bits o mixes propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Ni la model card ni los metadatos incluyen evaluaciones (MMLU, HumanEval, GSM8K ni similares) del modelo base ni de esta cuantizacion.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 71,8 GB en safetensors; para carga en memoria hay que sumar la sobrecarga del runtime MLX, por lo que se recomienda al menos 80-96 GB de memoria unificada.
- GPU recomendadas: chips Apple M3/M4 con 64 GB o mas de memoria unificada (M3 Max, M4 Max, M3 Ultra). La model card indica que los tensores bf16 requieren M3 o posteriores.
- Cabe en GPU consumer: si, en configuraciones Apple Silicon de gama alta con memoria unificada suficiente; no hay informacion sobre compatibilidad con GPUs NVIDIA en este checkpoint.
- Opciones de despliegue: oMLX (https://github.com/jundot/omlx) es el runtime documentado; al ser un checkpoint MLX, no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Comentarios |
|---|---|---|---|---|---|
| dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ6e-ngram-mtp | ~35,5B totales / ~3B activos (sin verificar) | no disponible | sin benchmarks | MIT | Cuantizacion 6 bits MLX del modelo base |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | ~35,5B / ~3B (sin verificar) | no disponible | sin benchmarks | MIT (segun el checkpoint cuantizado) | Modelo base sin cuantizar |
| Otros Qwen4 MoE de la familia | no disponible | no disponible | no disponible | no disponible | No hay informacion en la busqueda sobre modelos comparables de la misma serie |

## Limitaciones y advertencias

- Sesgos conocidos: no hay documentacion sobre sesgos; el modelo depende del merge origen y de los datos de entrenamiento de sus componentes, que no se detallan.
- Riesgo de alucinacion: no evaluado; al ser un merge de multiples checkpoints, conviene validar la coherencia de las respuestas antes de usar en produccion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas no estan especificados. No se puede asumir soporte de castellano ni de ventanas largas.
- La cuantizacion a 6 bits con bf16 en tensores criticos introduce una degradacion potencial no medida frente al base original; no hay numeros comparativos.
- Dependencia del ecosistema Apple: el checkpoint esta en formato MLX con bf16, lo que limita su portabilidad a entornos con GPU NVIDIA u otros aceleradores sin re-cuantizar.
- El sufijo ngram-mtp sugiere funcionalidades de decodificacion especulativa, pero no hay confirmacion en la documentacion.
- Uso comercial: la licencia es MIT, por lo que no impone restricciones conocidas, pero el archivo no documenta condiciones heredadas del modelo base ni de los modelos fusionados.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia publica de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dicksondickson/Uni-Merge-Qwen4-35B-A3B-General-10in1-oQ6e-ngram-mtp
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Repositorio oMLX: https://github.com/jundot/omlx
