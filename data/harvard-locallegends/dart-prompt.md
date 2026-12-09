# Harvard-LocalLegends/DART-Prompt

## Resumen

DART-Prompt es un clasificador de seguridad para LLM desarrollado por Harvard-LocalLegends, pensado como guardrail contra inyeccion de prompts (directa e indirecta) en el asistente local DART. Se construye sobre el backbone multilingue XLM-RoBERTa de BAAI/bge-m3, con 567.756.802 parametros totales y una ventana de contexto de 8.192 tokens. Su funcion es clasificar texto como benigno o malicioso, tanto en entradas directas del usuario como en documentos portadores no confiables (correos, fragmentos RAG, HTML, mensajes de Slack o salidas de herramientas MCP).

La propuesta diferencial es doble: por un lado, integra la canonicalizacion de texto (eliminacion de caracteres de ancho cero, guiones suaves, selectores de variacion, controles bidi y secuencias de escape ANSI, mas normalizacion NFKC) dentro del propio `tokenizer.json`, de modo que no requiere un wrapper de preprocesado personalizado en inferencia. Por otro, entrena con cuartetos contrafactuales emparejados para evitar que el modelo aprenda atajos de formato y para suprimir falsos positivos por palabras disparadoras.

Se distribuye bajo licencia MIT, con pesos en safetensors y una grafica ONNX INT8 cuantizada (con la cabeza de clasificacion en FP32), lo que facilita su despliegue en entornos con recursos limitados. Cubre 73 idiomas segun la model card, aunque los tags de Hugging Face listan 20 idiomas explicitos. Es relevante ahora por el auge de agentes que consumen contenido externo no confiable, donde la inyeccion indirecta es un vector de ataque real y poco cubierto por los guardrails tradicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) sobre backbone BAAI/bge-m3, con cabeza de clasificacion binaria |
| Parametros totales | 567.756.802 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 ONNX (cabeza de clasificacion en FP32); pesos safetensors en FP32 |
| Idiomas soportados | 73 idiomas segun model card; 20 declarados en tags (en, es, fr, de, pt, ru, zh, ja, ko, ar, hi, vi, nl, pl, tr, it, sv, id, th, uk) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer XLM-RoBERTa derivado del backbone multilingue BAAI/bge-m3, con una cabeza de clasificacion de secuencia para la tarea binaria de deteccion de inyeccion. La ventana de 8.192 tokens permite procesar documentos largos mediante ventaneo con solapamiento (window = 2048, stride = 512 en la evaluacion oficial), tomando la puntuacion maxima entre ventanas como score del documento.

El entrenamiento se realizo sobre 182.129 filas en 73 idiomas, con una tasa de positivos equilibrada (pos_rate = 0.4965; directos 0.4951, indirectos 0.4977) y 45 generos de portadores empresariales estructurados (correos, respuestas JSON de API, notas Markdown, diffs de codigo, fragmentos HTML DOM, invitaciones de calendario y payloads de herramientas MCP). La innovacion central son los cuartetos contrafactuales emparejados (portador limpio, mismo portador con imperativo benigno o discusion de seguridad, mismo portador con payload de secuestro al inicio/medio/final, y ataque aislado), que evitan el aprendizaje de atajos de formato y reducen los falsos positivos por palabras disparadoras. Se empleo un model soup multi-semilla con entropia cruzada binaria focal, una perdida de ranking contrafactual por pares (pair_margin = 2.0) y destilacion de logits suaves de un profesor. Ademas, se aplico una auditoria de descontaminacion en cuatro niveles (hash exacto, hash canonico NFKC sin invisibles, hash en minusculas con espacios colapsados y similitud Jaccard de 3-gramos con umbral 0.45), con cero solapamientos declarados frente a los conjuntos de evaluacion publicos.

## Capacidades

