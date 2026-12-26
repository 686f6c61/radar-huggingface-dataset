# FastFlowLM/LFM2.5-2.6B-NPU2

## Resumen
LFM2.5-2.6B-NPU2 es una cuantizacion especifica de LiquidAI/LFM2.5-2.6B (revision `3048f290`) preparada por FastFlowLM para ejecutarse en la NPU AMD Ryzen AI (arquitectura XDNA 2) mediante el runtime `flm`. El modelo base es un modelo de razonamiento de Liquid AI de 2.600 millones de parametros, con 30 capas que combinan 22 bloques de convolucion con compuerta y 8 bloques de atencion, disenado para bucles de agentes, uso de herramientas, extraccion de datos y RAG. Este repositorio no contiene pesos en safetensors ni GGUF genericos, sino en el formato propietario `q4nx` de FLM, que no es cargable por otros runtimes.

La relevancia de esta publicacion radica en que lleva un modelo de razonamiento con tool calling y 32.768 tokens de contexto a la NPU integrada de los procesadores AMD Ryzen AI, un escenario de despliegue local sin GPU discreta. El repositorio ocupa 2,2 GB y esta cuantizado a 4 bits en todas las matrices de proyeccion, MLP y cabeza de salida, manteniendo embeddings, kernels de convolucion y normas en BF16. Frente a una cuantizacion Q4_0 con matriz de importancia, esta version se eligio por su menor divergencia respecto al modelo BF16 (KL 0,0345 frente a 0,049 en CPU).

