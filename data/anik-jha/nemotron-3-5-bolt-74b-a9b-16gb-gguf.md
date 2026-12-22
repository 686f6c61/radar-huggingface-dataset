# anik-jha/Nemotron-3.5-Bolt-74B-A9B-16GB-GGUF

## Resumen

Nemotron 3.5 Bolt 74B-A9B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por NVIDIA, con 74B de parametros totales y 9B activos por token. Esta ficha concreta corresponde a un derivado publicado por el usuario anik-jha, que aplica poda de expertos (expert pruning) mediante el metodo REAP sobre el GGUF oficial cuantizado a 2 bits de NVIDIA, reduciendo el modelo para que quepa en GPUs de 16 GB y 12 GB sin re-cuantizar los pesos restantes.

El problema que resuelve es claro: el build oficial de NVIDIA esta disenado para 24 GB de VRAM. Este derivado elimina el 50% (build de 16 GB) o el 75% (build de 12 GB) de los expertos enrutados de cada capa, conservando byte a byte los pesos cuantizados originales de NVIDIA, y manteniendo el 93-94% de las puntuaciones de codigo del modelo original en el build de 16 GB. Incluye tambien soporte de vision mediante el proyector multimodal oficial sin modificar.

Es relevante ahora porque democratiza el acceso a un MoE de 74B en tarjetas consumer de gama alta (16 GB), con soporte de tool calling, codigo y contexto largo (hasta 128K tokens), y porque documenta de forma rigurosa el impacto de la poda en benchmarks de codigo y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 9 expertos activos de 240-496 por capa |
| Parametros totales | 24.392.112.592 (metadatos Hub; denominacion comercial 74B-A9B) |
| Parametros activos | 9B (segun denominacion A9B) |
| Longitud de contexto | Hasta 128K tokens (131072 configurado en llama.cpp; mediciones a 32K y 128K) |
| Tipos de cuantizacion | IQ2_XXS (2 bits, cuantizacion de NVIDIA, sin re-cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

Variantes en el repositorio:

| Fichero | Uso | Tamano |
|---|---|---|
| `Nemotron-3.5-Bolt-74B-A9B-16GB-REAP50-IQ2_XXS.gguf` | GPUs de 16 GB | 12.5 GB (13.4 GB en listado decimal de HF) |
| `Nemotron-3.5-Bolt-74B-A9B-12GB-REAP25-IQ2_XXS.gguf` | GPUs de 12 GB | 8.4 GB |
| `mmproj-NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB.gguf` | Proyector de vision (oficial, sin cambios) | ~1.7 GB en GPU al cargar |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de NVIDIA en el que cada token se enruta a 9 expertos de entre 240 y 496 por capa. El build oficial de 24 GB esta cuantizado a 2 bits mediante quantization-aware training (QAT) de NVIDIA, y la mayor parte del fichero corresponde a los expertos enrutados.

La poda de este derivado se realizo con REAP (router weight multiplicado por el tamano de salida del experto, promediado sobre los tokens enrutados a el), medido sobre 3,1 millones de tokens de calibracion (2.047 conversaciones con un 70% de codigo, trazas de agentes de codigo, llamadas a funciones y chat general). Se conserva el 50% (REAP50, build 16 GB) o el 25% (REAP25, build 12 GB) de los expertos de cada capa, escalando proporcionalmente los conteos por capa de NVIDIA en lugar de aplanarlos. La poda es una copia byte a byte: expertos conservados, filas del router y tensores no-expertos son identicos al fichero de NVIDIA, verificado tensor por tensor. La estabilidad de las puntuaciones de expertos se comprobo dividiendo el conjunto de calibracion en dos mitades: la correlacion mediana de rankings fue de 0,99 entre capas (0,95 en la capa menos estable). REAP se eligio frente a routing mass (solo peso del router) porque esta ultima puntuaba peor en ambos builds.

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento opcional (etiquetas think; desactivado en las evaluaciones mediante `--reasoning off`).
- Generacion de codigo: enfocado explicitamente a codigo, con evaluacion en HumanEval+ y MBPP+.
- Tool calling / function calling: evaluado con BFCL (simple y multiple), con tasas de validez del 99-100%.
- Razonamiento multi-paso y agentes: el conjunto de calibracion incluye trazas de agentes de codigo y llamadas a funciones.
- Capacidades multimodales: entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj oficial de NVIDIA.
- Contexto largo: hasta 128K tokens, con mediciones de memoria a 32K, 128K y en una peticion real de 124K tokens.
- Capacidades multilingues: no disponible (los idiomas no estan documentados).

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 16 GB: el build REAP50 cabe en una RTX 4090 o similar con 32K de contexto (12,7 GB asignados) y mantiene el 83,5% de pass@1 en HumanEval+, adecuado para autocompletado, refactorizacion y generacion de tests en local sin depender de la nube.
- Agentes de codigo con tool calling: las tasas de BFCL (99,5% valido / 90,8% correcto en simple; 99,0% / 93,0% en multiple) permiten integrarlo en pipelines de agentes que invocan herramientas y APIs, con cuatro slots paralelos en llama-server.
- Analisis de repositorios con contexto largo: con 128K tokens y 13,5 GB asignados en el build de 16 GB, puede procesar ficheros grandes o varios modulos en una sola peticion; una peticion real de 124K tokens pico en 13,6 GB.
- Procesamiento de imagenes y documentos en local: con el proyector mmproj puede hacer image-text-to-text; en tarjetas de 16 GB conviene usar `--no-mmproj-offload` para contexto largo con imagenes (el proyector en CPU tarda unos 40 s por imagen en la DGX Spark).
- Despliegue en GPUs de 12 GB con presupuesto ajustado: el build REAP25 (8,4 GB) permite servir el modelo en tarjetas de 12 GB con 128K de contexto (9,5 GB asignados), aceptando la perdida de un tercio de HumanEval+ a cambio de mantener el tool calling (99,3% / 89,0% en BFCL simple).
- Evaluacion e investigacion sobre poda de MoE: el repositorio incluye `selections/*.json` (expertos conservados por capa) y `eval/` con intervalos de confianza emparejados, resultados por problema y procedencia (revision y hash del origen, commit de llama.cpp, tamano de calibracion), util para reproducir o comparar metodos de poda.
- Servidor de inferencia local con llama.cpp: compatible con cualquier build de llama.cpp que ejecute el GGUF oficial de NVIDIA; en DGX Spark mide 41,4 tok/s de decodificacion y 1.398 tok/s de prefill en el build de 16 GB.

## Benchmarks y rendimiento

Datos publicados en la model card (pass@1 salvo indicacion):

| Metrica | NVIDIA Bolt 24GB | Build 16 GB (REAP50) | Build 12 GB (REAP25) |
|---|---|---|---|
| HumanEval+ (pass@1) | 0,890 | 0,835 (94% conservado) | 0,579 (65% conservado) |
| MBPP+ (pass@1) | 0,743 | 0,688 (93% conservado) | 0,571 (77% conservado) |
| BFCL simple (valido / correcto) | 100% / 94,3% | 99,5% / 90,8% | 99,3% / 89,0% |
| BFCL multiple (valido / correcto) | 99,0% / 92,0% | 99,0% / 93,0% | 97,5% / 89,0% |
| Decode / prefill (tok/s, DGX Spark) | 40,1 / 1.145 | 41,4 / 1.398 | 42,3 / 1.567 |
| Memoria GPU a 32K (inicio de servidor) | 20,7 GB | 12,7 GB | 8,6 GB |
| Memoria GPU a 128K (inicio de servidor) | 21,6 GB | 13,5 GB | 9,5 GB |
| Pico en peticion de 124K tokens | 21,6 GB | 13,6 GB | 9,6 GB |

La calidad en contexto largo no fue evaluada. Los benchmarks de codigo y tool calling se ejecutaron con cuatro slots paralelos y razonamiento desactivado; las cifras de memoria y contexto largo con un slot y el modelo completo en GPU.

## Requisitos de hardware

- VRAM estimada: build 16 GB, 12,7 GB a 32K y 13,5 GB a 128K (pico de 13,6 GB en peticion de 124K); build 12 GB, 8,6 GB a 32K y 9,5 GB a 128K (pico de 9,6 GB).
- Vision: el proyector mmproj anade unos 1,7 GB en GPU; con el build 16 GB se asignan 14,3 GB a 32K y 15,2 GB a 128K, dejando menos de 1 GB libre en una tarjeta de 16 GB (ajustado si la GPU tambien maneja pantalla). Alternativa: `--no-mmproj-offload` para mantener el proyector en CPU (unos 40 s por imagen en la DGX Spark). El build 12 GB con proyector asigna 10,3 GB a 32K y 11,1 GB a 128K.
- GPU recomendadas: RTX 4090 o cualquier GPU de 16 GB para el build REAP50; GPUs de 12 GB para el REAP25; DGX Spark como plataforma de referencia medida.
- Despliegue: llama.cpp (evaluado en el commit `547208d` con un pequeno parche local que devuelve salida de chat malformada como texto plano en lugar de error HTTP; no se activo en ninguna ejecucion). Ejemplo: `llama-server -m <gguf> -ngl 99 -c 32768 --parallel 1 --jinja --reasoning off --reasoning-format deepseek`. Para 128K, subir `-c` a 131072. LM Studio y Ollama no han sido probados.
- Latencia y throughput: en DGX Spark, 41,4 tok/s de decode y 1.398 tok/s de prefill (build 16 GB); 42,3 / 1.567 tok/s (build 12 GB); 40,1 / 1.145 tok/s (NVIDIA 24GB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL simple (correcto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Bolt 74B-A9B (24GB) | 74B-A9B | no disponible | 0,890 | 94,3% | openmdw-1.1 | GGUF oficial |
| Este repo, build 16 GB (REAP50) | 74B-A9B podado al 50% de expertos | hasta 128K | 0,835 | 90,8% | openmdw-1.1 | GGUF (12,5 GB) |
| Este repo, build 12 GB (REAP25) | 74B-A9B podado al 25% de expertos | hasta 128K | 0,579 | 89,0% | openmdw-1.1 | GGUF (8,4 GB) |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad en contexto largo no fue evaluada; las mediciones de memoria a 128K no garantizan el rendimiento en tareas de razonamiento largo.
- El build de 12 GB pierde aproximadamente un tercio de la puntuacion de HumanEval+ (0,579 frente a 0,890) y el 23% de MBPP+; solo es recomendable si la tarjeta no admite el build de 16 GB.
- El modo de pensamiento (reasoning) no fue evaluado: todas las cifras se obtuvieron con `--reasoning off`.
- Con vision en una GPU de 16 GB y contexto largo, el margen de memoria es inferior a 1 GB; el proyector en CPU implica unos 40 s por imagen.
- El modelo base y los derivados se distribuyen bajo openmdw-1.1; conviene revisar los terminos de la licencia para uso comercial.
- No hay informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- LM Studio y Ollama no han sido probados; el despliegue validado es llama.cpp.
- El repositorio incluye un parche local de llama.cpp usado en la evaluacion; aunque no se activo en ninguna ejecucion, conviene tenerlo en cuenta al reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anik-jha/Nemotron-3.5-Bolt-74B-A9B-16GB-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-24GB-GGUF
- Paper de REAP ("Half the Experts, All the Code"): https://arxiv.org/abs/2607.16721
- Workshop COLM 2026 on Efficient Reasoning: https://wdlctc.github.io/effic
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
