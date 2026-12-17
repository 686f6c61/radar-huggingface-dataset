# ctrltokyo/pf-loop

## Resumen

`pf-Loop` es un modelo autocontenido de redaccion de datos personales (PII) y secretos, desarrollado por el autor `ctrltokyo` y publicado en Hugging Face bajo el identificador `ctrltokyo/pf-loop`. Su proposito es detectar y enmascarar informacion sensible en texto multilingue antes de que llegue a un LLM o a un sistema externo, actuando como filtro de privacidad. A diferencia de aproximaciones basadas en modelos generativos grandes, `pf-Loop` esta disenado para ejecutarse de forma nativa en el Apple Neural Engine (ANE) mediante `_ANEClient` e `IOSurface`, con un consumo aproximado de 5 W y sin dependencias de runtime de terceros.

El modelo ocupa 278 MB en disco (repositorio de 0,3 GB) y combina un nucleo transformer recurrente en profundidad de 5,33 M de parametros con un modulo de memoria de n-gramas en INT8, un verificador estructural determinista de 8 canales y un CRF lineal BIOES de 33x33. Segun la model card, supera a `openai/privacy-filter` (1,5B MoE, 3,0 GB) en cinco benchmarks multilingues de PII, finanzas y secretos de codigo evaluados sobre 6.500 documentos no vistos.

