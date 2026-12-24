# kuwacom/Qwen4-35B-A3B-Enpitsu-JA-v2.1-IQ4_XS-GGUF

## Resumen

Qwen4-35B-A3B-Enpitsu-JA-v2.1-IQ4_XS-GGUF es una cuantizacion no oficial en formato GGUF del modelo Enpitsu-JA v2.1, un ajuste en japones e ingles derivado de Qwen4-35B-A3B (35.000 millones de parametros totales con 3.000 millones activos, arquitectura MoE de Alibaba Cloud). El modelo original pasa por dos derivaciones intermedias: Qwen4-35B-A3B-Unbound v1.4 de nokeep y posteriormente Enpitsu-JA v2.1 de yasono-enpitsu en BF16. Esta version, publicada por kuwacom el 24 de diciembre de 2026, aplica cuantizacion mixta IQ4_XS al cuerpo principal y IQ4_NL a la tabla PLE.

Su relevancia practica radica en que reduce el peso del modelo BF16 a un repositorio de 32 GB dividido en dos ficheros GGUF, permitiendo ejecutar un modelo MoE de 35B en configuraciones de doble GPU consumer (RTX 3060 de 12 GB) con decodificacion de hasta 130 tok/s a 32K de contexto. Sin embargo, presenta una degradacion medible frente al Q4_K_M oficial del autor (KL media 0.183 frente a 0.166; coincidencia top-1 del 85,9 % frente al 88,3 %), ademas de requerir la carga explicita de la tabla PLE como segundo fichero, sin soporte de auto-deteccion por numeracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B, con tabla PLE separada |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | 32K (verificado en pruebas del autor; contexto nativo del modelo base no especificado) |
| Tipos de cuantizacion | IQ4_XS mixto (cuerpo principal) + IQ4_NL (tabla PLE). Distribucion de tensores del cuerpo: 80 IQ4_XS, 40 Q4_K, 48 Q5_K, 81 Q6_K, 302 Q8_0, 335 F32, 1 F16, 24 BF16 |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache 2.0 (con NOTICE y CREDITS heredados del upstream) |
| Formato de pesos | GGUF dividido en 2 ficheros (`00001-of-00002.gguf` cuerpo, `00002-of-00002.gguf` PLE) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B con 35B parametros totales y 3B activos por token, ajustada por nokeep (variante Unbound v1.4), despues por yasono-enpitsu en japones (Enpitsu-JA v2.1) y finalmente cuantizada por kuwacom. La cuantizacion se realizo con `llama.cpp` en el commit `a105b192467c08611c1a00aec4f322bb947275ee` usando `llama-quantize` con imatrix y tipos por tensor, y `ggml_quantize_chunk` para la tabla PLE (`per_layer_token_embd.weight`). La calibracion del imatrix uso 24 entradas en japones (3.689 tokens), 21 de codigo (10.944 tokens) y 24 de llamada a herramientas (5.454 tokens).

No se dispone informacion sobre datos de entrenamiento del modelo base, el ajuste japones o el proceso RLHF/DPO. La cuantizacion IQ4_XS muestra un peor ajuste frente a BF16 que el Q4_K_M oficial del autor: KL media de 0.183 (top-1 del 85,9 %) frente a 0.166 (88,3 %). El modelo presenta un comportamiento de rechazo reducido heredado de la variante Unbound, sin evaluacion sistematica de seguridad en esta cuantizacion.

## Capacidades

- Generacion de texto en japones e ingles, con enfasis en japon escrito, instrucciones (IFEval), regresion y repeticion en generacion de novela.
- Razonamiento y matemáticas; no se reportan resultados numericos especificos en esta ficha.
- Llamada a herramientas (tool calling): 126/128 aciertos en el conjunto de pruebas del autor (control: 125/128).
- Generacion de codigo: validada como parte de los datos de calibracion (21 entradas, 10.944 tokens), sin benchmarks especificos reportados.
- Capacidad de contexto largo: probada a 32K con necesidad (needle) y reproduccion de hechos.
- Capacidad multilingue limitada a ja y en; sin cobertura de espanol ni otros idiomas.
- Comportamiento de rechazo reducido frente a Qwen4 estandar (heredado de Unbound), con implicaciones de seguridad.

## Casos de uso

- Atencion al cliente en japones: el modelo puede gestionar conversaciones multi-turno a 32K de contexto con tool calling verificado (126/128), adecuado para agentes de soporte en idioma japones.
- Generacion literaria y narrativa en japones: la evaluacion del autor incluye repeticion en novela (11/48 loops frente a 8/48 del control), indicando que el modelo tolera generacion larga con cierta tendencia a la repeticion.
- Agentes con herramientas: el soporte de tool calling validado permite integrarlo en pipelines de agentes multi-paso para tareas en japones e ingles.
- Despliegue en hardware consumer de gama media: los 32 GB en dos ficheros caben en configuraciones de doble RTX 3060 de 12 GB, habilitando inferencia de un modelo 35B MoE en infraestructura accesible (130,2 tok/s decode, 3.634,3 tok/s prefill a 32K, temperatura 0.8).
- Evaluacion comparativa de tecnicas de cuantizacion: util como caso de estudio de IQ4_XS mixto frente a Q4_K_M, con metricas KL y coincidencia top-1 publicadas.
- Investigacion sobre alineamiento laxo: la variante Unbound puede servir para estudiar comportamiento de rechazo reducido en modelos MoE de gran tamano, con las advertencias de seguridad correspondientes.
- Integracion en stacks llama.cpp para entornos sin GPU dedicada de alta gama: el formato GGUF permite uso con herramientas estandar del ecosistema.

