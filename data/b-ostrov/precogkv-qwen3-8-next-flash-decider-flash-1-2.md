# B-ostrov/PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2

## Resumen

PreCogKV v3 es un paquete de adaptadores de cache KV publicado por B-ostrov que permite transferir estados de cache entre dos modelos distintos: un modelo principal Qwen3.8-Flash-Next de 122B y un modelo auxiliar "Decider" pplx-decider-flash-v1.2 de 4B. No es un modelo generativo independiente, sino un conjunto de pesos auxiliares (proyector de guiado, mapeador de teleportacion KV y constantes de normalizacion) que se cargan junto a los modelos base mediante el runtime `precog-kv`, un proxy compatible con la API de OpenAI.

El problema que aborda es la latencia y el coste de las tareas agenticas y de tool calling en modelos grandes: el Decider de 4B procesa el contexto de forma barata y su cache KV se mapea al modelo principal de 122B para que este "herede" la comprension del contexto sin reprocesarlo completo. El paquete incluye el proyector v2.0 (523 MB, 16 ranuras virtuales de guiado QSA con supresion no lexica de `no_tool`), el mapeador NativeMapperV3-6L (316,7 MB en BF16, 158,2M de parametros) y las constantes de normalizacion (118 MB).

Es relevante porque propone un enfoque alternativo a la decodificacion especulativa clasica: en lugar de acelerar los tokens del modelo grande, reduce el trabajo de prefijo de contexto desplazando la representacion KV desde un modelo pequeno. El autor reporta una mejora de 40,9 puntos porcentuales en precision sobre el modelo nativo en una suite de 44 casos sin solapamiento y una aceleracion de 3,54x en la pista de 14 tareas del mapeador, con un tamano de repositorio total de 1,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mapeador Transformer hibrido Conv-BiRoPE + SwiGLU de 6 capas (NativeMapperV3-6L) con cabezas de prediccion pre-RoPE de K/V/Idx; proyector QSA de 16 ranuras virtuales; modelos base Qwen3.8-Flash-Next (122B, MoE segun nomenclatura del autor) y pplx-decider-flash-v1.2 (4B) |
| Parametros totales | 158,2M en el mapeador; el paquete completo no declara el total y los modelos base no se incluyen en el repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks cubren entradas de hasta 12,5K tokens en las pruebas OOD) |
| Tipos de cuantizacion | Pesos del mapeador en BF16 con normas y `gamma[36, 48]` en FP32; cuantizacion Q8_0 Hadamard (H256 en K, H64 en V) aplicada durante el entrenamiento del modelo base principal; NVFP4 usado en la fase de entrenamiento end-to-end |
| Idiomas soportados | no disponibles en la metadata; los benchmarks incluyen pruebas en ruso (registros cirilicos de 6,5K a 8,4K tokens) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`precog_mapper_v3_qwen38.safetensors`, `precog_projector_v2.0.safetensors`, `precog_consts_v1.0.safetensors`) |

## Arquitectura y entrenamiento

El componente central es `NativeMapperV3-6L`, un tronco de 6 capas completamente bidireccional que combina convoluciones Conv-BiRoPE con bloques SwiGLU, con atajos directos de copia desde `main_token_embd` (`k_skip`, `v_skip`, `idx_skip`). Predice conjuntamente K, V e Indice en espacio pre-RoPE para las 12 capas QSA del modelo receptor y aplica una compuerta de retencion GDN aprendida por cabeza (`gamma[36, 48]`, 9 KB). El conjunto ocupa 316,7 MB frente a 1,05 GB de la version anterior `MapperV7`, una reduccion de 3,3x. El proyector `Steering Projector v2.0` expone 16 ranuras de guiado virtuales alineadas por token con supresion no lexica de `no_tool`, y el paquete de constantes almacena `kv_mean`/`kv_std`, `idx_mean`/`idx_std` y estados recurrentes de referencia por capa.

El entrenamiento del mapeador se estructura en dos etapas. La etapa 1 aplica destilacion de atencion local por capa (`LLA`) durante 20 epocas, cacheando las queries post-RoPE del receptor junto con K, V e Indice pre-RoPE en 8 capas ascendentes del Decider v1.2 (`[3, 7, 11, 15, 19, 23, 27, 31]`), optimizando conjuntamente perdidas contrastivas de KV denso, coseno/MSE de salida de atencion LLA y KL de atencion; el autor reporta `K_cos = 0.845`, `V_cos = 0.794`, `Idx_cos = 0.907` y `LLA_cos = 0.985`. La etapa 2 entrena de extremo a extremo con el modelo 122B congelado y cuantizacion recta a traves de Q8_0 Hadamard compatible con `llama.cpp`, anadiendo KL de logits sobre Top-64 nativo, penalizacion por senuelos de 1 caracter, margen analytical SimPO a nivel de secuencia y refuerzo de tokens de diferencia 8x con `tail = 256` de reproduccion nativa. No se reporta el volumen de tokens de entrenamiento.

## Capacidades

- Transferencia de cache KV entre modelos de distinta escala (4B a 122B) mediante mapeo ciego sin acceso al texto original por parte del modelo principal.
- Tool calling y function calling, con una tasa de acierto reportada de 16/16 en el traspaso de argumentos de herramienta sobre tablas financieras de hasta 11K tokens.
- Razonamiento agente multi-paso: cadenas MCP multi-paso evaluadas con 3/3 tareas completadas.
- Extraccion estructurada en multiples formatos: CSV, Markdown, YAML, logfmt y UUID (11/12 en la suite OOD-12).
- Supresion no lexica de llamadas a herramienta (`no_tool`) con 0/35 fugas de frases en ingles y 72/72 en enrutado OOD de herramientas.
- Procesamiento multilingue parcial: pruebas sobre registros empresariales en cirilico ruso con senuelos de 1 caracter, 2/2 superadas.
- Integracion con `llama.cpp` via GGUF del modelo base y exposicion como proxy compatible con la API de OpenAI.
- Guiado mediante 16 ranuras de proyeccion alineadas por token en las capas QSA.

## Casos de uso

- Atendimiento de contexto largo en produccion: el Decider de 4B procesa prefijos de hasta 12,5K tokens y el mapeador transfiere la representacion KV al 122B, evitando reprocesar el contexto en el modelo grande. Apropiado cuando el texto de entrada se reutiliza entre peticiones (reutilizacion de prefijo caliente).
- Agentes con tool calling en cadenas MCP: el paquete puede montarse en un proxy compatible con OpenAI y enrutar peticiones single-tool y multi-paso; el autor reporta 14/14 tareas en la pista del mapeador. Util para orquestadores que necesitan mantener el estado del contexto entre llamadas a herramientas.
- Extraccion estructurada de registros empresariales: tablas financieras, CSV, YAML, logfmt y registros en cirilico, con mapeo directo de K/V/Indice que preserva argumentos exactos de herramienta. Adecuado para pipelines ETL donde la precision del argumento es critica.
- Enrutado de solicitudes por clasificador ligero: el Decider de 4B decide si se invoca una herramienta y el proyector de guiado impone `no_tool` de forma no lexica, evitando disparos espurios por palabras clave en el prompt.
- Reduccion de huella de memoria en despliegues divididos: con el mapeador en 316,7 MB (frente a 1,05 GB de la version anterior) y las constantes en 118 MB, es viable repartir el procesamiento del Decider y el modelo principal entre nodos separados (el autor usa Apple Silicon M3 Ultra/M2 Ultra con RDMA y un DGX Spark GB10).
- Inferencia acelerada de tareas cortas: la pista de 3 tareas MCP single-tool paso de 262,1 s a 27,9 s (aceleracion 9,40x) sobre hardware del autor; aplicable a endpoints interactivos donde el coste dominante es el prellenado de contexto.

## Benchmarks y rendimiento

Suite en vivo sin solapamiento exacto de IDs (44 casos, `PRECOG_EXACT_ID_GUARD=0`):

| Modelo | Set-1 no visto (16) | Set-2 nuevos (16) | Set-2 8K-12,5K (8) | OOD-12 | Total (44) | Huella del mapeador |
|---|---|---|---|---|---|---|
| Qwen3.8-122B nativo | 13/16 (81,3 %) | 8/16 (50,0 %) | 3/8 (37,5 %) | 2/12 (16,7 %) | 23/44 (52,3 %) | — |
| PreCogKV v2 (MapperV7) | 15/16 (93,8 %) | 10/16 (62,5 %) | 2/8 (25,0 %) | 8/12 (66,7 %) | 33/44 (75,0 %) | 1,05 GB (4 ficheros) |
| PreCogKV v3 (NativeMapperV3) | 16/16 (100,0 %) | 14/16 (87,5 %) | 7/8 (87,5 %) | 11/12 (91,7 %) | 41/44 (93,2 %) | 316,7 MB (1 fichero) |

Pista del mapeador v1 (14 tareas, sin el test externo `mcp.tutu.ru`):

| Pista | Tareas | 122B nativo (Think) | PreCogKV v3 (CUDA Spark) | Precision | Aceleracion |
|---|---|---|---|---|---|
| MCP single-tool | 3 | 262,1 s | 27,9 s | 3/3 (100 %) | 9,40x |
| MCP cadena multi-paso | 3 | 53,0 s | 41,3 s | 3/3 (100 %) | 1,28x |
| Extraccion estructurada | 8 | 51,8 s | 34,5 s | 8/8 (100 %) | 1,50x |
| Total | 14 | 366,9 s | 103,7 s | 14/14 (100 %) | 3,54x |

Precision agregada en las cuatro suites independientes (Set-1, Set-2, OOD-12 y Mapper-14): 55/58 (94,8 %). El coste del mapeador se situa en alrededor de 80 ms de forward mas 4-6 ms de preprocesado GPU (RoPE, Hadamard y empaquetado FP16). No se reportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks academicos.

## Requisitos de hardware

- VRAM para inferencia: 000 MB para el mapeador (316,7 MB en BF16), 523,3 MB para el proyector y 118 MB para las constantes; el modelo base Qwen3.8-Flash-Next de 122B no forma parte del repo y su huella depende de la cuantizacion (el autor usa Q8_0 con KV Hadamard).
- El Decider de 4B y el modelo principal pueden ejecutarse en nodos distintos: el autor reporta una configuracion con Apple Silicon M3 Ultra y M2 Ultra por RDMA mas un DGX Spark GB10 con CUDA para el mapeador.
- GPU recomendadas: el autor ha validado CUDA en DGX Spark GB10 (para `precog-spark-mapper`) y MPS en Apple Silicon; no hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: los adaptadores (menos de 1 GB en total) caben en cualquier GPU consumer, pero el modelo principal de 122B requiere cuantizacion agresiva o reparto en multiples dispositivos; no se especifican resultados para RTX 4090.
- Opciones de despliegue: `precog-kv serve` (proxy compatible con OpenAI) con `--mode single`, apuntando a los endpoints del modelo principal y del Decider; requiere `llama.cpp` con GGUF del modelo base y la extraccion previa de `token_embd.weight` en FP16 con `precog-kv extract-embd`.
- Latencia: mapeador 80 ms de forward mas 4-6 ms de GPU (RoPE, Hadamard, empaquetado FP16) segun el autor; la aceleracion end-to-end en la pista de 14 tareas es de 3,54x.

## Comparativa con modelos similares

| Enfoque | Idea | Modelos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PreCogKV v3 (este) | Mapeo KV de modelo pequeno a modelo grande | Decider 4B + Qwen3.8-122B | no disponible | Apache 2.0 | Hugging Face y GitHub del autor |
| PreCogKV v2 | Version anterior del mapeo KV | MapperV7 (1,05 GB) + 122B | no disponible | no disponible en la ficha | Repositorio del autor |
| Decodificacion especulativa clasica | Propuestas de un modelo borrador validado por el modelo grande | p. ej. EAGLE, Medusa | no disponible | variable | vLLM, `llama.cpp` |
| MTP K=4 (usado por el autor en el modelo base) | Prediccion multi-token nativa de Qwen3.8 | Qwen3.8-Flash-Next | no disponible | seguida del base | `llama.cpp` |

No se dispone de una comparativa con modelos de la misma categoria fuera de las variantes citadas por el autor, y los datos de parametros y contexto de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autosuficiente: requiere descargar y servir Qwen3.8-Flash-Next (122B) y pplx-decider-flash-v1.2 (4B) por separado, mas extraer `token_embd.weight` en FP16 del GGUF principal.
- Los benchmarks estan autoevaluados por el autor sobre hardware especifico (Apple Silicon con RDMA y DGX Spark), con 14 y 44 tareas de alcance reducido; no hay replicacion independiente ni benchmarks academicos estandar.
- La metadata de idiomas no esta declarada; las pruebas multilingues se limitan a ruso, por lo que el comportamiento en castellano u otras lenguas no esta verificado.
- Riesgo de alucinacion y errores de argumento latente: la transferencia de KV es ciega y dependiente de la calidad del mapeador; un mapeo incorrecto puede propagar contexto erroneo al modelo principal sin posibilidad de deteccion directa.
- La licencia Apache 2.0 cubre los adaptadores, pero el uso comercial queda sujeto a las licencias independientes de los modelos base (Qwen3.8-Flash-Next y pplx-decider-flash-v1.2), que deben verificarse por separado.
- El paquete se publico el 26 de diciembre de 2026, sin descargas ni valoraciones registradas; el runtime `precog-kv` es externo y no se ha auditado.
- Los resultados OOD-12 incluyen solo 12 casos y el Set-2 de contexto largo solo 8, por lo que las tasas porcentuales tienen alta varianza estadistica.
- Algunos identificadores de modelos y articulos arXiv citados (por ejemplo `arxiv:2610.15095` o `Qwen3.8-Flash-Next`) no son verificables de forma independiente en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B-ostrov/PreCogKV-Qwen3.8-Next-Flash-Decider-Flash-1.2
- Repositorio de runtime: https://github.com/b-ostrov/PreCog-kv
- Articulos citados en los tags, no verificados: `arxiv:2510.03215`, `arxiv:2610.15095`, `arxiv:2606.13594`, `arxiv:2609.00891`
- Modelo base principal: Qwen/Qwen3.8-Flash-Next (referenciado en la model card, sin enlace directo)
- Modelo base auxiliar: perplexity-ai/pplx-decider-flash-v1.2 (referenciado en la model card, sin enlace directo)
- Imagen de resultados de benchmarks: `./assets/chart_precog_v3_qwen38_matlab.png` en el repositorio del modelo
