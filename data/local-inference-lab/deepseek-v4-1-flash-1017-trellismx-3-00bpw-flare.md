# local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE es un paquete de runtime multimodal publicado por el laboratorio independiente local-inference-lab, derivado por cuantizacion del modelo base DeepSeek-V4.1-Flash-1017. No se trata de un modelo entrenado desde cero, sino de una compresion a 3,000 bits por peso (3,039 bpw contando las escalas CSF en linea) mediante la tecnica Hybrid TrellisMX, con destilacion consciente de cuantizacion (QAD-v5) de rango completo que preserva los 384 expertos enrutados por capa y el codificador de vision completo. El resultado se empaqueta en un unico nucleo `gb202` de 435,92 GiB con pesos canonicos compartidos entre los despliegues TP=1, TP=2 y TP=3.

El modelo resuelve el problema de servir un modelo multimodal de gran tamano en hardware Blackwell de gama profesional (RTX PRO 6000 de 96 GB) sin recurrir a frameworks de inferencia convencionales. Para ello se apoya en Flare, el runtime de inferencia nativo en Rust de NVIDIA, que no usa Python ni compilacion en tiempo de ejecucion, y que es incompatible con Transformers, vLLM, SGLang y llama.cpp. La propuesta incluye modos de ejecucion residente en VRAM (TP=3), offload agrupado y offload por niveles, con cifras de rendimiento declaradas de hasta 2.034,5 tok/s en regimen de 32 flujos concurrentes.

La relevancia actual del paquete radica en su enfoque de despliegue: cuantizacion agresiva a 3 bpw con perdida de calidad medida mediante divergencia KL, soporte de vision nativo verificado, decodificacion especulativa con borradores MTP y ajuste fino de paralelismo tensorial. Todo ello bajo licencia MIT, aunque con la restriccion practica de depender del runtime propietario de NVIDIA y de GPU SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE disperso (384 expertos enrutados por capa) y codificador de vision DeepSeek-V4.1; runtime Flare (Rust) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con 384 expertos enrutados por capa, sin datos de activacion) |
| Longitud de contexto | no disponible como ventana nominal; el KV cache declarado alcanza 20,58 M tokens en TP=3 residente y 25,00 M en TP=3 pooled |
| Tipos de cuantizacion | Hybrid TrellisMX a 3,000 bpw (3,039 bpw con escalas CSF sin perdida); formatos E2M1, E4M3, MXFP8, NVFP4, FP8; QAD-v5 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors dentro del runtime Flare (revision `gb202`); no compatible con GGUF ni con cargadores estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos de 384 expertos enrutados por capa y un codificador de vision con alineador espacial. Sobre esa base, el paquete aplica una cuantizacion Hybrid TrellisMX a 3,000 bpw con escalas CSF en linea sin perdida, combinando los formatos E2M1, E4M3, MXFP8, NVFP4 y FP8. La destilacion consciente de cuantizacion QAD-v5 se realiza a rango completo, sin podar ningun experto, de modo que se conservan los 384 expertos por capa y la totalidad de la capacidad de vision. Los pesos canonicos se comparten con LCM=6 entre los despliegues TP=1, TP=2 y TP=3, sin duplicacion.

El runtime incorpora varias innovaciones tecnicas declaradas por el autor: decodificacion especulativa con borradores MTP (hasta 7 tokens de borrador, verificacion adaptativa con presupuesto maximo de 128 tokens y alpha 1,0), atencion MLA de un solo lanzamiento (`H24`) con reduccion del 45 % de latencia, microfusiones SM120 con PDL, enrutador `FusedRouterTopK` con prefetch de pesos `LDG.E.NA`, muestreo con vocabulario paralelo en TP=3 y offload MoE por niveles dirigido por GPU con cero copias D2D. El paquete se distribuye como runtime firmado, no como checkpoint bruto: no se publican los pesos cuantizados ni los scripts de cuantizacion.

## Capacidades

