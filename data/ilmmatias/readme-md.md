# ilmmatias/README.md

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral AI dentro de su ecosistema Mistral 5, con 95.200 millones de parametros totales y 6.700 millones activos por token, una ventana de contexto de 1 millon de tokens y capacidad de vision. Este repositorio, publicado por el usuario ilmmatias, no contiene el modelo original sino un conjunto de cuantizaciones GGUF de alta fidelidad generadas con el metodo ZNQ, junto con la matriz de importancia (imatrix) de 5,73 millones de tokens y los corpus de calibracion y evaluacion utilizados para producirla.

El paquete resulta relevante porque permite ejecutar un modelo MoE de 95B en hardware de consumo mediante cuantizaciones dinamicas que van desde 32,7 GB (ZNQ2_S) hasta 52,9 GB (ZNQ7_L), con perdidas de perplejidad medidas y reproducibles (desde +0,080 % hasta +5,627 % respecto a BF16). Incluye ademas la cabeza MTP, el proyector de vision (mmproj) y todas las recetas por tensor, lo que facilita la auditoria y la reproduccion de los resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atencion y componentes SSM (tensores `attn_qkv`, `attn_qkv_gate`, `ssm_beta_alpha`); cabeza MTP y proyector de vision |
| Parametros totales | 95.200 millones (95.2B) |
| Parametros activos | 6.700 millones (6.7B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | BF16 (referencia), ZNQ7_L, ZNQ3_L, ZNQ3_M, ZNQ3_S, ZNQ2_L, ZNQ2_M, ZNQ2_S; expertos enrutados en MXFP4 nativo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (llama.cpp); incluye `mtp-BF16.gguf`, `mmproj-BF16.gguf` e `imatrix.gguf` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2B parametros totales con 6,7B activos por token, ventana de contexto de 1M tokens y soporte de vision mediante proyector multimodal. La arquitectura combina mecanismos de atencion con componentes de tipo SSM, lo que se refleja en los tensores fusionados `attn_qkv`, `attn_qkv_gate` y `ssm_beta_alpha` mencionados en la model card. Incluye una cabeza MTP (multi-token prediction) de 5,11 GB en BF16 y un proyector de vision (`mmproj`) de 3,38 GB.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este repositorio es el metodo ZNQ de cuantizacion dinamica guiada por una matriz de importancia construida con 5.734.400 tokens de calibracion (2.800 fragmentos de 2.048 tokens), con una cobertura del 99,958 % de los expertos enrutados. La evaluacion se realiza sobre un corpus held-out de 581.632 tokens (284 fragmentos de 2.048 tokens) con `llama-perplexity --kl-divergence`.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala con solo 6,7B parametros activos por token.
- Procesamiento multimodal: vision mediante el proyector `mmproj-BF16.gguf`.
- Ventana de contexto de 1 millon de tokens, adecuada para documentos extensos y conversaciones largas.
- Prediccion multi-token (MTP) mediante la cabeza `mtp-BF16.gguf`, que puede acelerar la decodificacion.
- Ejecucion en llama.cpp con cuantizaciones ZNQ que permiten desplegar el modelo en equipos de consumo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: la ventana de 1M tokens permite procesar libros completos, expedientes legales o bases de codigo en una sola pasada sin fragmentacion agresiva, algo especialmente util en tareas de resumen y extraccion de informacion.
- Despliegue local en estaciones de trabajo: con la cuantizacion ZNQ2_S (32,7 GB, ~27,2 GiB de RAM de CPU y ~3,1 GiB de VRAM) el modelo cabe en un equipo con 32 GB de RAM y una GPU de 12 GB, lo que habilita inferencia privada sin depender de la nube.
- Asistencia multimodal sobre imagenes: el proyector `mmproj-BF16.gguf` permite describir capturas, extraer texto de imagenes o responder preguntas sobre diagramas tecnicos dentro de un flujo llama.cpp.
- Servicio de chat de alta concurrencia: al activar solo 6,7B parametros por token, el modelo mantiene un throughput de 53-63 t/s en decodificacion y mas de 1.000 t/s en prefill sobre una RX 6750 XT de 12 GB, lo que lo hace viable para atender varias sesiones simultaneas en hardware modesto.
- Evaluacion y auditoria de cuantizaciones: los corpus `imatrix-5M-tekken.txt` y `eval-500K-tekken.txt` permiten reproducir las metricas de KLD y perplejidad, util para equipos que necesitan validar una cuantizacion antes de llevarla a produccion.
- Generacion de codigo asistida: la ventana de 1M tokens y el formato GGUF compatible con llama.cpp permiten integrar el modelo en editores y agentes locales que necesitan contexto de repositorio completo.
- Investigacion sobre cuantizacion dinamica: las recetas por tensor y la matriz de importancia publicadas sirven como referencia para desarrollar tecnicas propias de compresion en modelos MoE.

## Benchmarks y rendimiento

Evaluacion de perplejidad y divergencia KL sobre `eval-500K-tekken.txt` (581.632 tokens) frente a BF16 (`Mean PPL(base) = 3,262545 ± 0,013101`):

| Cuantizacion | Tamano (GiB / GB) | PPL media | ΔPPL (%) | KLD media | KLD max | RMS Δp | Top-1 igual |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 54,02 / 58,00 | 3,2625 | 0,000 % | 0,00000 | 0,00 | 0,000 % | 100,00 % |
| ZNQ7_L | 49,29 / 52,92 | 3,2652 | +0,080 % | 0,00130 | 0,80 | 1,123 % | 98,71 % |
| ZNQ3_L | 45,72 / 49,09 | 3,2857 | +0,709 % | 0,00878 | 3,55 | 2,923 % | 96,74 % |
| ZNQ3_M | 42,87 / 46,03 | 3,2929 | +0,932 % | 0,01190 | 5,45 | 3,423 % | 96,27 % |
| ZNQ3_S | 38,83 / 41,69 | 3,3238 | +1,877 % | 0,02350 | 12,06 | 4,827 % | 94,73 % |
| ZNQ2_L | 35,50 / 38,12 | 3,3503 | +2,691 % | 0,03325 | 7,48 | 5,721 % | 93,73 % |
| ZNQ2_M | 33,36 / 35,82 | 3,3687 | +3,255 % | 0,03912 | 9,65 | 6,214 % | 93,15 % |
| ZNQ2_S | 30,41 / 32,65 | 3,4461 | +5,627 % | 0,06274 | 11,65 | 7,828 % | 91,52 % |

Throughput medido con `llama-bench` en una RX 6750 XT de 12 GB, Ryzen 9 9950X y 64 GiB de DDR5 (`-t 16 -fa on -lm mlock -ngl 99 -ctk f16 -ctv f16 -eca 1 -ecw 2 -skr 16384 -b 2048 -ub 1024 -p 1024 -n 128 -r 10`):

| Cuantizacion | `-ecs` | pp1024 (d0) | tg128 (d0) | pp1024 (d32K) | tg128 (d32K) | pp1024 (d64K) | tg128 (d64K) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 20 | 608,5 t/s | 32,7 t/s | 595,8 t/s | 31,1 t/s | 575,0 t/s | 30,7 t/s |
| ZNQ7_L | 65 | 827,2 t/s | 48,6 t/s | 782,1 t/s | 45,3 t/s | 749,2 t/s | 44,4 t/s |
| ZNQ3_L | 85 | 1.014,6 t/s | 53,7 t/s | 924,7 t/s | 50,0 t/s | 863,7 t/s | 48,7 t/s |
| ZNQ3_M | 95 | 1.034,5 t/s | 54,9 t/s | 935,2 t/s | 50,9 t/s | 874,3 t/s | 49,7 t/s |
| ZNQ3_S | 105 | 1.067,0 t/s | 57,5 t/s | 958,9 t/s | 53,0 t/s | 894,4 t/s | 51,7 t/s |
| ZNQ2_L | 120 | 1.085,3 t/s | 59,0 t/s | 971,5 t/s | 54,3 t/s | 905,3 t/s | 53,1 t/s |
| ZNQ2_M | 130 | 1.099,1 t/s | 61,5 t/s | 972,3 t/s | 56,4 t/s | 904,2 t/s | 54,9 t/s |
| ZNQ2_S | 145 | 1.122,7 t/s | 63,3 t/s | 983,5 t/s | 57,7 t/s | 916,7 t/s | 56,3 t/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM y RAM estimadas segun la cuantizacion: ZNQ2_S requiere aproximadamente 27,2 GiB de RAM de CPU y 3,1 GiB de VRAM; el resto de variantes se reparten entre 32,7 GB y 58,0 GB de peso en disco, con la mayor parte descargable a RAM de sistema mediante `mlock` y offload parcial.
- GPU recomendadas: el punto de referencia medido es una RX 6750 XT de 12 GB con Ryzen 9 9950X y 64 GiB de DDR5. Para BF16 completo (58 GB) se necesita al menos una GPU de 80 GB (A100/H100) o un sistema con suficiente RAM de sistema para offload.
- Cabe en GPU de consumo: si, con las variantes ZNQ2 y ZNQ3, que caben en configuraciones de 32 GB de RAM mas 12 GB de VRAM; las variantes ZNQ3_L y superiores requieren mas memoria total.
- Opciones de despliegue: llama.cpp (las cuantizaciones ZNQ requieren un build habilitado para ZNQ, disponible en github.com/ilmmatias/llama.cpp); BF16 GGUF, `mtp-BF16.gguf`, `mmproj-BF16.gguf` e `imatrix.gguf` funcionan con llama.cpp estandar siempre que los tensores fusionados se desfusionen o el build los soporte. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput estimados: prefill de 608-1.123 t/s y decodificacion de 30,7-63,3 t/s segun cuantizacion y profundidad de contexto (d0 a d64K) en el hardware de referencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio modelo base Mistral 5 Nano Preview (95,2B totales / 6,7B activos, 1M de contexto, vision) es el punto de comparacion natural frente a estas cuantizaciones; la tabla de KLD y perplejidad de la seccion anterior muestra la degradacion exacta respecto a BF16.

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (BF16) | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Nano-95B-A7B-Preview-ZNQ3_L | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (ilmmatias) |
| NemoChonk-Nano-95B-A7B-Preview-ZNQ2_S | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face (ilmmatias) |

## Limitaciones y advertencias

- Las cuantizaciones ZNQ requieren un build especifico de llama.cpp (github.com/ilmmatias/llama.cpp); con builds estandar solo funcionan los ficheros BF16, MTP, mmproj e imatrix, y aun asi pueden necesitar el desfusionado de los tensores `attn_qkv`, `attn_qkv_gate` y `ssm_beta_alpha`.
- El visor GGUF de Hugging Face muestra celdas de precision en blanco para los tipos de tensor ZNQ personalizados; hay que consultar las recetas por tensor del repositorio.
- La cuantizacion ZNQ2_S presenta una degradacion notable: +5,627 % de perplejidad, KLD media de 0,06274 y solo 91,52 % de coincidencia en top-1, lo que puede afectar a tareas sensibles a la precision.
- No hay informacion sobre sesgos, idiomas soportados ni comportamientos en dominios especificos; el modelo base es una preview y puede no estar al nivel de versiones estables.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al tratarse de una preview conviene validar salidas en produccion.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones de uso comercial que deben revisarse antes de desplegar el modelo en productos; el repositorio la etiqueta como `other`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.
- Los benchmarks de throughput se midieron en un hardware concreto (RX 6750 XT, Ryzen 9 9950X, DDR5); los valores pueden variar en otras configuraciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ilmmatias/README.md
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build de llama.cpp con soporte ZNQ: https://github.com/ilmmatias/llama.cpp
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
