# Majid1511360/truth-guardian-models

## Resumen

Truth Guardian es un conjunto de modelos y artefactos publicados por Majid1511360 en Hugging Face, disenado para la deteccion de alucinaciones en sistemas RAG (Retrieval-Augmented Generation) y en flujos de agentes. El repositorio no contiene un unico modelo generativo, sino una familia de clasificadores y verificadores especializados (TG1 a TG7, TG_FUSION, TG_TRACER, TG_AUDIO, TG_IMAGE y perfiles de dominio) que se combinan para puntuar la veracidad de respuestas generadas por otros LLM.

El paquete agrupa 409 archivos y 38,6 GB, incluyendo pesos en safetensors, GGUF, ONNX y joblib, junto con una enciclopedia offline y datos de uso del proyecto. Segun los metadatos del Hub, el total de parametros de pesos completos es de 1.720.574.976. La licencia es propietaria (cerrada hasta el 16 de febrero de 2027, fecha en la que pasa a Apache-2.0 con excepciones por modelo).

Es relevante porque propone un enfoque modular y ligero para verificar alucinaciones: en lugar de un unico juez grande, usa detectores especializados (palabras exactas, cambios de significado, contexto largo, respuestas cortas, tipo de error) fusionados mediante regresion logistica y gradient boosting, con metricas AUROC publicadas sobre RAGTruth, HaluEval, PsiloQA y XQuAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de clasificadores transformer (ModernBERT-base, mDeBERTa-v3-base, nli-deberta-v3-base, MiniLM-L6, multilingual-e5-small) + Whisper large-v3-turbo (audio) + Qwen3-VL-2B-Instruct (vision) + modelos tabulares (logistic regression, gradient boosting) |
| Parametros totales | 1.720.574.976 (metadatos Hub, suma de pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en TG4 (detector de contexto largo); no disponible para el resto de componentes |
| Tipos de cuantizacion | GGUF Q4_K_M + mmproj Q8_0 (TG_IMAGE); CTranslate2 int8 (TG_AUDIO); ONNX (HHEM-2.1-open); safetensors y joblib para el resto |
| Idiomas soportados | Ingles, persian, espanol, chino, frances, arabe (segun metricas de TG2, TG6 y TG_FUSION_MULTI); lista oficial no disponible |
| Licencia | truth-guardian-closed-until-2027-02-16-then-apache-2.0 (con excepciones por modelo: TG3 y TG6 pasan a CC BY-SA 4.0; TG_IMAGE solo uso no comercial e investigacion desde 16-02-2027) |
| Formato de pesos | safetensors, GGUF, ONNX, joblib, CTranslate2 |

## Arquitectura y entrenamiento

El sistema combina varios componentes especializados. TG1 (`p1-exact-words`) es un ModernBERT-base ajustado sobre el split de entrenamiento de RAGTruth para detectar palabras exactas en frases marcadas. TG2 (`p2-persian`) usa mDeBERTa-v3-base entrenado en RAGTruth y luego en PsiloQA para deteccion multilingue en persian. TG3 (`p3-meaning-flips`) es un cross-encoder NLI (nli-deberta-v3-base) entrenado en RAGTruth y despues en 214.427 frases construidas a partir de Wikipedia en ingles, RAGTruth y PsiloQA para detectar cambios sutiles de significado. TG4 (`p4-long-context`) es otro ModernBERT-base para contexto de 4.096 tokens. TG6 (`p6-short-answers`) es un verificador NLI mDeBERTa entrenado en SQuAD v1.1 para respuestas cortas. TG7 (`p7-error-type`) clasifica el tipo de error (conflicto o sin base, evidente o sutil).

La fusion se realiza mediante TG_FUSION, un modelo tabular de regresion logistica y gradient boosting sobre las senales de los detectores, con variantes FALLBACK y LATEST. TG_FUSION_MULTI usa multilingual-e5-small y mDeBERTa XNLI para respuestas en otros idiomas. TG_TRACER identifica el paso erroneo en ejecuciones de agentes. Los componentes de audio (Whisper large-v3-turbo con decoder ajustado en FLEURS train, convertido a CTranslate2 int8) y vision (Qwen3-VL-2B-Instruct con LoRA fusionado sobre PixMo-Cap, PixMo-AMA, PixMo-Docs, TextVQA, COCO y FLEURS) extienden la verificacion a modalidades no textuales. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO.

## Capacidades

- Deteccion de alucinaciones en respuestas generadas por LLM sobre contexto recuperado (RAG), con puntuacion AUROC.
- Deteccion de palabras exactas sospechosas en frases marcadas (TG1, TG4).
- Deteccion de cambios sutiles de significado, como nombres, causas, signos o unidades atribuidos a la entidad equivocada (TG3).
- Verificacion de respuestas cortas frente a un pasaje (TG6).
- Clasificacion del tipo de error: conflicto con la fuente o afirmacion sin base, evidente o sutil (TG7).
- Fusion de senales de multiples detectores para una puntuacion final de veracidad (TG_FUSION, TG_FUSION_MULTI).
- Trazabilidad del paso erroneo en ejecuciones de agentes multi-paso (TG_TRACER).
- Transcripcion de audio con Whisper large-v3-turbo ajustado (TG_AUDIO) en siete idiomas.
- Descripcion de imagenes con Qwen3-VL-2B-Instruct ajustado (TG_IMAGE) para verificar afirmaciones visuales.
- Soporte multilingue en verificacion (persian, espanol, chino, frances, arabe, ingles).
- No se documenta soporte de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Verificacion de respuestas RAG en produccion: TG_FUSION combina TG1, TG3 y TG4 para puntuar cada respuesta generada frente al contexto recuperado; con AUROC 0.906 en RAGTruth dev, permite filtrar o marcar respuestas antes de mostrarlas al usuario.
- Auditoria de asistentes conversacionales: TG_FUSION_MULTI evalua respuestas en espanol (AUROC 0.849), chino (0.844), frances (0.814) y arabe (0.770), adecuado para despliegues multilingues con requisitos de trazabilidad.
- Control de calidad en generacion de resumenes y dialogos: los perfiles de dominio (TG_PROFILES) ajustados sobre HaluEval permiten detectar alucinaciones especificas de tarea (AUROC 0.911 en QA, 0.721 en dialogo, 0.790 en resumen).
- Depuracion de agentes autonomos: TG_TRACER identifica el paso concreto de una ejecucion de agente que introdujo el error (83% de acierto dentro de un paso del correcto en las ejecuciones del equipo), util para pipelines de agentes multi-paso.
- Verificacion de contenido audiovisual: TG_AUDIO transcribe audio con Whisper large-v3-turbo ajustado (tasa de error de palabras media de 0.092 en siete idiomas en FLEURS test) para alimentar la verificacion textual posterior.
- Verificacion de afirmaciones sobre imagenes: TG_IMAGE (Qwen3-VL-2B-Instruct con LoRA) reduce la tasa de objetos inexistentes nombrados (CHAIRi 0.072 frente a 0.116 del modelo base) y nombra el 57% de los objetos presentes, util en moderacion o accesibilidad.
- Filtrado previo en pipelines de generacion aumentada: TG1 y TG4 detectan palabras exactas sospechosas con F1 de span de 0.581 y 0.603 en RAGTruth dev, sirviendo como primera capa de bajo coste antes de la fusion.

## Benchmarks y rendimiento

| Componente | Metrica | Resultado |
|---|---|---|
| TG1 (p1-exact-words) | Span F1 en RAGTruth dev (cross-fitted) | 0.406 (TG_WORDS_LITE) a 0.581 |
| TG2 (p2-persian) | AUROC en PsiloQA dev (164 respuestas, persian) | 0.788 a 0.885 |
| TG3 (p3-meaning-flips) | AUROC de respuesta de TG_FUSION en RAGTruth dev | 0.849 a 0.884 |
| TG3 (p3-meaning-flips) | Acierto en 10.052 frases generadas por codigo | 65.7% a 92.4% |
| TG4 (p4-long-context) | Span F1 en RAGTruth dev | 0.511 a 0.603 |
| TG4 (p4-long-context) | AUROC de TG_FUSION con TG4 | 0.884 a 0.906 |
| TG6 (p6-short-answers) | AUROC en casos XQuAD (60 por idioma) | Ingles 0.495 a 0.981; otros cuatro idiomas 0.977 a 0.994 |
| TG6 (p6-short-answers) | Acierto en 2.053 respuestas cortas dificiles | 73% a 94% |
| TG7 (p7-error-type) | Precision en 830 frases marcadas de RAGTruth dev | 0.682 (reglas) a 0.948 |
| TG7 (p7-error-type) | Macro F1 | 0.405 a 0.940 |
| TG_FUSION LATEST | AUROC en RAGTruth dev | 0.906 (IC 95%: 0.888-0.922); 0.904 en la copia reconstruida |
| Guardian (2026-11-07, antes de TG3/TG4) | AUROC en conjuntos bloqueados | RAGTruth test 0.856; HaluEval QA 0.933; dialogo 0.670; resumen 0.691 |
| TG_FUSION_MULTI | AUROC dev | Espanol 0.849 (480), chino 0.844 (587), frances 0.814 (455), arabe 0.770 (106) |
| TG_TRACER | AUROC out-of-fold en AgentHallu dev | 0.562 (231 ejecuciones); 0.760 en ejecuciones del equipo (220); 0.534 en test bloqueado |
| TG_AUDIO | Tasa de error de palabras en FLEURS test (media de 7 idiomas) | 0.092 (frente a 0.221 del modelo previo); persian 0.131 (frente a 0.560) |
| TG_IMAGE | CHAIRi en 300 imagenes COCO dev | 0.072 (frente a 0.116 del modelo base); 57% de objetos nombrados frente a 33% |
| TG_PROFILES | AUROC en 450 respuestas HaluEval no vistas | QA 0.911; dialogo 0.721; resumen 0.790 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. Por componente, TG1 y TG4 (ModernBERT-base, 0.30 GB cada uno), TG2 y TG6 (mDeBERTa-v3-base, 0.57 GB cada uno), TG3 (nli-deberta-v3-base, 0.75 GB), MiniLM-L6 (0.12 GB), TG_AUDIO (0.82 GB, CTranslate2 int8), TG_IMAGE (1.55 GB, GGUF Q4_K_M), HHEM-2.1-open ONNX (0.44 GB).
- GPU recomendadas: no disponible. Los componentes textuales son lo bastante pequenos para caber en GPU consumer (RTX 3060, RTX 4090) en cuantizacion; TG_IMAGE con Q4_K_M cabe en GPU de 4-6 GB.
- Cabe en GPU consumer: si, todos los componentes individuales caben en GPU consumer; el conjunto completo en precision original requiere mas VRAM.
- Opciones de despliegue: llama.cpp (TG_IMAGE con GGUF + mmproj), faster-whisper (TG_AUDIO con CTranslate2 int8), ONNX Runtime (HHEM-2.1-open), scikit-learn y joblib (TG_FUSION, TG_PROFILES), transformers para los detectores safetensors. vLLM, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Truth Guardian (este) | 1.720.574.976 (conjunto) | 4.096 tokens (TG4) | Ensemble de detectores especializados + fusion | Cerrada hasta 16-02-2027, luego Apache-2.0 con excepciones | Hugging Face |
| vectara/hallucination_evaluation_model (HHEM-2.1-open) | no disponible | no disponible | Clasificador unico de alucinacion | Apache-2.0 | Hugging Face (incluido como componente ONNX) |
| RAGTruth baselines (ModernBERT-base, mDeBERTa) | ~0.15-0.30 B cada uno | 4.096 tokens | Clasificador unico | MIT/Apache segun modelo base | Hugging Face |

No se dispone de datos comparativos de benchmarks frente a otros sistemas de deteccion de alucinaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: el conjunto esta cerrado hasta el 16 de febrero de 2027; el uso comercial antes de esa fecha requiere consultar LICENSE y NOTICE.
- Excepciones por modelo: TG3 y TG6 pasan a CC BY-SA 4.0; TG_IMAGE queda limitado a uso no comercial e investigacion y docencia desde el 16-02-2027.
- El modelo no es un generador: no produce texto, solo puntua veracidad; requiere un LLM externo para la generacion.
- El rendimiento de TG_TRACER es bajo en el test bloqueado (AUROC 0.534) y en AgentHallu dev (0.562), lo que limita su fiabilidad en produccion para trazar errores en agentes.
- TG7 tiene una precision de 0.682 con reglas en la clasificacion de tipo de error, aunque sube a 0.948 con el modelo entrenado.
- La cobertura multilingue es desigual: el arabe obtiene AUROC 0.770 frente a 0.849 en espanol o 0.844 en chino.
- El repositorio incluye datos de uso del proyecto (`data/web/`) que pueden contener informacion sensible o no apta para redistribucion.
- Riesgo de alucinacion del propio verificador: los AUROC por debajo de 0.9 en varios dominios (dialogo 0.670, resumen 0.691) implican falsos positivos y negativos en produccion.
- La lista oficial de idiomas soportados no esta disponible; las lenguas mencionadas provienen de las metricas publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Majid1511360/truth-guardian-models
- Repositorio GitHub del proyecto: mencionado en la model card (no se proporciona URL directa)
- HHEM-2.1-open (componente incluido): vectara/hallucination_evaluation_model, revision de9a5e6b
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
