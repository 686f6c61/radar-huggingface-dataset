# BH-Language-AI/gama-2p4b-general-v18kn

## Resumen

GAMA-2.4B General (v18 + knowledge cards, kn18k) es un modelo de lenguaje causal entrenado desde cero por BH-Language-AI, orientado a bosnio y al resto de lenguas BCS (bosnio, croata, serbio) junto con ingles. Se trata de un checkpoint de chat general de aproximadamente 2,41 mil millones de parámetros con arquitectura propia `BsLlmForCausalLM` (34 capas, dimensión oculta 2304, 18 cabezas, vocabulario de 65.536 tokens, RoPE) y una ventana de contexto de 1024 tokens en bf16.

El modelo no parte de un preentrenamiento heredado de una familia conocida: la model card indica entrenamiento "from-scratch" específicamente para el ecosistema BCS, una de las regiones con menor cobertura de modelos abiertos de calidad. La versión v18kn combina el SFT general previo (48.738 filas, 1200 pasos) con una fase posterior de SFT sobre tarjetas de conocimiento de 26.904 filas (1000 pasos, LR 2e-6), que incluye tarjetas de Wikipedia generadas por agentes, tarjetas de RAG y filas de conocimiento.

Su relevancia actual reside en que es una alternativa Apache-2.0 para despliegue local de chat en lenguas del sur de Europa con requisitos de hardware moderados, si bien sus propias métricas internas muestran que el conocimiento factual almacenado en los pesos es todavía limitado (FACT 8,6 %) y conviene apoyarse en RAG para consultas de dominio abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal propio (`BsLlmForCausalLM`), 34 capas, hidden 2304, 18 cabezas, RoPE |
| Parametros totales | ~2,41 mil millones |
| Parametros activos | no aplica (arquitectura densa) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | no disponible (la model card indica que no hay GGUF todavía) |
| Idiomas soportados | bs (bosnio), hr (croata), sr (serbio), en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato PyTorch/transformers (repo de 4,9 GB), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso definido en código propio (`BsLlmForCausalLM`), con 34 capas, dimensión oculta de 2304, 18 cabezas de atención, vocabulario de 65.536 tokens y embeddings posicionales rotatorios (RoPE). Se distribuye en bf16 con un tamaño de repositorio de 4,9 GB, coherente con los ~2,41B de parámetros. La carga exige `trust_remote_code=True` porque la arquitectura no está integrada de serie en transformers.

El entrenamiento se estructura en dos fases según la model card. La primera, `sft_2p4b_v18`, parte del modelo general v9 (48.738 filas, 1200 pasos, LR 3e-6) y mezcla replay general de v9 (x2), replay de chat (8k), SFT de "universal harness" (9k), `det_tool` (x2), canonical, GAMA-L, razonamiento de doble modo (3k) y negativos (500). La segunda fase, kn18k, añade 26.904 filas (17.994 tarjetas de conocimiento de Wikipedia generadas por agentes en bosnio, 5.004 tarjetas de RAG, 1.909 filas de conocimiento de DeepSeek y 1.997 de replay de chat v9) durante 1000 pasos con LR 2e-6. Los datasets están publicados como `gama-universal-harness-sft` y `gama-det-tool-sft`. No se documentan fases de RLHF, DPO ni detalles del corpus de preentrenamiento (tokens totales, composición) más allá de lo indicado.

## Capacidades

- Generación de texto en bosnio, croata, serbio e inglés, con modo chat.
- Razonamiento de "doble modo" (dual-mode reasoning), según la receta de entrenamiento descrita.
- Soporte de tool calling / function calling (el SFT incluye `det_tool` y la rúbrica evalúa categoría TOOL).
- Respuestas con rechazo controlado: la categoría REFUSE obtiene un 97,1 % en la rúbrica interna.
- Tareas de copia y transformación literal (COPY: 76,7 %) y de diacríticos (DIACR: 56,2 %), relevantes para lenguas BCS.
- Tareas de listado (LIST: 30,0 %) e identificación (IDENT: 58,3 %).
- Conocimiento factual a partir de tarjetas de conocimiento inyectadas en el SFT, pensado para combinarse con RAG.
- No se documentan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Chat de atención al ciudadano en bosnio, croata o serbio: el modelo puede mantener conversaciones multi-turno dentro de su ventana de 1024 tokens y responder con directrices de rechazo cuando la consulta queda fuera de su ámbito (REFUSE 97,1 %).
- Integración en un pipeline de RAG para consultas abiertas: dado que el conocimiento en pesos es limitado (FACT 8,6 %), la arquitectura prevista es recuperar fragmentos, inyectarlos en el prompt y usar el modelo como generador con grounding; las tarjetas de RAG del entrenamiento reflejan este patrón.
- Asistente con tool calling en aplicaciones internas: el modelo está entrenado con datos `det_tool` y evalúa 55,0 % en la categoría TOOL, por lo que puede invocar funciones simples (búsqueda, cálculo, consultas estructuradas) siempre que el esquema de herramientas sea explícito y el contexto quede por debajo de 1024 tokens.
- Normalización de texto BCS con diacríticos: clasificación y corrección de caracteres ć/č/š/ž/đ en entradas de usuario (DIACR 56,2 %), útil como paso previo a indexación o búsqueda en motores locales.
- Generación de listados estructurados (categorías, opciones, enumeraciones cortas) en interfaces de chat, aunque con precisión moderada (LIST 30,0 %) y por tanto con validación posterior.
- Despliegue en entornos de baja capacidad o con requisitos de soberanía de datos: al caber en GPU consumer y ser Apache-2.0, sirve para prototipos locales en instituciones que procesan textos en bosnio y no pueden enviar datos a APIs externas.
- Investigación sobre modelos "from-scratch" en lenguas de bajos recursos: el modelo y sus datasets permiten reproducir y comparar recetas de SFT sobre un vocabulario y tokenizador propios para BCS.

