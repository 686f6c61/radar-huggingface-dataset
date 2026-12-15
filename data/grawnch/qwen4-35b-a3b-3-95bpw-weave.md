# Grawnch/Qwen4-35B-A3B-3.95bpw-Weave

## Resumen

Qwen4-35B-A3B-3.95bpw-Weave es una cuantización vectorial de precisión mixta del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario Grawnch bajo el formato propietario Weave (WV-v6.6). El objetivo declarado es conseguir que un modelo MoE de gran tamaño (56,82B parámetros totales, con una tabla Per-Layer Embedding de 20,5B y una torre de visión de 27 bloques) quepa íntegramente en una GPU de 24 GB de VRAM, manteniendo una fidelidad alta frente a los logits del modelo en BF16 puro.

La cuantización combina cuantización vectorial (4B38 / VQ4096 con SVD-8) para los expertos enrutados del MoE a 3,955 bits por peso, y un esquema denominado SWZ8 (8,5 bpw) para el núcleo denso, la torre de visión y el borrador especulativo DFlash2 SWZ4. La tabla PLE de 20,5B se mantiene fuera de la GPU (RAM del host o NVMe) y se sirve mediante un runtime propio, wv-serve, con streaming por UVA de copia cero.

El modelo resulta relevante porque demuestra que es posible ejecutar un MoE multimodal de ~57B parámetros en una GPU de consumo profesional de 24 GB con pérdida de calidad medida y documentada (KLD de 0,04823 frente a BF16 en cuatro dominios, 92,27% de Top-1), además de publicar evaluaciones reproducibles en AIME 2025 (29/30) y auditorías OOD multilingües y de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE) con torre de visión de 27 bloques, MTP de 1 capa y borrador especulativo DFlash2 |
| Parametros totales | 56,82B (incluye tabla Per-Layer Embedding de 20,5B) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; dato no detallado en la model card) |
| Longitud de contexto | 128k (evaluado a 128k con 3,95bpw; hasta 180k en la variante 2,32bpw) |
| Tipos de cuantizacion | Weave WV-v6.6: 3,955 bpw para MoE enrutado (4B38/VQ4096 + SVD-8), SWZ8 (8,5 bpw) para núcleo denso y visión, SWZ4 para el drafter, Q8_0 o Q4_0 para la tabla PLE |
| Idiomas soportados | No disponible (evaluación OOD incluye zh, ja, de, es, fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards en disco; runtime wv-serve v1.5.12+) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un transformer de tipo Mixture of Experts con 56,82B parámetros totales, de los cuales 20,5B corresponden a una tabla Per-Layer Embedding (PLE) y el resto se reparte entre un núcleo denso, los expertos enrutados del MoE, una torre de visión de 27 bloques, una cabeza MTP (Multi-Token Prediction) de 1 capa fechada el 7 de diciembre y un borrador especulativo DFlash2. La variante publicada no es un reentrenamiento, sino una cuantización del modelo base: no se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni uso de RLHF/DPO.

La innovación técnica principal es el esquema de cuantización Weave WV-v6.6, que aplica cuantización vectorial con geometría ortogonal exacta sin sobrecoste (transformadas FWHT-2048 y FWHT-512 de potencia de dos, más SwiGLU) a los expertos enrutados a 3,955 bpw, mientras que el núcleo denso y la torre de visión usan SWZ8 a 8,5 bpw. La tabla PLE se mantiene en RAM del host o NVMe y se transmite por UVA de copia cero, de modo que los pesos activos residentes en GPU suman 18,55 GiB. El runtime wv-serve incorpora decodificación especulativa con DFlash2 SWZ4 más MTP de 1 capa, con 7,944 tokens borrador por ronda y 4,271 tokens aceptados por ronda según los datos del autor.

## Capacidades

- Generación de texto y conversación multi-turno con ventana de contexto de hasta 128k tokens.
- Razonamiento matemático avanzado: 29/30 en MathArena/aime_2025 con reasoning_effort xhigh.
- Generación y comprensión de código en múltiples lenguajes (Rust, C++, TypeScript, JavaScript, SQL, Go), con auditoría OOD publicada.
- Capacidades multimodales de visión: la torre de visión de 27 bloques se conserva cuantizada en SWZ8 y se ha verificado con una prueba de humo VQA (100 tokens visuales, logits finitos, respuestas coherentes).
- Soporte multilingüe: evaluado en chino, japonés, alemán, español y francés en la auditoría OOD, aunque la lista oficial de idiomas no está documentada.
- Tool calling y JSON estructurado: dominio json_toolcall incluido en la auditoría OOD con KLD de 0,0753.
- Decodificación especulativa integrada mediante DFlash2 SWZ4 y MTP de 1 capa, con hasta 372,4 tok/s en B=1 en Blackwell.
- Modo de razonamiento configurable (reasoning_effort, incluido xhigh) a través de wv-serve.

