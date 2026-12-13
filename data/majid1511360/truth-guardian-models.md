# Majid1511360/truth-guardian-models

## Resumen

Truth Guardian es un conjunto de modelos y artefactos publicados por el autor Majid1511360 bajo el identificador `Majid1511360/truth-guardian-models`. No se trata de un unico modelo generativo, sino de un paquete de detectores de alucinaciones, verificadores y modelos auxiliares (voz, vision, fusion, trazado de agentes) que alimentan una aplicacion de escritorio llamada Truth Guardian. El repositorio ocupa 39,1 GB y contiene 409 archivos, incluidos pesos en safetensors, ONNX, GGUF y joblib, ademas de una enciclopedia offline de 17,13 GB.

El componente de mayor tamano con pesos declarados en safetensors suma 1.720.574.976 parametros, aunque el repositorio agrega varios modelos independientes de distinta naturaleza (ModernBERT, mDeBERTa, Whisper, Qwen3-VL, Qwen3.6-35B-A3B, MiniLM, entre otros). La propuesta es relevante porque aborda la deteccion de alucinaciones en pipelines RAG y en ejecuciones de agentes con un enfoque multi-senal: deteccion de palabras exactas, cambios sutiles de significado, contexto largo, verificacion de respuestas cortas y clasificacion del tipo de error.

La licencia es inusual: los modelos propios del equipo estan cerrados hasta el 16 de febrero de 2027 y pasan a Apache-2.0 a partir de esa fecha, con excepciones por modelo (algunos quedan en CC BY-SA 4.0 y otros en uso no comercial). El repositorio incluye ademas copias sin modificar de terceros bajo sus propias licencias. La model card esta parcialmente truncada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: ModernBERT-base, mDeBERTa-v3-base, MiniLM-L6, cross-encoder NLI, Whisper large-v3-turbo (CTranslate2), Qwen3-VL-2B-Instruct (GGUF), Qwen3.6-35B-A3B (GGUF IQ2_M), regresion logistica y gradient boosting |
| Parametros totales | 1.720.574.976 (suma declarada en safetensors); el repo contiene ademas modelos GGUF y ONNX de terceros |
| Parametros activos | No disponible (el unico MoE es Qwen3.6-35B-A3B, usado como juez offline; no se detalla su configuracion activa) |
| Longitud de contexto | 4096 tokens en TG4 (detector de contexto largo); no disponible para el resto de componentes |
| Tipos de cuantizacion | GGUF Q4_K_M y mmproj Q8_0 (vision), GGUF IQ2_M (juez), CTranslate2 int8 (audio), ONNX para CPU (HHEM) |
| Idiomas soportados | Ingles, persa y multilingue (espanol, chino, frances, arabe en TG_FUSION_MULTI); no se detalla la lista completa |
| Licencia | `truth-guardian-closed-until-2027-02-16-then-apache-2.0` con excepciones por modelo (CC BY-SA 4.0 y no comercial para investigacion y docencia) |
| Formato de pesos | safetensors, ONNX, GGUF, joblib, CTranslate2 |

## Arquitectura y entrenamiento

El sistema no es un transformer unico sino un ensemble de detectores especializados. TG1 (`p1-exact-words`) es un ModernBERT-base afinado sobre el split de entrenamiento de RAGTruth para detectar palabras exactas en frases marcadas. TG2 (`p2-persian`) usa mDeBERTa-v3-base entrenado primero en RAGTruth y luego en PsiloQA para persa y multilingue. TG3 (`p3-meaning-flips`) es un cross-encoder NLI (`nli-deberta-v3-base`) para cambios sutiles de significado. TG4 (`p4-long-context`) es otro ModernBERT-base con ventana de 4096 tokens para contexto largo. TG6 (`p6-short-answers`) es un mDeBERTa NLI entrenado sobre SQuAD v1.1 para verificar pregunta y respuesta contra el pasaje, entrenado dos veces y promediado. TG7 (`p7-error-type`) clasifica el tipo de error (conflicto o sin base, evidente o sutil) a partir de TG4.

