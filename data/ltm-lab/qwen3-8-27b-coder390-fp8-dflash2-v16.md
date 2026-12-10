# LTM-Lab/Qwen3.8-27B-Coder390-FP8-DFlash2-v16

## Resumen

LTM-Lab/Qwen3.8-27B-Coder390-FP8-DFlash2-v16 es un paquete de inferencia publicado por LTM-Lab que empaqueta el modelo Coder390 de 27.000 millones de parametros en precision FP8 junto con su borrador especulativo DFlash2, una cabeza MTP (multi-token prediction) y un almacen de memoria episodica persistente denominado V16. No se trata de un modelo entrenado desde cero: la model card indica explicitamente que V16 aporta unicamente la configuracion de memoria y que no requiere entrenamiento adicional, tomando los pesos, el tokenizer y la plantilla de chat del pack Coder390 original de 30,3 GB.

El interes tecnico del paquete reside en el runtime: un unico proceso nativo en C++/CUDA gestiona la generacion, las escrituras de memoria, la recuperacion y el replay durante el ciclo de sueno, sin interprete de Python en la imagen. Esta disenado para una sola GPU Blackwell con soporte `sm_120a` y expone una API compatible con `/v1/chat/completions`, ademas de endpoints propios para inspeccionar la memoria episodica.