- Generacion de texto y razonamiento multimodal: pipeline `image-text-to-text` con codificador de vision nativo y alineador espacial, con grafos de parches de 576, 1.152, 2.304, 4.608 y 9.216.
- Razonamiento sobre imagenes: verificado en 12 de 12 pruebas, incluido razonamiento sobre graficos de barras en 0,152 s.
- Codigo y tareas agenticas: el autor reporta 53 de 100 tareas resueltas en SWE-bench Verified con un arnes agentico de 65 turnos y 4.184 llamadas a herramientas sin payloads JSON corruptos.
- Soporte de tool calling y function calling: implicito en el arnes agentico empleado en la evaluacion.
- Razonamiento multi-paso y agentes: el arnes de 65 turnos sobre SWE-bench Verified evidencia capacidad de planificacion y ejecucion encadenada.
- Decodificacion especulativa MTP con verificacion adaptativa para reducir latencia en generacion.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento sobre documentos visuales en produccion: el modelo procesa imagenes con grafos de parches de hasta 9.216 tokens y responde en 0,152 s en el caso de graficos de barras, lo que lo hace adecuado para extraccion y analisis de tablas, diagramas e informes escaneados en flujos de back office.
- Agentes de ingenieria de software: con 53 de 100 tareas resueltas en SWE-bench Verified y cero payloads JSON corruptos en 4.184 llamadas, puede integrarse en pipelines de resolucion automatica de incidencias y parcheo de codigo con validacion en CI/CD.
- Atencion al cliente automatizada de alta concurrencia: en TP=3 residente con C=32 sostiene 32 flujos simultaneos a 73,4 tok/s por usuario y 2.034,5 tok/s agregados, lo que permite servir conversaciones multi-turno con KV cache de 20,58 M tokens.
- Despliegue en una sola GPU profesional: el modo TP=1 con offload por niveles cabe en una RTX PRO 6000 de 96 GB con 4,9 GiB de KV cache (5,80 M tokens) a 73,5-74,6 tok/s en C=1, util para entornos de desarrollo, prototipado y evaluacion interna sin clúster.
- Procesamiento por lotes de documentos multimodales: el prefill en frio de 43.210 tok/s en TP=3 y 8.225 tok/s en TP=1 permite ingerir grandes volumenes de imagenes y texto en pipelines ETL documentales.
- Servicio con presupuesto de VRAM ampliado: el modo TP=3 pooled con `--pool-vram 60G` eleva el KV cache a 62,3 GiB (25,00 M tokens), adecuado para sesiones muy largas o recuperacion aumentada sobre corpus extensos.
- Inferencia en nodos de dos GPU: el modo TP=2 con offload por niveles ofrece 185,4 tok/s en C=1 y 564,1 tok/s en C=16 con cero copias D2D, apropiado para servidores de gama media con dos aceleradores SM120.

## Benchmarks y rendimiento

| Prueba | Resultado | Referencia |
|---|---|---|
| KLD FP64 B200 (128 x 8.192) | 0,091991 (Top-1 91,27 %) | -14,0 % frente a 2,350 bpw QAD-v5 (0,106979); -16,1 % frente a K4 pre-QAD (0,1097) |
| KLD FP64 B200 (512 x 2.048) | 0,052844 (Top-1 92,11 %) | -22,0 % frente a 2,350 bpw QAD-v5 (0,067734) |
| SWE-bench Verified, 100 tareas, arnes de 65 turnos | 53/100 (53,0 %) | 57/100 en MXFP4 sin perdida (TP=4); 51/100 en 2,350 bpw QAD-v5; McNemar p = 0,344 frente a MXFP4 |
| SWE-bench Verified, tareas medias de 15 min a 1 h | 25/52 | 26/52 en MXFP4; +6 resueltas frente a 2,350 bpw |
| Prefill en frio TP=3 | 43.210 tok/s | — |
| Decodificacion TP=3 C=1 | 392,8-415,6 tok/s (7,32 ms por ronda) | — |
| Decodificacion TP=3 C=4 / C=8 / C=16 / C=32 | 700,5-755,6 / 946,1-964,6 / 1.402,8-1.425,9 / 1.991,5-2.034,5 tok/s | — |
| Decodificacion TP=3 a contexto 9K | 392,7 tok/s (pico 420,8) | — |
| Decodificacion TP=2 offload C=1 / C=16 | 185,4 / 564,1 tok/s | — |
| Prefill TP=2 offload | 20.884 tok/s | — |
| Decodificacion TP=1 offload C=1 | 73,5-74,6 tok/s | — |
| Prefill TP=1 offload | 8.225 tok/s (+6,7 %) | — |
| Vision, 12 pruebas | 12/12 PASS | Verificado en TP=3 residente y TP=1 offload |

