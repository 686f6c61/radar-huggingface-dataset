# haihengh/Qwen3.6-35B-A3B-finch-3bit

## Resumen

Qwen3.6-35B-A3B-finch-3bit es una cuantizacion de 3 bits del modelo Qwen3.6-35B-A3B, publicada por el usuario haihengh en Hugging Face. No es un modelo entrenado desde cero, sino una conversion del checkpoint original de Qwen (Apache-2.0) a un formato propietario denominado `.finch`, disenado para el motor de inferencia FinchMoE y su aplicacion de escritorio para Apple Silicon. El objetivo es ejecutar un modelo MoE de 35B parametros totales con unos 2 GB de RAM residente en equipos Mac con memoria unificada limitada, mediante streaming de expertos desde SSD.

La cuantizacion aplica 3 bits afines a los expertos enrutados (grupo 64, escala y sesgo en BF16), 4 bits a atencion, GDN y expertos compartidos, 8 bits a atencion lineal y router, y 4 bits a embeddings. El repositorio ocupa 14,93 GiB, aproximadamente 4,8 veces menos que los 71,9 GB del checkpoint BF16 de origen, y segun el autor mantiene paridad en HumanEval con la build de 4 bits.

Su relevancia actual es acotada pero especifica: demuestra que es viable comprimir agresivamente los expertos de un MoE y desacoplarlos de la memoria residente para inferencia en hardware de consumo Apple, sin depender de llama.cpp. La contrapartida es que requiere un runtime propio (FinchMoE) y no es directamente cargable en ecosistemas estandar como vLLM, Ollama o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal (GDN) y atencion estandar; expertos enrutados por capa |
| Parametros totales | 35B (segun nombre del modelo base; no se detalla desglose en la informacion disponible) |
| Parametros activos | 3B (segun nombre del modelo base; no se detalla en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 3 bits afines en expertos enrutados (grupo 64, escala y sesgo BF16); 4 bits en atencion, GDN, expertos compartidos y embeddings; 8 bits en atencion lineal y router |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.finch` (manifest.json, model_weights.bin, packed_experts/layer_00..39.bin, layout.json, tokenizer/) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, que combina atencion estandar con atencion lineal (referida en la model card como GDN) y expertos compartidos junto a expertos enrutados. La model card de esta cuantizacion no aporta datos sobre el entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento.

La innovacion tecnica de esta publicacion reside en la cuantizacion y el runtime. Los expertos enrutados se almacenan a 3 bits con cuantizacion afin por grupos de 64 y se empaquetan en 40 ficheros (uno por capa, 336 MiB cada uno, con 256 expertos de 1,31 MB). El motor FinchMoE hace streaming de esos expertos desde SSD bajo demanda, manteniendo en RAM solo los pesos no expertos (1,76 GiB) y una estructura de layout de 21,4 MiB. La model card menciona que un experimento previo de 3 bits (septiembre de 2026) obtuvo 28/164 en HumanEval y que el fallo se atribuyo a kernels int3 del runtime archivado, no al formato; la verificacion corregida se documenta en el repositorio del motor. No se menciona decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles, con soporte de plantilla de chat incluida en `tokenizer/`.
- Generacion de codigo: el autor reporta 90,9% pass@1 en HumanEval y 86,6% en HumanEval+ con decodificacion greedy.
- Razonamiento y matematicas: no se documentan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- Capacidades especiales: ninguna documentada (sin vision, audio ni modo de razonamiento explicito).
- Inferencia con streaming de expertos desde SSD y verificacion de integridad por digests al cargar.

## Casos de uso

- Ejecucion local de un MoE de 35B en Mac con 16 GB de memoria unificada: el streaming de expertos permite cargar el modelo con unos 2 GB residentes, algo inviable con el checkpoint BF16 de 71,9 GB. Es adecuado para desarrolladores que quieren probar un modelo grande sin GPU dedicada.
- Asistente de programacion en local: con 90,9% en HumanEval y un servidor compatible con OpenAI, puede integrarse en editores o scripts que consuman la API local para autocompletado y generacion de funciones en ingles.
- Prototipado de pipelines de codigo en CI: el servidor FinchMoEServer expone una API OpenAI-compatible en un puerto local, lo que permite sustituir llamadas a APIs remotas en tareas de generacion de tests o refactorizacion acotada.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores que comparan 2, 3 y 4 bits en MoE pueden usar este checkpoint junto al README del motor, que documenta la comparativa completa.
- Investigacion sobre inferencia con offloading a SSD: el formato `.finch` y el layout de expertos sirven como referencia para estudiar latencias de streaming y consumo de memoria en Apple Silicon.
- Despliegue de bajo consumo en equipos de sobremesa Mac: para tareas de generacion de texto en ingles con requisitos de memoria estrictos, el modelo ofrece un equilibrio entre calidad y huella de 14,93 GiB en disco.
- Pruebas de integracion de runtimes alternativos: util para validar compatibilidad de plantillas de chat Qwen y protocolos OpenAI en un motor distinto de llama.cpp.

## Benchmarks y rendimiento

EvalPlus HumanEval, decodificacion greedy (T=0), una muestra, limite de 768 tokens, ejecutado a traves del servidor OpenAI-compatible del motor FinchMoE:

| Metrica | 3-bit (este) | 4-bit |
|---|---:|---:|
| HumanEval pass@1 | 90,9% (149/164) | 90,9% (149/164) |
| HumanEval+ pass@1 | 86,6% (142/164) | 87,8% (144/164) |

Rendimiento en un Mac mini M4 (16 GB), casos `real-generation-v1`:

| Longitud de prompt | Prompt processing (tok/s) | Decode (tok/s) |
|---:|---:|---:|
| 50 tokens | 21,4 | 10,0 |
| 414 tokens | 54,6 | 10,8 |
| 2.928 tokens | 46,9 | 12,1 |

El autor indica que la tasa de decodificacion es 1,4-1,7 veces la de la build de 4 bits, con un 20% menos de disco. No se han publicado resultados de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: unos 2 GB residentes segun el autor; el resto de pesos (expertos) se leen desde SSD. El repositorio completo ocupa 14,93 GiB en disco.
- GPU recomendadas: Apple Silicon con Metal; el autor reporta mediciones en un Mac mini M4 de 16 GB. No se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con al menos 16 GB de memoria unificada y SSD con espacio para 14,93 GiB. No hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: motor FinchMoE (aplicacion Mac o servidor CLI `FinchMoEServer` compatible con OpenAI). No es compatible con vLLM, llama.cpp, Ollama ni TGI segun la informacion disponible.
- Latencia y throughput: prompt processing de 21,4 a 54,6 tok/s y decode de 10,0 a 12,1 tok/s en M4 mini de 16 GB, segun la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-finch-3bit | 35B totales / 3B activos | No disponible | 90,9% | Apache-2.0 | Formato `.finch`, solo FinchMoE |
| Qwen3.6-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Pesos BF16, 71,9 GB |
| Build FinchMoE 4-bit | 35B totales / 3B activos | No disponible | 90,9% | Apache-2.0 | Formato `.finch`, 4 bits |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language`; no hay evidencia de capacidades multilingues.
- Requiere el runtime FinchMoE y Apple Silicon con Metal; no es portable a ecosistemas estandar de inferencia.
- La cuantizacion a 3 bits puede degradar tareas distintas de generacion de codigo; no se han publicado evaluaciones en razonamiento, matematicas ni tool calling.
- El autor documenta un experimento previo de 3 bits con resultado anomalo (28/164 en HumanEval) atribuido a kernels del runtime; conviene verificar la version del motor antes de usar en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y la cuantizacion deben cumplir las condiciones de atribucion correspondientes.
- El rendimiento depende del SSD: el streaming de expertos introduce latencia variable segun la velocidad de disco y la cache.
- No hay datos sobre longitud de contexto efectiva ni sobre comportamiento con prompts largos mas alla de los 2.928 tokens medidos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/haihengh/Qwen3.6-35B-A3B-finch-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio del motor FinchMoE: https://github.com/haihengh/finchMoE
