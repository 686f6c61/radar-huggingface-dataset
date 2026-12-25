# IMLIULIAN/zeromem-core-4b

## Resumen

ZeroMem-Core-4B es un modelo especializado derivado de Qwen/Qwen3.5-4B, desarrollado por IMLIULIAN y publicado bajo licencia Apache-2.0. No es un modelo de propósito general: se ha ajustado mediante PEFT LoRA (r=32, alpha=64) con SFT y alineación por preferencias para dos tareas concretas dentro de un pipeline local de memoria para IA: extracción estructurada de hechos atómicos en JSON y admisión/revisión de hechos candidatos antes de su escritura en la base de memoria.

El problema que resuelve es el de la memoria persistente en asistentes y agentes locales. El modelo base Qwen3.5-4B-Memory-V2 presentaba deriva de idioma (hechos en chino convertidos a inglés) e inflación de índice de 2,2×; ZeroMem-Core-4B corrige ambos defectos y mantiene compatibilidad total con el protocolo JSON de doble tarea. Su relevancia actual radica en que permite construir capas de memoria local con coste cero en la nube: extracción y admisión se ejecutan en un modelo de 4B cuantizado, reduciendo el contexto inyectado en hasta un 96,6 % frente a contexto completo.

El repositorio ocupa 7,4 GB e incluye pesos en safetensors y GGUF (con cuantización imatrix), además de adaptadores LoRA. Los idiomas declarados son chino e inglés, y está orientado a generación de texto conversacional con salida estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B con ajuste PEFT LoRA (r=32, alpha=64) y SFT + alineación por preferencias (no disponible el detalle interno de la arquitectura base) |
| Parametros totales | no disponible (el alcance del recuento de parámetros del repo no está verificado; no se infiere tamaño de pesos a partir de él) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con Q4_K_M (imatrix) y Q8_0; safetensors para los pesos sin cuantizar |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

ZeroMem-Core-4B parte de Qwen/Qwen3.5-4B y se ajusta con PEFT LoRA de rango 32 y alpha 64. El entrenamiento combina SFT y alineación por preferencias, orientado a dos tareas específicas del pipeline de memoria: (1) extracción de hechos atómicos respetando el idioma de origen, con cumplimiento estricto de esquema JSON, identificadores de evidencia a nivel de segmento (s0, s1, ...) y separación entre fecha de registro y fecha efectiva; y (2) auditoría de hechos candidatos contra los segmentos de evidencia originales, con veredictos por slot (pass, revise, drop, hold) y sustituciones mínimas fieles para errores definidos.

El ajuste está pensado para ser un sustituto directo (drop-in) compatible con el protocolo JSON de doble tarea de Qwen3.5-4B-Memory-V2. La cuantización GGUF emplea imatrix, y la model card reporta que la variante Q4_K_M imatrix conserva la precisión de la versión Q8_0 en la suite de validación de admisión (99,1 % de precisión por slot en 109 slots), con latencias medias de extracción de 6,92 s (Q4_K_M) y 7,91 s (Q8_0) y de admisión de 2,31 s en Q8_0.

## Capacidades

- Generación de texto con salida estructurada JSON estricta (cumplimiento de esquema por encima del 96 % en extracción y 100 % en admisión según la model card).
- Extracción de hechos atómicos anclados a evidencia, con identificadores de segmento y separación de fechas de registro y fecha efectiva.
- Auditoría y admisión de hechos candidatos con veredictos por slot: pass, revise, drop y hold.
- Mantenimiento del idioma de origen en la extracción (96,75 % de cumplimiento en la evaluación de 324 casos, frente al 80,49 % de Memory-V2).
- Verificación de hechos contra segmentos de evidencia originales, con detección de errores (97,96 % de interceptación de casos non-pass en dev_v4).
- Soporte de tool calling o function calling: no disponible (la model card no lo declara; sí menciona integración MCP a través de la capa ZeroMem).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada del modelo; la orquestación multi-paso reside en la capa ZeroMem (extracción + admisión + guard determinista + supersesión con puerta).
- Capacidades multilingües limitadas a chino e inglés.
- Modo thinking / visión / audio: no disponible (no se declara).

## Casos de uso