La fusion se realiza con TG_FUSION (regresion logistica mas gradient boosting sobre las senales) y TG_FUSION_MULTI (multilingual-e5-small mas senales XNLI de mDeBERTa). TG_TRACER identifica que paso de una ejecucion de agente fallo. TG5 (`p5-agent-judge`) no fue entrenado por el equipo: es Qwen3.6-35B-A3B en GGUF IQ2_M usado como juez offline. TG_AUDIO es Whisper large-v3-turbo con decodificador afinado en FLEURS train y convertido a CTranslate2 int8. TG_IMAGE es Qwen3-VL-2B-Instruct con LoRA de lenguaje y vision fusionados (PixMo-Cap, PixMo-AMA, PixMo-Docs, TextVQA, COCO, FLEURS). No se detalla el numero total de tokens de entrenamiento ni la composicion completa de los datasets mas alla de los nombres citados.

## Capacidades

- Deteccion de alucinaciones en respuestas generadas por RAG, con senales de palabras exactas, cambios de significado y contexto largo.
- Verificacion de respuestas cortas contra el pasaje de origen (TG6), con soporte multilingue en cinco idiomas.
- Clasificacion del tipo de error: conflicto con la fuente o afirmacion sin base, evidente o sutil (TG7).
- Fusion de senales para una puntuacion agregada de veracidad (TG_FUSION y TG_FUSION_MULTI).
- Trazado de errores en ejecuciones de agentes multi-paso (TG_TRACER), identificando el paso que fallo.
- Juicio offline de una ejecucion completa de agente mediante Qwen3.6-35B-A3B (TG5).
- Transcripcion de voz con Whisper large-v3-turbo afinado (TG_AUDIO), con salida CTranslate2 int8.
- Descripcion de imagenes y respuesta a preguntas visuales con Qwen3-VL-2B-Instruct (TG_IMAGE), con LoRA fusionado y salida GGUF.
- Deteccion de palabras exactas en persa y multilingue (TG2).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente cubiertas por TG_TRACER y TG5, no por un modelo generativo propio.
- Modo thinking: no disponible.

## Casos de uso

- Verificacion de respuestas en pipelines RAG: TG1, TG3 y TG4 permiten marcar frases sospechosas y cambios sutiles de significado en la respuesta antes de mostrarla al usuario, usando la ventana de 4096 tokens de TG4 para pasajes largos.
- Atencion al cliente automatizada con control de alucinaciones: TG_FUSION agrega las senales de los detectores y ofrece una puntuacion de veracidad por respuesta, adecuada para filtrar respuestas antes de enviarlas.
- Verificacion de respuestas cortas en asistentes de FAQ: TG6 comprueba pregunta y respuesta contra el pasaje recuperado y alcanza AUROC de 0,977 a 0,994 en cuatro idiomas distintos del ingles en los casos XQuAD de la aplicacion.
- Auditoria de ejecuciones de agentes: TG_TRACER identifica el paso concreto que fallo en una ejecucion de agente, con un 83% de acierto al situar el paso dentro de uno del correcto en las ejecuciones del equipo.
- Transcripcion de audio multilingue: TG_AUDIO reduce la tasa media de errores por palabra de 0,221 a 0,092 en siete idiomas sobre FLEURS test, adecuado para dictado y subtitulado.
- Descripcion de imagenes con control de objetos inventados: TG_IMAGE reduce CHAIRi a 0,072 en las dos primeras frases y nombra el 57% de los objetos frente al 33% del modelo base, util para accesibilidad y catalogacion.
- Deteccion de alucinaciones en persa: TG2 ofrece AUROC de 0,788 a 0,885 en respuestas persas sobre PsiloQA dev, para sistemas de QA en ese idioma.
- Clasificacion del tipo de error en revision editorial: TG7 distingue conflicto o falta de base con exactitud de 0,948 y macro F1 de 0,940 sobre 830 frases marcadas de RAGTruth dev.

