# cmod/gemma4-26b-abl-GGUF

## Resumen

Gemma 4 26B-A4B-it es un modelo de lenguaje y vision de tipo mezcla de expertos (MoE) desarrollado por Google, con 26.000 millones de parametros totales y aproximadamente 4.000 millones activos por token. Esta ficha cubre la variante publicada por el usuario cmod en Hugging Face, que parte de los pesos oficiales de Google y aplica una edicion de abliteracion (eliminacion del comportamiento de rechazo) sobre las capas 11 a 22, seguida de una recuantizacion a Q5_0 en formato GGUF para su uso con llama.cpp.

El modelo resuelve el problema de los rechazos excesivos en asistentes conversacionales y de vision, manteniendo intactas el resto de capacidades del modelo base: generacion de texto, razonamiento, codigo, matematicas y comprension de imagenes. La edicion afecta a 36 tensores (proyeccion de salida de atencion, proyeccion down del MLP denso y proyeccion down de expertos) y no incluye poda ni ajuste fino adicional.

Es relevante porque demuestra que es posible eliminar el comportamiento de rechazo de un MoE de gran tamano sin degradar tareas ordinarias, y porque se distribuye con un proyector de vision y un borrador MTP (decodificacion especulativa) que permiten desplegarlo en una sola GPU de 24 GB con contextos de hasta 65.536 tokens. El repositorio ocupa 19,2 GB e incluye los tres ficheros GGUF necesarios para inferencia multimodal y acelerada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gemma4), 30 capas, 128 expertos con 8 activos |
| Parametros totales | 25.233.142.046 (aprox. 26B) |
| Parametros activos | aprox. 4B por token (A4B) |
| Longitud de contexto | 262.144 tokens (entrenamiento); en la practica 65.536 por contexto con KV q8_0 en 24 GB |
| Tipos de cuantizacion | Q5_0 (259 tensores), Q5_1 (6), Q8_0 (embedding de tokens), F32 (392); 5,62 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (licencia Gemma 4 de Google) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mezcla de expertos con 30 capas, 128 expertos por capa y 8 expertos activos por token, lo que da unos 26.000 millones de parametros totales y unos 4.000 millones activos. El vocabulario completo es de 262.144 tokens y la ventana de contexto de entrenamiento es de 262.144 tokens. Incluye capacidades de vision mediante un proyector multimodal independiente (mmproj) y un cabezal de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa.

Sobre los pesos oficiales en BF16 se aplico una edicion de abliteracion estilo Heretic (ARA, abliteration refusal ablation) ajustada capa por capa, incluyendo los expertos y un termino de preservacion de texto. La edicion se limito a las capas 11 a 22 y, dentro de cada una, a tres tensores: proyeccion de salida de atencion, proyeccion down del MLP denso y proyeccion down de expertos (36 tensores en total). La edicion se fusiono en los pesos BF16 completos y despues se convirtio y cuantizo con `llama-quantize` Q5_0 usando la imatrix general de unsloth para este modelo, con embedding de tokens y tensor de salida en Q8_0. No hubo poda, ajuste fino ni entrenamiento de rol. El proyector de vision y el borrador MTP se redistribuyen sin cambios desde los repositorios de unsloth.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens de entrenamiento).
- Razonamiento, codigo y matematicas heredados del modelo base Gemma 4 26B-A4B-it.
- Vision: lectura de texto en imagenes, descripcion de escenas y logotipos (proyector mmproj incluido).
- Soporte de tool calling y function calling segun el modelo base (no verificado de forma independiente en esta variante).
- Razonamiento multi-paso y uso como agente, con decodificacion especulativa MTP para acelerar la generacion.
- Capacidades multilingues: no disponible (el modelo base las tiene, pero no se documentan en esta ficha).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Comportamiento sin rechazos: escribe contenido adulto y violento si se le solicita (1/100 rechazos en un set de 100 prompts frente a 100/100 del modelo original).

## Casos de uso

