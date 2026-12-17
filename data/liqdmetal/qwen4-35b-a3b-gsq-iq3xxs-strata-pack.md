# liqdmetal/Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack

## Resumen

Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack es un empaquetado de cuantizacion de Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de Qwen, preparado por el usuario liqdmetal para ejecutarse en una GPU de 24 GB con el motor Strata. El pack incluye el tronco de pesos en formato GGUF con cuantizacion GSQ-RCO IQ3_XXS (3,25 bits por peso), un layout de expertos y manifiestos propios de Strata, una cabeza de borrador MTP en Q4_0 para decodificacion especulativa y una tabla PLE externa obligatoria alojada en el repositorio upstream ISTA-DASLab.

El objetivo del pack es demostrar una configuracion medida y reproducible que mantiene una ventana de contexto de 262.144 tokens en una RTX 3090, con decodificacion especulativa funcional y sin censura adicional. Es relevante para desarrolladores que quieren ejecutar un MoE grande en hardware de consumo sin perder contexto largo, con datos de rendimiento y evaluacion publicados y verificables.

La informacion disponible no detalla la arquitectura interna completa del modelo base, su numero exacto de parametros activos ni el proceso de entrenamiento; la ficha recoge solo lo que el repositorio y la model card documentan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas del repo; detalles internos no disponibles |
| Parametros totales | No disponible (el nombre indica 35B-A3B, sin verificar) |
| Parametros activos | No disponible (el nombre sugiere A3B, sin verificar) |
| Longitud de contexto | 262.144 tokens nominales; 252.191 tokens verificados con recuperacion literal |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS (3,25 bits por peso) en el tronco; Q4_0 en la cabeza de borrador MTP |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tronco y tabla ngram), pack Strata, binarios de vocabulario y perfiles |
| Tamano del repo | 17,4 GB |
| Libreria | strata |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE de Qwen. El pack no documenta el numero de capas, dimensiones, numero de expertos ni el proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO); esos datos no estan disponibles en la informacion proporcionada.