## Casos de uso

- Inferencia de un MoE de ~57B en GPU de 24 GB: el modelo permite ejecutar el modelo base completo con 18,55 GiB de VRAM activa en tarjetas como RTX 4090, RTX 5090 o RTX PRO 6000 Blackwell, manteniendo la tabla PLE en RAM del host; es adecuado cuando el presupuesto de VRAM es la restricción principal y se acepta una penalización medida de KLD de 0,048.
- Razonamiento matemático de alto nivel: con reasoning_effort xhigh y contexto de 128k, el modelo obtiene 29/30 en AIME 2025, por lo que sirve para resolución de problemas de competición, verificación de demostraciones y generación de soluciones paso a paso en entornos de investigación.
- Asistente de código en producción: la auditoría OOD en Rust, C++, TypeScript, SQL y Go con KLD entre 0,0154 y 0,0508 respalda su uso en pipelines de revisión de código, generación de tests y migraciones, integrándolo mediante tool calling y salida JSON.
- Agentes multi-paso con tool calling: el dominio json_toolcall auditado y el soporte de reasoning_effort permiten construir agentes que encadenan llamadas a herramientas, con contexto largo para mantener el estado de la tarea.
- Atención al cliente multilingüe: la ventana de 128k tokens y el rendimiento en chino, japonés, alemán, español y francés permiten gestionar conversaciones multi-turno con historial extenso y documentación adjunta.
- Análisis de documentos e imágenes (VQA): la torre de visión cuantizada en SWZ8 hace posible preguntas y respuestas sobre imágenes junto con texto, útil en extracción de información de capturas, formularios o diagramas.
- Despliegue en servidores con RAM limitada: la opción de mantener la tabla PLE en NVMe con O_DIRECT y un anillo LRU de menos de 1 GiB permite servir el modelo en máquinas con poca RAM del host, a costa de latencia adicional en la carga de embeddings.

## Benchmarks y rendimiento

Evaluación ciega en cuatro dominios frente a logits del modelo en BF16 puro (49.120 tokens puntuados):

| Modelo / tier | VRAM | KLD | Top-1 | wt2_test | c4_val | math | code |
|---|---:|---:|---:|---:|---:|---:|---:|
| ISTA IQ3_S (Q8_0) | 16,31 GiB | 0,08979 | 89,26% | 0,1148 | 0,0739 | 0,0869 | 0,0745 |
| RadixArk NVFP4 (FP8) | 25,32 GiB | 0,07762 | 90,24% | 0,1012 | 0,0649 | 0,0716 | 0,0618 |
| EXL3 3,65bpw | 16,69 GiB | 0,05524 | 91,47% | 0,0710 | 0,0461 | 0,0554 | 0,0419 |
| Unsloth UD-Q3_K_XL (IQ4_NL) | 18,87 GiB | 0,05116 | 91,54% | 0,0675 | 0,0431 | 0,0480 | 0,0376 |
| Weave 3,95bpw (Q4_0) | 18,55 GiB | 0,05063 | 92,05% | — | — | — | — |
| Unsloth UD-Q3_K_XL (Q8_0) | 18,87 GiB | 0,04952 | 91,77% | 0,0662 | 0,0417 | 0,0465 | 0,0347 |
| Weave 3,95bpw (Q8_0) | 18,55 GiB | 0,04823 | 92,27% | 0,0615 | 0,0388 | 0,0500 | 0,0388 |
| EXL3 4,17bpw | 18,83 GiB | 0,04083 | 92,46% | 0,0519 | 0,0338 | 0,0439 | 0,0296 |

Auditoría OOD multilingüe, código y JSON (32.744 tokens, seis dominios sin fuga):

| Modelo / tier | OOD KLD | Top-1 | zh | ja/de/es/fr | Rust | C++ | TS/SQL | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (Q8_0) | 0,06917 | 91,19% | 0,1200 | 0,0714 | 0,0508 | 0,0289 | 0,0154 | 0,0753 |
| Weave 2,87bpw (Q8_0) | 0,17400 | 86,46% | 0,3419 | 0,1812 | 0,1175 | 0,0739 | 0,0415 | 0,1128 |
| Weave 2,32bpw (Q4_0) | 0,23252 | 84,03% | 0,4148 | 0,2953 | 0,1516 | 0,0931 | 0,0612 | 0,1339 |

AIME 2025 completo (30 problemas, reasoning_effort xhigh, B=30):

