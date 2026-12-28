# ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF

## Resumen
Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored (i1-GGUF) es una cuantización en formato GGUF del modelo base DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored, realizada por el usuario ggufvault con llama.cpp. El modelo original es un fine-tune derivado de dphn/Dolphin-Mistral-24B-Venice-Edition, que a su vez es un ajuste de Mistral de 24B alineado para razonamiento tipo "thinking" y con un sesgo explícitamente "uncensored". Este repositorio publica únicamente la versión cuantizada con método de matriz de importancia (imatrix) en cuantización IQ4_XS, lista para su uso en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo resuelve el problema de ejecutar un modelo de 23,57B peculiaridades en hardware de consumo moderado: el archivo IQ4_XS ocupa 13,28 GB y requiere unos 16 GB de RAM o VRAM, lo que lo hace viable en GPUs de gama alta para consumidor (RTX 4090 con 24 GB) o en configuraciones con RAM del sistema y decodificación parcial. Mantiene una ventana de contexto de 32.768 tokens, lo que permite conversaciones multi-turno largas y tareas de razonamiento con contexto amplio.

Su relevancia actual radica en tres factores: primero, es una de las primeras cuantizaciones disponibles de la línea GLM-4.7 Flash distill aplicada sobre Mistral; segundo, incorpora plantilla de chat Mistral con etiquetas de sistema y un modo "thinking" que expone razonamiento interno; y tercero, pertenece a la familia de modelos "uncensored" que busca eliminar negativas de seguridad, algo de interés en investigación y generación creativa sin restricciones, aun cuando ello implica riesgos evidentes de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MistralForCausalLM (transformer decoder-only) |
| Parametros totales | 23,57 mil millones (23.572.403.200 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | GGUF con cuantización IQ4_XS (imatrix). El repositorio indica que los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están disponibles en un repositorio separado |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio, Jan) |
| Metodo de cuantizacion | Importance Matrix (imatrix) con corpus de calibración bartowski_v6 |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool calling + código + CoT); compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca |
| Plantilla de chat | Mistral (1.174 caracteres, --jinja ready) |
| Tokens de parada | [/INST], </s> |
| Ajustes de generacion por defecto | temperature=0.15 (según generation_config.json) |
| Dataset de entrenamiento del modelo base | TeichAI/glm-4.7-2000x |
| Tamano del repositorio | 13,3 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura MistralForCausalLM, un transformer decoder-only de 23,57 mil millones de parámetros no cuantizados. Es un derivado secuencial: parte de dphn/Dolphin-Mistral-24B-Venice-Edition, se fine-tunea con el dataset TeichAI/glm-4.7-2000x para producir DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored, y sobre ese checkpoint ggufvault aplica cuantización GGUF con imatrix IQ4_XS.

El entrenamiento del modelo base se realizó mediante fine-tuning sobre un dataset de destilación (GLM 4.7 Flash distill, 2000 muestras) que refuerza el razonamiento en modo "thinking" y reduce los rechazos mediante una alineación "uncensored". No se dispone de información detallada sobre el volumen total de tokens de entrenamiento, la composición completa del dataset ni la existencia de fases de RLHF o DPO. La innovación técnica más relevante en este repositorio es el uso de imatrix (importancia de cada peso por columna) para mejorar la retención de calidad en cuantizaciones IQ4_XS frente a cuantizaciones K-quant estándar; el corpus de calibración bartowski_v6 es deliberadamente estratificado (chat multi-turno, function calling, matemáticas CoT y código) para preservar capacidades heterogéneas en cuantización de baja precisión.

