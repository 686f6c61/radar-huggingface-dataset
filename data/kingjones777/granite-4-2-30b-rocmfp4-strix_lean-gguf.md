# kingjones777/Granite-4.2-30B-ROCmFP4-STRIX_LEAN-GGUF

## Resumen

Granite-4.2-30B-ROCmFP4-STRIX_LEAN-GGUF es una cuantizacion en formato GGUF del modelo base ibm-granite/granite-4.2-30b, publicada por el usuario kingjones777. Se trata de un build de 4 bits (4,31 bits por peso de media, 15.758.521.024 bytes) disenado especificamente para ejecutarse con el fork ROCmFPX de llama.cpp sobre GPUs AMD Strix Halo (gfx1151, Ryzen AI MAX+ 395).

El modelo resuelve un problema de despliegue concreto: permitir cargar un modelo de aproximadamente 29.276.770.304 parametros en memoria unificada de un SoC AMD con una huella de 14,68 GiB, preservando la cabeza de salida (LM head) en Q6_K y los embeddings de entrada en Q5_K para no degradar la calidad de los logits. Su relevancia radica en que demuestra una via de inferencia local para modelos de ~30B en hardware consumer AMD, aunque requiere un runtime no estandar.

La arquitectura subyacente es Granite de IBM (campo `architecture: granite` en el fichero GGUF), con una longitud de contexto declarada de 131.072 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Granite (transformer; campo `architecture: granite` en el GGUF) |
| Parametros totales | 29.276.770.304 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_0_ROCMFP4_STRIX_LEAN (ftype 106): ROCmFP4 para capas feed-forward y atencion, Q6_K para `output.weight`, Q5_K para embeddings de entrada, F32 para normas y escalas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (579 tensores; 14,68 GiB) |

Detalle de precision por componente segun cabeceras del fichero:

| Parte del modelo | Almacenamiento | Bits por peso | Tamano |
|---|---|---:|---:|
| Capas feed-forward y atencion | ROCmFP4 | 4,25 a 4,5 | 15,13 GB |
| Cabeza de salida | Q6_K | 6,56 | 0,34 GB |
| Embedding de entrada | Q5_K | 5,5 | 0,28 GB |
| Normas y escalas | FP32 | 32 | 2 MB |

Histograma de tipos declarado por el autor: `Q4_0_ROCMFP4_FAST x320, F32 x129, Q4_0_ROCMFP4 x128, Q6_K x1, Q5_K x1`.

Otros metadatos del repositorio: tamano del repo 15,8 GB, 164 descargas, 0 likes, creado el 2026-08-26 y actualizado el 2026-12-27.

## Arquitectura y entrenamiento

El fichero conserva la arquitectura Granite original del modelo base ibm-granite/granite-4.2-30b y el parametro `tie_word_embeddings: false`, lo que implica que `output.weight` es un tensor independiente y no compartido con los embeddings de entrada. El proceso de construccion descrito por el autor fue: descarga y verificacion byte a byte de 24 ficheros del modelo base (11 shards safetensors, 58.553.607.904 bytes), conversion con `convert_hf_to_gguf.py` a bf16 (579 tensores, 58.558.182.080 bytes) y cuantizacion con `llama-quantize` usando `--output-tensor-type q6_K`.

La innovacion tecnica principal es el formato ROCmFP4, un esquema de 4 bits disenado para GPUs AMD que emplea 4,25 bits por peso con una escala por cada 32 pesos y 4,5 bits por peso con dos escalas por cada 32 pesos. La variante STRIX_LEAN aplica ademas la receta de calidad de atencion K/V para Strix Halo y recorta la tabla de embeddings a Q5_K. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Granite 4.2-30B; no se detallan en la informacion disponible.
- Ventana de contexto de 131.072 tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidades multilingues: no disponible.
- Tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada (el autor menciona una variante Q8_0-AGENT para trabajo de tool-calling, pero no describe las capacidades de esta variante).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Inferencia local de un modelo de ~30B en un Ryzen AI MAX+ 395: el fichero ocupa 14,68 GiB y el autor lo ejecuta con carga completa en GPU (`-ngl 999`) sobre Strix Halo con ROCm 7.2.4, lo que hace viable un modelo de 4 bits en memoria unificada consumer sin GPU discreta.
- Asistente de codigo en estacion de trabajo Linux con GPU AMD: con 131.072 tokens de contexto y formato GGUF, puede servirse via `llama-server` como endpoint compatible con APIs de OpenAI para autocompletado y revision de parches en repositorios grandes.
- Procesamiento de documentos extensos en local: la ventana de 131.072 tokens permite resumir o extraer informacion de ficheros tecnicos y normativos de forma privada, sin enviar datos a la nube.
- Chatbot conversacional multi-turno en entornos con restricciones de conectividad: el tag `conversational` y el servidor GGUF permiten desplegar un asistente en una maquina individual con un unico fichero de pesos.
- Prototipado de agentes sobre hardware AMD: aunque las capacidades de tool calling no estan documentadas en esta ficha, el modelo base y la variante Q8_0-AGENT del mismo autor en el ecosistema sugieren una via de experimentacion con function calling en local.
- Evaluacion de cuantizaciones y rutas de inferencia AMD: gracias a su tamano reducido y al ftype documentado (106, Q4_0_ROCMFP4_STRIX_LEAN), es util para equipos que comparan precision y velocidad de flujos ROCmFPX frente a cuantizaciones estandar de llama.cpp.
- Reproduccion de cadenas de conversion: el autor documenta el comando exacto de `convert_hf_to_gguf.py` y `llama-quantize`, lo que permite auditar o regenerar el fichero en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ha realizado barridos de benchmark, de contexto ni de perplejidad, y que no publica numeros de offload parcial.