Se trata, por tanto, de una ficha orientada a desarrolladores que quieran desplegar inferencia local en hardware AMD Ryzen AI con FastFlowLM, no de un checkpoint de proposito general para vLLM, llama.cpp u otros motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas con 22 bloques de convolucion con compuerta y 8 bloques de atencion (base LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2,6B (herencia del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (valor por defecto) |
| Tipos de cuantizacion | Q4_0 en formato `q4nx` de FLM; el runtime convierte a bloques Q4_K al cargar (escalas redondeadas a 8 bits). Matrices de proyeccion, MLP y cabeza de salida en 4 bits; embeddings, kernels de convolucion y normas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con uso comercial limitado por ingresos de la empresa |
| Formato de pesos | `q4nx` (FastFlowLM); no cargable por otros runtimes |
| Requisito de runtime | FastFlowLM (`flm`) >= v1.0.18 |
| Tamano del repositorio | 2,2 GB |
| Pipeline | text-generation (texto entra, texto sale) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de LFM2.5-2.6B de Liquid AI: 30 capas que alternan 22 bloques de convolucion con compuerta y 8 bloques de atencion, una combinacion hibrida que reduce el coste de atencion a contexto largo manteniendo capacidad de modelado secuencial. El modelo base se describe como un modelo de razonamiento con tool calling, pensado para bucles de agentes, uso de herramientas, extraccion de datos y recuperacion aumentada.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base. Sobre el proceso de cuantizacion si hay datos: los pesos de 4 bits son los del GGUF Q4_0 con cuantizacion consciente del entrenamiento (QAD) de Liquid AI (LiquidAI/LFM2.5-2.6B-GGUF), con sus valores sin modificar y almacenados en el diseno de bloques de FLM. A partir de FLM v1.0.18, el runtime convierte esos bloques a Q4_K al cargar para que decodificacion y prefill compartan una unica copia en memoria; las escalas de bloque se redondean a 8 bits y la precision reportada incluye ese efecto.

## Capacidades
- Generacion de texto en modalidad texto a texto.
- Modo de razonamiento: el modelo siempre piensa antes de responder (etiquetas think en la model card del modelo base).
- Razonamiento multi-paso y bucles de agente.
- Tool calling / function calling.
- Extraccion estructurada de datos.
- Recuperacion aumentada (RAG) con contexto de hasta 32.768 tokens.
- Conversacion multi-turno (etiqueta `conversational`).
- Tareas de codigo y matematicas: la evaluacion de cuantizacion incluye familias de tareas de codigo, razonamiento y herramientas, aunque no se publican benchmarks de rendimiento absoluto.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Sin vision ni audio: el pipeline es text-generation y la model card indica explicitamente "text in, text out".

## Casos de uso
- Agentes locales en portatiles con Ryzen AI: el modelo soporta bucles de agente y tool calling con 32.768 tokens de contexto, y se ejecuta integramente en la NPU sin GPU discreta, lo que permite automatizaciones de escritorio con consumo bajo.
- Extraccion de datos estructurados de documentos: alimentar texto extraido de facturas, contratos o informes y obtener campos normalizados en JSON, aprovechando el modo de razonamiento para resolver ambiguedades en campos.
- RAG sobre documentacion tecnica local: indexar manuales o codigo y consultar con un contexto de hasta 32k tokens, con el prefill a 1.895 tokens/s a 32k de contexto en Strix Halo, suficiente para recuperar varios fragmentos y responder en local sin enviar datos a la nube.
- Asistente de codigo integrado en el escritorio: completar funciones, explicar errores y generar parches mediante tool calling contra el sistema de archivos o una terminal, en un portatil sin GPU dedicada.
- Analisis de conversaciones y clasificacion con razonamiento: la familia de tareas "reason" representa 1.484 de las 3.011 posiciones evaluadas en la cuantizacion (KL 0,0285, coincidencia top-1 del 96,2 %), lo que indica que la cuantizacion degrada poco esta capacidad.
- Prototipado de pipelines de agentes antes de pasar a produccion: permite validar prompts, herramientas y flujos de multi-paso en local con el mismo modelo base que se desplegara despues en GPUs, manteniendo la licencia y el formato de interaccion.
- Inferencia en entornos con requisitos de privacidad: al ejecutarse en la NPU integrada sin salida a red, es adecuado para tareas sobre datos personales o internos en trabajo remoto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publica una evaluacion de fidelidad de la cuantizacion frente al modelo BF16 en NPU (teacher-forced, logprobs top-20, 3.011 posiciones en 7 familias de tareas):

| Familia de tareas | Posiciones | KL vs BF16 | Coincidencia top-1 |
|---|---:|---:|---:|
| sweep | 479 | 0,1071 | 84,3 % |
| chat | 204 | 0,0497 | 94,1 % |
| reason | 1.484 | 0,0285 | 96,2 % |
| code | 327 | 0,0265 | 95,4 % |
| tools | 167 | 0,0464 | 94,6 % |
| long | 121 | 0,0857 | 87,6 % |
| multi | 229 | 0,0370 | 93,0 % |
| **total** | **3.011** | **0,0462** | **93,4 %** |

Rendimiento medido en AMD Ryzen AI MAX+ PRO 395 (Strix Halo, 128 GB de DRAM), Ubuntu 24.04, FLM v1.0.18, modo de energia Performance de la NPU, media de 3 ejecuciones con `flm bench`:

| Contexto | 1k | 2k | 4k | 8k | 16k | 32k |
|---|---:|---:|---:|---:|---:|---:|
| Prefill (tokens/s) | 3.773 | 4.308 | 3.963 | 3.407 | 2.724 | 1.895 |
| Decode (tokens/s) | 30,8 | 30,5 | 29,8 | 28,4 | 25,9 | 22,1 |

## Requisitos de hardware
- Hardware objetivo: NPU AMD Ryzen AI con arquitectura XDNA 2. El modelo no esta pensado para GPU discreta ni CPU.
- Hardware de referencia de las mediciones: Ryzen AI MAX+ PRO 395 (generacion Strix Halo) con 128 GB de DRAM y Ubuntu 24.04.
- VRAM: no aplica; el peso cuantizado reside en el espacio de memoria compartido del sistema, con un repositorio de 2,2 GB en disco.
- GPU recomendadas: no aplica a este repositorio (formato `q4nx` no cargable por otros runtimes).
- Da igual en GPU de consumo: no, el checkpoint esta bloqueado al ecosistema FLM/NPU.
- Opciones de despliegue: FastFlowLM version >= 1.0.18, con `flm run lfm2.5-tk:2.6b` para ejecucion interactiva o `flm serve lfm2.5-tk:2.6b` para exponer el modelo como servicio. No es compatible con vLLM, TGI, llama.cpp ni Ollama.
- Memoria compartida: las matrices de proyeccion, MLP y cabeza de salida se guardan en 4 bits y el runtime crea copias Q4_K al cargar, por lo que el uso real de memoria supera el tamano en disco (valor exacto no disponible).
- Latencia y throughput: prefill entre 1.895 y 4.308 tokens/s segun contexto; decodificacion entre 22,1 y 30,8 tokens/s en el hardware de referencia.
- En el modo de razonamiento el modelo genera tokens de pensamiento antes de la respuesta, lo que incrementa la latencia percibida y el consumo de tokens respecto a una respuesta directa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-2.6B-NPU2 (este) | 2,6B | 32.768 | Q4_0 en `q4nx` (escalas a 8 bits en Q4_K) | FastFlowLM >= 1.0.18, solo NPU Ryzen AI | LFM Open License v1.0 (uso comercial limitado por ingresos) | Hugging Face, 220 descargas |
| LiquidAI/LFM2.5-2.6B | 2,6B | 32.768 | BF16 y otras no detalladas | Multiples (no especificado en esta ficha) | LFM Open License v1.0 | Hugging Face (modelo base) |
| LiquidAI/LFM2.5-2.6B-GGUF | 2,6B | 32.768 | GGUF Q4_0 (QAD) | llama.cpp y compatibles | LFM Open License v1.0 | Hugging Face |
| Otras alternativas de menos de 3B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks comparativos en la informacion proporcionada para contrastar este modelo con alternativas de su misma categoria.

## Limitaciones y advertencias
- El checkpoint solo funciona en FastFlowLM >= v1.0.18 sobre NPU AMD Ryzen AI (XDNA 2); no es cargable por vLLM, llama.cpp, Ollama, TGI ni otros runtimes.
- La cuantizacion introduce divergencia frente al BF16: KL global de 0,0462 y coincidencia top-1 del 93,4 %; las familias "sweep" y "long" son las mas afectadas (84,3 % y 87,6 % de coincidencia top-1). En generaciones largas o con contexto muy extenso cabe esperar mayor deriva.
- Las etiquetas think generan tokens adicionales antes de cada respuesta, lo que penaliza latencia y coste por consulta; conviene controlarlas en produccion.
- No se publican datos de sesgos, idiomas soportados ni evaluaciones de alucinacion; el riesgo de alucinacion debe tratarse como el de cualquier modelo de 2,6B con modo de razonamiento y validarse en el dominio de uso.
- Licencia LFM Open License v1.0: el uso comercial esta limitado por el umbral de ingresos de la empresa, por lo que hay que revisarla antes de desplegar.
- La evaluacion de precision se realizo en teacher-forcing sobre 3.011 posiciones; no sustituye a una evaluacion agnostica de generacion libre.
- El rendimiento reportado corresponde a un unico sistema (Strix Halo con 128 GB) y a una unica configuracion de energia de NPU; otros SKUs Ryzen AI con NPU XDNA 2 de menor clase pueden rendir por debajo.
- El modelo es solo de texto: no admite entrada multimodal.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/FastFlowLM/LFM2.5-2.6B-NPU2
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- GGUF con cuantizacion QAD de Liquid AI: https://huggingface.co/LiquidAI/LFM2.5-2.6B-GGUF
- Repositorio de FastFlowLM: https://github.com/ROCm/FastFlowLM
- Documentacion de modelos LFM en FastFlowLM: https://fastflowlm.com/docs/models/lfm/
- Benchmarks de LFM2 en FastFlowLM: https://fastflowlm.com/docs/benchmarks/lfm2_results/
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM2.5-2.6B/blob/main/LICENSE
