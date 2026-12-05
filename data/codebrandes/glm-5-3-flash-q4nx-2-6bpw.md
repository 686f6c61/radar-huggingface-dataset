# codebrandes/GLM-5.3-Flash-Q4NX-2.6bpw

## Resumen

GLM-5.3-Flash-Q4NX-2.6bpw es una cuantización EXL3 del modelo multimodal GLM-5.3-Flash, desarrollado originalmente por Z.ai (zai-org). La publica el usuario codebrandes y está diseñada específicamente para servir el modelo en dos tarjetas NVIDIA CMP 170HX, GPUs de minería basadas en Ampere (sm_80) con 8 GB de HBM2e cada una. El checkpoint conserva el modelo completo: entrada de texto, imagen y vídeo, la capa MTP (multi-token prediction) y la ventana de contexto íntegra.

La innovación principal es el codebook A4NX, un nuevo esquema de cuantización trellis que sustituye al `mul1` por defecto de EXL3 en los expertos enrutados (el 97 % de los parámetros). A4NX produce pesos enteros en el rango −15 a 15 que se ejecutan directamente en los tensor cores INT8 de la tarjeta, con una sola multiplicación generando cuatro pesos en lugar de uno. Según las mediciones del autor, esto acelera el prefill de una capa MoE de 23,7 ms a 9,9 ms y el decode entre 1,45× y 1,59×.

El modelo pesa 109 GB en disco (225,9 GB el repositorio completo, que incluye también los pesos densos en INT8). El checkpoint solo es cargable con la build de vLLM parcheada para CMP 170HX del autor; exllamav3 estándar, TabbyAPI y vLLM upstream no pueden cargarlo. La licencia es MIT. Es un artefacto muy especializado: relevante para quien tenga CMP 170HX y quiera ejecutar un modelo MoE de 321 000 millones de parámetros totales en 16 GB de VRAM combinada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (GLM-5.3-Flash) con atención MLA, capa MTP y vision tower; cuantización EXL3 trellis con codebook A4NX |
| Parametros totales | 321 300 millones (según model card); 54 412 707 934 en safetensors del repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que se conserva "the full context" del modelo base, sin cifra) |
| Tipos de cuantizacion | EXL3 2,6 bpw (expertos enrutados a 2,5 bpw con A4NX; capa 3 a 3,5 bpw; atención, MLA, indexer, shared experts, MLPs densas y LM head a 6 bits; capa MTP a 4 bits; vision tower a 6 bits); pesos densos alternativos en INT8 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3), librería vLLM; pesos densos INT8 en `int8/dense.safetensors` |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE) que incorpora atención MLA, una capa de predicción multi-token (MTP), expertos compartidos y una torre de visión para entrada image-text-to-text. Esta ficha describe la cuantización, no el entrenamiento original: no se dispone de información sobre el número de tokens, la composición del dataset ni las fases de RLHF o DPO del modelo base en la información proporcionada.

La conversión se realizó desde la release FP8 original (`zai-org/GLM-5.3-Flash`, revisión `46a050be`) con exllamav3 1.6.6 y la rama `a4nx` del fork del autor. La calibración usó 719 filas de 2048 tokens: 250 de una traza de chat autogenerada por turboderp para GLM-5.3-Flash y 469 de fuentes incluidas en exllamav3 (172 de código, 150 de Wikipedia, 88 de C4, 33 técnicas y 26 multilingües). El codebook A4NX mantiene las teselas 16×16, las rotaciones de Hadamard, los vectores de signo, el trellis y el codificador Viterbi de EXL3, pero cambia la conversión de estado a pesos: un estado de 22 bits a 2,5 bpw, cuatro pesos enteros por multiplicación, orden de fragmento `m16n8k16` para que cada hilo decodifique sus registros sin reordenar, y escala aplicada una sola vez sobre el resultado acumulado.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imagen y vídeo (pipeline image-text-to-text, torre de visión conservada a 6 bits).
- Generación de código y matemáticas (el modelo base se distribuye como modelo generalista; no hay benchmarks publicados para esta cuantización).
- Capacidades multilingües: la calibración incluye 26 filas multilingües, pero no se especifica la lista de idiomas soportados.
- Predicción multi-token (capa MTP conservada a 4 bits), útil para decodificación especulativa.
- Tool calling y function calling: no confirmado explícitamente en la información disponible.
- Modo de razonamiento extendido (thinking mode): no confirmado en la información disponible.
- Ejecución en INT8 tensor cores para expertos enrutados y, opcionalmente, para matrices densas (variable `VLLM_EXL3_DENSE_W8`).

## Casos de uso