Los unicos datos de rendimiento publicados son las velocidades de generacion (128 tokens, decodificacion greedy, carga completa en GPU `-ngl 999`, Ryzen AI MAX+ 395 con ROCm 7.2.4) de toda su familia de cuantizaciones:

| Build | Tamano | tok/s (full GPU offload) |
|---|---:|---:|
| STRIX_LEAN (este repositorio) | 14,68 GiB | 13,99 |
| COHERENT | 15,54 GiB | 13,03 |
| Q8_0 | 28,12 GiB | 7,10 |
| Q8_0-AGENT | 28,60 GiB | 6,92 |

Nota: el autor senala que la velocidad de esta variante esta pendiente de medicion en una maquina ociosa y que la cifra de la tabla corresponde a su comparativa de variantes; no se afinade el estado en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,68 GiB para el fichero de pesos; hay que sumar el cache KV y la memoria del runtime, por lo que se recomienda al menos 20-24 GiB de memoria unificada o VRAM para el contexto completo.
- GPU recomendadas: AMD Strix Halo (Ryzen AI MAX+ 395, gfx1151) con ROCm 7.2.4, la plataforma para la que esta optimizado el formato.
- Compatibilidad con consumer GPU NVIDIA: no disponible; el formato `Q4_0_ROCMFP4_STRIX_LEAN` es especifico de ROCmFPX y no se declara que funcione en GPUs NVIDIA.
- Opciones de despliegue: llama.cpp del fork ROCmFPX (requerido); el comando documentado es `llama-server -m granite-4.2-30b-Q4_0_ROCMFP4_STRIX_LEAN.gguf -dev ROCm0 -fa on -ngl 999 -c 8192`. No es compatible con el llama.cpp estandar, Ollama ni vLLM tal como se describe.
- Latencia y throughput: 13,99 tok/s en la comparativa del autor para carga completa en GPU; el autor aclara que no publica cifras de offload parcial.

## Comparativa con modelos similares

Comparativa con las otras cuantizaciones del mismo modelo base publicadas por el mismo autor:

| Build | Bits | Tamano | tok/s | Cabeza de salida | Licencia |
|---|---|---:|---:|---|---|
| STRIX_LEAN (este) | ROCmFP4 + Q6_K + Q5_K | 14,68 GiB | 13,99 | Q6_K | Apache 2.0 |
| COHERENT | ROCmFP4 + Q6_K | 15,54 GiB | 13,03 | Q6_K | Apache 2.0 (presumible) |
| Q8_0 | ROCmFPX 8 bits | 28,12 GiB | 7,10 | no especificada | Apache 2.0 (presumible) |
| Q8_0-AGENT | ROCmFPX 8 bits, conjunto de tensores orientado a agentes | 28,60 GiB | 6,92 | no especificada | Apache 2.0 (presumible) |

Alternativas de cuantizacion convencional de Granite 4.2-30B en GGUF (Q4_K_M, Q5_K_M, IQ4_XS): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Incompatibilidad con llama.cpp estandar: el ftype `Q4_0_ROCMFP4_STRIX_LEAN` solo existe en el fork ROCmFPX; el fichero no cargara en binarios normales ni en Ollama, vLLM o TGI.
- Dependencia de un runtime de terceros: el autor indica que los terminos de ROCmFPX se aplican al runtime, no a los pesos; conviene revisar su licencia antes de produccion.
- Sin benchmarks ni mediciones de perplejidad: no hay evidencia publicada del impacto de la cuantizacion de 4,31 bpw sobre la calidad del modelo base.
- Velocidad medida en una unica plataforma (Strix Halo) y en condiciones de carga que el propio autor matiza; no hay datos de latencia en otras configuraciones.
- Riesgo de alucinacion: no se documenta; es un riesgo inherente de los modelos generativos de ~30B y no hay datos de evaluacion especificos.
- Sesgos: no disponible.
- Idiomas soportados: no disponible; no se garantiza castellano ni otras lenguas distintas del conjunto de entrenamiento original.
- Licencia: Apache 2.0 permite uso comercial de los pesos, pero la cadena de cuantizacion depende de un runtime cuyo licenciamiento debe verificarse por separado.
- Etiquetas de metadatos del Hub: el autor advierte que Hugging Face no reconoce los tipos de tensor ROCmFP4 y puede mostrar un numero de bits incorrecto en la etiqueta del repositorio; la referencia valida es la tabla de precision leida del propio fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFP4-STRIX_LEAN-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- Variante COHERENT: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFP4-COHERENT-GGUF
- Variante Q8_0: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFPX-Q8_0-GGUF
- Variante Q8_0-AGENT: https://huggingface.co/kingjones777/Granite-4.2-30B-ROCmFPX-Q8_0-AGENT-GGUF
