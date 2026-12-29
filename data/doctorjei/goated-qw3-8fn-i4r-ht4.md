# doctorjei/Goated-Qw3.8FN-I4R-HT4

## Resumen
Goated-Qw3.8FN-I4R-HT4 es una cuantización GGUF del modelo Qwen/Qwen3.8-Flash-Next realizada por el autor doctorjei para su runtime personalizado Goated (derivado de Gufo). El proyecto ofrece pesos de 4,38 bits por peso de media dirigidos a equipos con memoria limitada, empleando un esquema híbrido que aplica cuantización de 4 bits a los expertos enrutados (Goat), códigos trellis de 5 bits EXL3 a la atención y a los expertos compartidos, y Q8_0/Q6_K al resto del tronco. La arquitectura del modelo base corresponde a un transformer con mezcla de expertos (MoE) y atención lineal, con 51.200.245.760 parámetros totales según los metadatos del Hub y una ventana de contexto de 131.000 posiciones (estimada a partir de la propia model card, que menciona ventanas de 8K en la evaluación y un prompt de sistema de 50K tokens).

El problema que aborda es la ejecución de modelos MoE grandes en hardware sin capacidad para mantenerlos íntegros en memoria: el formato permite streaming de expertos desde disco con una caché configurable, y se acompaña de un borrador especulativo DFlash2 (más un head MTP opcional para modelos MTP) y de una tabla de n-grams en un archivo separado leída bajo demanda. El repo ocupa 241,8 GB, de los cuales los dos shards principales suman 68,8 GB, la tabla de n-grams 28,8 GB, el borrador DFlash2 0,36 GB, el proyector de imagen 0,91 GB y el archivo MTP 1,55 GB. Es relevante porque documenta un pipeline de cuantización MoE de nueva generación (Goat/EXL3) y una mejora medible respecto a la versión 0.2, pasando de una divergencia KL ponderada de 56,78 a 37,13 en textos de prosa y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atencion lineal (linaje Qwen3.8-Flash-Next; inferido a partir de las menciones a expertos enrutados, expertos compartidos y atencion lineal presente en la model card) |
| Parametros totales | 51.200.245.760 |
| Parametros activos | No disponible |
| Longitud de contexto | 131.000 posiciones (inferido de la evaluacion; el modelo usa ventanas de 8K en el calculo de KL y admite system prompts de 50K tokens) |
| Tipos de cuantizacion | Mixta: Goat4s6 (4 bits) para expertos enrutados, Goat3s6 (3 bits) en gate y up de las cuatro primeras capas, EXL3-5b (5 bits, codigos trellis) para atencion (QKV y gate), atencion output, expertos compartidos y claves de n-gram; Q8_0 para atencion lineal output, Q/K/V de atencion, indexer, up projections de los mixers, embedding y valores de n-gram; Q6_K para output head y down projections de los mixers; tensores pequenos en BF16 o F32; tabla de n-grams en IQ4_NL (archivo aparte); borrador DFlash2 en Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (campo license_name; el borrador DFlash2 se incluye bajo Apache 2.0) |
| Formato de pesos | GGUF (sharded en dos ficheros, mas ficheros auxiliares de n-gram table, mmproj, drafter y MTP) |

## Arquitectura y entrenamiento
El modelo base, Qwen/Qwen3.8-Flash-Next, es un MoE con 51.200.245.760 parámetros totales según los metadatos de Hugging Face Hub, con bloques de mezcla de expertos junto a una atención de tipo lineal; la model card describe explícitamente la existencia de expertos enrutados, expertos compartidos, un indexer y mixers con proyecciones up y down, lo que confirma una arquitectura híbrida de atención clásica y lineal con MoE. El autor no documenta datos de preentrenamiento, número de tokens, composición del dataset ni el uso de RLHF o DPO; todos esos datos deben consultarse en la model card del modelo base.

