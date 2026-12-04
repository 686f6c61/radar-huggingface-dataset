# Estarcode/campusdesk-ai

## Resumen

CampusDesk AI es un sistema de extremo a extremo de tipo Retrieval-Augmented Generation (RAG) bilingue (ingles y pidgin nigeriano) con soporte de voz, disenado para la oficina ficticia de becas y bienestar estudiantil del Zaria Institute of Technology (ZIT). No se trata de un unico modelo de lenguaje, sino de un pipeline orquestado que combina clasificacion de intenciones, recuperacion hibrida de pasajes, resolucion determinista de enmiendas normativas, generacion aumentada y validacion de citas, todo empaquetado en una aplicacion web Gradio. El autor es Estarcode y la licencia es MIT.

El componente de generacion se apoya en modelos Qwen2.5-Instruct (1.5B en CPU, 3B en CUDA), mientras que la clasificacion de intenciones se resuelve con dos alternativas: una linea base de TF-IDF con regresion logistica y un encoder Afro-XLM-R small afinado. La recuperacion combina embeddings densos de multilingual-e5-small con BM25 lexico y una fusion ponderada con bonus por intencion. El corpus es sintetico: ocho avisos PDF de becas (N01-N08) y una tabla CSV de tasas (N09), que se procesan en 17 pasajes deterministas.

Su relevancia actual radica en el enfoque de grounding estricto: el generador devuelve JSON estructurado con respuesta, proximos pasos, informacion faltante e identificadores de pasajes citados, y un validador posterior elimina citas alucinadas. Es un ejemplo practico de como construir asistentes de dominio acotado con trazabilidad documental y soporte multilingue de bajos recursos, aunque su alcance es acotado a un corpus sintetico de demostracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline RAG orquestado: planificador de consultas, clasificador de intenciones (TF-IDF + LogisticRegression y Afro-XLM-R small afinado), recuperador hibrido (E5 denso + BM25), resolvedor de enmiendas, generador Qwen2.5-Instruct y validador de citas |
| Parametros totales | No disponible como modelo unico; el generador usa Qwen2.5-1.5B-Instruct (CPU) o Qwen2.5-3B-Instruct (CUDA); el encoder es Davlan/afro-xlmr-small |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y pidgin nigeriano (pcm) |
| Licencia | MIT |
| Formato de pesos | joblib (linea base TF-IDF), checkpoint y tokenizer de Afro-XLM-R small, indices NPZ (embeddings) y JSON (BM25); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El sistema es un pipeline modular con seis etapas encadenadas. La primera es un planificador de consultas que detecta senales bilingues (ingles/pidgin) y divide consultas multiparte en subconsultas. La segunda es un clasificador de intenciones con cuatro clases, implementado como linea base TF-IDF (char_wb, C=2.0) con regresion logistica y como encoder Davlan/afro-xlmr-small afinado. La tercera etapa es un recuperador hibrido que combina similitud coseno sobre embeddings de intfloat/multilingual-e5-small con BM25Okapi, fusionados mediante la formula 0.62*dense + 0.38*BM25 + 0.08*intent_bonus, con max-pooling sobre subconsultas y seleccion de los tres mejores pasajes.

La cuarta etapa es un resolvedor de enmiendas determinista que aisla las modificaciones normativas mas recientes (N02 sobre N01 para plazos, N04 sobre N03 para CGPA) sin sobrescribir reglas no enmendadas. La quinta etapa es el generador fundamentado, que produce JSON con respuesta, proximos pasos, informacion faltante y citas. La sexta etapa es un validador de citas que elimina identificadores de pasaje alucinados, sincroniza etiquetas inline y suprime proximos pasos no fundamentados. El entrenamiento del clasificador se realizo sobre un dataset de 136 peticiones bilingues de 64 familias, con division 88/24/24 (train/val/test) agrupada por familia para evitar fuga de datos. No se detallan el numero de tokens de entrenamiento del generador ni si hubo RLHF o DPO, ya que el generador se usa preentrenado.

## Capacidades

