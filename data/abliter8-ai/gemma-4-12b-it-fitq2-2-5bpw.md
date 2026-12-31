# abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw

## Resumen

Gemma-4-12B-it-FITQ2-2.5bpw es un checkpoint cuantizado a 2,5 bits por peso (bpw) del modelo multimodal google/gemma-4-12B-it de Google, publicado por abliter8-ai el 24 de diciembre de 2026. El modelo base cuenta con 11,96 mil millones de parametros y acepta texto, imagenes y audio como entrada, con una ventana de contexto de 262.144 tokens. Esta version emplea el formato de cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation), desarrollado por Morrowmake, que codifica los pesos mediante trellis coding para conservar mas precision que la cuantizacion independiente por peso en regimenes por debajo de 4 bpw.

El checkpoint ocupa 4,95 GiB repartidos en 5 ficheros grandes (5.309.922.515 bytes en total, 25 ficheros en el repositorio) y esta pensado como checkpoint padre del que se construyen los paquetes especificos para cada motor. Es compatible con ExLlamaV3 CUDA, con constructores nativos y con runtimes Apple Metal/NAX. Su relevancia actual radica en que permite ejecutar un modelo de 12B con capacidades multimodales y contexto de 256K en GPUs de consumo de 16 GB, a costa de una degradacion notable de la fidelidad respecto al BF16 de referencia.

