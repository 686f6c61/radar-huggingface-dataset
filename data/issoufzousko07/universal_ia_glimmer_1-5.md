# issoufzousko07/Universal_IA_Glimmer_1.5

## Resumen

Universal_IA_Glimmer_1.5 es un modelo de lenguaje causal de 1.838 millones de parametros (1.838.015.488) publicado por issoufzousko07 en el Hub de Hugging Face el 29 de diciembre de 2026. Se distribuye con licencia Apache 2.0, soporta ingles y frances, y se ejecuta sobre una clase de modelado propia denominada `UniversalGlimmerForCausalLM` (`model_type: "universal_glimmer"`, con `modeling_universal_glimmer.py` y flag `custom_code`), no sobre `Qwen3ForCausalLM`.

El modelo se presenta como resultado de un pipeline de destilacion y trasplante entre arquitecturas: inicializa sus pesos a partir de `Qwen/Qwen3-1.7B` como donante en la etapa 1 y transfiere conocimiento de un profesor de 27.800 millones de parametros de texto (`meta-models/Muse-Glimmer-1.5-30B`) mediante subespacios PCA en FP64, destilacion de estados ocultos con CKA y 509 completaciones doradas. El resultado declarado es un modelo compacto bilingue orientado a generacion de texto, codigo, SQL, JSON estricto y flujos de agente con RAG.

Su relevancia practica reside en la relacion tamano-rendimiento declarada: 3,68 GB en BF16 (frente a los ~59,6 GB del profesor), una ventana de atencion hibrida con atencion de ventana deslizante de 2048 tokens y un 86/100 en una evaluacion propia de 100 preguntas en 10 categorias, incluido 10/10 en extraccion JSON estricta. Conviene senalar que estas cifras proceden exclusivamente de la model card del autor, sin replicacion independiente publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido `UniversalGlimmerForCausalLM` (custom): 28 capas en patron 7 x [3 x sliding-window attention (2048) + 1 x full attention], GQA y gated attention |
| Parametros totales | 1.838.015.488 (1,838B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible de forma explicita; la ventana deslizante es de 2048 tokens y las capas completas no declaran longitud maxima |
| Tipos de cuantizacion | No disponible (la model card solo reporta pesos BF16; no se publican artefactos GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles y frances (en, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales declarados: `hidden_size` 2048, MLP SwiGLU con `intermediate_size` 6144, 16 cabezas de consulta y 8 de clave/valor con `head_dim` 128, vocabulario de 151.936 tokens con embeddings atados y formato de chat ChatML, normalizacion RMSNorm centrada en cero con QK-Norm aprendible y gate de atencion con sesgo `+4.5` (`attn_out * sigmoid(gate_proj(x) + 4.5)`, +117M parametros). Tamano del repositorio en el Hub: 123,9 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con atencion hibrida: cada bloque de cuatro capas combina tres capas de atencion de ventana deslizante de 2048 tokens con una capa de atencion completa, repetido siete veces hasta sumar 28 capas. Sobre la atencion se anade una compuerta aprendible (`gate_proj`) con desplazamiento de sesgo de 4,5, y la normalizacion usa RMSNorm centrada en cero (`w - 1.0`) mas QK-Norm aprendible. El pipeline de entrenamiento, ejecutado segun el autor en AMD Instinct MI300X, consta de cuatro etapas:

1. Trasplante algebrico de pesos desde `Qwen/Qwen3-1.7B` a la clase propia, con compensacion exacta en `o_proj` por el factor `sigmoid(4.5)` de la nueva compuerta. El autor declara `max_logit_diff = 5.36e-07` y 100 % de equivalencia top-1 en el paso 0.
2. Extraccion de la base PCA en FP64 del flujo residual del profesor (6656 a 2048 dimensiones) y transferencia de los priors de `self_attn.gate_proj` en las 28 capas alineadas por profundidad.
3. Destilacion de estados ocultos entre tokenizadores distintos mediante alineamiento de los siete limites de bloque [S,S,S,F] con pooling de spans semanticos, con metrica CKA, durante 600 pasos.
4. Fase final de ajuste con 509 completaciones doradas del profesor (el texto de la model card se corta en este punto, por lo que la descripcion de esta etapa esta incompleta).

No se informa del numero total de tokens de entrenamiento ni de la composicion del dataset, ni se menciona RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y frances con plantilla ChatML.
- Extraccion estructurada y generacion de JSON estricto validado con `json.loads()` (10/10 en la evaluacion propia).
- Generacion y depuracion de codigo Python, con pruebas ejecutadas en sandbox (8/10 en algoritmos y 8/10 en depuracion).
- Consultas SQL con `JOIN`, `GROUP BY`, `SUM`, `DISTINCT`, `DELETE`, `UPDATE` y `EXCEPT` (8/10 estricto, 9/10 verificado).
- Razonamiento matematico y logico de nivel escolar y de problemas verbales (9/10).
- Traduccion bidireccional frances-ingles, incluida terminologia tecnica (9/10, 10/10 verificado).
- Tool calling y function calling, segun los tags y la model card (orientado a agentes y Agentic RAG).
- Lectura con contexto no visto y respuesta fiel al pasaje (9/10 en la prueba propia de fidelidad).
- Seguimiento estricto de instrucciones: palabra unica, OUI/NON, listas numeradas, mayusculas, terminaciones exactas (7/10).
- No se declaran capacidades de vision, audio, modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Atencion al cliente bilingue: conversaciones multi-turno en frances e ingles con contexto acotado por la ventana deslizante de 2048 tokens, adecuado para agentes de soporte de primer nivel donde el historial se resume o se recupera por RAG.
- Extraccion de datos estructurados: conversion de texto libre (facturas, correos, formularios) a JSON con esquema fijo, aprovechando el 10/10 declarado en validacion estricta de claves y tipos.
- Agente RAG con herramientas: orquestacion de busqueda en Wikipedia, calculadora y ejecucion de codigo, tal como se muestra en la demo Agentic RAG Studio del autor; el modelo emite llamadas a herramientas y sintetiza la respuesta.
- Generacion y revision de codigo Python en pipelines de CI: correccion de bugs tipicos (listas mutables por defecto, division por cero, errores off-by-one) y escritura de funciones con pruebas unitarias asociadas.
- Asistente de consultas SQL: traduccion de preguntas en lenguaje natural a consultas sobre esquemas relacionales y generacion de informes agregados.
- Generacion de documentacion tecnica y traduccion FR-EN: pares de documentacion, notas de version y contenidos tecnicos bilingues con terminologia consistente.
- Clasificacion y etiquetado con instrucciones estrictas: salidas de una sola palabra o formatos fijos para tareas de enrutamiento y moderacion, aunque con la cautela del 7/10 en instrucciones estrictas.
- Prototipado en entornos con poca VRAM: 3,68 GB en BF16 permiten ejecutar el modelo en una GPU de consumo o en una T4 de Colab.

## Benchmarks y rendimiento

Los unicos datos disponibles proceden de la suite propia del autor (100 preguntas, 10 categorias, 10 prompts por categoria) con validacion automatica estricta y verificacion humana. No hay resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estandar.

| Categoria | Puntuacion estricta | Nota verificada |
|---|---|---|
| JSON estricto y extraccion estructurada | 10/10 | 100 % JSON valido, claves y tipos exactos |
| Matematicas y logica | 9/10 | Problemas verbales, porcentajes, algebra |
| Traduccion FR <-> EN | 9/10 | 10/10 verificado |
| Conocimiento del mundo y geografia (Wiki RAG) | 9/10 | Sintesis fiel sobre Africa, Francia, Costa de Marfil |
| Ciencia, tecnologia y arquitectura de LLM | 9/10 | 10/10 verificado |
| Fidelidad en contexto no visto | 9/10 | QA fundamentado sin inventar fuera del pasaje |
| Algoritmos Python (ejecutados) | 8/10 | Pasan pruebas unitarias reales |
| Depuracion Python (ejecutada) | 8/10 | Correccion de bugs reales |
| Consultas SQL | 8/10 | 9/10 verificado |
| Seguimiento estricto de instrucciones | 7/10 | 8/10 verificado |
| Total (100 preguntas) | 86/100 | ~90/100 con formas alternativas validas |

Rendimiento declarado: 37-42 tokens/s en BF16 sobre AMD Instinct MI300X y 14,2 tokens/s en una Tesla T4 de Colab.

## Requisitos de hardware

- VRAM en BF16: 3,68 GB de pesos segun la model card; con cache KV y overhead de ejecucion, el consumo real sera algo superior y dependera de la longitud de secuencia.
- GPU recomendadas: AMD Instinct MI300X para el maximo throughput declarado (37-42 tok/s); NVIDIA Tesla T4 para inferencia funcional (14,2 tok/s medidos por el autor); cualquier GPU con al menos ~6-8 GB de VRAM libre en BF16.
- GPU de consumo: cabe en tarjetas consumer de gama media y alta con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores); no se han publicado medidas en estas tarjetas.
- Despliegue: la model card solo documenta la libreria `transformers` con `trust_remote_code=True` (requerido por `custom_code`). No hay artefactos GGUF ni soporte declarado para vLLM, llama.cpp, Ollama o TGI; al tratarse de una arquitectura `model_type` propia, la integracion en esos motores requeriria portar `modeling_universal_glimmer.py`.
- Latencia y throughput: 14,2 tok/s en T4 y 37-42 tok/s en MI300X en BF16; no se reportan tiempos de primera token ni metricas por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Universal_IA_Glimmer_1.5 | 1,838B | Ventana deslizante 2048 + capas completas; maximo no disponible | 86/100 en suite propia del autor | Apache 2.0 | safetensors (codigo custom) |
| Qwen/Qwen3-1.7B (donante de la etapa 1) | ~1,7B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | safetensors |
| meta-models/Muse-Glimmer-1.5-30B (profesor) | 27,8B texto / 30B total, 52 capas | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Apache 2.0 | no disponible |

La comparacion con modelos de tamano similar no es posible con datos publicos de la informacion disponible: los benchmarks de la suite propia no son directamente equiparables a evaluaciones estandar como MMLU o HumanEval, y no se han publicado resultados de ejecuciones independientes.

## Limitaciones y advertencias

- Toda la evaluacion (86/100 y ~90/100) es autocontenida y generada por el autor; no hay verificacion por terceros ni resultados en benchmarks estandar.
- La model card esta incompleta: la descripcion del pipeline se corta a mitad de la etapa 2B/4, por lo que se desconocen volumen de datos, composicion del entrenamiento y fases de alineacion.
- Cobertura linguistica limitada a ingles y frances: el castellano no esta en los idiomas declarados y su rendimiento no esta medido.
- Sesgos conocidos: no disponibles; la model card no documenta evaluaciones de sesgo, toxicidad ni seguridad.
- Riesgo de alucinacion en conocimiento del mundo: la propia evaluacion solo alcanza 9/10 en fidelidad a contexto, y el conocimiento procede de una destilacion parcial de un profesor, por lo que deberia fundamentarse en RAG en escenarios de alta exigencia.
- Dependencia de codigo remoto: exige `trust_remote_code=True` con `modeling_universal_glimmer.py`, lo que implica auditar el codigo del repositorio antes de su uso en produccion.
- Integracion limitada en servidores de inferencia: el `model_type` personalizado no esta soportado por vLLM, TGI, llama.cpp ni Ollama sin trabajo de portado.
- Seguimiento estricto de instrucciones con 7/10: formato de salida debe validarse siempre en cliente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de un donante Apache 2.0 y de un profesor cuyo repositorio (`meta-models/...`) no aparece verificado de forma independiente, por lo que conviene revisar la procedencia de los datos de destilacion.
- Tamano de repositorio de 123,9 GB: la descarga completa excede con holgura lo necesario para los pesos BF16 (el repositorio contiene material adicional no descrito).
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha y se publico un dia antes, por lo que su robustez en produccion no esta contrastada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/issoufzousko07/Universal_IA_Glimmer_1.5
- Demo Agentic RAG Studio: https://huggingface.co/spaces/issoufzousko07/Universal_IA_Glimmer_1_5_Studio
- Donante etapa 1: https://huggingface.co/Qwen/Qwen3-1.7B
- Profesor de destilacion: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
