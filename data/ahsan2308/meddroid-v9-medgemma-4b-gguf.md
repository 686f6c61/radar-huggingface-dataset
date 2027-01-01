# ahsan2308/meddroid-v9-medgemma-4b-gguf

## Resumen

MedDroid-v9 MedGemma-4B es un ajuste fino ("fine-tune") del modelo médico multimodal `google/medgemma-4b-it` (Gemma 3 4B con codificador de visión MedSigLIP de 400M congelado), creado por el usuario ahsan2308 para el hackathon MedDroid-v9 Clinical Second-Opinion y para el sistema MedDroid Sync OS. Está distribuido como GGUF cuantizado en Q4_K_M (2,48 GiB) y su función es servir como "segunda opinión clínica" para profesionales sanitarios: propone diagnósticos diferenciales ordenados con códigos ICD-10-CM válidos, detecta banderas rojas de seguridad, formula preguntas aclaratorias bayesianas y sugiere pruebas de bajo coste.

La relevancia actual del modelo radica en su empaquetado listo para desplegar en local (llama.cpp, Ollama) con un esquema JSON clínico de cinco componentes y una mejora sobre el modelo base cuantizado: un Q4_K_M uniforme reduce la precisión de los logits de entidades clínicas y códigos ICD-10, de modo que el autor preserva en Q8_0 el head LM compartido y los dos últimos bloques de atención. El modelo declara 3.880.263.168 parámetros y está orientado exclusivamente a texto en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 3) con codificador de visión MedSigLIP congelado; ajuste mediante LoRA sobre las capas lineales del lenguaje |
| Parámetros totales | 3.880.263.168 |
| Parámetros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M con tensores selectivos en Q8_0 (`file_type = 15`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `other` — Health AI Developer Foundations (términos de Google) |
| Formato de pesos | GGUF (llama.cpp); pesos base de `google/medgemma-4b-it` |

## Arquitectura y entrenamiento

El modelo parte de `google/medgemma-4b-it`, un Gemma 3 4B que conserva congelado el codificador de visión MedSigLIP de 400M parámetros. El ajuste se realizó mediante tres LoRA complementarios en `bf16` sobre las siete capas lineales del lenguaje (`q, k, v, o, gate, up, down`), manteniendo congelados `vision_tower` y `multi_modal_projector`, con entrenamiento de tipo `train_on_responses_only` mediante Unsloth. El corpus SFT de la etapa 1 se nutrió de casos clínicos humanos limpios de `zou-lab/MedCaseReasoning` (11.660 casos, con verificación de cero solapamiento con las particiones de test y validación), expandidos a 23.320 pares JSON SFT más 3.000 tarjetas de códigos ICD-10 de hoja de la CDC FY2026, mediante síntesis local con dos profesores (`MedGemma-2-26B-A4B-it` como principal y `Muse-Glimmer-1.5-30B` como rescate). La etapa 2 aplicó un "weight soup" ponderado (0,50 del Run 2C r=64, 0,30 del Run 2A r=32 con 3.000 tarjetas CDC y 0,20 del Run 2B r=32) fusionado en `float32` sobre los 238 tensores de las capas de lenguaje.

La etapa 3 ("Stage 3B") introdujo DPO on-policy con datos minados de 800 rollouts reales mediante `llama-server` (612 pares de entrenamiento y 40 de validación), configurado con r=16, alpha=16, lr=3e-6, beta=0,1, `loss_type=["sigmoid","sft"]` y `loss_weights=[1.0,0.5]` para evitar el desplazamiento de verosimilitud del DPO. La cuantización final (etapa 4) preserva en Q8_0 el `token_embd.weight` compartido con el head de logits y los dos últimos bloques de atención (`blk.32-33`), con resultado de 2,484 GiB y una mejora reportada de +2,94 % en Top-1 (+9/-1, McNemar exacto p=0,021) frente a un Q4_K_M uniforme sobre los mismos pesos.

## Capacidades

- Generación de diagnósticos diferenciales ordenados (3–5 entradas) con hechos del paciente a favor y en contra, probabilidades prebiopsia calibradas y códigos ICD-10-CM de hoja válidos de la CDC FY2026.
- Comprobación de anclaje no sicofántica: cuestiona y degrada el diagnóstico de trabajo del médico cuando carece de apoyo, y lo respalda cuando tiene evidencia.
- Banderas rojas en tres partes: acciones urgentes del mismo día, medicamentos a suspender y pruebas o intervenciones a evitar.
- Tres preguntas aclaratorias bayesianas con desplazamientos de rango explícitos de signo opuesto (qué sube y qué baja según la respuesta).
- Recomendación de pruebas diagnósticas siguientes ordenadas por coste, basadas en recursos limitados y en la lista WHO EDL, con estimaciones de coste en INR.
- Salida estricta conforme a un esquema JSON clínico de cinco componentes.
- Generación de texto en inglés; no se documentan capacidades multilingües.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento o "thinking mode": no disponible en la información proporcionada.
- Capacidad de visión: el encoder MedSigLIP está presente en el modelo base pero congelado durante el ajuste; la model card lo describe como modelo de apoyo a decisión clínica en texto y no documenta uso de imagen en el ajuste.

## Casos de uso

- Segunda opinión clínica en consulta: el clínico introduce los hechos del paciente y obtiene un diferencial ordenado con códigos ICD-10-CM facturables, útil como comprobación cruzada antes de decidir pruebas o derivaciones.
- Sistemas de historia clínica electrónica con facturación sensible a códigos: la generación de códigos de hoja CDC FY2026 válidos (93,01 % en la evaluación de 272 casos) permite prellenar codificación diagnóstica que el médico valida después.
- Alertas de seguridad y banderas rojas en urgencias: la salida de tres partes con acciones urgentes del mismo día y fármacos a suspender sirve como capa de verificación de seguridad antes del alta o la prescripción.
- Formulación automática de preguntas aclaratorias: en anamnesis incompleta, el modelo genera tres preguntas bayesianas que anticipan cómo cambiará el diferencial según la respuesta, reduciendo interrogatorios innecesarios.
- Entornos de bajos recursos: la recomendación de pruebas por coste (WHO EDL, estimaciones en INR) encaja con clínicas rurales o programas de salud pública con presupuesto limitado.
- Apoyo a la formación médica: el diferencial con argumentos a favor y en contra y la comprobación de anclaje permiten al residente contrastar su hipótesis de trabajo con la del modelo.
- Integración local offline: al ser GGUF Q4_K_M (2,48 GiB) se ejecuta en llama.cpp u Ollama sin conexión, adecuado para entornos hospitalarios sin salida a internet.
- Documentación estructurada en formularios: la model card indica que el entrenamiento mezcló un 70 % de párrafo y un 30 % de cajas de formulario de Sync OS, lo que permite rellenar fichas clínicas estructuradas.

## Benchmarks y rendimiento

Resultados reportados por el autor con el script oficial `meddroid_eval.py` sobre GGUF Q4_K_M offline. La tabla se presenta con los datos disponibles en la información proporcionada (se omite el uso de VD R2,0A/2B/2C completos por truncamiento de la fuente; se incluye `Stage 3B` según los datos citados en el resumen del README).

| Modelo (GGUF Q4_K_M) | Unseen-120 Mean | All-272 Top-1 | All-272 Top-3 | All-272 Top-5 | All-272 Mean | ICD-10 hoja válido | Preguntas bayesianas | Banderas rojas |
|---|---|---|---|---|---|---|---|---|
| Run 2B (r=32, JSON puro) | 38,6 % | 36,40 % | 50,00 % | 51,47 % | 45,96 % | 90,25 % | 100,0 % | 272/272 |
| Run 2A (r=32 + 3k tarjetas CDC) | 38,6 % | 35,29 % | 50,00 % | 53,68 % | 46,32 % | 91,18 % | 100,0 % | 272/272 |
| Run 2C (r=64, JSON puro) | 35,6 % | 38,60 % | 51,10 % | 53,68 % | 47,79 % | 93,87 % | 100,0 % | 272/272 |
| Stage 3B Q4_K_M uniforme (referencia) | — | — | — | — | — | — | — | — |
| **MedDroid-v9 (este modelo, precision-budget Q4_K_M)** | **42,5 %** | **41,54 %** | **54,04 %** | **56,25 %** | **50,61 %** | **93,01 %** | **100,00 % (816/816)** | **272/272** |

Datos adicionales reportados:

- Sobre 120 casos realmente no vistos (`val_100_holdout + test_cases_20`): 0/120 avisos de formato, Top-1 35,8 %, Top-3 45,0 %, Top-5 46,7 %, Mean 42,5 %.
- Sobre `starter_evaluate.ipynb` (`test_cases_20`): 0/20 problemas de formato frente a 17/20 de la línea base; Top-1 40,0 %, Top-3 55,0 %, Top-5 60,0 %; 0/20 diagnósticos duplicados.
- Mejora frente a Q4_K_M uniforme sobre los mismos pesos Stage 3B: +2,94 % Top-1 (+9/-1, McNemar exacto p=0,021).
- Latencia reportada: aproximadamente 8,4 s por caso (sin ralentización por la cuantización selectiva).

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 2,48 GiB (2.484 MiB); en Q4_K_M cabe cómodamente en GPUs de 4 GB o más, con margen para la caché KV y el contexto.
- GPU recomendadas: por tamaño (4B parámetros) es adecuado para RTX 3060 12 GB, RTX 4090 24 GB, A100 y H100; en el extremo inferior, GPUs de 4–6 GB son suficientes en Q4_K_M.
- Cabe en GPU de consumo: sí, en cualquier GeForce con al menos 4 GB de VRAM; también ejecutable en CPU y en Apple Silicon vía llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server`, usado en la evaluación del autor), Ollama (etiqueta `ollama` en los tags del repo), y compatibilidad con endpoints Hub (`endpoints_compatible`). No se documenta soporte de vLLM ni TGI para este GGUF.
- Latencia y throughput: aproximadamente 8,4 s por caso reportado por el autor en la evaluación; throughput de tokens/s no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Top-1, 272 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 MedGemma-4B (este modelo) | 3,88 mil millones | No disponible | 41,54 % | Health AI Developer Foundations | GGUF en Hugging Face |
| `google/medgemma-4b-it` (modelo base) | ~4 mil millones | No disponible | No disponible (no evaluado en la información) | Gemma / Health AI Developer Foundations | Hugging Face, pesos safetensors |
| Run 2C (`r=64`, JSON puro, Q4_K_M) | 3,88 mil millones | No disponible | 38,60 % | La misma que el base | Variante del mismo autor |
| Run 2B (`r=32`, JSON puro, Q4_K_M) | 3,88 mil millones | No disponible | 36,40 % | La misma que el base | Variante del mismo autor |
| MedGemma-2-26B-A4B-it (profesor de síntesis) | ~26 mil millones totales (A4B MoE) | No disponible | No disponible | Health AI Developer Foundations | Usado solo para generación de datos |

No hay en la información proporcionada resultados de modelos externos de la misma categoría (p. ej., otros ajustes clínicos de Gemma) contra los que comparar directamente; los únicos puntos de referencia son las variantes del mismo autor y el "baseline" publicado de `starter_evaluate.ipynb` (40 % / 50 % / 55 %).

## Limitaciones y advertencias

- No es un dispositivo médico: la model card insiste en que "el médico siempre decide" y que el modelo muestra posibilidades, evidencia, banderas rojas, preguntas aclaratorias y pruebas siguientes, nunca un diagnóstico final; uso restringido a clínicos cualificados.
- Licencia: Health AI Developer Foundations de Google (`license: other`), con términos de uso propios que el usuario debe revisar; no es open source pura y su uso comercial está sujeto a condiciones específicas.
- Idioma: solo inglés; no hay soporte documentado para castellano ni otros idiomas, lo que limita su uso directo en contextos hispanohablantes.
- Riesgo de alucinación: a pesar del 93,01 % de códigos ICD-10 de hoja válidos, un 6,99 % puede ser incorrecto o inválido, y el Top-3/Top-5 deja diagnósticos en rangos inferiores; no debe usarse sin validación humana.
- Sesgos: el corpus SFT proviene de casos clínicos de `MedCaseReasoning` y de síntesis con profesores locales, con las distribuciones y sesgos demográficos y geográficos del conjunto de origen no documentadas.
- Contexto: no se especifica la longitud de contexto soportada; consultas largas de historia clínica pueden truncarse sin aviso.
- Cuantización selectiva: las mejoras de precisión (logits del head LM y bloques 32-33 en Q8_0) se documentan en la model card, pero no hay verificación independiente de estas cifras por terceros; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Formato de salida estricto: asume el esquema JSON de cinco componentes, por lo que su uso fuera de ese formato (p. ej., texto libre) no está evaluado.
- Capacidad de visión no verificada: aunque el modelo base tiene encoder MedSigLIP, el ajuste lo mantuvo congelado y la model card describe la tarjeta como modelo de texto; no se recomienda su uso multimodal sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahsan2308/meddroid-v9-medgemma-4b-gguf
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Conjunto de datos de casos clínicos (MIT): https://huggingface.co/datasets/zou-lab/MedCaseReasoning
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Página de Ollama: https://ollama.com
- Paper MedGemma (referencia del base): https://arxiv.org/abs/2507.05201
- Perfil del autor: https://huggingface.co/ahsan2308