La contribución del autor es la cuantización. Los expertos enrutados se almacenan con 4 bits y una escala por grupo de 64 valores (esquema Goat4s6), salvo gate y up de las cuatro primeras capas que se reducen a 3 bits (Goat3s6); cada experto se guarda como una única slab para poder ser cargado por streaming desde disco. La atención QKV, el gate, la atención output, los expertos compartidos y las claves de n-gram usan códigos trellis EXL3 de 5 bits. El resto de capas sensibles (atención lineal output, Q/K/V, indexer, up projections de los mixers, embedding, valores de n-gram) permanece en Q8_0, y el output head y las down projections de los mixers se comprimen en Q6_K. La media global es de 4,38 bits por peso (4,27 en expertos enrutados, 7,08 en el resto). La generación especulativa se sirve mediante el borrador DFlash2 de incoai en Q4_K_M (adaptación que la model card describe como "drafting"), más un archivo MTP opcional que es el último release con head MTP. La tabla de n-grams se guarda aparte en IQ4_NL y se lee de disco según sea necesario, lo que reduce el coste de memoria residente. Todas las innovaciones son de formato y runtime, no de entrenamiento del modelo base.

## Capacidades
- Generacion de texto: modelo multimodal de tipo image-text-to-text con pipeline image-text-to-text.
- Razonamiento y codigo: las pruebas mostradas en la model card cubren ejercicios de programacion en C, C++, Rust y Python con un limite de 32K tokens de pensamiento; la cuantizacion aprobo 23 de 24 tareas selectas.
- Capacidad matematica y de resolucion de problemas: no disponible.
- Soporte de tool calling y function calling: no disponible en la model card (depende del modelo base Qwen3.8-Flash-Next).
- Agentes y razonamiento multi-paso: no disponible de forma explicita; la evaluacion usa respuestas largas y ventanas de 8K tokens, lo que sugiere un contexto amplio adecuado para tareas multi-turno.
- Capacidades multilingues: no disponible (el campo de idiomas del Hub aparece vacio).
- Vision: si; el repo incluye mmproj-BF16.gguf (0,91 GB) procedente de unsloth/Qwen3.8-Flash-Next-GGUF para entrada de imagen.
- Modo thinking: no disponible (no hay referencia al etiquetado think).
- Generacion especulativa: drafting con DFlash2 (aceptacion del 65,0% en la medicion del autor) y head MTP opcional.
- Streaming de expertos: el runtime puede mantener los expertos enrutados en disco y servir las generaciones desde una cache dimensionada a la memoria disponible.

## Casos de uso
- Inferencia local de un MoE grande en Strix Halo: el formato esta disenado para ejecutarse en un APU Strix Halo (gfx1151) con el runtime goated-halo; el autor mide 17,17 ms por token en decodificacion con prompt de sistema de 50K tokens, lo que permite usar el modelo como asistente local interactivo.
- Asistente de programacion en C, C++, Rust y Python: las pruebas de Exercism con limite de 32K tokens de pensamiento muestran 23 de 24 aciertos en seis tareas dificiles, por lo que sirve para resolver ejercicios o generar parches con tests automatizados.
- Analisis de imagen y documento escaneado: la inclusion de mmproj-BF16.gguf habilita entrada multimodal para tareas de descripcion de imagen y lectura de capturas o diagramas, siempre que el runtime soporte el proyector.
- Servicio de chat multi-turno con contexto largo: con 131K posiciones de contexto (inferidas) puede mantener conversaciones largas con system prompts de 50K tokens, algo util en RAG sobre documentos extensos o en revisiones de codigo de repositorios grandes.
- Despliegue con presupuesto de memoria restringido: el streaming de expertos permite servir el modelo en equipos donde los 68,8 GB de los shards principales no caben en RAM/VRAM, manteniendo resultados identicos al modo todo-en-memoria (verificado con la version 0.2).
- Evaluacion y experimentacion de tecnicas de cuantizacion MoE: la model card reporta KL divergencias y aceptacion de drafting, lo que convierte este repo en un banco de pruebas para investigar formatos Goat y EXL3 frente al modelo BF16.
- Generacion acelerada por drafting especulativo: el borrador DFlash2 (0,36 GB, Q4_K_M) permite reducir el coste de decodificacion alli donde el throughput sea el cuello de botella (aceptacion del 65%).