- Inferencia de un MoE de gran escala en hardware de bajo coste: dos CMP 170HX (16 GB de VRAM en total) sirven un modelo de 321 000 millones de parámetros totales gracias a la cuantización a 2,6 bpw, un escenario impensable con pesos en FP16.
- Procesamiento de documentos con imagen y texto: la torre de visión conservada permite extraer información de capturas, escaneos o diagramas junto con el texto asociado en una sola pasada.
- Análisis de vídeo de corta duración: la entrada de vídeo del modelo base se mantiene, lo que permite resumir o describir clips en pipelines de investigación.
- Asistente conversacional autoalojado: la ventana de contexto completa y la capa MTP lo hacen adecuado para chat multi-turno en entornos con requisitos de privacidad y sin dependencia de APIs externas.
- Experimentación en investigación sobre cuantización: el checkpoint y el documento `doc/a4nx.md` sirven como referencia reproducible para estudiar el impacto de codebooks trellis en modelos MoE.
- Despliegue en clústeres de GPUs Ampere reutilizadas: el autor señala que el razonamiento de A4NX es aplicable a otras GPUs sm_80, aunque solo se ha probado en CMP 170HX.
- Generación de código en local para equipos con hardware heredado: el modelo base cubre tareas de código y la cuantización reduce el coste de servir un modelo grande en estaciones de trabajo con GPUs de minería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo publica mediciones de velocidad de los kernels de expertos enrutados en una CMP 170HX, a 2,5 bpw:

| Métrica | `mul1` | A4NX |
|---|---:|---:|
| Prefill, una llamada a capa MoE con 2048 tokens | 23,7 ms | 9,9 ms |
| Decode, 1–8 filas por llamada (serving) | 1× | 1,45–1,59× |

Throughput INT8 frente a FP16 en la CMP 170HX según la model card: 189–200 TOPS INT8 frente a 115–137 TFLOPS FP16.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 109 GB en disco, pero está pensado para servirse repartido en dos CMP 170HX (8 GB cada una, 16 GB en total) gracias a la cuantización extrema y al offload que gestiona la build de vLLM del autor.
- GPU objetivo: NVIDIA CMP 170HX (Ampere, sm_80). El autor indica que el mismo razonamiento aplica a otras GPUs sm_80, pero no se ha probado.
- No cabe en una GPU de consumo convencional (RTX 4090, etc.) sin un esquema de offload equivalente; no hay datos de despliegue en esas tarjetas.
- Despliegue: exclusivamente la build de vLLM para CMP 170HX del repositorio `AlexBrandes/cmp170hx-glm53-flash-exl3`. exllamav3 estándar, TabbyAPI y vLLM upstream no cargan el checkpoint.
- El fichero INT8 de pesos densos ocupa 7,9 GB y es aproximadamente 1 GB mayor por tarjeta que los tensores de 6 bits, lo que reduce el espacio disponible para la caché KV.
- Latencia y throughput: solo se publican las cifras relativas de kernels de la tabla anterior; no hay datos de extremo a extremo (tokens/s) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Q4NX-2.6bpw (este) | 321,3 mil M (MoE) | no disponible | EXL3 2,6 bpw con A4NX | MIT | Hugging Face, requiere vLLM parcheado |
| GLM-5.3-Flash (base) | 321,3 mil M (MoE) | no disponible | FP8 | no disponible | Hugging Face (zai-org) |
| GLM-5.3-Flash EXL3 de turboderp | 321,3 mil M (MoE) | no disponible | EXL3 `mul1` | no disponible | Hugging Face |
| GLM-5.3-Flash-e (variante EXL3, referencia del autor) | 321,3 mil M (MoE) | no disponible | EXL3 | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única comparación publicada es la de velocidad de kernels A4NX frente a `mul1` recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Solo se carga con la build de vLLM específica para CMP 170HX; cualquier otro motor (exllamav3 estándar, TabbyAPI, vLLM upstream) fallará.
- El codebook A4NX solo se ha probado en CMP 170HX; su comportamiento en otras GPUs sm_80 es teórico.
- La cuantización a 2,5–2,6 bpw introduce pérdida de precisión frente al modelo FP8 original; el autor reconoce que el estado más largo de A4NX solo "recupera parte" de la precisión perdida por los valores enteros más gruesos.
- El fichero INT8 de pesos densos reduce el espacio para la caché KV en aproximadamente 1 GB por tarjeta.
- No hay benchmarks de calidad publicados para esta cuantización, por lo que no se puede evaluar su degradación frente al modelo base.
- Riesgo de alucinación inherente al modelo base; no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; la calibración incluye solo 26 filas multilingües.
- Licencia MIT, que permite uso comercial, pero el despliegue práctico está limitado por la dependencia del hardware y del motor parcheado.
- La revisión `799c91c` conserva el marcador antiguo `q4nx` en lugar de `a4nx`; el motor acepta ambos, pero conviene verificar la revisión al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/codebrandes/GLM-5.3-Flash-Q4NX-2.6bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Receta de despliegue: https://github.com/AlexBrandes/cmp170hx-glm53-flash-exl3
- Especificación del formato A4NX: https://github.com/AlexBrandes/exllamav3/blob/a4nx/doc/a4nx.md
- Rama `a4nx` del fork de exllamav3: https://github.com/AlexBrandes/exllamav3/tree/a4nx
