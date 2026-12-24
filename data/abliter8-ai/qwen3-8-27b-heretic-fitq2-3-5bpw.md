# abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw

## Resumen

Qwen3.8-27B-Heretic-FITQ2-3.5bpw es un checkpoint cuantizado de forma experimental del modelo Umranz/Qwen3.8-27B-heretic, una variante "heretic" (presumiblemente con alineacion de seguridad reducida) del Qwen3.8-27B original de Qwen. Lo publica el usuario abliter8-ai en el Hub de Hugging Face y emplea el formato FITQ2 en el esquema de shards de ExLlamaV3, con un peso total de 14,109 GiB y una tasa efectiva de 4,3625 bits por parametro fuente.

El interes tecnico esta en el metodo de cuantizacion: adapta la asignacion por tensor de ISTA-DASLab y usa 256 filas de calibracion de 2.048 tokens procedentes de un corpus incluido. El autor publica una verificacion de deriva de texto (perplejidad y divergencia KL) sobre tokens en ingles, chino y frances, lo que permite medir la fidelidad del empaquetado frente al checkpoint BF16 de origen.

No obstante, el modelo carece de ficha completa: no se declaran licencia, idiomas soportados ni pipeline, y el checkpoint no tiene descargas ni likes en el momento de la consulta. Las pruebas de referencia requieren versiones fijadas por commit de ExLlamaV3 y GPTQModel, por lo que el despliegue no es autosuficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos de lenguaje y vision derivados de un checkpoint BF16; incluye tensores MTP (multi-token prediction) del release oficial. Tag de arquitectura en Hub: qwen3_5 |
| Parametros totales | 7.570.140.160 (segun metadatos del Hub); el nombre del modelo indica 27B, discrepancia no resuelta |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ2 (formato de empaquetado propio, 4,3625 bits por parametro fuente, 14,109 GiB en shards) para ExLlamaV3; requiere decodificador de tensor FITQ |
| Idiomas soportados | no disponible (la evaluacion de deriva cubre ingles, chino y frances) |
| Licencia | no disponible |
| Formato de pesos | safetensors en esquema de shards de ExLlamaV3 (exl3); requiere parche sobre ExLlamaV3 y GPTQModel |
| Tamano del repositorio | 15,2 GB |
| Modelo base | Umranz/Qwen3.8-27B-heretic |
| Calibracion | 256 filas de 2.048 tokens de un corpus mixto incluido |

## Arquitectura y entrenamiento

El checkpoint se construye a partir de la variante Heretic en BF16 (base de Umranz), tomando de ella los pesos de lenguaje y vision, y recuperando del release oficial de Qwen el tokenizador original junto con 15 tensores MTP (multi-token prediction) ausentes en la variante. Los pesos presentan un tag de arquitectura qwen3_5 en el Hub.

La cuantizacion FITQ2 adapta la asignacion por tensor del metodo de ISTA-DASLab y se calibra con 256 filas de 2.048 tokens muestreadas de un corpus mixto incluido en el repositorio. El empaquetado produce shards de 14,109 GiB con 4,3625 bits por parametro fuente, incluidos los tensores auxiliares. La ruta de referencia expande los pesos durante la inferencia, por lo que el tamano en disco no predice la memoria en tiempo de ejecucion. El autor no documenta datos de pretraining, fases de RLHF/DPO ni el proceso de "abliteracion" aplicado en la variante Heretic.

## Capacidades

- Generacion de texto, con evaluacion de deriva en ingles, chino y frances (8.976 tokens en 27 filas).
- Procesamiento de vision: el checkpoint incorpora pesos de vision provenientes del base BF16, aunque el autor indica que la evaluacion realizada no mide precision de vision.
- Prediccion multi-token (MTP): se incluyen los 15 tensores MTP del release oficial, recurrentes en la decodificacion especulativa de la familia Qwen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso y agentes: no disponible en la informacion proporcionada.
- Capacidad multilingue: no disponible como dato declarado; la unica evidencia es la evaluacion sobre tres idiomas.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre cuantizacion de bajo bit-width: el checkpoint sirve como referencia replicable para estudiar la deriva de un empaquetado FITQ2 a 4,3625 bits por parametro, con metricas de perplejidad y KL publicadas.
- Evaluacion de variantes sin alineacion de seguridad: el modelo es la version "heretic" cuantizada, util para estudiar el efecto de la ablacion de seguridad en modelos de la familia Qwen bajo un mismo checkpoint.
- Integracion en pipelines ExLlamaV3: el repositorio incluye patch_exllamav3_fitq2.py y side_smoke.py para validar la correccion de la carga de pesos con versiones fijadas de ExLlamaV3 y GPTQModel.
- Desarrollo de decodificadores FITQ: los shards permiten poner a prueba implementaciones del decodificador de tensor FITQ frente a la ruta de expansion de referencia en inferencia.
- Pruebas de servidores de inferencia GPU: la ruta de referencia soporta comprobaciones de texto avidas y cortas en una sola GPU con memoria suficiente para los pesos expandidos.
- Analisis de discurso multilingue: los pesos permiten generar texto en chino o frances y medir la deriva del empaquetado frente a la version BF16.

