# ggufvault/Carbon-X-i1-GGUF

## Resumen

Carbon-X es un modelo de lenguaje especializado en genómica y biología computacional desarrollado por HuggingFaceBio, orientado a tareas como la predicción de efectos de variantes (variant-effect prediction), comprensión de secuencias de ADN y clasificación de elementos reguladores. El modelo parte de la arquitectura Qwen3ForCausalLM con 14.820 millones de parámetros y una ventana de contexto de 40.960 tokens, lo que le permite procesar secuencias genómicas extensas y mantener conversaciones multi-turno con contexto técnico.

La ficha que nos ocupa, `ggufvault/Carbon-X-i1-GGUF`, es una versión cuantizada en formato GGUF publicada por ggufvault mediante cuantización IQ4_XS (con protección de tensores de salida y embeddings en Q8_0), calibrada con el corpus híbrido `bartowski_v6` que combina chat, tool calling, código y cadenas de razonamiento. Esta distribución está pensada para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

Su relevancia actual radica en que permite desplegar un modelo de 14,82B parámetros especializado en biología con una huella de memoria reducida (repo de 8,9 GB), facilitando su uso en entornos de investigación sin acceso a infraestructura de gran escala. La licencia Apache 2.0 elimina restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal, familia Qwen3) |
| Parametros totales | 14.820.046.720 (14,82B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | IQ4_XS (este repo); Q8_0, Q6_K, Q5_K_M, Q4_K_M en repo separado ggufvault/Carbon-X-GGUF |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

Carbon-X hereda la arquitectura Qwen3ForCausalLM, un transformer causal denso de 14,82B parámetros derivado de Qwen/Qwen3-14B. La ventana de contexto de 40.960 tokens está orientada a secuencias genómicas largas y conversaciones técnicas. El modelo base fue adaptado y afinado por HuggingFaceBio para tareas de genómica: predicción de efectos de variantes (SNV y complejas), comprensión de ADN (GenomeQA), predicción de siguiente base (NextBase / FrontierVEP) y clasificación de elementos funcionales (enhancers, promotores, sitios de splicing, marcas de histonas, motivos).

La cuantización presente en este repo emplea cuantización no lineal compacta IQ* con protección de tensores de salida/embeddings en Q8_0 (perfil `kaggle_27b_q8`), calibrada con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: Chat + Tool + Code + CoT). La composición de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, lo que busca preservar calidad en chat multi-turno, function calling, matemáticas con razonamiento y código. No se detallan en la información disponible datos sobre tokens de entrenamiento del modelo base, ni sobre uso de RLHF/DPO o innovaciones técnicas específicas adicionales.

## Capacidades

- Generación de texto y razonamiento conversacional en inglés con plantilla ChatML (compatible con modo thinking mediante etiquetas think).
- Predicción de efectos de variantes genéticas (SNV y variantes complejas).
- Comprensión de secuencias de ADN y clasificación de elementos funcionales (enhancer/promoter, splice sites, motivos, sitios de unión de factores de transcripción, marcas de histonas).
- Soporte de tool calling / function calling mediante formato `<tool_call>` en la plantilla Jinja2.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI (compatible con `--jinja`).
- Capacidad de conversación multi-turno con contexto de hasta 40.960 tokens, útil para mantener historial de análisis genómicos.
- Parámetros de muestreo por defecto: temperature=0.6, top_p=0.95, top_k=20.

## Casos de uso

- Predicción de efectos de variantes en investigación genética: el modelo puede evaluar variantes de un solo nucleótido (SNV) y complejas sobre secuencias de ADN de hasta 40K tokens, sirviendo como herramienta de triaje en pipelines de análisis genómico.
- Comprensión de secuencias de ADN y clasificación de elementos reguladores: clasificar enhancers frente a promotores, motivos, sitios de splicing y sitios de unión de factores de transcripción integrando el modelo en flujos bioinformáticos.
- Predicción de la siguiente base en secuencias genómicas (NextBase / FrontierVEP): útil para modelos de lenguaje genómico en tareas de continuación de secuencia.
- Asistente conversacional para bioinformáticos: mediante chat multi-turno con 40K tokens de contexto, el modelo puede asistir en la interpretación de resultados de variantes manteniendo el historial técnico.
- Integración en agentes con tool calling: el soporte de function calling permite conectar el modelo con APIs de bases de datos genómicas (por ejemplo, consultas a ensamblados de referencia o anotaciones), encadenando pasos de razonamiento.
- Despliegue local en estaciones de trabajo de laboratorios: al estar en GGUF IQ4_XS (repo de 8,9 GB), se puede ejecutar con llama.cpp u Ollama en equipos con GPU consumer, sin necesidad de infraestructura en la nube.
- Filtro previo en pipelines de anotación clínica: usar el modelo como primera capa de scoring de variantes antes de validación experimental, reduciendo el volumen a revisar manualmente.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base `HuggingFaceBio/Carbon-X` (referencia pre-cuantización, copiados de su model card), evaluados en modo "No reasoning":

