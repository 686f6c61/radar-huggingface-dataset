# arbo-team/gemma-3-1b-makna-gandul-gguf

## Resumen

Gemma 3 1B Makna Gandul (GGUF) es un ajuste fino ligero del modelo base `google/gemma-3-1b-it` desarrollado por el equipo `arbo-team`. Su proposito concreto es la traduccion y anotacion de textos arabes clasicos (matan de kitab kuning) a la llamada "makna gandul" en javanes de pesantren, es decir, la glosa interlineal en javanes con marcadores de i'rab clasicos (utawi, iku, sapa, apa, ing, saking, etc.) que se emplea tradicionalmente en las escuelas islamicas javanesas.

El modelo se ha entrenado mediante LoRA sobre 6.242 pares de matan arabe y glosa javanesa (11.236 lineas de entrenamiento, con y sin harakat). Se distribuye unicamente en formato GGUF cuantizado en Q6_K (973 MB), pensado para ejecutarse en equipos con VRAM muy limitada (2 GB, como una NVIDIA GeForce MX150), y se presenta como alternativa ligera al modelo principal del mismo equipo, `arbo-team/gemma-4-e2b-makna-gandul-gguf` (3.24 GB).

Su relevancia es de nicho pero clara: cubre una tarea linguistica muy especifica (glosa de arabe clasico a javanes de pesantren) en un formato que cabe en hardware de consumo, con soporte para `llama.cpp` y `llama-server`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-3-1b-it`; detalles internos no disponibles en la ficha) |
| Parametros totales | 999.885.952 (~1B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de ejecucion usan `-c 2048` |
| Tipos de cuantizacion | Q6_K (unico archivo publicado: `gemma3_1b_gandul_v4_q6_k.gguf`, 973 MB). Los benchmarks mencionan tambien Q8_0, pero no se distribuye en el repo |
| Idiomas soportados | arabe (ar), javanes (jv), indonesio (id) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de aproximadamente 1.000 millones de parametros. Sobre esa base se aplico un ajuste fino con LoRA utilizando 6.242 pares de matan arabe y su correspondiente makna gandul javanesa de pesantren, lo que totaliza 11.236 lineas de entrenamiento que incluyen tanto texto vocalizado (berharakat) como sin vocalizar (gundul).

No se especifican en la informacion disponible hiperparametros del LoRA (rango, alpha, epochs), composicion exacta del dataset, ni si hubo etapas de RLHF o DPO adicionales. Tampoco se documentan innovaciones tecnicas propias del ajuste; el valor del modelo reside en el dominio especializado del corpus y en el empaquetado GGUF optimizado para VRAM reducida.

## Capacidades

- Traduccion/glosa de matan arabe clasico a javanes de pesantren en formato `<matan arab> : <makna gandul jawa pesantren>`.
- Generacion de glosa con marcadores de i'rab clasicos (utawi, iku, sapa, apa, ing, saking, ing dalem, kelawan, ing atase, keduwe/marang, hale, lamun, mangka, saktemene, kejaba).
- Manejo de texto arabe vocalizado (con harakat) y sin vocalizar.
- Conversacion de un solo turno orientada a la tarea (system prompt + user prompt); no se documenta soporte de tool calling ni de agentes multi-paso.
- Capacidades multilingues limitadas al arabe, javanes e indonesio segun los metadatos del modelo.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Glosa automatica de kitab kuning para estudiantes de pesantren: el modelo recibe un fragmento de matan arabe y devuelve la glosa interlineal en javanes con marcadores de i'rab, acelerando la preparacion de materiales de estudio.
- Digitalizacion y anotacion de manuscritos: procesar lotes de lineas arabes de textos clasicos y generar glosas javanesas como capa interlineal para ediciones digitales.
- Herramienta de apoyo en aula: ejecutada en un portatil con GPU de 2 GB (MX150) mediante `llama-server`, permite al docente obtener una primera glosa que luego revisa manualmente.
- Asistente de traduccion en indonesio/javanes: servir como backend de una interfaz conversacional para consultas puntuales sobre vocabulario arabe clasico.
- Prototipado de pipelines de NLP de bajo recurso: por su tamano (~1B parametros, 973 MB en Q6_K), es adecuado para experimentar con ajustes LoRA en dominios linguisticos minoritarios sin infraestructura de GPU grande.
- Despliegue en entornos con hardware restringido: el modelo funciona en equipos con 2 GB de VRAM (medido: 1.047 MiB en una MX150 con `-ngl 99 -c 2048`), lo que permite integraciones locales sin depender de la nube.
- Generacion de datos sinteticos de glosa javanesa: usar el modelo para producir glosas candidatas que luego se filtran y corrigen, ampliando corpus de entrenamiento para modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta mediciones de rendimiento en hardware:

| Plataforma | Configuracion | VRAM | Arranque | Velocidad |
|---|---|---|---|---|
| Laptop con NVIDIA GeForce MX150 2 GB | `llama-server -ngl 99 -c 2048` | 1.047 MiB / 2.048 MiB | 9,31 s | 4,43 s/clausula (12 clausulas en 53,15 s) |
| Desktop con RTX 5060 Ti 16 GB | `llama-server -ngl 99 -c 2048` | no disponible | no disponible | 0,30 s/clausula (Q8_0) a 0,62 s/clausula (Q6_K, CPU ocupada) |

## Requisitos de hardware

- VRAM estimada: ~1 GB para el archivo Q6_K (973 MB de pesos) mas overhead de contexto; medido en 1.047 MiB con `-c 2048`.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; probado en NVIDIA GeForce MX150 (2 GB) y RTX 5060 Ti (16 GB). Tambien cabe en A100, H100 o RTX 4090, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, incluidas GPUs integradas o de portatil con 2 GB; con `-ngl 0` podria ejecutarse en CPU, aunque no se documenta ese caso.
- Opciones de despliegue: `llama.cpp` / `llama-server` (formato GGUF). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 4,43 s por clausula en MX150 2 GB; 0,30-0,62 s por clausula en RTX 5060 Ti 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `arbo-team/gemma-3-1b-makna-gandul-gguf` (este) | ~1B | no disponible (ejemplos usan 2048) | Gemma | GGUF (Q6_K) | Repo HF, 0 descargas, 0 likes |
| `arbo-team/gemma-4-e2b-makna-gandul-gguf` | no disponible (repo de 3,24 GB) | no disponible | no disponible en la ficha | GGUF | Repo HF del mismo autor; recomendado para mayor precision en vocabulario arabe clasico raro |
| `google/gemma-3-1b-it` (base) | ~1B | no disponible en la ficha | Gemma | safetensors (base) | Repo oficial de Google; no especializado en makna gandul |

La comparativa con otros modelos especializados en glosa javanesa no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision limitada en vocabulario arabe clasico poco frecuente: la propia model card recomienda usar el modelo mayor `gemma-4-e2b-makna-gandul-gguf` (3,24 GB) para maxima exactitud en esos casos.
- Riesgo de alucinacion en la generacion de glosas: al ser un ajuste fino con LoRA sobre un corpus pequeno (6.242 pares), es probable que produzca glosas plausibles pero incorrectas en terminos gramaticales; se recomienda revision humana en contextos academicos o religiosos.
- Cobertura linguistica restringida a arabe, javanes e indonesio; el rendimiento fuera de esos idiomas no esta documentado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de uso de Google Gemma, que imponen obligaciones (incluida la redistribucion de los terminos y restricciones de uso). Debe revisarse antes de integrarlo en productos.
- Modelo de nicho con 0 descargas y 0 likes en el Hub en el momento de la consulta: no hay validacion externa de la comunidad.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso; no es adecuado para tareas generales fuera de la glosa arabe-javanesa.
- El unico archivo publicado es Q6_K; no hay variantes Q4_K_M, Q5_K_M ni Q8_0 en el repo, lo que limita el ajuste fino de memoria/calidad.
- La longitud de contexto real soportada no esta documentada; los ejemplos usan 2048 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/gemma-3-1b-makna-gandul-gguf
- Modelo principal del mismo equipo: https://huggingface.co/arbo-team/gemma-4-e2b-makna-gandul-gguf
- Modelo base: `google/gemma-3-1b-it` (no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponible
