# hletrd/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Qwen (Alibaba), publicada por el usuario hletrd. Se trata de una version "abliterated" (con las direcciones de rechazo ortogonalizadas) pensada para ejecucion local con llama.cpp, que incluye proyector multimodal (mmproj) en BF16 y Q8_0, calibracion con imatrix y drafter MTP para decodificacion especulativa nativa.

El modelo base emplea una arquitectura hibrida de atencion lineal y atencion dispersa con ventana de contexto nativa de 1.000.000 de tokens, orientada a cargas agenticas de largo horizonte. El repositorio cuantizado ocupa 556,9 GB e incluye variantes desde Q8_0 (59,08 GB) hasta IQ1_S (21,27 GB), lo que permite desplegarlo en equipos con distinta memoria. Las cuantizaciones de 4 bits o menos estan marcadas como destinadas a entornos con memoria limitada.

La relevancia actual radica en que combina un modelo de la serie Qwen4 con cuantizacion de alta calidad (KL divergence medido frente al BF16 abliterated) y soporte multimodal, todo bajo licencia Apache 2.0 y compatible con endpoints. La abliteracion reduce la tasa de rechazo en HarmBench-200 del 97,5% al 7,5%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de atencion lineal y atencion dispersa (familia Qwen4) |
| Parametros totales | 55.518.065.792 (metadatos Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 de tokens (nativa, segun model card del base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_NL, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con mmproj BF16/Q8_0 y drafter MTP en BF16, Q8_0 y Q4_K_M) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B se construye sobre una arquitectura hibrida que combina atencion lineal y atencion dispersa, disenada para reducir la huella de cache y acelerar la inferencia en secuencias largas, lo que permite una ventana nativa de 1.000.000 de tokens. Ademas incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo ni memoria de acelerador. Es un modelo MoE (Mixture of Experts) con 55.518.065.792 parametros totales en los metadatos del Hub y 3B activos segun la nomenclatura A3B; incluye una tabla PLE (probablemente positional/layer embedding table) de unos 20B que, con `--lazy-mode auto`, permanece en disco y ahorra 11-13 GB de RAM.

La variante publicada por hletrd aplica abliteracion mediante ortogonalizacion direccional de rango 3 en las capas 14-39, dejando intactos embeddings, capas 0-13, tabla PLE y torre de vision. Segun la model card, la tasa de rechazo en HarmBench-200 baja del 97,5% al 7,5%, en thinking refusal del 96,7% al 8,3% y en Alpaca-200 del 0,5% al 0,0%. Las cuantizaciones se calibran con imatrix y se acompanan de drafter MTP para decodificacion especulativa nativa, con variantes BF16 (3,76 GB), Q8_0 (2,02 GB) y Q4_K_M (1,30 GB).

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y modo thinking (la model card menciona thinking refusal, lo que implica soporte de modo de razonamiento).
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`, con mmproj BF16/Q8_0).
- Codigo, matematicas y tareas agenticas de largo horizonte (el modelo base se presenta como asistente de trabajo con soporte para frontend, modelado 3D y desarrollo de juegos).
- Soporte de tool calling y function calling heredado del modelo base Qwen4 (la model card del base menciona herramientas integradas en el servicio oficial).
- Contexto nativo de hasta 1.000.000 de tokens, adecuado para documentos extensos y agentes multi-paso.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Decodificacion especulativa nativa mediante MTP drafters.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.000.000 de tokens, manteniendo el historial completo de la interaccion sin truncamiento.
- Analisis de documentos extensos: procesamiento de informes, contratos o codigo fuente de gran tamano en una sola pasada, con la ventaja de la atencion lineal para reducir el coste de cache en secuencias largas.
- Asistentes agenticos de largo horizonte: tareas que requieren multiples pasos y llamadas a herramientas (tool calling), donde el modelo base esta optimizado para flujos de trabajo sostenidos.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante llama-server y la API compatible con endpoints, con decodificacion especulativa MTP para reducir latencia.
- Flujos multimodales: descripcion de imagenes, extraccion de informacion de capturas o diagramas y respuesta a preguntas sobre contenido visual, usando el mmproj incluido.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ2/IQ3 y el modo lazy de la tabla PLE permiten ejecutar el modelo en equipos de gama alta de consumo o servidores con VRAM moderada.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de rechazo, con metricas de KL divergence documentadas por cuantizacion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de cuantizacion (KL divergence frente al BF16 abliterated, contexto 512, `-ngl 99`) sobre WikiText-2 (80 muestras), chat (40)	y texto held-out (40):

| Cuantizacion | Tamano | KL medio | Wiki / Chat / Held KL | Ans |
|---|---:|---:|---|---:|
| Q8_0 | 59,08 GB | 0,026141 | 0,0285 / 0,0184 / 0,0315 | 7/7 |
| Q6_K | 51,30 GB | 0,027582 | 0,0315 / 0,0185 / 0,0327 | 7/7 |
| Q5_K_M | 42,37 GB | 0,031837 | 0,0350 / 0,0205 / 0,0399 | 7/7 |
| Q4_K_M | 35,17 GB | 0,043557 | 0,0462 / 0,0272 / 0,0573 | 7/7 |
| Q4_K_S | 34,16 GB | 0,047299 | 0,0495 / 0,0301 / 0,0623 | 7/7 |
| IQ4_NL | 33,10 GB | 0,049578 | 0,0533 / 0,0308 / 0,0646 | 7/7 |
| IQ4_XS | 32,03 GB | 0,055873 | 0,0599 / 0,0319 / 0,0758 | 7/7 |
| Q3_K_M | 30,88 GB | 0,063707 | 0,0697 / 0,0389 / 0,0825 | 7/7 |
| IQ3_S | 29,81 GB | 0,074567 | 0,0790 / 0,0447 / 0,1000 | 7/7 |
| IQ3_XXS | 28,73 GB | 0,089616 | 0,1017 / 0,0539 / 0,1132 | 7/7 |
| Q2_K | 27,68 GB | 0,114601 | 0,1275 / 0,0652 / 0,1511 | 7/7 |
| IQ2_M | 26,61 GB | 0,135927 | 0,1486 / 0,0811 / 0,1781 | 7/7 |
| IQ2_S | 25,54 GB | 0,168057 | 0,1875 / 0,1026 / 0,2141 | 7/7 |
| IQ2_XS | 24,47 GB | 0,208370 | 0,2432 / 0,1246 / 0,2573 | 6/7 |
| IQ2_XXS | 23,39 GB | 0,257825 | 0,2898 / 0,1617 / 0,3220 | 7/7 |
| IQ1_M | 22,34 GB | 0,328744 | 0,3603 / 0,2002 / 0,4258 | 7/7 |
| IQ1_S | 21,27 GB | 0,427529 | 0,4886 / 0,2579 / 0,5361 | 7/7 |

Las cuantizaciones marcadas con asterisco en la model card (por debajo de 4,5 bpw) estan destinadas a entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 21-22 GB para IQ1_S/IQ1_M hasta 59 GB para Q8_0; Q4_K_M requiere aproximadamente 35 GB de pesos mas overhead de contexto y cache.
- GPU recomendadas: para Q8_0 o Q6_K, A100 80GB, H100 o dos GPUs de 48 GB; para Q4_K_M, una A6000 48GB, L40S o RTX 4090 24GB no es suficiente para el modelo completo (habria que usar cuantizaciones IQ2/IQ3 o descarga parcial de capas).
- En GPU de consumo: las variantes IQ2_XXS (23,39 GB), IQ2_XS (24,47 GB) e IQ1_M (22,34 GB) son las unicas que se acercan a los 24 GB de una RTX 4090, con perdida de fidelidad notable (KL medio de 0,208 a 0,329). Con `--lazy-mode auto` la tabla PLE de 20B permanece en disco y se ahorran 11-13 GB de RAM.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de mmproj para multimodal y MTP drafters para decodificacion especulativa; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed, pero las cuantizaciones GGUF estan orientadas a llama.cpp.
- Latencia y throughput: no disponible. La model card no publica cifras de tokens por segundo; menciona que MTP reduce latencia mediante decodificacion especulativa con `--spec-draft-n-max 3`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-GGUF (este) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | GGUF cuantizado | Abliterated, multimodal, MTP |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1.000.000 | Apache 2.0 | Safetensors (Transformers) | Sin abliterar, con capas de rechazo |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship ultra-sparse de la serie Qwen4 para agentes de largo horizonte |

No se dispone de datos de benchmarks de tareas para comparar rendimiento frente a alternativas de la misma categoria; la comparativa se limita a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La abliteracion elimina las capas de rechazo (HarmBench-200 del 97,5% al 7,5%), lo que implica que el modelo puede generar contenido que el modelo base rechazaria; no es apto para despliegues sin filtros de seguridad adicionales.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3, IQ2, IQ1) presentan divergencia KL creciente (hasta 0,427 en IQ1_S) y pueden degradar la calidad de forma notable; IQ2_XS solo aprueba 6 de 7 pruebas de respuesta.
- Idiomas soportados no disponibles en la model card; no se puede confirmar el rendimiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado mantiene la obligacion de incluir LICENSE y NOTICE; la model card indica que fue modificado por hletrd a partir de Qwen/Qwen4-35B-A3B.
- El repositorio ocupa 556,9 GB; descargar todas las cuantizaciones no es practico para la mayoria de entornos.
- El modelo base es de diciembre de 2026 segun los metadatos del Hub; verificar la vigencia de la informacion antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio oficial): https://www.qwencloud.com
- Overview Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md y accuracy-by-size.csv: incluidos en el repositorio del modelo
