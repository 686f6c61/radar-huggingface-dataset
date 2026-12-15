# ggufvault/K2-Horizon-7B-i1-GGUF

## Resumen

K2-Horizon-7B-i1-GGUF es la version cuantizada en formato GGUF del modelo IFM/K2-Horizon-7B, un modelo de lenguaje denso de 9.000 millones de parametros desarrollado por IFM. Esta publicacion corre a cargo de ggufvault y emplea cuantizacion no lineal con calibracion iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M), disenada para ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base emplea la arquitectura K2HorizonForCausalLM (tipo k2_horizon) y declara una ventana de contexto maxima de 524.288 tokens, lo que lo situa en la categoria de modelos de 7-9B con contexto muy largo. Se distribuye bajo licencia Apache 2.0, con pesos abiertos y soporte declarado unicamente para ingles.

Su relevancia practica reside en que ofrece una alternativa de despliegue local con requisitos de memoria moderados (entre 6,5 y 7,6 GB segun cuantizacion) para cargas conversacionales y de generacion de texto con contexto extenso, sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | K2HorizonForCausalLM (k2_horizon), transformer denso |
| Parametros totales | 8.999.178.240 (~9,00B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ4_NL (~4,50 bpw), IQ4_XS (~4,25 bpw), IQ3_M (~3,66 bpw); cuantizacion iMatrix con proteccion de tensores de salida/embedding en Q8_0 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 17,4 GB con multiples archivos |
| Modelo base | IFM/K2-Horizon-7B |
| Tamano de archivo por cuantizacion | IQ4_NL 6,15 GB; IQ4_XS 5,94 GB; IQ3_M 5,31 GB |
| RAM/VRAM minima indicada | IQ4_NL ~7,6 GB; IQ4_XS ~7,2 GB; IQ3_M ~6,5 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9.000 millones de parametros identificado con la arquitectura K2HorizonForCausalLM (etiqueta k2_horizon) y clasificado como `custom_code` en el Hub, lo que implica que requiere codigo personalizado para cargarse en transformers. La model card no detalla el numero de capas, dimensiones de atencion, mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa.

Los datasets declarados para el entrenamiento del modelo base son IFM/K2-Horizon-Pretrain-Data e IFM/K2-Horizon-Midtrain-Data, lo que sugiere un pipeline en dos fases (pretraining y midtraining). No se especifica el numero de tokens, la composicion del corpus ni si hubo etapas de RLHF, DPO u otro alineamiento. Tampoco se documenta el metodo de cuantizacion iMatrix en detalle mas alla de la referencia al corpus de calibracion `bartowski_v6` y al perfil de proteccion de tensores `sota_protect`.

La innovacion tecnica destacable de esta publicacion es el uso de cuantizacion no lineal IQ* con calibracion por importancia (iMatrix) y proteccion en Q8_0 de los tensores de salida y de embedding. Segun la model card, IQ4_NL supera a Q4_K_S con un tamano similar e IQ3_M supera a Q3_K_M gracias a la calibracion por importancia.

## Capacidades

- Generacion de texto conversacional y continuacion de texto en ingles.
- Ventana de contexto declarada de 524.288 tokens, adecuada para tareas de contexto largo.
- Soporte de tool calling nativo mediante el flag `--jinja` en llama-server (indicado en la configuracion de Open WebUI y llama-swap).
- Compatibilidad con endpoints OpenAI-compatibles a traves de llama-server.
- Ejecucion en multiples runtimes: llama.cpp, Ollama, LM Studio, Jan, KoboldCpp y Open WebUI.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, modo thinking ni razonamiento multi-paso especifico.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno en ingles con una ventana de hasta 524.288 tokens, lo que permite mantener historiales extensos o documentos de referencia largos en memoria sin truncar.
- Procesamiento de documentos largos: con casi 512K tokens de contexto, es adecuado para resumir, extraer informacion o responder preguntas sobre contratos, informes o codebases completos en una sola pasada.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones IQ4_XS (5,94 GB) e IQ3_M (5,31 GB) caben en GPUs de consumo con 8-12 GB de VRAM, lo que permite ejecutar el modelo en portatiles o equipos de sobremesa.
- Integracion en pipelines de tool calling: mediante llama-server con `--jinja` y una conexion OpenAI-compatible, el modelo puede invocar funciones externas en flujos de automatizacion (consultas a APIs, ejecucion de comandos, recuperacion de datos).
- Prototipado de agentes con llama-swap: la configuracion YAML proporcionada permite exponer el modelo como servicio gestionado y cambiar entre cuantizaciones segun la carga, util en entornos de desarrollo.
- Servicio de generacion de texto autoalojado: con licencia Apache 2.0 y pesos abiertos, es apto para despliegues on-premise donde no se permite enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles de compresion con tamanos y requisitos de memoria documentados, lo que facilita medir el compromiso calidad/memoria en un mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun la model card: ~7,6 GB para IQ4_NL (6,15 GB de archivo), ~7,2 GB para IQ4_XS (5,94 GB) y ~6,5 GB para IQ3_M (5,31 GB). La diferencia corresponde a margen para la cache KV.
- GPU recomendadas: no se especifican modelos concretos. Por el perfil de memoria, las cuantizaciones de 4 bits encajan en GPUs de consumo con 8-12 GB de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070) y en GPUs profesionales como A10, L4 o A100/H100 con holgura amplia.
- Cabe en GPU de consumo: si, con IQ4_XS o IQ3_M en tarjetas de 8 GB o superiores; IQ4_NL requiere algo mas de margen.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (`ollama run hf.co/ggufvault/K2-Horizon-7B-i1-GGUF:IQ4_XS`), LM Studio, Jan, KoboldCpp, Open WebUI y llama-swap. La model card recomienda `-ngl 99` para descarga completa en GPU y Flash Attention cuando este soportado.
- Latencia y throughput: no disponibles. La model card no publica mediciones.
- Nota sobre contexto: aunque el modelo declara 524.288 tokens, los ejemplos de ejecucion usan `-c 16384` y `-c 32768`; el contexto completo incrementaria de forma significativa la memoria de la cache KV.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de comparativas publicadas en la informacion proporcionada. La unica comparacion documentada es interna, entre cuantizaciones:

| Cuantizacion | Tamano | Memoria minima | Comparacion indicada por el autor |
|---|---|---|---|
| IQ4_NL | 6,15 GB | ~7,6 GB | Supera a Q4_K_S con tamano similar |
| IQ4_XS | 5,94 GB | ~7,2 GB | Mejor equilibrio calidad/tamano del repositorio |
| IQ3_M | 5,31 GB | ~6,5 GB | Supera a Q3_K_M gracias a la calibracion por importancia |

Como referencia de categoria, el modelo compite por tamano (9B denso) con familias como Llama 3.1 8B, Mistral 7B o Qwen2.5 7B, pero no hay datos en la informacion disponible que permitan establecer una comparacion cuantitativa con ellas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card. Al estar entrenado solo en ingles, es previsible un sesgo linguistico y cultural hacia ese idioma.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad ni tasas de alucinacion; debe asumirse el riesgo habitual en modelos de 9B.
- Limitaciones de idioma: los metadatos declaran unicamente ingles (`language: en`); el rendimiento en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la model card.
- Codigo personalizado: la arquitectura `custom_code` (K2HorizonForCausalLM) implica que la carga en transformers requiere `trust_remote_code` y codigo del autor; los GGUF evitan esta dependencia al ejecutarse en llama.cpp.
- Contexto real: la ventana de 524.288 tokens es la declarada por el autor; no hay verificacion independiente ni benchmarks de agujas en un pajar (needle-in-a-haystack) en la informacion disponible.
- Cuantizacion de 3 bits: IQ3_M reduce el tamano a 5,31 GB pero introduce perdida de calidad adicional; para produccion se recomienda IQ4_XS o IQ4_NL.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni validacion externa del artefacto.
- Los archivos GGUF divididos en shards deben descargarse completos y pasar solo el primer shard al runtime.

## Enlaces

- Repositorio GGUF (esta publicacion): https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Cuantizaciones K-quant estandar del mismo modelo: https://huggingface.co/ggufvault/K2-Horizon-7B-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- Dataset de pretraining: https://huggingface.co/datasets/IFM/K2-Horizon-Pretrain-Data
- Dataset de midtraining: https://huggingface.co/datasets/IFM/K2-Horizon-Midtrain-Data
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo IQ4_XS: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF/resolve/main/K2-Horizon-7B.i1-IQ4_XS.gguf
- Archivo IQ4_NL: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF/resolve/main/K2-Horizon-7B.i1-IQ4_NL.gguf
- Archivo IQ3_M: https://huggingface.co/ggufvault/K2-Horizon-7B-i1-GGUF/resolve/main/K2-Horizon-7B.i1-IQ3_M.gguf