Su relevancia actual radica en que demuestra que una tarea de clasificacion de spans sensible a la privacidad puede resolverse con un modelo de pocos millones de parametros y latencias de milisegundos en hardware de consumo, en lugar de recurrir a un LLM de miles de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente en profundidad (looped transformer) con Differential Attention V2 de 2 bloques, mas memoria de n-gramas, verificador determinista y CRF lineal BIOES |
| Parametros totales | 5,33 M en el nucleo (10,7 MB en FP16); el resto del paquete son modulos auxiliares no neuronales o de memoria (66 MB INT8 de engram de n-gramas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 para el nucleo; INT8 para el modulo de engram de n-gramas y subwords |
| Idiomas soportados | en, ja, de, fr, es, it, nl, sv |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible de forma explicita; el paquete se distribuye como directorio de modelo para el binario `pf` (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El nucleo es un transformer recurrente en profundidad ("looped") de dos bloques con Differential Attention V2: dimension de modelo C=384, feed-forward de 1024, 6 cabezas, ALiBi, activacion SwiGLU e interpolacion residual sobre hiperesfera unitaria. Incorpora gating de bucle de rango 64, mezcla de profundidad ponderada por atencion y una puerta de salida calibrada que decide cuando detener la recursion. A esto se suma un modulo de memoria de tokens y byte-polynomial de 8 cabezas (66 MB en INT8 con mmap) que aporta memoria bidireccional O(1) de n-gramas, prefijos y sufijos de subpalabras y formas estructurales.

La capa de decision combina un verificador estructural determinista de 8 canales (`s_det[8]`, unos 6 microsegundos por documento) que aplica comprobaciones como Luhn para tarjetas, mod-97 ISO-13616 para IBAN, decodificacion de cabeceras JWT de tres partes, prefijos de secretos de cloud/API/PEM/URI de base de datos, runs de entropia de Shannon, supresion de hashes tecnicos, UUID e timestamps ISO, y deteccion de emails, telefonos y placeholders; con un CRF lineal BIOES de 33x33 y un refinador de decision de spans de menos de 0,01 ms. El CRF se entreno con scoring estrictamente propio (Brier y Log-Loss) destilado de juicios calibrados de un modelo de decision y de reescrituras adversariales con dificultad escalada. Existe un juez conformal opcional de Tier 3 (`--judge-url`) que solo enruta conjuntos conformales no singleton (`|C_2(s)| >= 2`) a un endpoint compatible con OpenAI `POST /v1/decisions`. No se especifica en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Deteccion y redaccion de PII en texto multilingue (8 idiomas: ingles, japones, aleman, frances, espanol, italiano, neerlandes y sueco).
- Reconocimiento de entidades nombradas (NER) orientado a privacidad: nombres, emails, telefonos y direcciones.
- Deteccion de datos financieros: tarjetas de credito validadas por Luhn e IBAN validados por mod-97.
- Deteccion de secretos en codigo y configuraciones: claves de cloud/API, bloques PEM, URIs de base de datos y tokens JWT.
- Verificacion estructural determinista que reduce falsos positivos sobre hashes tecnicos, UUID, timestamps ISO y placeholders.
- Clasificacion de spans mediante CRF lineal BIOES con refinador de decision.
- Modo de adjudicacion conformal opcional (Tier 3) para spans inciertos mediante un endpoint externo compatible con OpenAI.
- Ejecucion nativa en Apple Neural Engine con bajo consumo (~5 W) y sin dependencias de runtime de terceros.
- Servidor HTTP integrado (`--serve 8080`) con proxy compatible con OpenAI y Anthropic, y cache de segmentos (`SegCache`) para conversaciones multi-turno.
- No se indica soporte de tool calling, agentes generativos ni vision; el modelo es un clasificador de spans, no un generador de texto.

## Casos de uso

- Filtro previo a LLM en produccion: `pf-Loop` se despliega como proxy (`--serve 8080`) delante de una API compatible con OpenAI o Anthropic para redactar PII y secretos antes de que el prompt salga del entorno. Su latencia de 2,0 ms por documento permite hacerlo de forma transparente.
- Cumplimiento de privacidad en atencion al cliente: redaccion de nombres, telefonos, emails e IBAN en transcripciones y tickets antes de almacenarlos o enviarlos a analitica, con cobertura de 8 idiomas europeos y japones.
- Proteccion de secretos en pipelines de CI/CD: deteccion de claves de cloud, bloques PEM, URIs de base de datos y JWT en logs y artefactos de build, con una tasa de falsos positivos del 0,1% en el benchmark Secrets+Clean.
- Enmascarado de datos financieros: validacion y redaccion de tarjetas de credito e IBAN en documentos contables, usando los verificadores Luhn y mod-97 para evitar falsos positivos sobre numeros que no son financieros.
- Procesamiento local en Mac sin GPU: despliegue en Apple Silicon (M4 Max reportado) con consumo de ~5 W y throughput de 75k a 221k tokens/s en modo batch, adecuado para portatiles y estaciones de trabajo sin acelerador dedicado.
- Saneado de datasets de entrenamiento: redaccion masiva de PII en corpus multilingues antes de publicarlos o usarlos para fine-tuning, con throughput de 6,14 s para 6.500 documentos en modo `turbo`.
- Adjudicacion de casos ambiguos: cuando el clasificador devuelve un conjunto conformal no singleton, el juez Tier 3 opcional resuelve los spans inciertos sin cargar el modelo en el camino critico de baja latencia.

## Benchmarks y rendimiento

Evaluacion gold congelada sobre 6.500 documentos estrictamente no vistos, en Apple M4 Max con High Power Mode, ejecutando el binario C nativo con ANE directo (`./pf --model model/pf_loop`):

| Benchmark | `openai/privacy-filter` (1,5B MoE, 3,0 GB) | `pf-Loop` `fast` (278 MB) | `pf-Loop` `turbo` (`k=1`, 278 MB) |
|---|---:|---:|---:|
| ai4privacy-300k (Strict / Relax / FPR) | 73,15% / 78,34% / 31,9% | 91,45% / 95,20% / 4,8% | 91,39% / 95,20% / 5,1% |
| Nemotron-PII-EN (Strict / Relax / FPR) | 69,70% / 72,83% / 40,0% | 97,40% / 98,23% / 0,0% | 97,35% / 98,27% / 0,0% |
| Nemotron-PII-JP (Strict / Relax) | 36,74% / 50,88% | 99,34% / 99,97% | 99,37% / 99,98% |
| Gretel-Finance (Strict / Relax / FPR) | 44,71% / 53,08% / 25,0% | 77,40% / 83,74% / 6,4% | 77,02% / 83,45% / 5,4% |
| Secrets+Clean (Strict / Relax / FPR) | 36,33% / 45,46% / 31,5% | 93,80% / 99,80% / 0,1% | 93,33% / 100,00% / 0,0% |
| Media macro (Strict / Relax / PII-Any) | 52,13% / 60,12% / 71,99% | 91,88% / 95,39% / 96,36% | 91,69% / 95,38% / 96,47% |

Rendimiento en Apple M4 Max (High Power Mode):

- Latencia CLI por documento: 2,0 ms de forward y 43,6 ms de arranque en frio.
- Batch CLI (`--lines`): `fast` entre 75,0k tok/s (100% PII) y 136,6k tok/s (50% limpio); `turbo` entre 203,7k tok/s y 221,1k tok/s, con los 6.500 documentos procesados en 6,14 s.
- Servidor HTTP (`--serve 8080`, C=32 a C=64): 891 req/s (59,3k tok/s) sin cache y 17.732 req/s (1,18M tok/s) con aciertos de `SegCache` en conversaciones multi-turno.
- Consumo aproximado: ~5 W en ambos modos.

## Requisitos de hardware

- Inferencia en Apple Neural Engine (ANE): el modelo esta disenado para ejecutarse de forma nativa via `_ANEClient` / `IOSurface`, con ~5 W de consumo. Los datos de rendimiento se midieron en un Apple M4 Max en High Power Mode.
- VRAM estimada: no aplica en el camino ANE; el paquete completo ocupa 278 MB en disco y el nucleo FP16 10,7 MB.
- GPU recomendadas: no hay datos para GPU NVIDIA o AMD; el modelo no esta pensado para CUDA. La ejecucion reportada es en Apple Silicon.
- Cabe en hardware de consumo: si, en equipos Apple Silicon con Neural Engine; no se reportan requisitos para GPU consumer NVIDIA.
- Opciones de despliegue: binario nativo `pf` (CLI y servidor HTTP con `--serve`), proxy compatible con OpenAI y Anthropic, y juez conformal opcional via `--judge-url`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,0 ms por documento en forward, 75k-221k tok/s en batch, 891 req/s sin cache y 17.732 req/s con `SegCache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (media macro Strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pf-Loop` (ctrltokyo) | 5,33 M nucleo (278 MB paquete) | No disponible | 91,88% (`fast`) / 91,69% (`turbo`) | Apache-2.0 | Hugging Face `ctrltokyo/pf-loop` |
| `openai/privacy-filter` | 1,5B MoE (3,0 GB) | No disponible | 52,13% | No disponible en la informacion | Referenciado en la model card |
| Alternativas de NER/PII open source | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos en la informacion proporcionada es frente a `openai/privacy-filter`: `pf-Loop` obtiene 91,88% frente a 52,13% en Strict y 95,39% frente a 60,12% en Relax, con una tasa de falsos positivos de 4,8% frente a 31,9% en ai4privacy-300k, usando un paquete de 278 MB frente a 3,0 GB. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un clasificador de spans multilingue, el rendimiento puede variar entre idiomas y dominios fuera de los benchmarks evaluados (ai4privacy, Nemotron-PII, Gretel-Finance, Secrets+Clean).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion de spans; la FPR reportada es de 0,0% a 6,4% segun el benchmark.
- Limitaciones de contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Cobertura de idiomas: 8 idiomas (en, ja, de, fr, es, it, nl, sv); no se reportan datos para otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia en despliegues de produccion.
- Dependencia de plataforma: el camino de ejecucion nativo depende del Apple Neural Engine; no se documenta soporte para GPU NVIDIA/AMD ni para entornos Linux/Windows.
- El juez conformal Tier 3 requiere un endpoint externo compatible con OpenAI (`POST /v1/decisions`), lo que introduce una dependencia de red en el camino de adjudicacion de spans inciertos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creo en diciembre de 2026; se trata de un artefacto muy reciente sin validacion independiente conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ctrltokyo/pf-loop
- Repositorio de `piifilterc` (`pf`): https://github.com/alexandernicholson/pf
- Endpoint de adjudicacion conformal (referencia en la model card): `POST /v1/decisions` en un servidor compatible con OpenAI (por ejemplo, NVIDIA Nemotron 3.5 Decision 8B)