## Benchmarks y rendimiento

La model card publica resultados de una rúbrica interna de 360 tareas (retenida, decodificación greedy) con las categorías LIST, IDENT, REFUSE, FACT, DIACR, COPY, TOOL y BIZ:

| Metrica | Resultado (kn18k) |
|---|---|
| Overall (micro) | 193/360 = 53,6 % |
| Overall (macro) | 54,0 % |
| LIST | 30,0 % |
| IDENT | 58,3 % |
| REFUSE | 97,1 % |
| DIACR | 56,2 % |
| COPY | 76,7 % |
| TOOL | 55,0 % |
| BIZ | 50,0 % |
| FACT | 8,6 % (6/70) |
| Grounded (fecha) | 85,1 % |
| Grounded (número) | 81,0 % |
| Grounded (definición) | 100 % |

La model card indica que este resultado (193/360) es la mejor puntuación para un modelo general de 2,4B en su suite interna, comparado con v9 (188/360) y v18 (190/360). No se han publicado resultados en benchmarks públicos estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que estos números no son comparables con los de modelos de otras familias.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,8 GB solo de pesos más caché KV y activaciones; en la práctica son necesarios del orden de 6-8 GB de VRAM para contexto completo de 1024 tokens.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090, L4, A10). Con 16-24 GB (RTX 4090, A10G, L40S) se puede servir con holgura y mayor concurrencia.
- GPU de datacenter (A100 de 40/80 GB, H100): sobredimensionadas para un modelo de 2,4B; solo justificables si se sirven muchas instancias en paralelo (vLLM con varios workers).
- Cabe en GPU consumer: sí, en tarjetas de 8 GB o más en bf16/fp16; en cuantización a 4 bits el peso baja a ~1,2-1,5 GB, pero la model card indica que no hay pesos GGUF publicados todavía.
- Opciones de despliegue: transformers con `trust_remote_code=True` (forma documentada). Al no existir GGUF, no hay soporte directo para llama.cpp ni Ollama; vLLM y TGI dependen de que la arquitectura custom sea compatible con su infraestructura, y la model card no lo confirma. Servidores propios basados en transformers o FastAPI son la vía segura.
- Latencia y throughput: no disponible (no se publican mediciones sobre hardware concreto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento reportado |
|---|---|---|---|---|---|
| GAMA-2.4B General v18kn | ~2,41B | 1024 | Apache-2.0 | bs, hr, sr, en | 193/360 en rúbrica interna propia (53,6 %) |
| Qwen2-1.5B / Qwen2.5-1.5B | ~1,5B | 32k (Qwen2.5) | Apache-2.0 | multilingüe | n/a en esta ficha; benchmarks públicos no comparables con la rúbrica interna |
| Llama 3.2 1B Instruct | ~1,2B | 128k | Llama Community License | multilingüe (sin foco BCS) | n/a en esta ficha |
| SmolLM2-1.7B Instruct | ~1,7B | 8k | Apache-2.0 | inglés principalmente | n/a en esta ficha |

La comparación cuantitativa directa no está disponible: GAMA publica únicamente evaluación en una rúbrica interna de 360 tareas de la que no hay equivalente en las alternativas. Como referencia estructural, los modelos Qwen2.5-1.5B y Llama 3.2 1B ofrecen contextos mucho mayores (32k y 128k) y ecosistema de cuantizaciones GGUF ya publicado, mientras que GAMA 2.4B se posiciona por entrenamiento específico en bosnio y croata y por licencia Apache-2.0.

## Limitaciones y advertencias

- Conocimiento factual muy bajo en pesos: FACT 8,6 % (6/70), por lo que el modelo no debe usarse para preguntas de dominio abierto sin RAG ni verificación externa.
- Ventana de contexto de solo 1024 tokens: insuficiente para documentos largos, historiales de chat extensos o prompts con muchas herramientas.
- Arquitectura custom: requiere `trust_remote_code=True`, lo que implica auditar el código remoto antes de ejecutarlo y limita la compatibilidad con servidores de inferencia estándar.
- No hay pesos GGUF publicados: el despliegue en llama.cpp, Ollama u otros runtimes orientados a CPU no está soportado de forma directa.
- Riesgo de alucinación en tareas factuales y de listado: LIST 30,0 % y FACT 8,6 % indican que las enumeraciones y los datos concretos no son fiables sin comprobación.
- Precisión moderada en diacríticos BCS (DIACR 56,2 %) y en tareas de negocio (BIZ 50,0 %): conviene validación humana o postprocesado en producción.
- Métricas no comparables con benchmarks públicos: la rúbrica de 360 tareas es interna y no permite situar al modelo frente a MMLU, HumanEval u otros estándar.
- Licencia Apache-2.0: permite uso comercial y modificaciones con atribución; no se especifican restricciones adicionales de uso aceptable en la información disponible.
- Datos de entrenamiento limitados a las fases SFT descritas: no se documenta el corpus de preentrenamiento, su procedencia ni su composición, lo que dificulta auditar sesgos y cobertura lingüística.
- Sesgos conocidos: no disponible (la model card no publica análisis de sesgos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/gama-2p4b-general-v18kn
- Dataset SFT universal harness: https://huggingface.co/datasets/BH-Language-AI/gama-universal-harness-sft
- Dataset det_tool SFT: https://huggingface.co/datasets/BH-Language-AI/gama-det-tool-sft
- Repositorio de código: https://github.com/gamai-io/gama-models
- Paper o blog técnico: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