- Generacion de texto fundamentada en un corpus documental acotado, con salida JSON estructurada (respuesta, proximos pasos, informacion faltante, citas).
- Clasificacion de intenciones en cuatro clases sobre consultas bilingues (ingles y pidgin nigeriano).
- Recuperacion hibrida densa y lexica con fusion de subconsultas para consultas multiparte.
- Resolucion determinista de enmiendas normativas con prioridad temporal.
- Validacion de citas para suprimir referencias alucinadas y proximos pasos no fundamentados.
- Transcripcion de voz local mediante Whisper ASR con fallback ante silencio o error, con caja de transcripcion editable.
- Interfaz web Gradio para uso interactivo.
- Soporte multilingue limitado a ingles y pidgin nigeriano.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso mas alla de la descomposicion de subconsultas.

## Casos de uso

- Atencion al estudiantado en oficinas de becas: el pipeline responde consultas sobre plazos, tasas y requisitos citando pasajes concretos del corpus, lo que permite verificar la respuesta contra el documento fuente.
- Consultas en pidgin nigeriano: el clasificador y el planificador detectan senales en pcm, de modo que un estudiante puede preguntar en su variedad linguistica y recibir respuesta fundamentada.
- Consultas multiparte: el divisor de clausulas descompone preguntas como "cual es el plazo y que CGPA necesito" en subconsultas que se recuperan por separado y se fusionan con max-pooling.
- Gestion de enmiendas normativas: cuando un aviso nuevo modifica un plazo o un requisito, el resolvedor aplica la version mas reciente sin invalidar reglas no afectadas, util en oficinas con normativa cambiante.
- Canal de voz para accesibilidad: la transcripcion Whisper con caja editable permite a usuarios con dificultades de escritura formular consultas habladas y corregir la transcripcion antes de enviar.
- Auditoria de respuestas: el validador de citas y la salida JSON con identificadores de pasaje facilitan revisiones de cumplimiento y deteccion de respuestas no fundamentadas en produccion.
- Prototipo docente de RAG: el repositorio incluye notebooks reproducibles, tests pytest y scripts CLI para reconstruir corpus, indices y clasificadores, util como material de formacion en sistemas RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona notebooks de evaluacion (04_model_evaluation.ipynb), un conjunto de 12 pares bilingues de referencia (24 prompts), registros de salidas end-to-end y un fichero classifier_comparison.json, pero no se incluyen cifras numericas de MMLU, HumanEval, GSM8K ni metricas de recuperacion o clasificacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el generador Qwen2.5-1.5B-Instruct puede ejecutarse en CPU y el Qwen2.5-3B-Instruct requiere CUDA.
- GPU recomendadas: no se especifican modelos concretos; la configuracion distingue entre ruta CPU (1.5B) y ruta CUDA (3B).
- Cabe en GPU de consumo: probablemente si para el generador de 1.5B y 3B en cuantizacion, pero no se documentan requisitos ni cuantizaciones concretas.
- Opciones de despliegue: aplicacion Gradio local (por defecto en http://127.0.0.1:7860); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros sistemas RAG, helpdesks o asistentes de dominio acotado, ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- El corpus es sintetico y acotado a ocho avisos PDF y una tabla CSV de una institucion ficticia (ZIT); no es un asistente de proposito general ni transferible directamente a otros dominios sin reconstruir corpus e indices.
- El alcance linguistico se limita a ingles y pidgin nigeriano; no hay soporte documentado para castellano ni otras lenguas.
- Riesgo de alucinacion mitigado pero no eliminado: el validador de citas suprime identificadores inventados, pero la calidad de la respuesta depende de la recuperacion y del generador.
- El dataset de intenciones es pequeno (136 peticiones, 64 familias), lo que limita la robustez del clasificador ante formulaciones fuera de distribucion.
- Las rutas de ejecucion documentadas usan PowerShell en Windows; la portabilidad a otros sistemas no se detalla.
- No se documentan sesgos conocidos, evaluaciones de seguridad ni pruebas con usuarios reales.
- La licencia MIT permite uso comercial, pero el corpus sintetico y la naturaleza de demostracion del proyecto desaconsejan su despliegue en produccion sin validacion adicional.
- El repositorio figura con 0.0 GB y sin descargas ni likes en el momento de la consulta, lo que sugiere un proyecto reciente y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Estarcode/campusdesk-ai
- Modelo base del encoder: https://huggingface.co/Davlan/afro-xlmr-small
- Modelo de embeddings: https://huggingface.co/intfloat/multilingual-e5-small
- Generador Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Generador Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