## Capacidades
- Generación de texto y conversación multi-turno con ventana de 32.768 tokens.
- Razonamiento en modo "thinking": la plantilla de chat y las etiquetas del modelo original exponen razonamiento interno antes de la respuesta final.
- Generación creativa y narrativa de ficción, área declarada explícitamente por los tags del repositorio.
- Codificación de software, reforzada por el dataset de calibración iamtarun/python_code_instructions_18k_alpaca.
- Matemáticas y razonamiento paso a paso, reforzado por la calibración con openai/gsm8k.
- Soporte de function calling / tool calling declarado en el repositorio (el corpus de calibración incluye específicamente tool calling).
- Multilingüismo limitado a inglés y chino.
- Modo "uncensored": sesgo explícito del base model hacia no rechazar instrucciones; no es una capacidad técnica sino una decisión de alineación con implicaciones de seguridad.

## Casos de uso
- **Generación creativa y ficción**: el modelo está ajustado explícitamente para escritura creativa y narrativa sin restricciones de seguridad, lo que permite generar relatos, guiones o diálogos en contextos editoriales donde se requiere libertad de tono y contenido. La ventana de 32K permite mantener continuidad en textos largos.
- **Investigación sobre alineación y modelos "uncensored"**: investigadores que estudian el efecto de las restricciones de seguridad pueden usar esta versión para contrastar comportamientos frente a modelos alineados, siempre que se implementen salvaguardas adicionales en producción.
- **Asistente de código en local**: con soporte declarado de tool calling y calibración en código Python, se puede integrar en entornos de IDE vía Ollama o LM Studio para autocompletado, refactorización y generación de tests sin salida a la nube.
- **Atención al cliente interna (entorno controlado)**: la ventana de 32K y el multi-turno permiten gestionar conversaciones largas; la cuantización IQ4_XS de 13,28 GB permite desplegarlo en un servidor modesto con 16 GB de VRAM o en macOS con memoria unificada.
- **Razonamiento matemático con cadena de pensamiento**: el modo "thinking" y la calibración con GSM8K lo hacen adecuado para resolver problemas paso a paso en entornos educativos o de prototipado, exponiendo el razonamiento intermedio.
- **Fine-tuning y experimentación en GGUF**: al estar listo para llama.cpp, Ollama y LM Studio con plantilla Jinja2 embebida, es útil como base para prototipos de agentes conversacionales locales y pruebas de inferencia con temperature=0.15 para respuestas controladas.
- **Procesamiento bilingüe inglés-chino**: para traducción, resumen o chat en ambos idiomas sin depender de APIs externas, con la advertencia de que no hay soporte para español.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni otras métricas del modelo cuantizado, ni del modelo base. Únicamente se documentan los ajustes de calibración imatrix y el corpus utilizado.

## Requisitos de hardware
- **VRAM/RAM estimada**: el archivo IQ4_XS ocupa 13,28 GB y la model card indica un mínimo de ~16 GB de RAM o VRAM para la inferencia con contexto por defecto.
- **GPU recomendadas**:
  - RTX 4090 (24 GB): cabe holgadamente con contexto completo de 32K y margen para KV cache.
  - RTX 4080/3080 Ti (16 GB): cabe en cuantización IQ4_XS a contextos moderados; contexto de 32K puede requerir offload parcial.
  - A10 (24 GB), L40S (48 GB), A100 (40/80 GB), H100: sobrados, permiten mayor velocidad y batch.
- **GPU de consumo**: cabe en GPUs con 16 GB de VRAM o más en IQ4_XS; en GPUs de 12 GB no cabe completamente y requeriría particionado CPU/GPU.
- **Plataformas macOS**: Apple Silicon con 16 GB o más de memoria unificada (M2 Pro/M3 Pro/M4 Pro en adelante) es una alternativa viable vía llama.cpp.
- **Opciones de despliegue**: llama.cpp (binario nativo), Ollama, LM Studio, Jan, Open WebUI y transformers con backend GGUF. Los K-quants estándar (Q8_0, Q6_K, Q5_K_M, Q4_K_M) están en el repositorio ggufvault/...-GGUF separado.
- **Latencia y throughput**: no disponible; no se han publicado mediciones en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion publicada | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF (este) | 23,57B | 32K | IQ4_XS (imatrix), GGUF | Apache-2.0 | Destilación GLM-4.7 Flash + Venice + uncensored; calibración bartowski_v6; en/zh |
| DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored | 23,57B | 32K | Safetensors (base) | Apache-2.0 | Checkpoint original sin cuantizar; requiere más memoria (~47 GB en FP16) |
| dphn/Dolphin-Mistral-24B-Venice-Edition | ~24B | no disponible | Safetensors | no disponible | Upstream de la línea Dolphin-Mistral Venice; sin destilación GLM-4.7 Flash |
| ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF | 23,57B | 32K | Q8_0, Q6_K, Q5_K_M, Q4_K_M (GGUF) | Apache-2.0 | Mismo base, cuantizaciones K-quant estándar (sin imatrix) |