## Benchmarks y rendimiento

Divergencia KL media de las distribuciones del siguiente token frente al modelo BF16 (multiplicada por 1000, menor es mejor), ventanas de 8K tokens, dos textos de prosa y dos de codigo, unos 131.000 posiciones, ponderacion 62,5% codigo y 37,5% prosa, medido con la misma build de Goated del 27 de diciembre:

| Release | Tamano de ficheros principales | Prosa | Codigo | Ponderado |
|---|---:|---:|---:|---:|
| 0.2 | 62,6 GiB | 58,64 | 55,66 | 56,78 |
| 0.3 (esta release) | 64,1 GiB | 36,38 | 37,57 | 37,13 |

Rendimiento medido en Goated runtime 0.3.20261228 sobre Strix Halo (gfx1151), una sesion, DFlash2 drafting, temperatura 0, KV cache q8_0, conversacion de siete turnos desde un system prompt de 50K tokens con hasta 1024 tokens por respuesta (dos ejecuciones):

| Medida | Valor |
|---|---:|
| Decodificacion | 17,17 ms por token |
| Prefill primer turno | 0,56 ms por token |
| Prefill en turnos con cache | 0,60 ms por token nuevo |
| Aceptacion del draft | 65,0% |

Pruebas de programacion: en seis tareas de Exercism (C, C++, Rust y Python, con sus tests, 32K tokens de pensamiento) en las que builds anteriores discrepaban, cuatro semillas cada una, esta release aprobo 23 de 24. El autor indica que hay una comparativa completa de 520 respuestas en ejecucion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM para inferencia: los shards principales suman 68,8 GB; con la tabla de n-grams aparte (28,8 GB sobre disco) y los ficheros auxiliares (mmproj 0,91 GB, DFlash2 0,36 GB, MTP 1,55 GB), la carga completa exige aproximadamente 70-100 GB dependiendo de si se mantienen residentes tabla y drafter.
- GPU recomendadas: el autor solo ha publicado mediciones sobre APU Strix Halo (gfx1151). No hay datos para A100, H100, RTX 4090 u otras GPU; el runtime Goated se publica para Linux y Windows.
- Cabe en GPU de consumo: no de forma completa; 68,8 GB de pesos exceden cualquier GPU consumer actual. El streaming de expertos permite ejecutarlo en un unico host con memoria inferior, a costa de lectura desde disco.
- Opciones de despliegue: requiere el runtime Goated (doctorjei/goated-halo, tag goated-0.3.20261228 o posterior); llama.cpp y Gufo en su version upstream no pueden cargar todavia estos formatos (el autor indica que esta enviando PR para integrarlos). El servidor se lanza con `gufo serve llm --model Goated-Qw3.8-FN-4.38bpw-00001-of-00002.gguf` y acepta `--mtp-model`, `--speculative off`, `--stream-experts` y `--expert-cache-bytes N`.
- Latencia y throughput estimados: decodificacion de 17,17 ms por token, prefill de 0,56 ms por token en primer turno y 0,60 ms por token nuevo en turnos con cache, con drafting DFlash2 y KV cache q8_0. Traducido, alrededor de 58 tokens por segundo en decodificacion en esa configuracion.
- El streaming se midio con los ficheros de la version 0.2 (resultados identicos al modo todo-en-memoria); no hay todavia mediciones de streaming con esta release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Goated-Qw3.8FN-I4R-HT4 (esta ficha) | 51.200.245.760 (total; activos no disponibles) | 131.000 (inferido) | KL ponderada 37,13; 23/24 en Exercism; 17,17 ms/token en Strix Halo | Qwen Community License 1.0 (borrador DFlash2 Apache 2.0) | Repo GGUF en HF; requiere runtime goated-halo |
| Goated 0.2 (I4R7S/HT4) | 51.200.245.760 (mismo base) | No disponible | KL ponderada 56,78; streaming verificado | Qwen Community License 1.0 | Historial del mismo repo |
| Qwen/Qwen3.8-Flash-Next (BF16, modelo base) | 51.200.245.760 (total; activos no disponibles) | No disponible | Referencia para las mediciones de KL | Qwen Community License 1.0 | Disponible en HF como modelo base |
| unsloth/Qwen3.8-Flash-Next-GGUF | No disponible | No disponible | No disponible (solo se reutiliza su mmproj-BF16.gguf) | No disponible en la informacion | Disponible en HF |
| incoai/Qwen3.8-Flash-Next-DFlash2-GGUF | No disponible (borrador de generacion especulativa) | No disponible | Aceptacion 65,0% como drafter en esta ficha | Apache 2.0 | Disponible en HF |