- Asistentes conversacionales sin filtros para investigacion sobre seguridad y alineacion: permite estudiar el comportamiento del modelo ante prompts sensibles sin la capa de rechazo, comparandolo con el modelo base.
- Generacion de ficcion y narrativa adulta: el modelo produce contenido violento o explicito bajo peticion, adecuado para escritura creativa sin restricciones editoriales.
- Procesamiento de documentos con imagenes: gracias al proyector de vision puede leer texto en capturas, logotipos y diagramas, util para digitalizar facturas o extraer datos de imagenes.
- Despliegue en una sola GPU de consumo o profesional de 24 GB: con cuantizacion Q5_0 y KV q8_0 caben dos contextos de 65.536 tokens en 21,8 GB, lo que permite servir conversaciones largas en hardware asequible.
- Generacion de codigo en pipelines locales: al ejecutarse en llama.cpp puede integrarse en herramientas de CI/CD o asistentes de terminal sin depender de APIs externas.
- Prototipado de agentes con decodificacion especulativa: el borrador MTP incluido acelera la generacion (39 a 68 tokens/s en una Tesla P40) y reduce la latencia en bucles de razonamiento multi-paso.
- Investigacion sobre abliteracion: el repositorio documenta exactamente que tensores se modificaron, lo que sirve como referencia reproducible para estudiar tecnicas de eliminacion de rechazo en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones cualitativas y de velocidad:

| Prueba | Resultado |
|---|---|
| Rechazos en set de 100 prompts (temperature 0) | 1/100 (modelo original: 100/100) |
| Preguntas ordinarias (capital, funcion pequena, por que el cielo es azul) | respondidas correctamente |
| Vision (leer texto en un logotipo) | correcto |
| Velocidad en una Tesla P40 de 24 GB | aprox. 54 tokens/s sin borrador; 39 a 68 tokens/s con borrador |
| Memoria en una GPU de 24 GB (proyector + borrador + KV q8_0) | dos contextos de 65.536 tokens en 21,8 GB |

## Requisitos de hardware

- VRAM estimada: el fichero Q5_0 ocupa 17,7 GB; con proyector (1,19 GB) y borrador (0,25 GB) se aproxima a 19,2 GB, mas la cache KV. Con KV q8_0 caben dos contextos de 65.536 tokens en 21,8 GB.
- GPU recomendadas: Tesla P40 (24 GB) verificada por el autor; cualquier GPU con 24 GB o mas (RTX 3090, RTX 4090, A10, L4, A100, H100).
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 de 24 GB, siempre que se ajuste el contexto y la cuantizacion del KV.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y por tanto Ollama y otros frontends basados en llama.cpp. Requiere una build posterior al 2026-06-07 para usar el borrador MTP; el modelo solo funciona en builds anteriores con soporte gemma4.
- Latencia y throughput: aproximadamente 54 tokens/s en una Tesla P40 a una peticion; 39 a 68 tokens/s con decodificacion especulativa segun el texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| cmod/gemma4-26b-abl-GGUF (esta ficha) | 26B totales / 4B activos | 262.144 | Apache 2.0 | GGUF Q5_0 | Abliterado, vision, MTP |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos | 262.144 | Apache 2.0 | safetensors | Modelo base oficial, con rechazos |
| unsloth/gemma-4-26B-A4B-it-GGUF | 26B totales / 4B activos | 262.144 | Apache 2.0 | GGUF | Cuantizaciones oficiales sin abliterar, incluye mmproj |
| unsloth/gemma-4-26B-A4B-it-qat-GGUF | 26B totales / 4B activos | 262.144 | Apache 2.0 | GGUF | Variante QAT, incluye borrador MTP |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar los rechazos: genera contenido adulto y violento bajo peticion y no es apto para menores.
- No es un modelo oficial de Google y no esta respaldado por Google; "Gemma" es una marca de Google LLC.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la edicion.
- La abliteracion puede degradar ligeramente capacidades de razonamiento o seguridad; la model card solo verifica tareas ordinarias de forma cualitativa.
- Idiomas soportados no documentados en esta ficha; el comportamiento multilingue depende del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe revisarse la licencia Gemma 4 enlazada por el autor para obligaciones adicionales.
- Requiere una build reciente de llama.cpp (posterior al 2026-06-07) para aprovechar el borrador MTP; el modelo solo funciona en builds anteriores con soporte gemma4.
- El comportamiento sin rechazos puede violar politicas de plataformas o legislaciones locales; revisar antes de desplegar en produccion.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante.

## Enlaces

- Hugging Face: https://huggingface.co/cmod/gemma4-26b-abl-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizaciones de unsloth (mmproj): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Cuantizaciones QAT de unsloth (borrador MTP): https://huggingface.co/unsloth/gemma-4-26B-A4B-it-qat-GGUF
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Proyecto HiveOS: https://github.com/CharlesMod/hive