## Benchmarks y rendimiento

| Componente | Metrica | Resultado |
|---|---|---|
| TG1 (`p1-exact-words`) | Span F1 cruzado en RAGTruth dev | 0,406 a 0,581 |
| TG2 (`p2-persian`) | AUROC en respuestas persas, PsiloQA dev (164) | 0,788 a 0,885 |
| TG3 (`p3-meaning-flips`) | AUROC de respuesta en RAGTruth dev | 0,849 a 0,884 |
| TG4 (`p4-long-context`) | Span F1 en RAGTruth dev | 0,511 a 0,603 |
| TG4 + fusion | AUROC en RAGTruth dev | 0,884 a 0,906 |
| TG6 (`p6-short-answers`) | AUROC XQuAD, ingles | 0,495 a 0,981 |
| TG6 (`p6-short-answers`) | AUROC XQuAD, otros cuatro idiomas | 0,977 a 0,994 |
| TG6 (`p6-short-answers`) | Acierto en 2053 respuestas cortas dificiles | 73% a 94% |
| TG7 (`p7-error-type`) | Exactitud en 830 frases marcadas, RAGTruth dev | 0,682 a 0,948 |
| TG7 (`p7-error-type`) | Macro F1 | 0,405 a 0,940 |
| TG_FUSION | AUROC RAGTruth dev (Kaggle, IC 95%) | 0,884 a 0,906 (IC 0,888 a 0,922) |
| TG_FUSION | AUROC RAGTruth test (bloqueado) | 0,856 |
| TG_FUSION | AUROC HaluEval QA | 0,933 |
| TG_FUSION | AUROC dialogo | 0,670 |
| TG_FUSION | AUROC resumen | 0,691 |
| TG_FUSION_MULTI | AUROC dev espanol (480) | 0,849 |
| TG_FUSION_MULTI | AUROC dev chino (587) | 0,844 |
| TG_FUSION_MULTI | AUROC dev frances (455) | 0,814 |
| TG_FUSION_MULTI | AUROC dev arabe (106) | 0,770 |
| TG_TRACER | AUROC fuera de fold, AgentHallu dev (231) | 0,562 |
| TG_TRACER | AUROC en ejecuciones del equipo (220) | 0,760 |
| TG_TRACER | Acierto del paso dentro de uno del correcto | 83% |
| TG_TRACER | AUROC AgentHallu test bloqueado | 0,534 |
| TG_AUDIO | Tasa media de errores por palabra, FLEURS test, siete idiomas | 0,221 a 0,092 |
| TG_AUDIO | Tasa de errores por palabra en persa | 0,560 a 0,131 |
| TG_IMAGE | CHAIRi en 300 imagenes COCO dev, dos primeras frases | 0,072 (base 0,116 en descripcion completa, 0,152 en la propia) |
| TG_IMAGE | Porcentaje de objetos nombrados | 57% (base 33%) |
| TG5 | AUROC AgentHallu dev (231 ejecuciones, IC 95%) | 0,647 (IC 0,571 a 0,717) |
| TG_PROFILES | AUROC QA en 450 no vistas | 0,874 a 0,912 |
| TG_PROFILES | AUROC dialogo | 0,660 a 0,725 |
| TG_PROFILES | AUROC resumen | 0,658 a 0,791 |

## Requisitos de hardware

