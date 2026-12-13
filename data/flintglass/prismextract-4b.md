# flintglass/PrismExtract-4B

## Resumen

PrismExtract-4B es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-4B, desarrollado por Flintglass Labs, especializado en extracción de datos estructurados: generar JSON anidado que cumple un esquema (JSON-Schema) estricto e invariantes matemáticos entre campos. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para despliegues en el borde (edge-ai), donde el coste y la latencia importan más que la capacidad generalista.

El ajuste se realizó con LoRA de rango 64 sobre todas las capas lineales, fusionado posteriormente en BF16 limpio, y se entrenó exclusivamente con el corpus sintético propio flintglass/PrismExtract-Hard-Corpus (3.547 documentos de entrenamiento, 300 de validación). No se usaron datos de terceros con restricciones, lo que permite una trazabilidad completa de la procedencia.

Su relevancia radica en que demuestra que un modelo de 4.205 millones de parámetros puede alcanzar una validez de esquema del 100% y una coincidencia exacta superior al 92% en documentos con esquemas no vistos, reduciendo además un 19,8% el número de tokens generados respecto al modelo base. Es, por tanto, una opción práctica para pipelines de extracción en producción con requisitos estrictos de formato y coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, familia qwen3_5_text) |
| Parametros totales | 4.205.751.296 (4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos originales); GGUF Q4_K_M, Q5_K_M, Q8_0 (repo separado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF en flintglass/PrismExtract-4B-GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4,2 mil millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA de rango 64 en todas las capas lineales, que después se fusionó en pesos BF16 limpios, sin cuantización intermedia. El entrenamiento utilizó exclusivamente el split de entrenamiento de flintglass/PrismExtract-Hard-Corpus: 3.547 documentos sintéticos con esquemas JSON anidados estrictos e invariantes matemáticos entre campos (cross-field math invariants). El corpus es 100% sintético y Apache-2.0, generado con un pipeline propio de pesos abiertos.

La selección del checkpoint se hizo estrictamente sobre el conjunto de validación (300 documentos), eligiendo la época 1, donde la coincidencia exacta pasó del 77,67% al 98,33%. La evaluación final se realizó con decodificación greedy idéntica para base y modelo ajustado (temperature=0.0, max_tokens=1200, enable_thinking=False), usando validadores deterministas de esquema, invariantes matemáticos y canonicalización. No se mencionan en la información disponible detalles sobre RLHF, DPO ni innovaciones de atención o decodificación especulativa.

## Capacidades

- Generación de JSON anidado que cumple esquemas JSON-Schema estrictos, con validez de esquema del 100% en el conjunto de prueba.
- Cumplimiento de invariantes matemáticos entre campos (por ejemplo, totales que deben cuadrar con sumas parciales).
- Extracción de información estructurada a partir de documentos, con canonicalización de la salida.
- Generación de texto conversacional heredada del modelo base Qwen3.5-4B.
- Soporte de modo sin razonamiento explícito (enable_thinking=False) para minimizar tokens de salida.
- Capacidad multilingüe limitada: la model card declara únicamente inglés (en).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Extracción de datos de facturas y albaranes: el modelo genera JSON anidado con líneas de detalle, subtotales e impuestos, verificando invariantes matemáticos entre campos; su validez de esquema del 100% lo hace apto para ingesta automática sin corrección manual.
- Procesamiento de formularios en el borde: con cuantización GGUF Q4_K_M o Q5_K_M puede ejecutarse en dispositivos con recursos limitados, extrayendo campos estructurados de documentos localmente sin enviar datos a la nube.
- Enriquecimiento de catálogos de producto: a partir de descripciones textuales genera fichas JSON con atributos anidados (dimensiones, materiales, variantes) siguiendo un esquema fijo, reduciendo el coste por documento gracias a su menor número medio de tokens de salida (225,1 frente a 280,6 del base).
- Normalización de registros médicos o administrativos: extrae entidades y relaciones a un esquema canónico, con validación determinista posterior en el pipeline; el modo sin etiquetas think evita latencia adicional.
- Generación de payloads para APIs: produce cuerpos JSON válidos contra el esquema OpenAPI de un servicio, lo que permite usarlo como paso previo a llamadas automatizadas en integraciones ligeras.
- Preprocesado en pipelines de datos a gran escala: al ser Apache-2.0 y de 4,2 B, puede desplegarse en clústeres de GPUs modestas para procesar lotes de documentos con vLLM o llama.cpp, con throughput alto y coste contenido.
- Anonimización y reestructuración de logs: convierte texto libre en registros estructurados con campos tipados, útil para sistemas de observabilidad que exigen esquemas rígidos.

## Benchmarks y rendimiento

Resultados verificados en PrismExtract-Hard (n = 700 documentos con esquema JSON anidado, 95% de esquemas no vistos), decodificación greedy idéntica:

| Modelo | Exact Match global | EM esquemas no vistos | Esquema válido | Invariante matemático válido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.5-4B (base) | 92,14% | 92,18% | 100,00% | 100,00% | 280,6 |
| flintglass/PrismExtract-4B | 92,57% | 92,33% | 100,00% | 100,00% | 225,1 |
| Delta frente al base | +0,43 pts | +0,15 pts | 0,00 pts | 0,00 pts | -55,5 (-19,8%) |

Referencias del leaderboard PrismBench-Hard (n = 700, según leaderboard.json del autor):

| Modelo de referencia | EM global | EM esquemas no vistos | Esquema válido | Invariante matemático válido |
|---|---:|---:|---:|---:|
| Qwen3.6-35B-A3B | 99,00% | 99,25% | 100,00% | 100,00% |
| Qwen3.8-27B (base) | 97,71% | 98,35% | 100,00% | 100,00% |
| Gemma-4-26B-A4B-IT | 97,29% | 97,59% | 100,00% | 100,00% |
| Gemma-4-31B-IT | 96,86% | 97,59% | 100,00% | 100,00% |
| GPT-OSS-20B (base) | 96,14% | 96,39% | 100,00% | 100,00% |
| GPT-OSS-120B | 96,00% | 96,24% | 100,00% | 100,00% |
| DeepSeek-V4.1-Flash | 95,14% | 95,79% | 98,57% | 98,57% |
| Qwen3.5-9B (base) | 92,29% | 92,03% | 100,00% | 100,00% |
| Qwen3-Coder-30B-A3B | 90,57% | 90,83% | 99,86% | 99,86% |
| DeepSeek-V3.2 | 90,43% | 90,83% | 100,00% | 100,00% |
| Mistral-Small-2603 (24B) | 90,43% | 90,68% | 98,29% | 98,29% |
| Llama-3.3-70B-Instruct | 87,71% | 88,12% | 96,43% | 96,29% |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 10-12 GB.
- Cuantización GGUF Q8_0: en torno a 4,5 GB; Q5_K_M: en torno a 3 GB; Q4_K_M: en torno a 2,5 GB (estimaciones a partir del tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia con vLLM o TGI; RTX 4090 o RTX 3090 para BF16 en una sola tarjeta; GPUs consumer de 8 GB o menos con cuantización Q4_K_M o Q5_K_M.
- Cabe en GPU consumer: sí, con cuantización GGUF en tarjetas de 8 GB (RTX 3060 Ti, RTX 4060) y en BF16 en tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp y Ollama con los GGUF del repo flintglass/PrismExtract-4B-GGUF; vLLM y TGI con los pesos safetensors en BF16; transformers para integración directa.
- Latencia y throughput estimados: no disponibles. El dato de 225,1 tokens medios de salida frente a 280,6 del base implica una reducción del 19,8% en coste de decodificación por documento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | EM global (PrismExtract-Hard) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/PrismExtract-4B | 4,2 B | no disponible | 92,57% | Apache-2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3.5-4B (base) | 4,2 B | no disponible | 92,14% | Apache-2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9 B | no disponible | 92,29% | no disponible | Hugging Face (referencia del leaderboard) |
| GPT-OSS-20B (base) | 20 B | no disponible | 96,14% | no disponible | Hugging Face (referencia del leaderboard) |
| Llama-3.3-70B-Instruct | 70 B | no disponible | 87,71% | no disponible | Hugging Face (referencia del leaderboard) |

Frente al modelo base, la mejora en exactitud es modesta (+0,43 puntos), pero la reducción de tokens de salida (-19,8%) y la validez de esquema del 100% son las ventajas prácticas. Modelos mucho mayores como GPT-OSS-20B superan en exactitud al modelo, pero a un coste de inferencia muy superior; Llama-3.3-70B-Instruct queda por debajo en esta tarea específica pese a su tamaño.

## Limitaciones y advertencias

- El corpus de entrenamiento y prueba es 100% sintético y comparte el mismo pipeline de generación; el 95% de esquemas no vistos en hard_test procede de esa misma distribución, por lo que el rendimiento en documentos reales puede ser inferior.
- La model card solo declara inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- La longitud de contexto no está documentada; los documentos de entrenamiento no indican su tamaño máximo, lo que limita la planificación de cargas con entradas largas.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no debe asumirse que las hereda del base.
- La mejora frente al modelo base es pequeña en exactitud; el valor diferencial está en la reducción de tokens y en la validez de esquema, no en una ganancia grande de precisión.
- Riesgo de alucinación en campos no presentes en el documento de entrada: el modelo puede rellenar valores plausibles que cumplan el esquema pero no estén respaldados por el texto.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías; conviene validar la salida con un validador de esquema determinista en producción.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismExtract-4B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismExtract-4B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismExtract-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