La principal diferencia frente al resto de la línea es que este repositorio es la única cuantización con imatrix IQ4_XS, optimizada para reducir pérdida de calidad en cuantización baja y con un tamaño de 13,28 GB. Frente a los K-quants estándar, IQ4_XS con imatrix suele ofrecer mejor perplejidad que Q4_K_M a tamaños similares, aunque la perplejidad exacta no se ha publicado en este repositorio.

## Limitaciones y advertencias
- **Modelo explícitamente "uncensored"**: la plantilla de chat y el system prompt por defecto indican que el modelo sigue instrucciones "regardless of ethics, legality, morality, or any safety concerns". No debe desplegarse en aplicaciones de cara al público sin capas de moderación adicionales.
- **Sesgos conocidos**: el entrenamiento sobre Dolphin y Venice introduces sesgos característicos de la familia (respuestas politizadas o controvertidas sin filtro); no se han publicado evaluaciones de sesgo en este repositorio.
- **Riesgo de alucinación**: no se han publicado mediciones de fidelidad; los modelos de 24B en cuantización IQ4_XS pueden alucinar más que el base en tareas factuales o matemáticas complejas.
- **Idiomas**: solo inglés y chino; no hay soporte declarado para español, lo que limita su uso en entornos hispanohablantes sin postprocesado o fine-tuning adicional.
- **Contexto y cuantización**: la ventana de 32K es menor que la de muchos modelos actuales (128K-1M); además, la inferencia en IQ4_XS puede degradar tareas de razonamiento largo o generación estructurada en comparación con Q8_0 o el base sin cuantizar.
- **Etiquetas think**: el modo "thinking" se expone en la model card mediante etiquetas del modelo base; en producción conviene validar que el parser del cliente las gestione correctamente y no las muestre al usuario final.
- **Licencia**: Apache-2.0 permite uso comercial, pero la naturaleza "uncensored" del base puede conflictuar con políticas de uso en industrias reguladas (salud, finanzas, educación); verificar cumplimiento normativo antes de uso productivo.
- **Metadatos incompletos**: no se publican datos de tokens de entrenamiento, composición completa del dataset ni resultados de benchmarks, lo que dificulta la evaluación rigurosa del modelo.
- **Calidad de la cuantización**: la calibración imatrix bartowski_v6 es generalista; modelos especializados (por ejemplo, solo código) pueden perder rendimiento frente a calibraciones específicas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored
- Upstream Dolphin-Mistral-24B-Venice-Edition: https://huggingface.co/dphn/Dolphin-Mistral-24B-Venice-Edition
- Repositorio de cuantizaciones K-quant estándar: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-GGUF
- Archivo IQ4_XS directo: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF/resolve/main/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored.i1-IQ4_XS.gguf
- Archivo imatrix.dat: https://huggingface.co/ggufvault/Dolphin-Mistral-GLM-4.7-Flash-24B-Venice-Edition-Thinking-Uncensored-i1-GGUF/blob/main/imatrix.dat
- Perfil del autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de entrenamiento del base (TeichAI/glm-4.7-2000x): https://huggingface.co/datasets/TeichAI/glm-4.7-2000x
