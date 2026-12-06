# flintglass/PrismVerify-9B-v2

## Resumen

PrismVerify-9B-v2 es un modelo de verificacion de fidelidad (faithfulness) y deteccion de alucinaciones en pipelines de RAG, desarrollado por Flintglass Labs. Se construye como un fine-tuning del modelo base Qwen/Qwen3.5-9B (Apache-2.0) mediante aprendizaje por refuerzo con GRPO sobre pares contrafactuales, y su tarea es actuar como juez estricto que dictamina si una afirmacion esta respaldada por un contexto dado. El modelo devuelve una salida JSON estructurada con veredicto (FAITHFUL, UNSUPPORTED o CONTRADICTION), flag de alucinacion y justificacion basada en evidencia.

El modelo resuelve el problema de la evaluacion automatica de groundedness en sistemas RAG, donde un LLM puede generar afirmaciones no respaldadas por las fuentes recuperadas. Frente al modelo base, el autor reporta mejoras de +7,96 puntos en el promedio macro F1 sobre cinco benchmarks de alucinaciones (8.857 documentos) y una reduccion de la tasa de falsos positivos de 3,4x en RAGTruth-Test. Con 9.653.104.368 parametros totales, se posiciona en la categoria de 9B densos y, segun los datos del autor, iguala o supera a modelos densos de 27B en esta tarea especifica.

La relevancia actual radica en que ofrece una alternativa open source (Apache-2.0) para sustituir a jueces LLM propietarios en la evaluacion de fidelidad de sistemas RAG, con salida JSON estricta apta para pipelines automatizados y una variante GGUF cuantizada para despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5; tag de pipeline image-text-to-text) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,5 GB), Q5_K_M (6,3 GB), Q8_0 (9,2 GB); pesos base en BF16 |
| Idiomas soportados | ingles y multilingue (segun metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 fusionado) y adaptador PEFT LoRA independiente en lora/; GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de aproximadamente 9,65 mil millones de parametros. Sobre esa base se aplica un fine-tuning con PPO-Clipped GRPO (r=32, alpha=32, K=8 rollouts por prompt) en regimen puramente on-policy. La senal de recompensa combina un componente determinista de fidelidad con una penalizacion por JSON invalido, entrenada sobre el corpus PrismVerify-Corpus y pares contrafactuales de PrismVerify-Hard. El resultado se fusiona en BF16 y se publica tambien como adaptador LoRA independiente.

La innovacion principal es el enfoque de pares contrafactuales: para una misma evidencia se generan afirmaciones fieles y afirmaciones alteradas, de modo que el modelo aprende a discriminar diferencias sutiles (por ejemplo, cifras cambiadas) en lugar de solo detectar texto no relacionado. El entrenamiento busca ademas una salida JSON estricta y determinista, con decodificacion a temperatura 0 y sin modo de razonamiento (enable_thinking=False) en la evaluacion reportada.

## Capacidades

- Verificacion de fidelidad: clasifica una afirmacion respecto a un contexto como FAITHFUL, UNSUPPORTED o CONTRADICTION.
- Deteccion de alucinaciones: emite un flag booleano hallucinated junto con justificacion basada en evidencia.
- Salida JSON estructurada: el autor reporta 100,0% de validez JSON estricta en 5 de 6 suites evaluadas.
- Evaluacion de RAG: actua como juez (llm-as-a-judge) para groundedness y faithfulness en pipelines de recuperacion.
- Razonamiento sobre pares contrafactuales: detecta discrepancias finas entre contexto y afirmacion (cifras, entidades, relaciones).
- Capacidad multimodal potencial: el pipeline declarado es image-text-to-text y el quickstart usa AutoModelForImageTextToText, aunque no se documentan tareas de vision en la model card.
- Multilingue: los metadatos declaran soporte multilingue, con evaluacion reportada solo en ingles.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion automatica de pipelines RAG: el modelo se inserta como juez tras la generacion para comprobar si cada afirmacion esta respaldada por los documentos recuperados, sustituyendo revisiones manuales o jueces propietarios.
- Control de calidad en atencion al cliente: verificar que las respuestas generadas sobre politicas, precios o plazos coinciden con la base de conocimiento antes de enviarlas al usuario.
- Deteccion de alucinaciones en dominios financieros: aunque su rendimiento en FinQA-OOD es el mas bajo (49,28% macro F1), la mejora de +19,93 puntos frente al base lo hace util como filtro de primera linea en resumenes de informes.
- Validacion de resumenes largos: con resultados de 93,90% macro F1 en LongRAG-Bench, puede auditar resumenes de documentos extensos comprobando fidelidad oracion a oracion.
- Monitorizacion en produccion: al devolver JSON estricto, se integra en pipelines de CI/CD o en observabilidad de LLM para registrar tasas de alucinacion por version del sistema.
- Generacion de datasets de evaluacion: usar el modelo para etiquetar pares contexto-afirmacion a gran escala y construir conjuntos de test de groundedness.
- Filtrado previo a publicacion: en sistemas de documentacion tecnica, bloquear respuestas que contradigan la fuente antes de exponerlas.

