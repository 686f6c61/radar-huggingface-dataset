# mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer de tipo Mixture-of-Experts (MoE) con 95.192.439.439 parametros totales y aproximadamente 7B parametros activos por token (segun la nomenclatura A7B del identificador). La cuantizacion la firma mudler, autor del proyecto LocalAI, dentro del programa APEX (Adaptive Precision for EXpert Models), orientado a reducir el peso de modelos MoE grandes preservando la precision de los expertos enrutados.

El modelo resuelve el problema de desplegar un MoE de ~95B en hardware de consumo o en nodos con 48 GB de VRAM: el checkpoint oficial ya almacena los expertos enrutados en MXFP4, y APEX asigna precision por rol de tensor y posicion de capa, ofreciendo cuatro niveles (Quality, Balanced, Compact y Mini) que van de 52,88 GB a 39,51 GB. Es relevante ahora porque permite ejecutar un MoE de esta escala en un unico nodo con llama.cpp, aunque con restricciones importantes: contexto limitado a 2048 tokens, soporte unicamente en un pull request en borrador y ausencia total de benchmarks.

Se trata de una preview no evaluada: los ficheros se construyeron y verificaron para cargar y producir texto coherente, pero no se ha ejecutado ninguna bateria de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer con atencion densa |
| Parametros totales | 95.192.439.439 |
| Parametros activos | ~7B (segun nomenclatura A7B del identificador) |
| Longitud de contexto | 2048 tokens (atencion densa; atencion dispersa no implementada) |
| Tipos de cuantizacion | MXFP4 (expertos copiados bit a bit en Quality/Balanced), Q3_K, IQ3_XXS, con matriz de importancia (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (no Apache 2.0) |
| Formato de pesos | GGUF (4 ficheros: I-Quality, I-Balanced, I-Compact, I-Mini) |

Tabla de ficheros publicados:

| Fichero | Tamano | Expertos | Uso previsto |
|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-APEX-I-Quality.gguf | 52,88 GB | MXFP4, copiados | maxima calidad |
| NemoChonk-Nano-95B-A7B-Preview-APEX-I-Balanced.gguf | 51,92 GB | MXFP4, copiados | pesos densos ligeramente menores |
| NemoChonk-Nano-95B-A7B-Preview-APEX-I-Compact.gguf | 46,21 GB | MXFP4 en capas externas, Q3_K en capas medias | hardware de clase 48 GB, poco margen |
| NemoChonk-Nano-95B-A7B-Preview-APEX-I-Mini.gguf | 39,51 GB | Q3_K en capas externas, IQ3_XXS en capas medias | el mas pequeno |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral AI con 95,19B parametros totales y unos 7B activos por token. El checkpoint oficial ya almacena los expertos enrutados en 4 bits MXFP4, que constituyen la mayor parte del modelo. APEX (Adaptive Precision for EXpert Models) asigna precision segun el rol del tensor y la posicion de la capa: el nivel superior copia los expertos MXFP4 bit a bit y solo cuantiza los pesos densos; los niveles inferiores recuantizan los expertos una segunda vez, acumulando error sobre la fuente de 4 bits.

El checkpoint almacena varios modulos densos en BF16 con escala de bloque FP8, y el runtime de referencia los sirve en FP8, por lo que la conversion aplica el mismo redondeo FP8. Esto requiere un parche local al conversor dentro del pull request de llama.cpp; sin el, el modelo produce ruido. Los ficheros con prefijo `I-` usan una matriz de importancia construida con datos de calibracion diversos: chat, codigo, razonamiento, tool-calling, trazas agenticas y Wikipedia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo solo texto; no hay vision ni prediccion multi-token.
- Razonamiento y generacion de codigo presumiblemente heredados del modelo base, aunque no verificados con benchmarks en esta cuantizacion.
- Soporte de tool calling y trazas agenticas inferido del uso de datos de calibracion de ese tipo, no confirmado por evaluacion publicada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No incluye plantilla de chat en el GGUF: la tokenizacion de conversaciones debe hacerse con mistral-common.
- Contexto efectivo limitado a 2048 tokens; no hay modo thinking documentado.

## Casos de uso

- Inferencia local de un MoE de ~95B en un nodo con 48 GB de VRAM: usando el fichero I-Compact (46,21 GB) con llama-server y `-ngl 99`, se puede servir generacion de texto en un unico equipo de clase workstation.
- Servicio de chat de texto corto en LocalAI: el modelo se integra en el stack de LocalAI (mismo autor) como backend GGUF para endpoints compatibles con OpenAI, con conversaciones de hasta 2048 tokens.
- Clasificacion y extraccion de informacion sobre documentos breves: la ventana de 2048 tokens permite procesar fragmentos de texto para tareas de etiquetado o resumen corto.
- Prototipado de pipelines agenticos con tool calling: las trazas agenticas forman parte de los datos de calibracion de la imatrix, lo que sugiere comportamiento razonable en llamadas a herramientas, aunque sin garantia por falta de evaluacion.
- Generacion de codigo asistida en entornos aislados: util como modelo de pruebas para validar el soporte MoE de llama.cpp en el pull request en borrador antes de adoptarlo en produccion.
- Investigacion sobre cuantizacion adaptativa: los cuatro niveles con sus metricas de PPL y KLD sirven como caso de estudio reproducible para comparar estrategias de precision por rol de tensor en MoE.
- Despliegue en DGX Spark o equipos con memoria unificada de 122 GB: el autor indica que su hardware local (NVIDIA DGX Spark, 122 GB de memoria unificada) es suficiente para MoE de clase 30-50B, y los ficheros Mini y Compact encajan con margen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ninguna evaluacion y que la comprobacion rapida no constituye una evaluacion.

Unica metrica publicada: perplejidad y divergencia KL sobre 40 fragmentos de wikitext-2 a contexto 512, con referencia de expertos MXFP4 y pesos densos BF16.

| Fichero | PPL | KLD media respecto a referencia |
|---|---|---|
| referencia (no publicada) | 6,08 | 0 |
| I-Quality | 6,06 | 0,046 |
| I-Balanced | 6,09 | 0,048 |
| I-Compact | 6,24 | 0,070 |
| I-Mini | 6,69 | 0,136 |

El error estandar de cada valor de PPL es de aproximadamente 0,15.

## Requisitos de hardware

- VRAM estimada: 52,88 GB (I-Quality), 51,92 GB (I-Balanced), 46,21 GB (I-Compact) y 39,51 GB (I-Mini), sin contar la cache KV ni el contexto adicional.
- GPU recomendadas: H100, H200 o Blackwell para los niveles superiores; para I-Compact el autor apunta a hardware de clase 48 GB con poco margen; NVIDIA DGX Spark (122 GB de memoria unificada) como equipo de referencia del autor.
- GPU de consumo: I-Mini (39,51 GB) queda por encima de una RTX 4090 de 24 GB; no cabe en consumer GPU de una sola tarjeta sin descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (unicamente el pull request ggml-org/llama.cpp#35028, compilado en `56489a569`; master no puede cargar estos ficheros), llama-server con `-c 2048 -ngl 99`. No hay soporte documentado en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni datos de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Contexto limitado a 2048 tokens por atencion densa; la atencion dispersa no esta implementada.
- Solo texto: sin vision ni prediccion multi-token.
- El GGUF no incluye plantilla de chat; hay que tokenizar con mistral-common.
- Soporte exclusivo en un pull request en borrador de llama.cpp; la rama master no carga estos ficheros.
- Requiere un parche local al conversor para el redondeo FP8 de los modulos densos; sin el, la salida es ruido.
- Preview no evaluada: no hay benchmarks, solo perplejidad y KLD sobre wikitext-2 a contexto 512.
- Los niveles Compact y Mini recuantizan expertos que ya estaban en 4 bits, acumulando error; I-Mini presenta KLD de 0,136 frente a 0,046 de I-Quality.
- Licencia Mistral 5 Ecosystem Open-Weight License, no Apache 2.0: los negocios de Model-as-a-Service y las organizaciones con mas de 1.000 millones de dolares de ingresos anuales necesitan un acuerdo separado con Mistral.
- Riesgo de alucinacion no cuantificado por ausencia de evaluacion.
- Sesgos conocidos e idiomas soportados: no disponibles.
- El repositorio ocupa 243,4 GB en total, muy por encima del tamano de un unico fichero GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Pull request de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- mistral-common: https://github.com/mistralai/mistral-common