La relevancia es acotada pero concreta: demuestra un patron de memoria episodica persistente entre reinicios de contenedor sobre un modelo de codigo de 27B cuantizado a FP8, con contexto declarado de hasta 262.144 tokens. El modelo acumula 7 descargas y 0 likes en el momento de la consulta, y su licencia es Apache-2.0 tanto para los pesos como para el parche de codigo nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificacion especulativa (DFlash2 y MTP) y torre de vision; runtime nativo C++/CUDA |
| Parametros totales | 27.000 millones (denominacion del modelo, no verificado en la model card) |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 262.144 tokens (`--max-context 262144` en el ejemplo de ejecucion) |
| Tipos de cuantizacion | FP8 para pesos de texto y KV cache (`--kv-dtype fp8`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos y parche nativo) |
| Formato de pesos | `.ninfer` (pack propietario del runtime NInfer); no se distribuyen safetensors ni GGUF |
| Tamano del repositorio | 30,3 GB |
| SHA-256 del pack | `ebacda594ff7bdce5ab13eac88ea1b15dff0df0fffb4691c1b333a88a4baceb3` |
| Hardware objetivo | GPU Blackwell con `sm_120a` (probado en RTX PRO 6000 de 96 GB) |
| Concurrencia maxima | 8 (`--max-concurrency 8`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna del transformer base ni el proceso de entrenamiento: no se indican numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otra fase de alineamiento. Lo que si se describe es la cadena de derivacion del artefacto: los pesos FP8 proceden de un artefacto upstream de nerkyor denominado `Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2`, cuyo nombre sugiere fases de SFT y RLOO junto con las cabezas MTP y DFlash2, aunque esto es una inferencia a partir de la nomenclatura y no un dato confirmado en la documentacion.

El componente diferencial es la capa de memoria V16: un almacen episodico persistente basado en una base de datos SQLite con formato FORMAT 7 y ficheros de segmento, montado en un volumen Docker. El proceso nativo escribe ocurrencias, recupera recuerdos y ejecuta un ciclo de replay durante el "sueno" del sistema. Se soportan dos modos de decodificacion especulativa configurables: DFlash2 con 7 tokens de borrador y MTP con 3 tokens de borrador. La torre de vision se activa con `--vision` y el pipeline declarado es `image-text-to-text`.

## Capacidades

- Generacion de texto y codigo sobre un modelo base orientado a programacion (Coder390), con contexto nominal de 262.144 tokens.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`, flag `--vision`).
- Decodificacion especulativa con dos backends: DFlash2 (7 tokens de borrador) y MTP (3 tokens de borrador).
- Memoria episodica persistente: almacenamiento de ocurrencias, recuperacion por consulta y replay en ciclo de sueno, con persistencia entre reinicios de contenedor mediante volumen Docker.
- Servidor HTTP compatible con el esquema `/v1/chat/completions` y endpoint adicional `POST /v16/memory/occurrences` para inspeccionar recuerdos guardados.
- Capacidades de tool calling, function calling, razonamiento multi-paso o modo thinking: no disponibles en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Asistencia de codigo con memoria de proyecto: el modelo puede recordar decisiones, convenciones y fragmentos de codigo discutidos en sesiones anteriores gracias al almacen V16 persistente, de modo que un reinicio del servicio no borra el contexto acumulado. Adecuado para equipos que trabajan sobre un mismo repositorio durante semanas.
- Agentes de larga duracion sobre bases de codigo extensas: con 262.144 tokens de contexto y memoria episodica, resulta viable mantener el hilo de una refactorizacion amplia sin reenviar todo el historial en cada peticion.
- Analisis de capturas y diagramas tecnicos: la torre de vision permite enviar imagenes junto al texto, por ejemplo diagramas de arquitectura o errores en pantalla, y obtener explicaciones o parches de codigo asociados.
- Automatizacion de revision de codigo con estado: el endpoint de ocurrencias permite auditar que recuerdos se han almacenado y cuales se recuperaron, lo que facilita trazar por que el asistente aplico una convencion concreta en una revision.
- Despliegue on-premise en una unica GPU Blackwell: al ejecutarse como un proceso nativo sin interprete de Python y con una imagen Docker acotada, encaja en entornos con requisitos estrictos de superficie de ataque y sin gestor de paquetes Python.
- Servicio de chat interno con latencia controlada: con 106,6 tok/s de decodificacion media en DFlash2 y 0,39 s hasta el primer token sobre RTX PRO 6000, es utilizable para asistencia interactiva a equipos de desarrollo con hasta 8 peticiones concurrentes.
- Experimentacion en memoria episodica para LLM: el paquete sirve como banco de pruebas reproducible (volumen Docker, SQLite, replay) para investigar recuperacion de recuerdos sin reentrenar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye mediciones de velocidad de la release V15 del mismo pack, sobre una RTX PRO 6000 Blackwell de 96 GB con KV en FP8, tres prompts fijos servidos secuencialmente y 400 tokens de salida por prompt:

| Backend (build V15) | Velocidad media de decodificacion | Latencia media al primer token | Aceptacion del borrador |
|---|---:|---:|---:|
| DFlash2, 7 tokens de borrador | 106,6 tok/s | 0,39 s | 20,77 % |
| MTP, 3 tokens de borrador | 98,8 tok/s | 0,45 s | 45,97 % |

La model card tambien describe una prueba funcional de memoria con el build nativo V16 `57f15f0`: el sistema almaceno un codigo de taquilla de taller y dos tokens de respuesta aceptados, un ciclo de sueno reprodujo tres eventos y, tras arrancar un contenedor nuevo contra el mismo volumen, tanto una pregunta ordinaria como una consulta restringida al evento original devolvieron el codigo correcto `QV-823`. Es una prueba cualitativa de un solo caso, no un benchmark.

## Requisitos de hardware

- VRAM: el pack pesa 30,3 GB en FP8; con KV cache en FP8 y contexto de 262.144 tokens el consumo es muy superior al de los pesos. La unica configuracion validada en la model card es una RTX PRO 6000 Blackwell de 96 GB.
- GPU objetivo: Blackwell con soporte `sm_120a`. No se documenta compatibilidad con arquitecturas anteriores (Hopper, Ada, Ampere).
- GPU de consumo: no hay evidencia de que funcione en RTX 4090 u otras consumer, dado el requisito de `sm_120a` y el tamano del contexto maximo.
- Despliegue: exclusivamente mediante la imagen Docker `lovewin10/ninfer-v16:coder390-cu13` con el runtime NInfer. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos `.ninfer` no es compatible con ellos.
- Volumen persistente: se requiere un volumen Docker para el almacen de memoria (SQLite FORMAT 7 y segmentos); reutilizarlo en el reinicio recupera ocurrencias, respuestas aceptadas y resultados de sueno.
- Flags de ejecucion relevantes: `--vision`, `--spec dflash2|mtp`, `--draft-tokens`, `--kv-dtype fp8`, `--max-context`, `--kv-capacity auto`, `--max-concurrency 8`, `--shm-size=4g`, `--stop-timeout 150`.
- Latencia y throughput: 106,6 tok/s y 0,39 s al primer token con DFlash2; 98,8 tok/s y 0,45 s con MTP (mediciones V15 en RTX PRO 6000 de 96 GB).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks de calidad ni datos de modelos comparables de la misma categoria, por lo que no es posible establecer una comparacion rigurosa con alternativas. Como referencia estructural, el propio paquete se apoya en el artefacto upstream de nerkyor `Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2` y en la release anterior de LTM-Lab `Qwen3.8-27B-Coder390-FP8-DFlash2-v15`, que comparten pesos y difieren en la configuracion de memoria o en el build del runtime.

## Limitaciones y advertencias

- Dependencia total del runtime NInfer y del formato `.ninfer`: no hay pesos en safetensors ni GGUF, de modo que el modelo no se puede servir con las herramientas habituales del ecosistema.
- Requisito de hardware muy restrictivo: GPU Blackwell con `sm_120a`. No hay evidencia de funcionamiento en generaciones anteriores ni en GPUs de consumo.
- La memoria episodica V16 no ha sido validada mas que con un caso cualitativo de un unico evento y un codigo (`QV-823`); no hay evaluacion de precision de recuperacion, olvido, contaminacion entre sesiones ni comportamiento con volumenes grandes.
- Las mediciones de velocidad proceden del build V15, no del V16; la model card no aporta cifras de rendimiento propias de esta release.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- Idiomas soportados no disponibles: se desconoce la cobertura multilingue real y el comportamiento fuera del ingles o del castellano.
- Licencia Apache-2.0 declarada por el publicador upstream; conviene verificar la cadena de licencias de los datos de entrenamiento originales antes de un uso comercial, ya que la model card no detalla la procedencia del corpus.
- El nombre del modelo base sugiere un entrenamiento derivado de terceros (SFT y RLOO sobre pesos Qwen), pero la documentacion no confirma la composicion ni los derechos sobre esos datos.
- Trazabilidad escasa: 7 descargas y 0 likes, sin historial de evaluacion independiente; no se recomienda como dependencia de produccion sin validacion propia.
- El contexto maximo de 262.144 tokens es una opcion de configuracion del runtime; no se especifica la calidad de atencion efectiva a esa longitud.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LTM-Lab/Qwen3.8-27B-Coder390-FP8-DFlash2-v16
- Release anterior V15: https://huggingface.co/LTM-Lab/Qwen3.8-27B-Coder390-FP8-DFlash2-v15/tree/9f2c84bd8a0c9649606e8407929c7906c0f88b25
- Mediciones V15: https://huggingface.co/LTM-Lab/Qwen3.8-27B-Coder390-FP8-DFlash2-v15/blob/9f2c84bd8a0c9649606e8407929c7906c0f88b25/README.md#measurements
- Artefacto FP8 upstream: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2/blob/7eced947d7132dffbc2c0ea4db332081360afbf8/FP8/Qwen3.8-27B-Coder390-FP8-DFlash2.ninfer
- Model card original upstream: https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
- Parche nativo (en el repositorio): `ninfer-v16-patch/ninfer_v16.patch`
- Dockerfile (en el repositorio): `ninfer-v16-patch/image/Dockerfile`
- Imagen Docker: `lovewin10/ninfer-v16:coder390-cu13`
- Licencia del modelo (en el repositorio): `LICENSE`
- Licencia del parche (en el repositorio): `ninfer-v16-patch/LICENSE`
