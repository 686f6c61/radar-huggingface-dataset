# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4

## Resumen

DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 es una version transcodificada del modelo MoE DeepSeek-V4.1-Flash-1214 (publicado por deepseek-ai) distribuida por el usuario kapitoshkina-ai en Hugging Face bajo el marco que el autor denomina "Stage H-NX". La modificacion consiste en recodificar los pesos expertos desde el formato original MXFP4_E2M1_UE8M0_BLK32 a simbolos de la retícula E8 de Gosset, comprimidos mediante codificacion entropica rANS64, abarcando 43 shards y 15.744 expertos enrutados (40 capas MoE de 384 expertos mas 3 shards MTP de 128 expertos).

Es relevante porque propone una alternativa de compresion sin perdida de tablas de consulta (zero-HLUT4) y sin rotaciones WHT128, con una tasa efectiva declarada de 4,204927 bits por peso y un SQNR medio de 21,2001 dB. El repositorio ocupa 522,5 GB e incluye sellos de integridad SLH-DSA (FIPS 205), sumas SHA512 y documentacion alineada con ISO 27001/42001/IEC 62304, orientada a despliegues aislados de red.

Conviene tratarlo con cautela: el README mezcla afirmaciones tecnicas verificables con terminologia de metrologia y certificacion no contrastada (nombres de auditoria propios como "CA-20" o "KDK"), y la libreria declarada, `bespoke-dsv41-cpp17`, no es un ecosistema estandar de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de DeepSeek-V4.1-Flash-1214; 40 capas MoE x 384 expertos + 3 shards MTP x 128 expertos |
| Parametros totales | no disponible (no se declara el numero total; se indican 15.744 expertos enrutados) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M (segun la etiqueta `1m-context` del autor) |
| Tipos de cuantizacion | E8-RANS4 y E8-RANS3 (transcodificacion de MXFP4_E2M1_UE8M0_BLK32 a retícula E8 con rANS64); 4,204927 bpw efectivos; spine en BF16 sin perdida |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | MIT (pesos y repo); Apache-2.0 para el codigo de "bespoke ontology" segun el README |
| Formato de pesos | safetensors (43 shards, sin ficheros `.part*`), + SHA512SUMS.txt, firma SLH-DSA, documentacion ISO |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de DeepSeek-V4.1-Flash-1214 y no se ha reentrenado: el README lo describe como un *finetune* pero en la practica detalla una transcodificacion de pesos ("transcoded once from clean upstream MXFP4_E2M1_UE8M0_BLK32 expert weights"). Los 40 bloques MoE (384 expertos cada uno) y los 3 shards MTP (128 expertos cada uno) se recodifican en simbolos de 8 dimensiones de la retícula E8 de Gosset, codificados con tablas rANS64 sin ficheros auxiliares en tiempo de ejecucion. El resto del modelo, 1.037 tensores segun el autor, se mantiene en BF16 sin perdida.