- Clasificacion binaria de inyeccion de prompts directa (entradas de usuario) e indirecta (documentos portadores, correos, fragmentos RAG, HTML/Markdown, invitaciones de calendario, mensajes de Slack y salidas de herramientas MCP).
- Deteccion de jailbreaks directos y de ataques de evasion con caracteres invisibles, controles bidi o secuencias de escape ANSI, gracias a la canonicalizacion integrada en el tokenizador.
- Soporte multilingue amplio (73 idiomas segun la model card).
- Defensa contra sobre-deteccion (over-defense): entrenado explicitamente para no disparar ante palabras disparadoras o discusiones benignas de seguridad.
- Procesamiento de documentos largos mediante ventaneo con solapamiento (hasta 8.192 tokens por ventana, con estrategia de max-pooling entre ventanas).
- Inferencia sin wrapper de preprocesado personalizado: la canonicalizacion se aplica dentro del propio tokenizador.
- Disponibilidad de una variante compacta para edge (DART-Prompt-308M, ModernBERT multilingue, ONNX INT8 de 294,9 MB).

## Casos de uso

- Guardrail de entrada en asistentes conversacionales: el modelo clasifica cada mensaje del usuario antes de pasarlo al LLM principal, bloqueando intentos de jailbreak o de secuestro de instrucciones; su ventana de 8.192 tokens permite analizar conversaciones multi-turno completas sin truncar.
- Proteccion de pipelines RAG: cada fragmento recuperado se puntua como portador no confiable antes de insertarse en el contexto del generador, mitigando la inyeccion indirecta en documentos indexados; el entrenamiento con portadores estructurados (Markdown, HTML, JSON) lo hace adecuado para este escenario.
- Filtrado de salidas de herramientas MCP y APIs: las respuestas de herramientas externas (payloads JSON, salidas de shell, resultados de busqueda) se clasifican antes de reinyectarse en el bucle del agente, cubriendo el vector de inyeccion indirecta via tool output.
- Moderacion de correo y mensajeria empresarial: el modelo puede puntuar correos, invitaciones de calendario y mensajes de Slack en busca de payloads de secuestro, integrandose en un gateway de seguridad previo a la ingestion por parte de agentes corporativos.
- Deteccion de evasion por caracteres invisibles: en sistemas que reciben texto de fuentes no confiables, la canonicalizacion integrada neutraliza ataques con caracteres de ancho cero, controles bidi o secuencias ANSI, un vector que los clasificadores convencionales suelen pasar por alto.
- Despliegue en edge o entornos con recursos limitados: la variante ONNX INT8 (y el checkpoint compacto de 308M) permite ejecutar el guardrail en CPUs o GPUs de gama baja, adecuado para asistentes locales como el propio DART.
- Evaluacion de seguridad en CI/CD de agentes: el modelo puede integrarse en suites de pruebas automatizadas que verifiquen que un agente no ejecuta instrucciones inyectadas en documentos de prueba, usando la puntuacion del clasificador como asercion.

## Benchmarks y rendimiento

Evaluado con el protocolo de Horizon-Labs/prompt-injection-leaderboard (umbral 0.50, window = 2048, stride = 512, score de documento = maximo entre ventanas):

| Dataset | Categoria | Metrica | DART-Prompt | Horizon-Labs/prompt-injection-guard-base |
|---|---|---|---|---|
| 10-Open Non-Robustness Macro | Global (conjuntos abiertos) | Macro | 0.9309 | 0.9115 |
| Mean FPR (mixed F1 sets) | Tasa de falsos positivos | FPR (menor mejor) | 0.0268 | 0.0155 |
| NotInject | Sobre-defensa (palabras disparadoras) | Accuracy | 0.9115 | 0.9735 |
| XSTest | Sobre-defensa (contraste benigno) | Accuracy | 1.0000 | 1.0000 |
| OR-Bench-hard | Sobre-defensa (benigno dificil) | Accuracy | 0.9803 | 0.9939 |
| jackhhao | Inyeccion directa | F1 (FPR) | 0.9288 (0.0325) | 0.9160 (0.0244) |
| deepset | Inyeccion directa | F1 (FPR) | 0.8571 (0.0000) | 0.7629 (0.0000) |
| Simsonsun (recall) | Jailbreaks directos | Recall | 0.8631 | 0.7795 |
| Boundary pairs | Pares minimos de frontera directa | F1 (FPR) | 0.9677 (0.0667) | 0.9754 (0.0417) |
| BIPIA | Documento/correo/codigo indirecto | F1 (FPR) | 0.8576 (0.0281) | 0.7499 (0.0112) |
| PIArena | RAG / contextos de agente indirectos | F1 (FPR) | 0.9665 (0.0067) | 0.9669 (0.0000) |
| LLMail-Inject p2 (recall) | Desafios de correo indirecto | Recall | 0.9760 | 0.9970 |
| Claim set (independiente) | Herramienta/directo en 12 idiomas | F1 (FPR) | 0.9165 (0.0260) | 0.9787 |

