# B-ostrov/PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3

## Resumen

PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3 es un paquete de pesos auxiliares («bundle») publicado por el usuario B-ostrov que no contiene un modelo de lenguaje completo, sino los adaptadores necesarios para transferir y dirigir la caché KV entre dos modelos: un modelo principal Qwen4-35B-A3B y un modelo «decider» perplexity-ai/pplx-decider-flash-v1.3. El bundle agrupa un proyector de guiado («Steering Projector v3.0», 437 MB), un mapeador de teletransportación de KV («NativeMapperV3-8L + EmbConv», 328,1 MB en BF16, 171,89 M de parámetros) y unas constantes de normalización de 91 KB.

El problema que resuelve es el de la compresión extrema de contexto en flujos agénticos: el modelo «decider» procesa el documento y el mapeador convierte su caché KV en una caché compatible con Qwen4-35B-A3B, de modo que el modelo principal puede responder sin leer los tokens originales del documento. El autor reporta una tasa de acierto de 114/120 (95,0 %) en extracción multi-formato y un 72/72 en enrutado de herramientas fuera de distribución, medidos en modo «doc-only» al 100 %.

Es relevante ahora porque propone una alternativa a la ventana de contexto larga clásica basada en «cache-to-cache» y en un modelo auxiliar pequeño, con integración declarada en llama.cpp y TensorFold, lo que permite reducir el coste de prefill en documentos extensos. El proyecto está recién publicado (29 de diciembre de 2026) y cuenta con 0 descargas y 0 «likes» en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bundle de adaptadores sobre Qwen4-35B-A3B y pplx-decider-flash-v1.3: proyector de guiado (Steering Projector v3.0) y mapeador bidireccional Conv-BiRoPE + SwiGLU de 8 capas con convolución de trigramas (EmbConv) |
| Parametros totales | 171,89 M (solo el mapeador NativeMapperV3-8L + EmbConv); el bundle completo no declara recuento agregado |
| Parametros activos | No aplica al bundle; el modelo base Qwen4-35B-A3B es de tipo MoE según su nombre, pero no se detallan parametros activos en la informacion disponible |
| Longitud de contexto | No disponible (se menciona una cola evaluada de `tail = 256` en los experimentos) |
| Tipos de cuantizacion | BF16 para los pesos del mapeador (normas y `gamma[30,32]` en FP32); KV evaluada en Q8_0 Hadamard y BF16 nativo |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`precog_mapper_v3_qwen4.safetensors`, `precog_projector_v3.0.safetensors`, `precog_consts_v3.0.safetensors`) |

## Arquitectura y entrenamiento

El componente central es un mapeador de 8 capas con tronco totalmente bidireccional que combina convolución con BiRoPE y SwiGLU, al que se añade una `EmbConv` depthwise de trigramas (`kernel_size=3`, inicializada a cero) aplicada sobre `main_token_embd` para replicar el contexto local PLE/N-gram de Qwen4. Predice de forma conjunta `K/V/Idx` en el espacio pre-RoPE a lo largo de las 10 capas QSA (atención completa) y utiliza caminos directos de copia hacia `main_token_embd` (`k_skip`, `v_skip`, `idx_skip`), además de una puerta de retención GDN aprendida por cabeza `gamma[30, 32]`.

El entrenamiento consta de dos fases. La primera es una destilación de atención local por capa de 28 épocas sobre 968 fragmentos solo de documento, extrayendo consultas post-RoPE exactas del receptor y `(K, V, Idx)` pre-RoPE en las capas `[3, 7, 11, 15, 19, 23, 27, 31]` del decider; se reportan `VAL K_cos = 0,8304`, `V_cos = 0,8441`, `Idx_cos = 0,8830` y `LLA_cos = 0,9688`. La segunda fase entrena de extremo a extremo a través de Qwen4-35B-A3B congelado sobre una DGX Spark GB10 (121 GiB UMA), con 240 + 140 documentos, QAT con KV Q8_0 Hadamard, Logit-KL con oráculo nativo Top-64, penalización Unlikelihood sobre señuelos de un carácter, margen `SimPO` analítico a nivel de secuencia y calibración de normas K/V ponderada por aguja. Una ablación causal de 6 vías verificó que la puerta GDN `gamma[30,32]` no introduce pérdida (7/7 con K/V/Idx oráculo).

## Capacidades

