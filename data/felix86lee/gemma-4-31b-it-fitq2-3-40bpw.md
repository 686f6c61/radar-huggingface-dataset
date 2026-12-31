# felix86lee/Gemma-4-31B-it-FITQ2-3.40bpw

## Resumen

Gemma-4-31B-it-FITQ2-3.40bpw es una cuantizacion de 3,40 bits por peso del modelo instructivo Google Gemma 4 de 31B, publicada por el usuario felix86lee y creada para el motor de inferencia Hyangdan (HD_SM86) v1.0.0. No es un modelo entrenado desde cero, sino un checkpoint cuantizado del modelo base google/gemma-4-31B-it con el esquema propietario FITQ 2.0 (fq2), orientado a GPUs consumer de arquitectura sm86 como la RTX 3090.

Su relevancia practica es la eficiencia de memoria: segun el autor, el modelo completo con contexto de 256K ocupa 22,21 GiB en una unica RTX 3090 de 24 GB, con un tiempo de arranque de 6,17 s. Ademas incluye un drafter MTP oficial de Google (236 MB, KV adicional de 0 bytes) para decodificacion especulativa, que segun las mediciones del autor eleva el rendimiento hasta 191,8 tok/s en ciertas categorias, frente a 46,0 tok/s en autoregresivo puro.

El repositorio ocupa 20,5 GB en el Hub y sus metadatos declaran 6.125.709.348 parametros de pesos completos, un dato que no coincide con el nombre "31B" del base model y que conviene verificar antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/gemma-4-31B-it, con drafter MTP (multi-token prediction) acoplado; arquitectura interna no detallada en la model card |
| Parametros totales | 31B segun el nombre del modelo base; los metadatos del Hub declaran 6.125.709.348 pesos completos (discrepancia no resuelta) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (validado con NIAH a 32K y 128K: 3/3) |
| Tipos de cuantizacion | FITQ 2.0 fq2 a 3,40 bpw para el modelo principal; FITQ 2.0 fq4 para el drafter (rot_in=128, K=6) |
| Idiomas soportados | no disponibles en la model card (hay mediciones de rendimiento con prosa en coreano) |
| Licencia | no disponible |
| Formato de pesos | safetensors (library_name: hd_sm86) |

## Arquitectura y entrenamiento

La ficha disponible no detalla la arquitectura interna del modelo base: no se indica el numero de capas, la dimension del modelo, si Gemma 4 emplea atencion estandar o alguna variante hibrida, ni el regimen de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card solo confirma que el checkpoint deriva de google/gemma-4-31B-it, un modelo instructivo (sufijo -it), y que se redistribuye cuantizado con FITQ 2.0 a 3,40 bits por peso.

La innovacion tecnica documentada esta en el sistema de inferencia: HD_SM86 v1.0.0 combina el modelo cuantizado con un drafter MTP oficial de Google convertido a FITQ 2.0 fq4 (226 MiB, SHA-256 ed1e630e3b90ef6e8e1548729bc1fb15b0ba8de5591e8484bf34b0a83bc889e5). El drafter añade 0 bytes de KV cache y, segun el autor, produce salidas identicas bit a bit al autoregresivo en el 100 % de los casos medidos. No hay informacion sobre el proceso de cuantizacion (calibracion, dataset de calibracion, error de reconstruccion) ni sobre decodificacion especulativa fuera de ese drafter.

## Capacidades

- Generacion de texto en modo instructivo, heredada de google/gemma-4-31B-it.
- Contexto largo de hasta 256K tokens, con pruebas NIAH a 32K y 128K (3/3 en ambas).
- Tool calling: la model card reporta 4/4 en su bateria de pruebas de uso de herramientas.
- Rendimiento medido en coreano (prosa: 99,6 tok/s; SpeedBench en 8 categorias: 128,4-191,8 tok/s), lo que evidencia al menos capacidad multilingue en coreano; el resto de idiomas no se especifica.
- Decodificacion especulativa con drafter MTP integrado, sin coste adicional de KV cache.
- Segun la model card, coincide bit a bit con la generacion autoregresiva (no hay degradacion observable por el drafter).
- No se documentan capacidades de vision, audio, razonamiento explicito con etiquetas think ni agentes multi-paso mas alla del tool calling medido.

## Casos de uso

- Procesamiento de documentos largos en una workstation: con 256K de contexto y 22,21 GiB de huella en una RTX 3090, el modelo permite analizar informes, contratos o expedientes completos en una sola pasada sin fragmentar.
- Asistencia de codigo local en un equipo individual: el modelo, al ser instructivo, puede resolver tareas de generacion y explicacion de codigo sin recurrir a APIs externas.
- Tool calling en pipelines internos: las pruebas 4/4 de uso de herramientas respaldan integrarlo en flujos donde el modelo invoque funciones locales (busqueda, bases de datos, scripts) en entornos aislados.
- Aplicaciones en coreano: el rendimiento medido en prosa coreana (99,6 tok/s) lo hace utilizable para generacion y QA en ese idioma con latencia interactiva.
- Evaluacion de ingenieria de cuantizacion: el checkpoint sirve como referencia para estudiar el compromiso entre 3,40 bpw, contexto de 256K y calidad bit-exact frente a la version autoregresiva.
- Servidor local de inferencia para prototipos: con ds-server y el drafter empaquetado, se levanta un endpoint en 6,17 s, util para pruebas de concepto en hardware consumer.
- Recuperacion con contexto masivo (RAG de baja fragmentacion): la NIAH validada a 128K permite insertar bibliotecas de documentos en el prompt sin busqueda vectorial.