## Benchmarks y rendimiento

Datos reportados por el autor, evaluados con temperature=0, enable_thinking=False, parser JSON estricto y sin LLM-as-a-judge, sobre 9.923 documentos estrictamente reservados:

| Benchmark | Documentos | Qwen3.5-9B base | PrismVerify-9B-v2 | Delta |
|---|---:|---:|---:|---:|
| Promedio macro F1 (5 benchmarks) | 8.857 | 67,65% | 75,61% | +7,96 pts |
| Promedio F1 de alucinacion (5 benchmarks) | 8.857 | 68,30% | 70,63% | +2,33 pts |
| RAGTruth-Test | 2.700 | 72,42% macro F1 (37,6% FPR) | 82,31% macro F1 (11,2% FPR) | +9,89 pts / FPR 3,4x menor |
| HaluEval-Test | 1.500 | 65,82% macro F1 (50,1% FPR) | 71,56% macro F1 (32,1% FPR) | +5,74 pts / -18,0 FPR |
| DocNLI-Test | 2.000 | 77,77% macro F1 (32,1% FPR) | 81,02% macro F1 (12,6% FPR) | +3,25 pts / FPR 2,5x menor |
| FinQA-OOD | 1.657 | 29,35% macro F1 (80,6% FPR) | 49,28% macro F1 (44,7% FPR) | +19,93 pts / -35,9 FPR |
| LongRAG-Bench | 1.000 | 92,89% macro F1 (10,6% FPR) | 93,90% macro F1 (7,4% FPR) | +1,01 pts / -3,2 FPR |
| PrismVerify-Hard (OOD) | 1.066 | 96,48% F1 / 93,06% pairwise (4,88% FPR) | 98,39% F1 / 96,81% pairwise (0,38% FPR) | +3,75 pairwise / FPR 12,8x menor |

El autor afirma que el promedio macro F1 de 75,61% supera al del Qwen/Qwen3.8-27B base (75,55%), aunque esta comparacion no se detalla por benchmark en la informacion disponible.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 19,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda 24 GB o mas.
- VRAM en cuantizacion GGUF: Q4_K_M unos 5,5 GB, Q5_K_M unos 6,3 GB y Q8_0 unos 9,2 GB.
- GPU consumer: cabe en tarjetas de 8 GB con Q4_K_M (ajustado), en 12-16 GB con Q5_K_M o Q8_0, y en 24 GB (RTX 3090/4090) en BF16.
- GPU profesionales: A100 40/80 GB y H100 para BF16 con lotes grandes o contexto largo.
- Despliegue: transformers (referencia del autor), llama.cpp y Ollama mediante los GGUF publicados; vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (5 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-9B-v2 | 9,65B | no disponible | 75,61% | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | 67,65% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | 75,55% | no disponible | Hugging Face |
| PrismVerify-9B (v1) | ~9B | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros verificadores de alucinaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en dominios especializados es bajo: 49,28% macro F1 en FinQA-OOD, con un 44,7% de falsos positivos, lo que limita su uso directo en QA financiero sin calibracion.
- La tasa de falsos positivos en HaluEval-Test sigue siendo alta (32,1%), por lo que puede marcar como no fieles afirmaciones correctas.
- La evaluacion reportada es del propio autor y no ha sido replicada de forma independiente; los numeros deben tratarse con cautela.
- El modelo esta optimizado para ingles; el soporte multilingue se declara en metadatos pero no se aportan resultados por idioma.
- Riesgo de alucinacion del propio juez: al ser un LLM, puede generar justificaciones plausibles pero incorrectas, aunque la salida este estructurada.
- La longitud de contexto no esta documentada, lo que impide planificar su uso con documentos largos sin pruebas previas.
- Licencia Apache-2.0 permite uso comercial, pero no se especifican terminos adicionales ni garantias por parte de Flintglass Labs.
- El modelo esta disenado exclusivamente como verificador; no debe emplearse como generador de texto general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-9B-v2
- GGUF cuantizados: https://huggingface.co/flintglass/PrismVerify-9B-v2-GGUF
- Version anterior: https://huggingface.co/flintglass/PrismVerify-9B
- Coleccion Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