## Requisitos de hardware

- VRAM: el nucleo completo ocupa 435,92 GiB, pero los modos de despliegue permiten ajustar la huella. TP=3 residente requiere 3 GPU de 96 GB (288 GB en total); TP=2 offload funciona con 2 GPU de 96 GB; TP=1 offload funciona con 1 GPU de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (SM120) para los modos TP=1, TP=2 y TP=3. El autor menciona tambien B200 como plataforma de referencia para las mediciones KLD.
- GPU de consumo: no cabe en GPU de consumo convencionales (RTX 4090, 5090) por el tamano del nucleo y la dependencia de SM120; el modo TP=1 exige una GPU profesional de 96 GB.
- Despliegue: exclusivamente mediante el runtime Flare de NVIDIA, distribuido como imagen `ghcr.io/local-inference-lab/flare:release` (v0.7.0). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Memoria del sistema: el modo TP=1 usa offload a RAM con doble buffer Cold Wave (`wave_cap=64`) y satura PCIe 5.0 x16 a 54,5 GB/s; se recomienda `--pool-vram 64G` para 4,9 GiB de KV cache.
- Latencia: 7,32 ms por ronda en TP=3 C=1; 0,152 s en el caso de razonamiento visual sobre graficos de barras.
- Throughput: desde 73,5 tok/s en TP=1 C=1 hasta 2.034,5 tok/s agregados en TP=3 C=32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE | no disponible | KV cache hasta 25,00 M tokens | 53/100 SWE-bench Verified; 2.034,5 tok/s en TP=3 C=32 | MIT | Runtime Flare, revision `gb202` |
| DeepSeek-V4.1-Flash-1017 en MXFP4 sin perdida (TP=4) | no disponible | no disponible | 57/100 SWE-bench Verified | no disponible | Referencia interna del autor |
| DeepSeek-V4.1-Flash-1017 en 2,350 bpw QAD-v5 | no disponible | no disponible | 51/100 SWE-bench Verified; KLD 0,106979 (128 x 8.192) | no disponible | Referencia interna del autor |

No se dispone de datos publicos de otras alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total del runtime Flare: el paquete no se puede cargar en Transformers, vLLM, SGLang ni llama.cpp, lo que limita la portabilidad y ata el despliegue al ecosistema de NVIDIA.
- Requisito de hardware restrictivo: los modos verificados exigen GPU SM120 (RTX PRO 6000 Blackwell de 96 GB) o B200; no hay soporte declarado para otras arquitecturas.
- No se publican los pesos cuantizados brutos ni los scripts de cuantizacion, solo el runtime firmado en la revision `gb202`, lo que impide auditar la compresion o reproducirla.
- Perdida de calidad medible: la KLD de 0,091991 y el 53/100 en SWE-bench Verified quedan por debajo del MXFP4 sin perdida (57/100); la diferencia no es estadisticamente significativa segun McNemar (p = 0,344), pero existe una brecha de 4 puntos.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue ni evaluar sesgos por idioma.
- Parametros totales y activos no disponibles: impide estimar coste por token o comparar con modelos de tamano conocido.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de sesgo.
- El rendimiento declarado procede del autor y se ha verificado en su propio entorno; no hay replicacion independiente.
- Aunque la licencia es MIT, el uso comercial esta condicionado por la disponibilidad del runtime Flare y del hardware Blackwell profesional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE
- Revision `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE/tree/gb202
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Imagen del runtime Flare: ghcr.io/local-inference-lab/flare:release (v0.7.0)