- Memoria persistente para asistentes locales: el modelo extrae hechos atómicos concisos de las conversaciones y los admite antes de escribirlos en una base de memoria, lo que en el benchmark de 51.947 caracteres redujo el contexto inyectado medio de 1.919,6 a 1.436,0 caracteres (-25,2 %) y los tokens de entrada medios de 1.720,2 a 1.429,8.
- Agentes con memoria a largo plazo vía MCP: la capa ZeroMem expone el modelo como servidor MCP (CLI/SDK/Workbench en Python, sin dependencias), de modo que un agente puede consultar y escribir hechos sin llamar a APIs en la nube.
- Deduplicación y control de supersesión de hechos: la tarea de admisión decide qué hechos nuevos sustituyen a los antiguos (revise/drop) frente a los que se conservan (pass/hold), evitando memorias contradictorias.
- Extracción de hechos para RAG estructurado: convertir documentos largos en registros JSON con identificadores de evidencia permite construir índices de hechos en lugar de índices de fragmentos, con 27.617 caracteres indexados frente a 114.185 del modelo anterior (-75,8 %) en el mismo corpus.
- Auditoría de calidad de memorias existentes: ejecutar la tarea de admisión sobre hechos ya almacenados para detectar valores o fechas erróneas y proponer sustituciones mínimas fieles (97,73 % de tasa exacta en revise en dev_v4).
- Despliegue en dispositivos sin conexión: con cuantización GGUF Q4_K_M imatrix y 4B de tamaño base, el modelo cabe en equipos de consumo (probado vía Ollama con 104,4 tok/s en Q4_K_M), lo que permite pipelines de memoria con coste de nube cero.
- Filtrado previo de contexto para preguntas y respuestas: inyectar solo hechos destilados en lugar de fragmentos crudos redujo los tokens de entrada en un 96,6 % respecto al contexto completo (31.720 tokens) manteniendo una precisión objetivo de 11/12 (91,7 %) en el benchmark de 12 preguntas.

## Benchmarks y rendimiento

Evaluación de 324 casos (dev_v4: 123 de extracción y 201 de admisión, JSON sin restricciones):

| Metrica | Qwen3.5-4B-Memory-V2 | ZeroMem-Core-4B | Delta |
|---|---|---|---|
| Extracción · tasa de esquema válido | 96,75 % | 96,75 % | — |
| Extracción · cumplimiento de mismo idioma | 80,49 % | 96,75 % | +16,26 pp |
| Extracción · recall de hechos gold | 0,3534 | 0,4972 | +40,7 % rel. |
| Extracción · Token F1 / Evidence F1 | 0,3389 / 0,5606 | 0,4122 / 0,5925 | +7,33 / +3,19 pp |
| Extracción · evidencia alucinada / fugas de fecha | 0 / 0 | 0 / 0 | limpio |
| Admisión · esquema válido / lote exacto | 96,52 % / 80,60 % | 100,0 % / 94,53 % | +13,93 pp |
| Admisión · precisión por slot | 94,00 % | 98,47 % | +4,47 pp |
| Admisión · interceptación de errores (non-pass) | 80,00 % (80/100) | 97,96 % (96/98) | +17,96 pp |
| Admisión · revise exacto | 77,78 % | 97,73 % | +19,95 pp |
| Admisión · retención de pass limpios | 96,43 % | 98,71 % | +2,28 pp |

Benchmark extremo a extremo en ZeroMem (L3-FIX, 71 documentos / 51.947 caracteres × 12 preguntas; QA con deepseek-flash y juez independiente sobre toda la BD):

| Metrica | Memory-V2 (L3-FIX) | ZeroMem-Core-4B (L3-FIX) | Memory-V2 (L3-FIX-FO) | ZeroMem-Core-4B (L3-FIX-FO) |
|---|---|---|---|---|
| Proporción de hechos en chino | 22,3 % (82/368) | 100,0 % (300/300) | misma BD | misma BD |
| Caracteres indexados (frente a 51.947 de origen) | 114.185 (219,8 %) | 27.617 (53,2 %, -75,8 %) | misma BD | misma BD |
| Caracteres medios por hecho destilado | 310,3 | 92,1 | misma BD | misma BD |
| Tasa de defecto en reglas deterministas | 0,00 % (0/368) | 0,00 % (0/300) | 0,00 % | 0,00 % |
| Tasa de error combinada (regla ∪ juez) | 6,79 % (25/368) | 5,00 % (15/300) | 6,79 % | 5,00 % |
| Errores de valor/fecha / hechos sin anclaje | 2 / 14 | 0 / 5 | 2 / 14 | 0 / 5 |
| Precisión objetiva en 12 preguntas | 11/12 (91,7 %) | 11/12 (91,7 %) | 11/12 (91,7 %) | 11/12 (91,7 %) |
| Contexto inyectado medio (caracteres) | 1.919,6 | 1.436,0 (-25,2 %) | 1.407,1 | 859,8 (-38,9 %) |
| Tokens de entrada medios (12Q / 11 pasos) | 1.720,2 / 1.499,5 | 1.429,8 / 1.427,1 | 1.349,3 / 1.233,3 | 1.090,0 / 1.095,1 |
| Reducción de tokens vs. contexto completo (31.720) | -94,6 % | -95,5 % | -95,7 % | -96,6 % |
| Fugas de secretos en BD / nube | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |

Suite de validación de 50 casos (val_benchmark_50.jsonl, 30 casos de admisión / 109 slots) y holdout ciego de 158 casos de admisión:

| Metrica | V2 (Q4_K_M) | V2 (Q8_0) | Core-4B (imatrix Q4_K_M) | Core-4B (Q8_0) |
|---|---|---|---|---|
| val_50 · admisión schema válido | 96,7 % | 100,0 % | 100,0 % | 100,0 % |
| val_50 · precisión por slot | 93,6 % | 97,3 % | 99,1 % (108/109) | 99,1 % (108/109) |
| val_50 · interceptación de errores (revise) | 71,4 % (15/21) | 90,5 % (19/21) | 100,0 % (21/21) | 100,0 % (21/21) |
| val_50 · retención de pass limpios | 98,9 % | 98,9 % | 98,9 % (87/88) | 98,9 % (87/88) |
| val_50 · latencia media extracción / admisión | 11,64 s / 2,98 s | 13,55 s / 3,79 s | 6,92 s / — | 7,91 s / 2,31 s |
| Holdout ciego de 158 casos · interceptación | — | — | 89,83 % (53/59) | 89,83 % (53/59) |
| Suite sintética pública de 8 casos (verify_ollama.py) | — | — | 8/8 PASS (104,4 tok/s) | 8/8 PASS (67,8 tok/s) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 7,4 GB e incluye safetensors y varias cuantizaciones GGUF; el tamaño exacto de cada artefacto no se detalla en la información proporcionada.
- GPU recomendadas: no disponible. El modelo base es de 4B y se ha probado íntegramente en local, pero la model card no enumera GPU concretas (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: sí, según la evidencia de ejecución local vía Ollama en la suite verify_ollama.py (8/8 PASS a 104,4 tok/s en Q4_K_M imatrix y 67,8 tok/s en Q8_0). No se especifica el hardware usado.
- Opciones de despliegue: Ollama (verificado con verify_ollama.py), GGUF cuantizado (Q4_K_M imatrix, Q8_0), safetensors con adaptadores LoRA, y la capa ZeroMem (CLI/SDK/MCP/Desktop Workbench en Python).
- Latencia y throughput estimados: 104,4 tok/s en Q4_K_M y 67,8 tok/s en Q8_0 (suite de 8 casos sintéticos en Ollama); latencia media de extracción de 6,92 s (Q4_K_M) y 7,91 s (Q8_0), y de admisión de 2,31 s (Q8_0) en la suite val_50.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZeroMem-Core-4B | no disponible (base Qwen3.5-4B) | no disponible | Recall de hechos gold 0,4972; precisión Admisión 98,47 %; interceptación non-pass 97,96 % | Apache-2.0 | Hugging Face (21 descargas, 0 likes) |
| Qwen3.5-4B-Memory-V2 | no disponible | no disponible | Recall de hechos gold 0,3534; precisión Admisión 94,00 %; interceptación non-pass 80,00 % | no disponible | referenciado en la model card |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible en la información proporcionada | no disponible (el derivado es Apache-2.0) | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de la misma categoría (extracción y verificación de hechos con salida JSON estructurada en tamaño 4B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible (no se documentan sesgos específicos en la model card).
- Riesgo de alucinación: en la extracción se reportan 0 evidencias alucinadas y 0 fugas de fecha en dev_v4, pero en el benchmark extremo a extremo persisten 5 hechos sin anclaje (frente a 14 del modelo anterior), por lo que conviene mantener un guard determinista posterior.
- Limitaciones de idioma: solo chino e inglés. Cualquier uso en castellano u otros idiomas no está soportado según los metadatos.
- Limitaciones de contexto: la longitud de contexto no está publicada; el modelo está orientado a extracción y auditoría de segmentos, no a documentos largos de una sola pasada.
- Restricciones de licencia: Apache-2.0 permiten uso comercial del modelo. No obstante, el plugin asociado @imliulian/dsh-zeromem se distribuye bajo AGPL-3.0, lo que impone obligaciones de apertura si se integra en productos de red; la capa ZeroMem es Apache-2.0.
- Compromiso documentado de destilación: la redacción concisa en chino provocó que, en una nota de reversión de arquitectura (sig_05), el texto destilado no contuviera las palabras clave de la pre-verificación de supersesión, con 0 aristas de supersesión (0 falsos positivos) y Top-1 hit de 9/10 frente a 10/10; Recall@6 y la precisión objetiva (11/12) se mantuvieron.
- El alcance del recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.
- Los benchmarks reportados (dev_v4, val_50, holdout de 158 casos, L3-FIX) son evaluaciones internas del autor, no resultados de terceros; el QA y el juez del benchmark extremo a extremo usan deepseek-flash.
- El modelo está especializado en dos tareas concretas; no debe esperarse rendimiento de propósito general comparable al de Qwen3.5-4B en otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IMLIULIAN/zeromem-core-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Motor de memoria ZeroMem (零忆), CLI/SDK/MCP/Workbench, Apache-2.0: https://github.com/IMLIULIAN/zeromem
- Plugin nativo de DeepSeek Harness, AGPL-3.0: https://github.com/IMLIULIAN/dsh-zeromem
- Referencia arXiv citada en las etiquetas (arXiv:2607.29377): no disponible el enlace verificado en la información proporcionada.