## Benchmarks y rendimiento

El autor publica una comparacion frente al checkpoint de origen, sobre 8.976 tokens de respuesta (teacher forcing) en ingles, chino y frances, en 27 filas. Segun advierte el propio autor, estas metricas miden deriva de texto y no recuperacion de benchmarks, comportamiento de rechazo, precision de vision ni velocidad especulativa.

| Referencia | Perplejidad de referencia | Perplejidad empaquetada | KL mediana | KL media |
|---|---:|---:|---:|---:|
| source | 5,37467 | 5,34424 | 0,012823 | 0,027950 |
| original | 5,36696 | 5,34424 | 0,013894 | 0,030437 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- La ruta de referencia expande los pesos durante la inferencia: la memoria de VRAM debe cubrir los pesos expandidos, no solo los 14,109 GiB en disco.
- El autor indica para las comprobaciones de humo "u na GPU con espacio para los pesos expandidos"; con el nombre del modelo (27B) y precision BF16, la expansion exigiria del orden de 54 GB de VRAM. Con la cifra de 7,57B parametros del Hub, la expansion seria algo mas de 15 GB.
- GPU compatibles: no se publica lista. La ruta de referencia exige entorno CUDA.
- GPU de consumo (RTX 4090 con 24 GB): no hay confirmacion del autor. Con el conteo de 7,57B y expansion BF16 cabria en una RTX 4090 (24 GB), pero no con el conteo implicito de 27B.
- Herramientas de despliegue: ExLlamaV3 (con patch_exllamav3_fitq2.py) y tpurtell/GPTQModel, ambos en commits fijados: ExLlamaV3 4a6d9e2255f475bad2dee41a3e07c7e6783f3733 y GPTQModel 6370734015e59803378b6cbbda566aac8a7694af.
- Dependencias de ejecucion: viene documentado el pin FITQ2_STREAM_LAYER=1 para el script side_smoke.py; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor no los mide, y advierte que las metricas de deriva no miden velocidad especulativa.

## Comparativa con modelos similares

No se dispone de datos verificados de los modelos comparables en la informacion proporcionada. La tabla recoge unicamente lo que el propio autor compara.

| Modelo | Relacion | Parametros | Perplejidad (conjunto de evaluacion) | Licencia |
|---|---|---|---|---|
| Qwen3.8-27B-Heretic-FITQ2-3.5bpw | Este checkpoint | 7,57B (metadatos Hub) / 27B (nombre) | 5,34424 | no disponible |
| Umranz/Qwen3.8-27B-heretic (original, BF16) | Checkpoint de partida | no disponible | 5,36696 | no disponible |
| Qwen/Qwen3.8-27B (fuente) | Release oficial | no disponible | 5,37467 | no disponible |

## Limitaciones y advertencias

- Discrepancia no resuelta: el nombre indica 27B con 4,3625 bits por parametro y shards de 14,109 GiB, lo que es coherente con 27B; en cambio, el campo de parametros del Hub es 7,570,140,160. El autor no lo aclara.
- Requiere parches fijados por commit (ExLlamaV3 y GPTQModel): inferir con otra version puede producir resultados incorrectos.
- La ruta de referencia expande los pesos en inferencia; el tamano del fichero no sirve para dimensionar la VRAM.
- El modelo deriva de una variante "heretic", lo que sugiere alineacion de seguridad reducida; el autor advierte que las metricas no miden comportamiento de rechazo. Conviene revisarlo antes de uso publico.
- Licencia no declarada: riesgo legal directo para uso comercial y redistribucion.
- No se evalua la precision de vision pese a incluir pesos de vision.
- Corpus de calibracion mixto incluido; la evaluacion se limita a ingles, chino y frances.
- El checkpoint es experimental; conviene tratarlo como objeto de investigacion, no como un modelo listo para produccion.
- Sin descargas ni validacion comunitaria: no hay informes independientes de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/abliter8-ai/Qwen3.8-27B-Heretic-FITQ2-3.5bpw
- Modelo base (Heretic): https://huggingface.co/Umranz/Qwen3.8-27B-heretic
- Revision concreta del base: https://huggingface.co/Umranz/Qwen3.8-27B-heretic/tree/0db6877ba3ca6ab8ff1a6dcec4587f364e8f0e2f
- Referencia original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