| Modelo / tier | Puntuación | Precisión | AIME I | AIME II | Tokens medio / máx | Tiempo (B=30) | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| Weave 3,95bpw (128k) | 29/30 | 96,67% | 14/15 | 15/15 | 13.246 / 130.048 | 12m 19s | 537,6 |
| Weave 2,87bpw (128k) | 28/30 | 93,33% | 14/15 | 14/15 | 15.874 / 117.926 | 19m 35s | 405,4 |
| Weave 2,32bpw (180k) | 27/30 | 90,00% | 13/15 | 14/15 | 20.865 / 184.320 | 16m 32s | 630,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: 18,55 GiB de pesos activos residentes en GPU para el tier 3,95bpw; 16,31 GiB para el tier de 2,87bpw (en A100-80GB) y 2,32bpw en RTX PRO 6000 Blackwell.
- GPU recomendadas: RTX PRO 6000 Blackwell (evaluación principal de 3,95bpw y 2,32bpw), A100-80GB (evaluación de 2,87bpw). El requisito declarado es "24 GB+ de VRAM".
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas de 24 GB (RTX 4090, RTX 5090, RTX PRO 6000) siempre que se disponga de RAM del host suficiente para la tabla PLE (~20,3 GiB en Q8_0 o ~10,1 GiB en Q4_0) o almacenamiento NVMe con O_DIRECT.
- Opciones de despliegue: runtime propio wv-serve v1.5.12+ (wv_runtime), con Paged KV en q8 y decodificación especulativa DFlash2 SWZ4 + MTP. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato de cuantización.
- Latencia y throughput: en B=1 sobre Blackwell, 179,3 tok/s en greedy puro, 345,4 tok/s con MTP K=3 (AL=2,93), 372,4 tok/s con MTP K=4 (AL=3,36) y 368,0 tok/s con MTP K=5 (AL=3,59). En AIME con B=30, 537,6 tok/s para 3,95bpw y 630,9 tok/s para 2,32bpw.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD (4 dominios) | Top-1 | VRAM activa | Licencia |
|---|---|---|---:|---:|---:|---|
| Weave 3,95bpw (Q8_0) | 56,82B totales / 3B activos | 128k | 0,04823 | 92,27% | 18,55 GiB | Apache 2.0 |
| Unsloth UD-Q3_K_XL (Q8_0) | 56,82B totales / 3B activos | no disponible | 0,04952 | 91,77% | 18,87 GiB | Apache 2.0 |
| EXL3 4,17bpw | 56,82B totales / 3B activos | no disponible | 0,04083 | 92,46% | 18,83 GiB | Apache 2.0 |
| EXL3 3,65bpw | 56,82B totales / 3B activos | no disponible | 0,05524 | 91,47% | 16,69 GiB | Apache 2.0 |
| RadixArk NVFP4 (FP8) | 56,82B totales / 3B activos | no disponible | 0,07762 | 90,24% | 25,32 GiB | Apache 2.0 |

La comparativa se ha extraído de la propia model card; no se dispone de datos independientes para otros modelos de la misma categoría fuera de los tiers listados.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KLD de 0,04823 en dominios internos y 0,06917 en OOD; el rendimiento en chino (KLD 0,1200) y JSON (0,0753) es notablemente peor que en TS/SQL (0,0154) o C++ (0,0289).
- El formato Weave WV-v6.6 es propietario y requiere el runtime wv-serve v1.5.12+; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y el ecosistema de herramientas.
- La tabla PLE de 20,5B debe residir en RAM del host (~20,3 GiB en Q8_0) o en NVMe con O_DIRECT; en entornos con poca RAM la latencia puede degradarse.
- Riesgo de alucinación no cuantificado en la model card; los benchmarks publicados son del autor y no han sido verificados de forma independiente.
- El modelo es una cuantización del base Qwen4-35B-A3B: hereda sus sesgos y limitaciones, que no se documentan en la ficha.
- La lista oficial de idiomas soportados no está disponible; la evaluación multilingüe se limita a zh, ja, de, es y fr.
- Licencia Apache 2.0 en el modelo base y en la cuantización; no se indican restricciones adicionales de uso comercial, pero conviene revisar los términos del modelo base Qwen/Qwen4-35B-A3B.
- El repositorio tiene 42,7 GB y 107 descargas en el momento de la consulta; el soporte de la comunidad y la madurez del runtime son limitados.

## Enlaces

- Hugging Face (cuantización): https://huggingface.co/Grawnch/Qwen4-35B-A3B-3.95bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Logits de referencia BF16: https://huggingface.co/Grawnch/Qwen4-35B-A3B-BF16-Reference-Logits
