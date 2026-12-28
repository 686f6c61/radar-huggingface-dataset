# BlivionIaG/Qwen4-35B-A3B-Spotlight

## Resumen

BlivionIaG/Qwen4-35B-A3B-Spotlight es un adaptador sidecar de poda de contexto (context pruning) para el modelo base Qwen/Qwen4-35B-A3B, distribuido bajo el identificador hix2 de BlivionIaG. No es un modelo generativo completo: es un cabezal de atencion auxiliar (spotlight head) entrenado para puntuar la relevancia de cada linea de contexto a partir de los scores de atencion de 10 capas globales y 16 cabezas de consulta (160 cabezas en total). Su funcion es reducir los tokens que el modelo base necesita procesar sin sacrificar recall.

El paquete es extremadamente ligero: 82,3 KiB en safetensors en F32, con una MLP de entrada 640 y capa oculta 32. Se sirve a traves de hix2 mediante el endpoint POST /v1/spotlight y produce probabilidades calibradas en [0, 1] con cero tokens de decodificacion adicionales.

Es relevante para desarrolladores que despliegan Qwen4-35B-A3B en contextos muy largos (hasta 106.000 tokens en las pruebas publicadas) porque permite ahorrar hasta un 50,8% de tokens manteniendo un 95% de recall, con un incremento de latencia p50 de solo 9,8 ms respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sidecar MLP sobre scores de atencion: mapea [n_global_layers=10, n_q_heads=16] (160 cabezas) a probabilidades [0, 1]; MLP in=640, hidden=32 |
| Parametros totales | No disponible en numero; fichero de pesos de 82,3 KiB en F32 |
| Parametros activos | No aplica (no es MoE; el modelo base Qwen4-35B-A3B si lo es, pero no se detalla) |
| Longitud de contexto | Hasta 106.000 tokens evaluados (NIAH multi-profundidad) |
| Tipos de cuantizacion | No disponible; los pesos del sidecar se distribuyen en F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (spotlight_head.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un cabezal lineal/MLP de calibracion que toma los scores de atencion agregados de 10 capas globales y 16 cabezas de consulta del modelo base Qwen4-35B-A3B, los proyecta a traves de una MLP con entrada de 640 dimensiones y capa oculta de 32, y emite probabilidades calibradas de relevancia por linea de contexto. La calibracion se realiza por cabeza (per_head_calibrated: True) mediante una division de Platt con 36 ejemplos, sobre un conjunto de entrenamiento de 166 ejemplos.

El entrenamiento se evaluo con 100 commits futuros estrictamente reservados (held-out SWE) procedentes de los repositorios hix2, hi2, opengfx1030_vllm-rdna y xgrammar-0.2.8, sin solapamiento con el conjunto de entrenamiento ni de calibracion. La conformidad de red (GET 204, CORS en OPTIONS, identidad 1q/32q, zstd, chat concurrente) se reporta como PASS, y el delta de KFD evictado es 0 tanto en base como en adaptador.

## Capacidades

- Puntuacion de relevancia de contexto linea a linea mediante probabilidades calibradas en [0, 1].
- Poda de contexto sin tokens de decodificacion adicionales (cero overhead de generacion).
- Compatibilidad con el modelo base Qwen4-35B-A3B y con cuantizaciones que comparten las mismas capas QSA globales: HI2 v7 3.75 bpw, FITQ2 3.75 bpw e HI2 v6 4 bpw.
- Evaluacion validada en longitudes de contexto de 4.096, 16.384, 53.000 y 106.000 tokens.
- Integracion via endpoint HTTP POST /v1/spotlight del servidor hix2.
- Conformidad de red verificada: GET 204, CORS en OPTIONS, identidad 1q/32q, compresion zstd y chat concurrente.
- No se documentan capacidades de generacion, tool calling, agentes, vision, audio ni multilingues propias, porque el adaptador no genera texto.

## Casos de uso

- Gestion de contextos muy largos en agentes de codigo: el sidecar puntua cada linea del contexto y permite descartar hasta el 50,8% de tokens manteniendo un 95% de recall, lo que reduce el coste y la latencia en sesiones con repositorios extensos.
- Recuperacion de agujas en documentos largos (NIAH): con un 100% de acierto en Needle Rank #1 hasta 106.000 tokens, es adecuado para pipelines que necesitan localizar informacion concreta en contratos, informes o bases de conocimiento extensas.
- Servicios de chat con ventanas de contexto amplias: al no anadir tokens de decodificacion, el overhead de latencia es de solo 9,8 ms en p50, por lo que puede insertarse en produccion sin penalizar la experiencia de usuario.
- Poda previa a inferencia en despliegues con cuantizacion: compatible con HI2 v7 (3.75 bpw), FITQ2 (3.75 bpw) e HI2 v6 (4 bpw), permite reducir la carga de atencion en entornos con memoria limitada.
- Evaluacion de relevancia de contexto en pipelines de RAG: el cabezal devuelve probabilidades calibradas con ECE de 0,0231, utiles para filtrar fragmentos recuperados antes de pasarlos al modelo generador.
- Integracion en servidores hix2 existentes: se despliega con una unica bandera --spotlight-head en el comando hix2 serve, sin cambios en la arquitectura del servidor.
- Monitorizacion y ajuste de recall: la metrica de tokens ahorrados al 95% de recall (50,80% en el adaptador frente a 31,74% en base) sirve como indicador operativo de la agresividad de la poda.

## Benchmarks y rendimiento

Evaluacion held-out SWE (100 commits futuros, base frente a adaptador):

| Metrica | Base | Adapter | Delta |
|---|---:|---:|---:|
| Hit@1 | 0,4400 | 0,6900 | +0,2500 |
| Hit@3 | 0,6500 | 0,8300 | +0,1800 |
| Hit@5 | 0,7500 | 0,8800 | +0,1300 |
| MRR@10 | 0,5734 | 0,7725 | +0,1990 |
| nDCG@10 | 0,4587 | 0,6690 | +0,2103 |
| Macro AUROC | 0,6901 | 0,8542 | +0,1640 |
| BCE | 0,9158 | 0,3951 | -0,5208 |
| ECE | 0,1903 | 0,0231 | -0,1673 |
| Tokens ahorrados @ 95% recall | 31,74% | 50,80% | +19,06 pp |
| Latencia p50 (ms) | 318,0 | 327,8 | +9,8 |

NIAH multi-profundidad con el adaptador:

| Longitud de contexto | Needle Rank #1 | Contraste needle/p95 | Margen de score | Throughput (tok/s) |
|---:|---:|---:|---:|---:|
| 4.096 | 100,00% | 4,82 | 0,7725 | 4477,0 |
| 16.384 | 100,00% | 4,47 | 0,7749 | 5339,5 |
| 53.000 | 100,00% | 5,59 | 0,8205 | 5285,8 |
| 106.000 | 100,00% | 6,50 | 0,8459 | 5129,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del adaptador: despreciable; los pesos en F32 ocupan 82,3 KiB mas el estado de la MLP (in=640, hidden=32).
- VRAM del modelo base: no se detalla en la informacion proporcionada. La guia de despliegue usa 4 GPU (--gpus 0,1,2,3) para Qwen4-35B-A3B-HI2-v7-3.75bpw.
- GPU recomendadas: no disponibles de forma explicita; el repositorio de evaluacion menciona opengfx1030_vllm-rdna, lo que sugiere compatibilidad con vLLM sobre GPUs AMD RDNA, y el despliegue de referencia usa 4 GPU.
- Inferencia en GPU consumer: no disponible como afirmacion verificada; el sidecar por si solo no anade requisito de VRAM relevante.
- Opciones de despliegue: hix2 serve con la bandera --spotlight-head, endpoint POST /v1/spotlight, --no-vision, --host y --port configurables. No se documentan otras opciones (llama.cpp, Ollama, TGI).
- Latencia p50 reportada: 327,8 ms, frente a 318,0 ms del modelo base (+9,8 ms).
- Throughput reportado en NIAH: entre 4477,0 y 5339,5 tok/s segun la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Spotlight (este) | Sidecar de poda de contexto | 82,3 KiB (F32) | Hasta 106.000 tokens evaluados | Apache 2.0 | Hugging Face, integrado en hix2 |
| Qwen/Qwen4-35B-A3B | Modelo base generativo | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B-HI2-v7-3.75bpw | Cuantizacion del base | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B-FITQ2-3.75bpw | Cuantizacion compatible | No disponible | No disponible | No disponible | Hugging Face, autor Morrowmake |

No se dispone de datos de otros sidecars de poda de contexto comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no genera texto; depende completamente del modelo base Qwen4-35B-A3B y del servidor hix2.
- La compatibilidad esta restringida a cuantizaciones que comparten las mismas capas QSA globales (HI2 v7 3.75 bpw, FITQ2 3.75 bpw, HI2 v6 4 bpw); otras cuantizaciones no estan verificadas.
- Los conjuntos de entrenamiento y calibracion son pequenos (166 y 36 ejemplos), lo que limita la generalizacion fuera de los dominios evaluados.
- La evaluacion held-out se realizo sobre commits de repositorios concretos (hix2, hi2, opengfx1030_vllm-rdna, xgrammar-0.2.8); el rendimiento en otros dominios no esta documentado.
- No se proporcionan datos de sesgo, alucinacion ni comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial del adaptador, pero las condiciones del modelo base y de las cuantizaciones compatibles no se detallan en la informacion disponible y deben verificarse por separado.
- La latencia y el throughput reportados corresponden a un entorno de evaluacion concreto; no se garantizan en otros despliegues.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y el repositorio ocupa 0,0 GB, lo que indica una publicacion muy reciente (creado el 2026-12-28) sin validacion independiente.
- El margen de poda al 50,80% de tokens ahorrados se evalua al 95% de recall; usos que exijan un recall mayor pueden reducir el ahorro.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-Spotlight
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion HI2 v7 (3.75 bpw): https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-v7-3.75bpw
- Cuantizacion FITQ2 (3.75 bpw): https://huggingface.co/Morrowmake/Qwen4-35B-A3B-FITQ2-3.75bpw
- Cuantizacion HI2 v6 (4 bpw): https://huggingface.co/BlivionIaG/Qwen4-35B-A3B-HI2-v6-4bpw