| Tarea | Benchmark | Carbon-X (No reasoning) | GPT-6.1 Sol (Max) | Opus 5.5 (Max) | Gemini 4 Argon (Low) | GLM-5.3 (Low) | Kimi K3 (Low) | DeepSeek V4.1 Flash (Low) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Coding variant effects | BioReason Coding | **74,9** | 71,0 | 70,3 | 6,5 | 52,1 | 53,9 | 51,4 |
| Complex variant effects | BioReason Non-SNV | 85,1 | 91,7 | **94,8** | 90,3 | 60,1 | 65,3 | 55,9 |
| DNA understanding | GenomeQA | 63,6 | **67,2** | 62,2 | 63,1 | 44,6 | 52,0 | 49,7 |
| DNA prediction | NextBase | **39,4** | 32,9 | 1,1 | 31,2 | 9,7 | 30,6 | 27,2 |
| Single-base variant effects | FrontierVEP | 70,4 | 74,9 | **76,2** | 58,0 | 32,7 | 50,1 | 51,3 |
| **Media** | | 66,7 | **67,5** | 60,9 | 49,8 | 39,8 | 50,4 | 47,1 |

| Tarea | Precision |
|---|---:|
| Enhancer vs. promoter | 70,0 |
| Splice sites | 29,8 |
| Organism group (eukaryote classification) | 93,2 |
| Histone marks | 34,6 |
| Transcription-factor binding sites | 64,0 |
| Motifs | 90,0 |

No se han publicado benchmarks específicos de la versión cuantizada IQ4_XS en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (IQ4_XS, repo de 8,9 GB): aproximadamente 8-10 GB de VRAM con contexto moderado; el contexto completo de 40K requiere más memoria por la caché KV, cifra no disponible exacta.
- GPU recomendadas: para ejecución cómoda con contexto largo, GPU de 16 GB o más (RTX 4080/4090, A100, H100). Para contexto reducido, GPU consumer de 8-12 GB (RTX 3060 12GB, RTX 4070).
- Cabe en GPU consumer: sí, con IQ4_XS en tarjetas de 8-12 GB si se limita la longitud de contexto; no hay cifras exactas de VRAM por contexto en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (compatibles con GGUF; plantilla ChatML --jinja).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---:|---|---|---|
| Carbon-X (HuggingFaceBio/Carbon-X) | 14,82B | 40.960 | Apache 2.0 | Hugging Face (transformers/safetensors) | Modelo base especializado en genómica |
| Carbon-X i1-GGUF (este repo) | 14,82B | 40.960 | Apache 2.0 | Hugging Face (GGUF IQ4_XS) | Cuantización para ejecución local |
| Carbon-X GGUF (ggufvault/Carbon-X-GGUF) | 14,82B | 40.960 | Apache 2.0 | Hugging Face (GGUF K-quants) | Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Qwen/Qwen3-14B | 14,8B (aprox.) | no disponible | Apache 2.0 (según linaje declarado) | Hugging Face | Modelo base generalista del que deriva Carbon-X |

No se dispone de comparativas cuantitativas frente a otros modelos específicos de genómica en la información proporcionada, más allá de los modelos propietarios incluidos en la tabla de benchmarks del modelo base.

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado únicamente para inglés (`language: en`); no se garantiza rendimiento en otros idiomas.
- Los benchmarks mostrados corresponden al modelo base sin cuantizar; la versión IQ4_XS puede degradar ligeramente las métricas, especialmente en tareas sensibles a precisión numérica.
- Riesgo de alucinación inherente a modelos de lenguaje; en aplicaciones genómicas, las predicciones deben validarse experimentalmente y no usarse como diagnóstico clínico sin validación.
- Métricas débiles en tareas específicas: splice sites (29,8) e histone marks (34,6) son considerablemente bajas, por lo que no se recomienda su uso directo en esas tareas sin supervisión.
- No se han publicado datos de sesgos, datos de entrenamiento detallados (composición, tokens) ni proceso de alineación (RLHF/DPO) en la información disponible.
- La cuantización IQ4_XS está calibrada con un corpus general (chat, tool, código, matemáticas) y no específicamente con datos genómicos; el impacto en las tareas biológicas no está medido.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el uso en contextos clínicos o regulatorios recae en el usuario.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso en producción ni soporte de la comunidad.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/ggufvault/Carbon-X-i1-GGUF
- Repositorio de cuantizaciones K-quants: https://huggingface.co/ggufvault/Carbon-X-GGUF
- Modelo base: https://huggingface.co/HuggingFaceBio/Carbon-X
- Linaje upstream (Qwen3-14B): https://huggingface.co/Qwen/Qwen3-14B
- Perfil del autor de cuantizaciones: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