El README afirma cero tensores hlut4, cero tensores wht128, 0 diferencias de bits y 100 % de simbolos E8 sin recortar, con un coseno minimo de SwiGLU de 0,987978 y un SQNR medio de 21,2001 dB. No se indica el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni detalles del dataset de la transcodificacion. Las referencias a redes Niederreiter-Xing, cubaturas esfericas 7-design de Venkov E8 y CVaR corresponden a la capa de verificacion estadistica que el autor presenta como "KDK Metrology", no a un procedimiento de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`).
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash-1214.
- Ventana de contexto de hasta 1M tokens segun la etiqueta `1m-context`.
- Modo MTP (multi-token prediction) conservado en 3 shards codificados en E8-RANS4.
- Metadatos de integridad de pesos: firmas SLH-DSA-SHA2-256s y SHA512SUMS.
- Diseno para entornos aislados: etiquetas `air-gapped`, `zero-egress`, `zero-pii`, `zero-python`, `bare-metal-cpp17`.
- Soporte declarado de multiples aceleradores: AMD Instinct MI50 (gfx906), Tenstorrent Blackhole P150a, NVIDIA Blackwell SM120/SM121a (DGX Spark), Google Cloud TPU v6e.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Evaluacion de cuantizacion E8-RANS para inferencia de modelos MoE: permite a un equipo de investigacion comprobar si la transcodificacion a retícula E8 con rANS64 conserva calidad (coseno SwiGLU >= 0,9879) frente a MXFP4 original, reutilizando el mismo grafo de DeepSeek-V4.1-Flash-1214.
- Despliegue en infraestructura aislada de red: los sellos SLH-DSA y las sumas SHA512 permiten verificar la integridad de los pesos antes de cargarlos en un entorno sin salida a internet.
- Procesado de documentos largos de hasta 1M tokens: la ventana extendida facilita analisis de contratos, expedientes o codigos completos en una sola pasada, aunque el rendimiento real en esa longitud no esta publicado.
- Inferencia en hardware no convencional: el autor declara soporte de Tenstorrent Blackhole P150a y AMD MI50 (gfx906), lo que lo hace candidato para pilotos en equipos propios fuera del ecosistema CUDA.
- Documentacion regulatoria en entornos ISO: el repo incluye `SOA_ISO27001_42001_IEC62304.md`, util como plantilla para el expediente de validacion de un sistema que use el modelo en entornos sanitarios o industriales.
- Comparativa de tasas de compresion: el dato declarado de 4,204927 bpw y 21,2001 dB de SQNR sirve para contrastar frente a cuantizaciones GGUF/AWQ/FP8 en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni GSM8K). Las unicas metricas publicadas son internas a la transcodificacion:

| Metrica | Valor |
|---|---|
| Bits efectivos por peso (bpw) | 4,204927 |
| SQNR medio | 21,2001 dB |
| Coseno minimo SwiGLU | 0,987978 |
| Diferencias de bits frente al original | 0 |
| Tensores hlut4 / wht128 | 0 / 0 |
| Simbolos E8 sin recortar | 100 % |
| Submatrices F_2 de rango completo (Niederreiter-Xing, s=64, m=12, N=4096, t=1) | 1.429 / 1.429 |
| Error absoluto estimacion CVaR_0,995 (20,19505342 exacto vs 20,16981034 estimado) | 0,02524308 |
| Ratio de varianza Koksma-Hlawka | 95,81x |
| Firmas SLH-DSA-SHA2-256s sin firmar | 0 (tamano de sello 29.792 B) |

## Requisitos de hardware

- Repositorio de 522,5 GB; el modelo base DeepSeek-V4.1-Flash-1214 con pesos en E8-RANS4 a 4,20 bpw necesita del orden de 520 GB de almacenamiento y no cabe en GPU de consumo.
- GPU recomendadas segun las etiquetas del autor: AMD Instinct MI50 (gfx906), NVIDIA Blackwell (SM120) y DGX Spark (SM121a), Google Cloud TPU v6e, Tenstorrent Blackhole P150a.
- No cabe en consumer GPU (RTX 4090, etc.) por tamano de pesos; requeriria repartir los 43 shards entre varios nodos o GPUs.
- Opciones de despliegue: la libreria declarada es `bespoke-dsv41-cpp17`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. Se menciona un runtime "live :8042" propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Los modelos comparables no tienen datos de rendimiento publicados de este fork; solo se puede comparar en metadatos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, deepseek-ai) | no disponible en la informacion | 1M (etiqueta heredada) | MIT | Hugging Face | Pesos originales MXFP4_E2M1_UE8M0_BLK32; este repo es un finetune/transcodificacion |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4 (este) | 15.744 expertos, 43 shards | 1M | MIT | Hugging Face, 477 descargas, 1 like | Requiere runtime C++17 propio (`bespoke-dsv41-cpp17`) |
| DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS3 | no disponible | 1M | MIT | Hugging Face (mencionado) | Variante con 3 bits en la codificacion E8-RANS |

No se dispone de terceros modelos publicados con transcodificacion E8-rANS en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara idioma inglés (`language: en`); no hay informacion sobre calidad multilingue.
- Riesgo de alucinacion no cuantificado: no se han publicado benchmarks de calidad generativa tras la transcodificacion.
- La libreria `bespoke-dsv41-cpp17` no es estandar; integrar el modelo en stacks habituales (transformers, vLLM, llama.cpp) puede requerir conversiones adicionales.
- El SQNR medio de 21,20 dB y el coseno minimo SwiGLU de 0,987978 son metricas autoreportadas por el autor y no estan verificadas de forma independiente.
- El README mezcla afirmaciones de cumplimiento (ISO 13485, ISO 27001, ISO 42001, ISO 5725-2, California AB 2013, SB 942, FIPS 205) que no implican certificacion del modelo: son etiquetas y documentacion del autor.
- Terminologia y estrutura del README (acreditaciones internas "CA-20", "KDK Metrology", "Wave 12") no corresponden a marcos de auditoria reconocidos; conviene desconfiar de las afirmaciones de verificación sin comprobacion independiente.
- Licencia MIT declarada, pero conviene revisar la cadena con el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214 y con el codigo Apache-2.0 de "bespoke ontology" antes de uso comercial.
- Tamano de 522,5 GB: alto coste de almacenamiento y transporte; no apto para entornos con presupuesto de disco limitado.
- No hay informacion sobre sesgos conocidos ni limite efectivo de contexto mas alla de la etiqueta `1m-context`.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-RAREBAL-E8-RANS4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- No se han proporcionado enlaces adicionales (paper, blog, repositorio, demo) en la busqueda web.