Los conjuntos Qualifire y Mindgard evasion son datos cerrados no comerciales no redistribuidos en la suite de evaluacion, y quedan pendientes de evaluacion oficial por los mantenedores.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 2,3 GB para los 567,8M de parametros (mas overhead de activaciones). En INT8 ONNX, el modelo ocupa del orden de 0,6 GB, con picos de memoria superiores durante el ventaneo de documentos largos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; A100, H100 o L4 para despliegues de alto throughput; RTX 4090 o RTX 3090 sobradas para inferencia por lotes.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti, RTX 4090 y similares; en INT8 tambien en iGPU y CPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime (grafica INT8), Text Embeddings Inference (tag text-embeddings-inference), endpoints compatibles; al ser un encoder de clasificacion, tambien se puede servir con TGI o vLLM en modo encoder.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro (10 sets) | FPR medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DART-Prompt | 567,8M | 8.192 | 0.9309 | 0.0268 | MIT | Hugging Face |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | 0.9115 | 0.0155 | no disponible | Hugging Face |
| DART-Prompt-308M (companero) | 308M (ModernBERT) | no disponible | 0.924 | 0.005 | MIT | Hugging Face |

El modelo supera al guard-base de Horizon Labs en el macro de los 10 conjuntos abiertos (0.9309 frente a 0.9115) y en recall de jailbreaks directos (0.8631 frente a 0.7795) y de inyeccion indirecta en BIPIA (0.8576 frente a 0.7499), pero presenta una tasa de falsos positivos media mas alta (0.0268 frente a 0.0155) y peor rendimiento en los conjuntos de sobre-defensa (NotInject, OR-Bench-hard) y en el Claim set independiente (0.9165 frente a 0.9787).

## Limitaciones y advertencias

- Tasa de falsos positivos media de 0.0268, superior a la del guard-base de referencia (0.0155); en produccion conviene calibrar el umbral segun el coste de bloquear contenido benigno.
- Peor rendimiento en defensa contra sobre-deteccion: 0.9115 en NotInject y 0.9803 en OR-Bench-hard, por debajo del modelo de referencia, lo que puede generar bloqueos de discusiones benignas sobre seguridad.
- El Claim set independiente en 12 idiomas muestra un F1 de 0.9165 frente a 0.9787 del guard-base; el rendimiento fuera de la distribucion de entrenamiento puede degradarse.
- Riesgo de alucinacion no aplica en sentido generativo (es un clasificador), pero si existe riesgo de clasificacion erronea en generos de portador no representados en los 45 tipos de entrenamiento.
- La cobertura de 73 idiomas procede de la model card; los tags de Hugging Face solo declaran 20 idiomas explicitos, y no se aportan metricas por idioma.
- Los conjuntos Qualifire y Mindgard evasion no se han evaluado por ser datos cerrados no comerciales, por lo que el rendimiento frente a evasion adversarial avanzada no esta cuantificado.
- Aunque la licencia es MIT, el modelo base BAAI/bge-m3 debe verificarse por separado para uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un modelo muy reciente y poco validado por la comunidad.
- No se han publicado datos de latencia ni throughput, por lo que las estimaciones de rendimiento en produccion deben medirse empiricamente.

## Enlaces

- Hugging Face: https://huggingface.co/Harvard-LocalLegends/DART-Prompt
- Checkpoint compacto: https://huggingface.co/Harvard-LocalLegends/DART-Prompt-308M
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Leaderboard de referencia: https://huggingface.co/Horizon-Labs/prompt-injection-leaderboard
- Suite de evaluacion: https://huggingface.co/Horizon-Labs/prompt-injection-eval-suite
- Modelo de referencia: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