## Benchmarks y rendimiento

| Metrica | Este IQ4_XS | Q4_K_M del autor |
|---|---:|---:|
| KL media vs BF16 (menor es mejor) | 0.183 | 0.166 |
| Coincidencia top-1 vs BF16 (mayor es mejor) | 85.9 % | 88.3 % |
| Tool calling (aciertos) | 126/128 | 125/128 (control) |
| Repeticion en novela (loops) | 11/48 | 8/48 (control) |

Rendimiento medido en RTX 3060 12 GB x2, runtime Strata, contexto 32K, temperatura 0.8, 5 mediciones con expert pack y MTP activos: prefill 3.634,3 tok/s; decode 130,2 tok/s. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (IQ4_XS): aproximadamente 20-24 GB para el cuerpo principal mas la tabla PLE; el repositorio completo ocupa 32 GB en disco con ambos ficheros GGUF.
- Caben en GPU consumer de 12 GB x2 (verificado con RTX 3060 12 GB x2 en Strata a 32K); en GPU consumer single de 24 GB (RTX 3090/4090) la viabilidad no esta confirmada en la informacion disponible.
- GPUs recomendadas: no especificadas por el autor; la unica configuracion medida es RTX 3060 12 GB x2.
- Opciones de despliegue documentadas: llama.cpp (carga verificada, inferencia de tokens fijos confirmada, generacion libre no verificada; requiere pasar la PLE como segundo fichero con `--shard`) y Strata (con `--ple-gguf` apuntando a la segunda parte).
- Latencia/throughput: 130,2 tok/s decode y 3.634,3 tok/s prefill en Strata con expert pack y MTP; no hay mediciones en llama.cpp ni en vLLM/Ollama/TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (kuwacom IQ4_XS) | 35B (3B activos) | 32K verificado | IQ4_XS + IQ4_NL PLE | Apache 2.0 | HF, sin descargas al publicar |
| Enpitsu-JA v2.1 BF16 (upstream directo) | 35B (3B activos) | no especificado | BF16 | Apache 2.0 | Disponible (yasono-enpitsu) |
| Q4_K_M del autor Enpitsu-JA | 35B (3B activos) | no especificado | Q4_K_M | Apache 2.0 | Disponible (autor upstream) |
| Qwen4-35B-A3B-Unbound v1.4 | 35B (3B activos) | no especificado | BF16 | Apache 2.0 | Disponible (nokeepai) |
| Qwen4-35B-A3B (original) | 35B (3B activos) | no especificado | BF16 | Apache 2.0 | Disponible (Qwen) |

El Q4_K_M oficial del autor es la alternativa mas directamente comparable: misma familia de cuantizacion, mejor KL y coincidencia top-1, pero presumiblemente mayor peso en disco. Unbound v1.4 y Qwen4 original ofrecen el modelo sin cuantizar; el primero con rechazo reducido, el segundo con comportamiento de seguridad estandar.

## Limitaciones y advertencias

- Cuantizacion degradada frente al Q4_K_M oficial (KL 0.183 vs 0.166; top-1 85,9 % vs 88,3 %).
- La tabla PLE se distribuye en un segundo fichero sin metadatos `split.*`; la carga automatica por numeracion no funciona. Strata exige `--ple-gguf` explicito.
- En llama.cpp solo se verifico la carga y la inferencia de continuacion fija; la generacion libre no esta probada.
- No se ha evaluado la compatibilidad ni el rendimiento en vLLM, Ollama, TGI u otros runtimes.
- No se han incluido packs, perfiles ni ficheros MTP de Strata; las cifras de 130 tok/s requieren expert pack y MTP que no estan en este repositorio.
- Comportamiento de rechazo reducido heredado de Unbound; sin evaluacion sistematica de seguridad en esta cuantizacion.
- Idiomas solo japones e ingles; cobertura limitada si se requiere espanol u otros idiomas.
- Riesgo de alucinacion en generacion libre: no cuantificado por el autor mas alla de needle y reproduccion de hechos.
- Requisito de atribucion si se ofrece como servicio alojado: indicar "[Qwen4-35B-A3B-Unbound by nokeep](https://nokeep.ai)" con enlace en la descripcion del modelo.
- El repositorio no tiene descargas ni likes al momento de la publicacion, por lo que su ecosistema de verificacion externo es practicamente nulo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kuwacom/Qwen4-35B-A3B-Enpitsu-JA-v2.1-IQ4_XS-GGUF
- Modelo upstream directo (Enpitsu-JA v2.1 BF16): https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA-BF16
- Enpitsu-JA v2.1: https://huggingface.co/yasono-enpitsu/Qwen4-35B-A3B-Enpitsu-JA
- Variante Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Web de nokeep: https://nokeep.ai
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (commit usado): https://github.com/ggml-org/llama.cpp/tree/a105b192467c08611c1a00aec4f322bb947275ee