La advertencia principal del autor es explicita: a 2,5 bpw la velocidad de decodificacion es alta (91+ tok/s), pero el KLD medio sube a 0,6411 frente a 0,0703 en la variante de 4,5 bpw. Para tareas sensibles a la precision, el propio autor recomienda la version de 4,5 bpw, que requiere unos 8,6 GiB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta gemma4_unified); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 11,96 mil millones en el modelo base; 2.622.094.384 parametros en los pesos almacenados de esta cuantizacion (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FITQ 2.0 a 2,5 bpw; 328 matrices de texto; 3,51 bpw medios por shard; codigos top: fitq_fq2 (184), fitq_q2k3p5 (46), fitq_fq3 (44) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 en el repositorio; el modelo base enlaza a la licencia de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | Safetensors (shards FITQ 2.0 de 5,25 GB), libreria exllamav3, con measurements.json y SHA256SUMS |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base google/gemma-4-12B-it (Google) como un modelo de 11,96 mil millones de parametros con entrada de texto, imagen y audio y contexto de 262.144 tokens. No se detallan en la informacion proporcionada el tipo de atencion, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio es la cuantizacion FITQ 2.0 (Fewest-Instruction Trellis Quantisation), un formato y cuantizador abiertos creados por Morrowmake (especificacion del formato bajo CC BY 4.0, cuantizador bajo Apache-2.0). FITQ se apoya en tres ideas: el trellis coding, en el que cada simbolo almacenado depende de sus vecinos en lugar de redondear cada peso de forma independiente, lo que conserva mas precision a igual numero de bits por debajo de 4 bpw; una decodificacion barata, que recupera 4, 8 o 16 pesos en un solo paso con aritmetica entera de 32 bits; y una asignacion de tasas de bits no uniforme entre matrices, con 328 matrices de texto y un total efectivo de 3,51 bpw medios por shard. El checkpoint es el padre del que se derivan los paquetes de motor de esta familia (BASALT, STRATA, etc.).

## Capacidades

- Generacion de texto conversacional e instructiva (pipeline image-text-to-text, etiqueta conversational).
- Procesamiento de imagenes como entrada, ademas de texto.
- Procesamiento de audio como entrada, segun la descripcion del modelo base.
- Ventana de contexto larga de 262.144 tokens, apta para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades de razonamiento, matematicas y codigo: la evaluacion del autor sobre el modelo base incluye resultados en LCB (2/10), MATH (3/10), MMLU (4/10) e IFEval (4/10) tras cuantizar, aunque no como porcentajes agregados.
- Ejecucion optimizada con ExLlamaV3 CUDA, con kernel opt2 y soporte verificado en CPU/GPU de gama consumer y profesional.
- Compatibilidad declarada con Apple Silicon (runtimes Metal y Metal 4 NAX) y con AMD Strix Halo (128 GB UMA) mediante paquetes HIP.
- Tool calling, function calling y comportamiento agente: no disponible en la informacion proporcionada.
- Modo de razonamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos largos con imagen y texto: el contexto de 262.144 tokens permite cargar un expediente completo (informes, contratos, actas) junto con sus figuras escaneadas en una sola pasada, sin trocear el contenido ni perder referencias cruzadas.
- Transcripcion y resumen de reuniones: al aceptar audio como entrada, el modelo puede recibir una grabacion y generar un resumen estructurado o extraer acuerdos, dentro de los limites de contexto disponibles.
- Inferencia en GPU de consumo de 16 GB: con solo 4,95 GiB de pesos descargados, cabe en tarjetas como RTX 5070 Ti o RTX 5060 Ti de 16 GB junto con la cache de contexto, lo que lo hace apto para prototipado y demostraciones locales sin infrastructura en la nube.
- Generacion asistida de codigo y autocompletado interactivo: en pruebas del autor sobre estos kernels alcanza 112,1 tok/s en codigo con RTX 5070 Ti (s8), velocidad adecuada para bucles de edicion asistida en local; para codigo con correccion estricta conviene la variante de 4,5 bpw.
- Asistente conversacional multilingue de ambito local: el modelo base es instructivo y conversacional, y el pipeline image-text-to-text admite turnos mixtos de texto e imagen; aunque los idiomas no estan documentados en esta ficha, la ventana de 256K permite mantener el historial completo de la sesion.
- Evaluacion y comparacion de metodologias de cuantizacion: comprender el compromiso entre velocidad y fidelidad (KLD 0,6411 frente a 0,0703) es un caso de uso de investigacion para seleccionar el regimen de bpw adecuado antes de desplegar un modelo en produccion.
- Ejecucion en portatiles o equipos de escritorio con Apple Silicon o AMD Strix Halo: los paquetes Metal y HIP/STRATA (85 % / 82,5 % en Strix Halo, .faf 95 %) permiten probar el modelo sin GPU NVIDIA, con la salvedad de que los runtimes Metal no estaban verificados en registro.

## Benchmarks y rendimiento

| Metrica | Valor | Referencia / notas |
|---|---|---|
| Perplejidad (PPL) | 25,6430 | BF16 de referencia: 20,8800 |
| KLD medio | 0,6411 | Variante 4,5 bpw: 0,0703 |
| KLD mediano | 0,3382 | No disponible |
| KLD p90 | 1,5514 | No disponible |
| Evaluacion sobre base uniforme 4K | 32,5 % (13/40) | LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10 |
| Decodificacion, RTX 5070 Ti (s8) | 91,0 tok/s prosa / 112,1 tok/s codigo | Kernel opt2: 1.283,0 GB/s |
| Decodificacion, RTX 5060 Ti (s8) | 54,9 / 67,7 tok/s | |
| GB10 (DGX Spark) C12 | 146,6 tok/s | Kernel opt2 verificado (495,9 / 678,1 GB/s) |
| AMD Strix Halo (.faf / STRATA) | 52,6 / 81,0 tok/s; B=16 176,3 | .faf 95,0 %; STRATA 85 % / 82,5 % |
| 12B / 31B Split en sm_120 | 35,3 / 44,7 tok/s | cos=1.0 |

Los datos corresponden a la tarjeta del autor y a mediciones de revisiones anteriores; no consta ninguna ejecucion de este repositorio en su registro. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) sobre el modelo cuantizado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 4,95 GiB (5,25 GB), a lo que hay que sumar la cache de contexto y los buffers de trabajo del motor. Para 262.144 tokens de contexto la cache puede ser muy voluminosa y no se especifica su coste; el autor indica que la variante de 4,5 bpw necesita unos 8,6 GiB, lo que da una referencia del orden de magnitud.
- GPUs probadas: RTX 5070 Ti y RTX 5060 Ti de 16 GB (sm_120, kernel exllamav3_ext/opt2), DGX Spark GB10 y RTX 3090 (sm_121a/86, kernel opt2 verificado con paridad 18/18 y cero spills).
- GPU de consumo: si cabe en GPUs de 16 GB (5070 Ti, 5060 Ti); el modelo base tiene 12B parametros y el checkpoint comprimido pesa menos de 5 GiB, por lo que el cuello de botella es la cache de contexto, no los pesos.
- Plataformas alternativas: Apple Silicon con TensorFold v1.4.10 Metal (desempaquetado binario verificado offline, no probado en ejecucion); AMD Strix Halo con 128 GB UMA mediante paquetes HIP .faf o -STRATA (probado).
- Despliegue: ExLlamaV3 CUDA es el runtime principal; existen packs de motor derivados (BASALT, STRATA, TensorFold). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: 91,0 tok/s de prosa y 112,1 tok/s de codigo en RTX 5070 Ti con configuracion s8; 54,9 / 67,7 tok/s en RTX 5060 Ti; 146,6 tok/s en GB10; 52,6 / 81,0 tok/s en Strix Halo con .faf.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-it-FITQ2-2.5bpw (este) | 11,96B (2,62B en pesos cuantizados) | 262.144 | KLD 0,6411; 32,5 % en evaluacion 4K | Apache-2.0 en repo; base enlaza licencia Gemma 4 | Hugging Face, 165 descargas |
| Gemma-4-12B-it-FITQ2-4.5bpw | 11,96B | 262.144 | KLD 0,0703; 80,0 % | Apache-2.0 en repo | Hugging Face |
| Gemma-4-12B-it-Heretic-FITQ2-4.5bpw | 11,96B | 262.144 | 82,5 % | Apache-2.0 en repo | Hugging Face |
| google/gemma-4-12B-it (BF16) | 11,96B | 262.144 | PPL 20,8800 (referencia) | Licencia Gemma 4 | Hugging Face |