## Limitaciones y advertencias
- Compatibilidad de runtime: los pesos no se pueden cargar en llama.cpp ni en Gufo upstream; solo funcionan con Goated (doctorjei/goated-halo, tag goated-0.3.20261228 o superior). La integracion en Gufo upstream solo ha sido anunciada como PR pendiente.
- Restricciones de licencia: el modelo hereda Qwen Community License 1.0, que no equivale a Apache 2.0 ni MIT; debe revisarse antes de uso comercial. El borrador DFlash2 se distribuye aparte con licencia Apache 2.0 y no impone condiciones sobre el modelo principal.
- Discrepancia de nomenclatura: el ID del repo es Goated-Qw3.8FN-I4R-HT4 pero los ficheros de esta release se renombran a Goated-Qw3.8-FN-4.38bpw; la tabla de n-grams debe renombrarse o redescargarse si se actualiza desde 0.2, y los ficheros antiguos (0.1, 0.2) permanecen en el historial y exigen runtimes antiguos.
- Riesgo de alucinacion: como cuantizacion de un modelo base, hereda el riesgo del modelo original; la cuantizacion no se evalua frente a MMLU u otros benchmarks publicos en la model card, solo frente a KL y pruebas de codigo.
- Sesgos: no hay informacion sobre sesgos del modelo base ni sobre los idiomas efectivamente soportados (el campo de idiomas del Hub aparece vacio).
- Evaluacion sesgada hacia codigo: el informe de calidad pondera un 62,5% codigo, por lo que las cifras de prosa son menos representativas; la medicion de ketering KL se ha hecho solo con cuatro textos.
- Limitacion de contexto e idioma: la ventana de 131K se infiere de la evaluacion y del tamanio de los prompts de prueba; no hay confirmacion oficial en la model card. El rendimiento en idiomas distintos del ingles no esta documentado.
- Rendimiento dependiente de hardware: todos los numeros de velocidad son de una unica maquina (Strix Halo) y de una build concreta; no hay datos para GPUs de servidor.
- Streaming no medido: las cifras de streaming de expertos proceden de la version 0.2 y no se han repetido con esta release; el modo `--speculative off` no tiene medicion publicada.
- Mantenimiento: la model card indica que las futuras releases solo incluirani el drafter DFlash2 y que el archivo MTP es el ultimo con head MTP; todo lugar que dependa de MTP debera adaptarse.

## Enlaces
- Hugging Face: https://huggingface.co/doctorjei/Goated-Qw3.8FN-I4R-HT4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Proyector de imagen (mmproj-BF16.gguf): https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2-GGUF
- Repositorio del runtime Goated: https://github.com/doctorjei/goated-halo
- Release del runtime goated-0.3.20261228: https://github.com/doctorjei/goated-halo/releases/tag/goated-0.3.20261228
- Fichero de licencia (referenciado en la model card): LICENSE
- Fichero de checksums (referenciado en la model card): SHA256SUMS
- Licencia Apache 2.0 del borrador (referenciada en la model card): LICENSE-Apache-2.0