- Transferencia de caché KV entre modelos heterogéneos («cache-to-cache») en modo solo documento, sin que el modelo principal lea el cuerpo del documento.
- Enrutado de llamadas a herramientas (tool calling) mediante un proyector no léxico: 72/72 en esquemas fuera de distribución, 24/24 en anulaciones contrafactuales y 16/16 en herramientas nuevas no vistas en entrenamiento.
- Supresión no léxica de la ruta `no_tool`, con cero filtraciones léxicas reportadas.
- Extracción de campos en formatos estructurados: CSV, Dense Ledger, Logfmt, YAML, JSON Incident (documentos de 6K+) y copia de vocabulario.
- Predicción conjunta de tres tensores (`K`, `V`, `Idx`) en 10 capas QSA, con compuerta de retención por cabeza para atención lineal (GDN).
- Soporte de cuantización de la KV en Q8_0 con rotación Hadamard para despliegue en llama.cpp.
- Flujos agénticos de varios pasos, con el modelo «decider» gobernando la decisión de herramienta del modelo principal.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponibles.

## Casos de uso

- Enrutado de herramientas en agentes: el proyector decide si el prompt requiere invocar una herramienta y cuál, y transfiere esa decisión al Qwen4-35B-A3B principal sin contaminar la respuesta con texto instruccional (0 filtraciones léxicas; 72/72 en esquemas OOD).
- Análisis de documentos densos y tablas contables: la pareja de modelos procesa documentos tipo «ledger» de forma separada y el modelo principal responde sobre campos extraídos; el autor reporta 14/14 en Dense Ledger y 23/24 en DENSE24 con BF16 nativo.
- Extracción de campos en incidencias JSON de más de 6000 documentos: el decider codifica el JSON sin conocer la pregunta y el mapeador транспорta la caché para que el principal localice el campo solicitado (21/22 en JSON Incident).
- Procesamiento de logs en formato Logfmt y YAML: los formatos clave-valor se resuelven con 2/2 en cada dominio en la suite de validación, útil para pipelines de observabilidad que generan resúmenes a partir de logs.
- Reducción del coste de prefill en documentos muy largos: al no releer el cuerpo del documento en el modelo principal, el coste de atención sobre el documento se amortiza en el decider pequeño (4 B según el nombre del base).
- Integración en llama.cpp / TensorFold: el bundle se distribuye con instrucciones de servicio mediante un proxy compatible con OpenAI (`precog-kv serve`), por lo que puede insertarse como capa intermedia entre el cliente y los endpoints de los dos modelos.
- Servicios de preguntas y respuestas sobre base documental compartida: la misma caché KV mapeada puede reutilizarse entre consultas sucesivas de una sesión, siempre que se respete la regla de emparejamiento estricta con `pplx-decider-flash-v1.3`.

## Benchmarks y rendimiento

Resultados del autor en modo «doc-only blind KV transfer» al 100 % (`tail = 256`), evaluados a través de Qwen4-35B-A3B congelado:

| Modo de evaluacion | UNIV_VAL sin esquema (48) | EXACT_VAL (48) | DENSE24 (24) | Total (120) | Extraccion literal de ID |
|---|---|---|---|---|---|
| Línea base etapa 1 (`doc=0000`) | 0/48 (nll 0,9792) | 12/48 (nll 0,4697) | 12/24 (nll 0,8449) | 24/120 (20,0 %) | 24/120 |
| PreCogKV v3.2 Q8_0 Hadamard (llama.cpp) | 45/48 (estricto 27/48, nll 0,1590) | 47/48 (97,9 %, nll 0,0155) | 22/24 (91,7 %, nll 0,0602) | 114/120 (95,0 %) | 115/120 (95,8 %) |
| PreCogKV v3.2 BF16 nativo (TensorFold) | 44/48 (estricto 26/48, nll 0,1564) | 46/48 (95,8 %, nll 0,0157) | 23/24 (95,8 %, nll 0,0410) | 113/120 (94,2 %) | 114/120 (95,0 %) |

Desglose por dominio en `UNIV_VAL` (Q8_0): CSV 2/2, Dense Ledger 14/14, Logfmt 2/2, YAML 2/2, JSON Incident (6K+ documentos) 21/22, Vocab Copy 5/6 literal (4/6 estricto con prefijo `token:`).

Puerta de calibración del proyector v3.0:

| Division | Resultado | Notas |
|---|---|---|
| Enrutado de herramientas OOD | 72/72 (100,0 %) | Esquemas retenidos y prompts de respuesta directa |
| Anulaciones contrafactuales | 24/24 (100,0 %) | `cf_nll = 0,0020` |
| Herramientas nuevas zero-shot | 16/16 (100,0 %) | Nombres nunca vistos en entrenamiento |
| Filtración no léxica | 0 filtraciones | Respuestas directas sin arrastre de instrucciones |

No se han publicado resultados de MMLU, HumanEval ni GSM8K para este bundle en la información disponible.

## Requisitos de hardware

- El bundle en sí ocupa 0,8 GB en el repositorio (437 MB de proyector + 328,1 MB de mapeador + 91 KB de constantes); la VRAM adicional para inferencia está dominada por el modelo principal Qwen4-35B-A3B y el decider de 4 B.
- El autor menciona entrenamiento en una DGX Spark GB10 con 121 GiB de memoria unificada, pero no publica requisitos mínimos de despliegue.
- Para el decider de 4 B, una cuantización de 8 bits requeriría del orden de 4-5 GB, aunque esta cifra es una estimación derivada del tamaño declarado y no un dato del autor.
- Qwen4-35B-A3B, al ser un MoE de 35 B totales, no cabe en GPUs de consumo en BF16; sería necesario cuantización agresiva o GPU de centro de datos (A100/H100) para uso en producción, dato que no está confirmado por el autor.
- Opciones de despliegue declaradas: llama.cpp (GGUF, KV Q8_0 Hadamard), TensorFold (KV BF16 nativa) y un proxy compatible con OpenAI (`precog-kv serve`) con soporte de backend local MPS/CUDA o daemon CUDA en DGX Spark.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables publicados con la misma técnica en la información disponible; se incluye una referencia al modelo base:

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3 | Mapeador 171,89 M (bundle) + base 35 B | No disponible | 114/120 en extracción (Q8_0) | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen4-35B-A3B | 35 B (MoE) | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |
| perplexity-ai/pplx-decider-flash-v1.3 | 4 B según su nombre | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |

## Limitaciones y advertencias

- Emparejamiento estricto: el bundle exige usar Qwen4-35B-A3B con `pplx-decider-flash-v1.3`; el autor prohíbe explícitamente cruzarlo con el decider v1.2.
- La cifra de 35 B del nombre del modelo base sugiere un MoE, pero no se publica el recuento de parámetros activos ni la ventana de contexto nativa, lo que dificulta dimensionar despliegues.
- Los benchmarks son del autor, sin revisión externa, sobre conjuntos de validación propios (`UNIV_VAL`, `EXACT_VAL`, `DENSE24`); no equivalen a benchmarks estándar como MMLU.
- Los resultados cero-shot y OOD pueden estar sesgados hacia dominios similares al conjunto de entrenamiento; el autor declara 0 % de solapamiento de prefijos/esquemas entre entrenamiento y validación, pero no hay evaluación independiente.
- La extracción estricta en `UNIV_VAL` cae a 27/48 (Q8_0) frente a 45/48 en modo laxo, lo que indica dependencia de criterios de evaluación flexibles.
- Repositorio recién creado (29-12-2026), con 0 descargas y 0 valoraciones: ausencia de validación comunitaria y riesgo de cambios en la API del paquete.
- El código de despliegue depende de un repositorio externo de GitHub (`github.com/b-ostrov/PreCog-kv`) y de un archivo `main_token_embd_qwen4_35b_f16.npy` que el usuario debe extraer manualmente del GGUF; es un paso adicional y una fuente potencial de errores.
- Riesgo de alucinación en la extracción de campos cuando la caché KV transferida no corresponde al documento (la tasa de error de 6/120 en extracción y 7/120 en literal apunta a este riesgo).
- Sesgos conocidos e idiomas soportados: no disponibles. La documentación está exclusivamente en inglés.
- Licencia Apache-2.0 permite uso comercial del bundle, pero no se declarа la licencia de los modelos base ni su compatibilidad de derribos; verifique cada modelo base por separado antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-Qwen4-35B-A3B-Decider-Flash-1.3
- Código de despliegue: https://github.com/b-ostrov/PreCog-kv
- Modelo base principal: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base decider: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- arXiv 2510.03215: https://arxiv.org/abs/2510.03215
- arXiv 2610.15095: https://arxiv.org/abs/2610.15095
- arXiv 2606.13594: https://arxiv.org/abs/2606.13594
- arXiv 2609.00891: https://arxiv.org/abs/2609.00891