Las alternativas mas directas son las otras dos variantes del mismo autor publicadas en la coleccion FITQ2 de Gemma 4. No se dispone en la informacion proporcionada de comparativas con modelos de otros autores o familias.

## Limitaciones y advertencias

- Elevada degradacion por cuantizacion: KLD medio 0,6411 frente a 0,0703 de la variante de 4,5 bpw; la perplejidad pasa de 20,8800 (BF16) a 25,6430. El propio autor recomienda 4,5 bpw para tareas criticas de precision.
- Riesgo de alucinacion acentuado en 2,5 bpw: los resultados de evaluacion del modelo base (LCB 2/10, MATH 3/10, MMLU 4/10, IFEval 4/10) indican que no debe usarse para tareas que exijan exactitud sin validacion posterior.
- Estado de verificacion: no consta ninguna ejecucion de este repositorio en el registro del autor; las cifras provienen de revisiones anteriores y deben tratarse como no re-medidas.
- Compatibilidad de licencias: el repositorio se etiqueta Apache-2.0 pero enlaza a la licencia de Gemma 4; debe revisarse la condicion real aplicable al modelo derivado antes de uso comercial.
- Idiomas soportados no documentados en la informacion proporcionada, por lo que el comportamiento en castellano o en idiomas distintos del ingles no esta garantizado.
- Restricciones de contexto: el coste de memoria de la cache de 262.144 tokens no esta cuantificado, y en GPUs de 16 GB el contexto efectivo usable sera inferior al maximo nominal.
- Soporte hardware limitado: sin soporte documentado para vLLM, llama.cpp, Ollama o TGI; el runtime Metal de Apple Silicon figura como no probado; los datos de sm_120 y GB10 provienen de kernels especificos y tunados.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Coleccion FITQ2 de Gemma 4: https://huggingface.co/collections/abliter8-ai/fitq2-gemma-4-6b2e619516faac3c93666643
- Variante 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-4.5bpw
- Variante Heretic 4,5 bpw: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-Heretic-FITQ2-4.5bpw
- Formato y cuantizador FITQ: https://github.com/Morrowmake/fitq
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Revision de ficheros: https://huggingface.co/abliter8-ai/Gemma-4-12B-it-FITQ2-2.5bpw/tree/37f14c1d000fe0d5fd5e5cfa886278071d8db701
- AGENTS.md (instrucciones de configuracion): ./AGENTS.md
- Imagen de portada: https://artifacts.abliter8.ai/a8-github/fitq2-card-gemma4.png