## Benchmarks y rendimiento

Las unicas mediciones publicadas son de rendimiento de inferencia realizadas por el autor en v1.0.0 (commit f38b392), no benchmarks de calidad tipo MMLU o HumanEval.

| Metrica | Resultado |
|---|---|
| SpeedBench, 8 categorias | 128,4 a 191,8 tok/s (hasta 4,17x sobre AR base de 46,0 tok/s) |
| Prosa en coreano | 99,6 tok/s |
| QA | 115,6 tok/s |
| Hard 131K | 141,5 tok/s |
| Prefill en frio 4K a 256K | 2.407 a 2.370 tok/s (decaimiento del 1,53 %) |
| Frontera 4K a 256K con 512 | round +4,42 % (256K a 86,16 tok/s) |
| Decaimiento continuo 0 a 4.096 | -6,80 % |
| AR frente a MTP (coincidencia bit a bit) | 100 % |
| fixed-12 | 12/12 |
| NIAH 32K / 128K | 3/3 |
| Uso de herramientas | 4/4 |
| Memoria residente con 256K | 22,21 GiB |
| Tiempo de arranque | 6,17 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,21 GiB con contexto completo de 256K en el motor HD_SM86, segun el autor.
- GPU objetivo: una unica RTX 3090 de 24 GB (arquitectura sm86), unica configuracion medida.
- Cabe en GPU consumer: si, en RTX 3090 de 24 GB; no hay datos para GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente el servidor ds-server del proyecto HD_SM86 (`ds-server --model-path <model_dir> --drafter-path <model_dir>/drafter`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI; la libreria declarada es hd_sm86, no estandar.
- Latencia y throughput: 6,17 s de arranque; 128,4-191,8 tok/s en SpeedBench; 86,16 tok/s al final de 256K; prefill de 2.370-2.407 tok/s.
- El drafter MTP ocupa 236 MB adicionales y 0 bytes de KV cache.

## Comparativa con modelos similares

No hay datos publicados que permitan comparar este checkpoint con otras cuantizaciones de Gemma 4 31B (por ejemplo variantes GGUF Q4_K_M o AWQ) en calidad o velocidad: la model card solo aporta cifras frente a su propio modo autoregresivo. La comparativa se limita a datos estructurales.

| Modelo | Parametros | Contexto | Formato | Motor | Licencia |
|---|---|---|---|---|---|
| felix86lee/Gemma-4-31B-it-FITQ2-3.40bpw | 31B (nombre base); 6,13B segun metadatos | 256K | FITQ 2.0 fq2, safetensors | HD_SM86 | no disponible |
| google/gemma-4-31B-it (base) | 31B | no disponible | original | segun libreria upstream | no disponible |
| Otras cuantizaciones de Gemma 4 31B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no indica la licencia del checkpoint ni aclara si hereda los terminos de Google Gemma; antes de uso comercial hay que verificar la licencia del modelo base en Hugging Face.
- La discrepancia entre "31B" en el nombre del modelo base y 6.125.709.348 parametros declarados en los metadatos del Hub no esta explicada; hay que validar el tamano real y, por tanto, las estimaciones de VRAM fuera del motor medido.
- La cuantizacion a 3,40 bpw puede degradar calidad frente al modelo original; el autor solo demuestra equivalencia bit a bit con su propio modo autoregresivo, no con el checkpoint sin cuantizar.
- No hay benchmarks de calidad publicados, por lo que no se puede cuantificar la perdida por cuantizacion en razonamiento, codigo o matematicas.
- El despliegue esta restringido al proyecto HD_SM86 (GitHub Felix-lee86/HD_SM86), de autor unico y sin ecosistema conocido; no hay soporte estandar en vLLM, llama.cpp, Ollama ni TGI.
- El modelo tiene 0 descargas y 1 like en el Hub, y fue creado el 30 de diciembre de 2026: es un artefacto recien publicado y sin validacion independiente.
- Solo se han medido rendimiento y tareas de contexto largo en coreano; el resto de idiomas y capacidades no estan documentados.
- Riesgo de alucinacion no evaluado; las pruebas NIAH (3/3) no sustituyen una evaluacion de fidelidad factual.
- Ignora reediciones de la model card en coreano que pueden aparecer desactualizadas respecto al repositorio; el codigo fuente del motor conviene revisarlo antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/felix86lee/Gemma-4-31B-it-FITQ2-3.40bpw
- Repositorio del motor HD_SM86: https://github.com/Felix-lee86/HD_SM86
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper o blog: no disponible
- Demo: no disponible