- TG1, TG3, TG4 y TG7 ocupan entre 0,30 y 0,75 GB cada uno y pueden ejecutarse en CPU o en GPU consumer con pocos GB de VRAM.
- TG2 y TG6 ocupan 0,57 GB cada uno; tambien viables en CPU.
- TG_AUDIO ocupa 0,82 GB en CTranslate2 int8 y esta pensado para ejecutarse en el procesador de un ordenador.
- TG_IMAGE ocupa 1,55 GB en GGUF Q4_K_M con mmproj Q8_0 para llama.cpp; cabe en GPU consumer con al menos 4 GB de VRAM.
- TG5 (Qwen3.6-35B-A3B en IQ2_M) ocupa 12,96 GB; requiere al menos 16 GB de VRAM o memoria unificada para inferencia comoda.
- El repositorio completo ocupa 39,1 GB, incluida la enciclopedia offline de 17,13 GB.
- Opciones de despliegue: llama.cpp (GGUF), faster-whisper (CTranslate2), ONNX Runtime para CPU (HHEM), scikit-learn para los modelos de fusion y perfiles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Truth Guardian (conjunto) | 1.720.574.976 en safetensors, mas componentes GGUF/ONNX | 4096 en TG4 | Ensemble de detectores de alucinacion y verificadores | Cerrada hasta 2027-02-16, luego Apache-2.0 con excepciones | Hugging Face, 453 descargas |
| HHEM-2.1-open (vectara) | No disponible | No disponible | Detector de alucinacion unico | Apache-2.0 | Incluido en el repo como ONNX |
| Qwen3-VL-2B-Instruct | 2B | No disponible | Vision-lenguaje | No disponible | Incluido como base de TG_IMAGE |
| Qwen3.6-35B-A3B | 35B totales, MoE | No disponible | Juez offline de ejecuciones de agente | Apache-2.0 | Incluido como TG5 en IQ2_M |

No se dispone de comparativas directas con otros ensembles de deteccion de alucinaciones en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia mantiene los modelos propios cerrados hasta el 16 de febrero de 2027; el uso comercial antes de esa fecha no esta permitido.
- TG_IMAGE queda restringido a investigacion y docencia no comercial a partir de 2027, y TG6 pasa a CC BY-SA 4.0 en esa fecha, lo que impone obligaciones de compartir bajo la misma licencia.
- El repositorio incluye copias de terceros bajo sus propias licencias (HHEM Apache-2.0, Qwen Apache-2.0), que deben respetarse por separado.
- Los AUROC en dominios de dialogo y resumen son bajos (0,670 y 0,691 en TG_FUSION), lo que limita su uso en esos escenarios.
- TG_TRACER tiene un AUROC de 0,562 fuera de fold y 0,534 en el test bloqueado, cercano al azar en ese conjunto.
- TG5 presenta un AUROC de 0,647 en AgentHallu dev, con intervalo de confianza amplio (0,571 a 0,717).
- La model card esta truncada en la informacion disponible; faltan detalles de la enciclopedia offline y de varios componentes.
- No se detallan sesgos conocidos, composicion completa de datasets ni evaluaciones de robustez frente a ataques adversariales.
- El sistema esta disenado como aplicacion de escritorio con verificacion de integridad por SHA-256, no como API de servicio; su integracion en produccion requiere adaptacion.
- No hay informacion sobre tool calling, function calling ni modo thinking en los modelos propios.

## Enlaces

- Hugging Face: https://huggingface.co/Majid1511360/truth-guardian-models
- Repositorio GitHub del proyecto: mencionado en la model card como origen del codigo y del script `Get-Truth-Guardian.bat`, sin URL concreta en la informacion disponible.
- HHEM-2.1-open (vectara): https://huggingface.co/vectara/hallucination_evaluation_model (referencia de revision de9a5e6b citada en la model card)
- Qwen3-VL-2B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct (base de TG_IMAGE)
- Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B (base de TG5)
- Archivo GGUF de bartowski para Qwen3.6-35B-A3B: referenciado en la model card sin URL concreta.
- RAGTruth, PsiloQA, SQuAD v1.1, XQuAD, FLEURS, HaluEval, AgentHallu, PixMo, TextVQA y COCO: citados como datasets de entrenamiento y evaluacion, sin enlaces en la informacion disponible.