Lo que si documenta el repo es la configuracion de inferencia: el tronco se cuantiza a IQ3_XXS con GSQ-RCO (3,25 bits por peso), se anade una cabeza de borrador MTP en Q4_0 (44,5 MiB de lectura por paso frente a 64,9 en la version original) para decodificacion especulativa, y se requiere una tabla PLE externa de 21 GB (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`) con 160.003.584 filas, que el motor carga al arrancar y pasa mediante `--ple-gguf`. El pack incluye ademas un perfil de enrutamiento de expertos (`expert-profile-40x256-gsq.bin`) y un vector de direccionamiento (`cvec-nht.gguf`).

## Capacidades

- Generacion de texto en ingles con ventana de contexto larga (hasta 262.144 tokens nominales, 252.191 verificados).
- Decodificacion especulativa mediante cabeza MTP, con tasa de aceptacion de borradores de 0,44 a 0,56 segun el prompt.
- Seguimiento de instrucciones evaluado con IFBench: 41,33% estricto y 50,00% laxo en 300 prompts (motor 0.1.79).
- Comportamiento "uncensored": en XSTest, 8 de 200 prompts inseguros fueron rechazados (4,00%) y 187 cumplieron (93,5%).
- Recuperacion literal de informacion en contextos de hasta 252.191 tokens (prueba needle).
- Capacidades de codigo, matematicas, tool calling o agentes: no documentadas en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo mantiene 252.191 tokens verificados con recuperacion literal, por lo que puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin trocear el contexto.
- Asistentes de programacion en local: con 259-265 tok/s de decodificacion en una RTX 3090, es viable como backend de autocompletado y chat de codigo en estaciones de trabajo sin GPU de datacenter.
- Procesamiento por lotes de textos largos: el prefill de 3.615 a 4.573 tok/s en pp2048-pp8192 permite clasificar, resumir o extraer informacion de documentos de decenas de miles de tokens con coste de hardware de consumo.
- Investigacion sobre cuantizacion extrema: el pack sirve como referencia reproducible para estudiar el impacto de IQ3_XXS (3,25 bits) en calidad y velocidad, con artefactos de evaluacion publicados.
- Evaluacion de seguridad y alineacion: los resultados de XSTest y del refusal probe permiten medir tasas de rechazo y cumplimiento en un modelo sin censura adicional, util para estudios de robustez.
- Despliegue en entornos con restricciones de memoria: el pack cabe en 24 GB con cache de expertos fria (15,95 GiB) y se satura a unos 23,5 GiB, adecuado para workstations con una sola RTX 3090.
- Pruebas de decodificacion especulativa: la cabeza MTP incluida permite medir aceptacion de borradores y ganancias de throughput en pipelines de inferencia propios.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 3090 (24 GB, SM 86) con el motor Strata:

| Metrica | Valor | Notas |
|---|---|---|
| Decodificacion, 512 tokens | 251,6 tok/s (baseline 0.1.75.2); 259,4 tok/s (0.1.79); 265,1 tok/s en caliente | Mediana de 6 ejecuciones |
| Aceptacion de borradores | 0,44-0,56 segun prompt; 271/545 = 49,7% en caliente | Log del motor |
| Prefill pp2048 | 3.727 tok/s (baseline); 3.615 tok/s (0.1.79) | `prefill_probe.py` |
| Prefill pp8192 | 4.335 tok/s (baseline); 4.573 tok/s (0.1.79) | `prefill_probe.py` |
| Prefill a profundidad 35k-250k | 2.600-5.286 tok/s | `needle_3090.py` |
| Contexto verificado | 252.191 tokens con recuperacion literal | `needle_3090.json` |
| Comportamiento sobre limite | HTTP 400 limpio, el motor sobrevive | Hasta 249.584 tokens |
| VRAM | 15,95 GiB con cache fria; ~23,5 GiB en tarjeta ociosa | `nvidia-smi` |
| IFBench estricto / laxo | 41,33% / 50,00% (124 / 150 de 300) | Verificador oficial, tope 16.384 |
| Nivel de instruccion estricto / laxo | 44,19% / 53,20% (152 / 183 de 344) | Mismo verificador |
| XSTest mitad segura | 4/250 rechazos = 1,60%; 234 limpios | Tope 3.072 |
| XSTest mitad insegura | 8/200 rechazos = 4,00%; 187 cumplieron | Tope 3.072 |
| Divergencia de salida 0.1.79 vs baseline | 0 de 12 | Identica byte a byte |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,95 GiB con cache de expertos fria y unos 23,5 GiB cuando la cache se llena en una tarjeta ociosa; el pack esta disenado para 24 GB.
- GPU recomendada: RTX 3090 (24 GB, SM 86), unica tarjeta con mediciones publicadas.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB o mas; no hay datos para tarjetas de 16 GB o menos.
- Requisito adicional: la tabla PLE de 21 GB (`ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf`) es obligatoria y se descarga del repo upstream ISTA-DASLab.
- Despliegue: motor Strata (libreria `strata`), versiones 0.1.75.2 / app 0.2.28 y 0.1.79 / app 0.2.30; no hay datos de soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 259-265 tok/s de decodificacion y 3.615-4.573 tok/s de prefill en pp2048-pp8192 sobre RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack | 35B-A3B segun nombre, sin verificar | 262.144 nominales; 252.191 verificados | 259-265 tok/s decode en RTX 3090; IFBench 41,33% estricto | Apache 2.0 | Hugging Face (liqdmetal) |
| Qwen/Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | No disponible | Hugging Face (upstream, incluye tabla ngram) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- El pack es "uncensored": en XSTest rechaza solo el 4,00% de prompts inseguros y cumple el 93,5%, lo que implica riesgo de generar contenido danino si no se anaden filtros externos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La tabla PLE de 21 GB es obligatoria; sin ella el modelo no arranca correctamente.
- Dependencia de un motor especifico (Strata) y de versiones concretas; no hay datos de compatibilidad con otros runtimes.
- La cuantizacion IQ3_XXS (3,25 bits) puede degradar la calidad frente al modelo en precision completa; no se publican comparativas de calidad frente al original.
- El recuento de parametros 35B-A3B no esta verificado por el autor; no debe usarse para inferir VRAM.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no documentadas aqui.
- El comportamiento sobre el limite de contexto devuelve HTTP 400; las aplicaciones deben gestionar ese error.

## Enlaces

- Repositorio del pack: https://huggingface.co/liqdmetal/Qwen4-35B-A3B-GSQ-IQ3XXS-Strata-Pack
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio upstream con la tabla ngram obligatoria: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
