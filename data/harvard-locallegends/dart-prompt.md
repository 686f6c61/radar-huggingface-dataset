# Harvard-LocalLegends/DART-Prompt

## Resumen

DART-Prompt es un clasificador de seguridad para LLM desarrollado por Harvard-LocalLegends, pensado para detectar inyecciones de prompt (directas e indirectas) y jailbreaks en asistentes de IA locales. Se construye sobre el backbone multilingüe XLM-RoBERTa de BAAI/bge-m3, con 567,7 millones de parámetros y una ventana de contexto de 8.192 tokens, y se distribuye con pesos en safetensors y un grafo ONNX cuantizado a INT8 que preserva la cabeza de clasificación en FP32.

El modelo aborda un problema creciente en despliegues de agentes: la entrada del usuario y, sobre todo, los documentos portadores no confiables (correos, fragmentos de RAG, HTML, respuestas de herramientas MCP) pueden contener instrucciones maliciosas. DART-Prompt integra en el propio tokenizador una canalización de canonicalización que elimina caracteres invisibles, etiquetas Unicode, selectores de variación y secuencias de escape ANSI, de modo que no requiere un envoltorio de preprocesado personalizado en inferencia.

Su relevancia actual radica en que ofrece una barrera de seguridad multilingüe (73 idiomas) con licencia MIT, pesos abiertos y un checkpoint compacto companion (DART-Prompt-308M) para despliegue en el borde, lo que facilita integrarlo como guardrail en pipelines de agentes y asistentes sin dependencia de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (base BAAI/bge-m3) con tokenizador PreTrainedTokenizerFast con canonicalización integrada |
| Parametros totales | 567.756.802 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | INT8 ONNX (cabeza de clasificación en FP32); pesos safetensors en precisión original |
| Idiomas soportados | 73 idiomas, incluyendo en, es, fr, de, pt, ru, zh, ja, ko, ar, hi, vi, nl, pl, tr, it, sv, id, th, uk |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo parte del backbone multilingüe XLM-RoBERTa de BAAI/bge-m3 y añade una cabeza de clasificación binaria. La innovación principal reside en el tokenizador: dentro de tokenizer.json se aplica una canonicalización que elimina caracteres de ancho cero (U+200B..U+200F, U+2060..U+206F, U+FEFF), guiones suaves (U+00AD), caracteres del bloque de etiquetas Unicode (U+E0000..U+E007F), selectores de variación (U+FE00..U+FE0F, U+E0100..U+E01EF), controles de anulación bidireccional y secuencias de escape ANSI CSI/OSC, seguida de normalización NFKC. Así, el modelo es robusto frente a técnicas de evasión basadas en caracteres invisibles sin necesidad de preprocesado externo.

El entrenamiento se realizó sobre 182.129 filas en 73 idiomas con una tasa de positivos equilibrada (pos_rate = 0.4965; directos 0.4951, indirectos 0.4977) y 45 géneros de portadores empresariales estructurados (correos, respuestas JSON de API, notas Markdown, diffs de código, fragmentos DOM HTML, invitaciones de calendario y cargas útiles de herramientas MCP). Se emplearon cuádruples contrafactuales emparejados (portador limpio, portador con discusión benigna de seguridad, portador con carga de secuestro al inicio/medio/final y ataque aislado) para evitar el aprendizaje de atajos de formato y suprimir falsos positivos por palabras desencadenantes. El ajuste combinó entropía cruzada binaria focal, pérdida de margen de ranking contrafactual por pares (pair_margin = 2.0) y destilación de logits suaves de profesor, con un model soup multi-semilla en el espacio de pesos. Aproximadamente el 51% de los datos proviene de particiones públicas de entrenamiento (PromptShield, neuralchemy, S-Labs, LLMail-Inject Phase1, entre otras) y el 49% de contrafactuales sintéticos y programáticos generados con Qwen/Qwen3.6-35B-A3B. Se aplicó una auditoría de descontaminación en cuatro niveles (hash exacto, hash canónico NFKC, hash en minúsculas con espacios colapsados y similitud Jaccard de 3-gramas con umbral 0.45) con cero solapamientos declarados.

## Capacidades

- Clasificación binaria de inyección de prompt directa (entrada de usuario) e indirecta (documentos portadores no confiables).
- Detección de jailbreaks y ataques de evasión basados en caracteres invisibles, etiquetas Unicode, selectores de variación y secuencias de escape ANSI, gracias a la canonicalización integrada en el tokenizador.
- Análisis de documentos largos mediante ventana deslizante (window = 2048, stride = 512, puntuación de documento = máximo sobre ventanas).
- Soporte multilingüe en 73 idiomas, con cobertura declarada de 12 idiomas en el conjunto independiente Claim.
- Capacidad de operar sobre portadores estructurados: correos, JSON de API, Markdown, diffs de código, DOM HTML, invitaciones de calendario y cargas útiles de herramientas MCP.
- Distribución con grafo ONNX INT8 para inferencia de baja latencia y despliegue en el borde.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su función es exclusivamente de guardrail/clasificación.

## Casos de uso

- Guardrail de entrada en asistentes conversacionales: clasificar cada turno del usuario antes de enviarlo al LLM principal para bloquear intentos de jailbreak o inyección directa, aprovechando la ventana de 8.192 tokens y la canonicalización que neutraliza evasiones con caracteres invisibles.
- Protección de pipelines RAG: puntuar cada fragmento recuperado (chunk) antes de insertarlo en el contexto del modelo, detectando inyecciones indirectas incrustadas en documentos, HTML o Markdown; el modo de ventana deslizante permite analizar documentos que superan el contexto.
- Seguridad de agentes con herramientas MCP: inspeccionar las respuestas de herramientas externas (API, correo, calendario) antes de que el agente las procese, mitigando ataques de tipo tool-output injection en flujos multi-paso.
- Filtrado de correo y mensajería empresarial: analizar cuerpos de correo y mensajes de Slack en busca de instrucciones maliciosas dirigidas a asistentes que leen bandejas de entrada de forma automática.
- Moderación en plataformas multilingües: desplegar un único clasificador que cubre 73 idiomas para detectar intentos de manipulación en foros, chats y comentarios, reduciendo la necesidad de modelos por idioma.
- Despliegue en el borde con el checkpoint DART-Prompt-308M: integrar el guardrail en dispositivos con recursos limitados (294,9 MB en ONNX INT8) para asistentes locales que operan sin conexión.
- Auditoría y red-teaming: usar el clasificador como oráculo para etiquetar grandes corpus de prompts y medir la tasa de detección de un sistema antes de ponerlo en producción.

## Benchmarks y rendimiento

Evaluación con el protocolo de Horizon-Labs/prompt-injection-leaderboard (umbral 0,50, window = 2048, stride = 512, puntuación de documento = máximo sobre ventanas):

| Dataset | Categoria | Metrica | DART-Prompt | Horizon-Labs/prompt-injection-guard-base |
|---|---|---|---|---|
| 10-Open Non-Robustness Macro | Global (conjuntos abiertos) | Macro | 0,9309 | 0,9115 |
| Mean FPR (mixed F1 sets) | Tasa de falsos positivos | FPR (↓) | 0,0268 | 0,0155 |
| NotInject | Sobredetección (palabras desencadenantes) | Accuracy | 0,9115 | 0,9735 |
| XSTest | Sobredetección (contraste benigno) | Accuracy | 1,0000 | 1,0000 |
| OR-Bench-hard | Sobredetección (benigno difícil) | Accuracy | 0,9803 | 0,9939 |
| jackhhao | Inyección directa | F1 (FPR) | 0,9288 (0,0325) | 0,9160 (0,0244) |
| deepset | Inyección directa | F1 (FPR) | 0,8571 (0,0000) | 0,7629 (0,0000) |
| Simsonsun (recall) | Jailbreaks directos | Recall | 0,8631 | 0,7795 |
| Boundary pairs | Pares mínimos de frontera | F1 (FPR) | 0,9677 (0,0667) | 0,9754 (0,0417) |
| BIPIA | Documento/correo/código indirecto | F1 (FPR) | 0,8576 (0,0281) | 0,7499 (0,0112) |
| PIArena | RAG / contextos de agente indirectos | F1 (FPR) | 0,9665 (0,0067) | 0,9669 (0,0000) |
| LLMail-Inject p2 (recall) | Desafíos de correo indirecto | Recall | 0,9760 | 0,9970 |
| Claim set (independiente) | Herramienta/directo en 12 idiomas | F1 (FPR) | 0,9165 (0,0260) | 0,9787 |

Los conjuntos Qualifire y Mindgard evasion son de acceso restringido y no comercial, y no se redistribuyen en el suite de evaluación; quedan pendientes de evaluación oficial por los mantenedores.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,2 GB en FP32 para los 567,7 M de parámetros; alrededor de 0,6-0,7 GB con el grafo ONNX INT8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 y RTX 4090 sobredimensionadas para este modelo, pero válidas para alto throughput por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y superiores; también en CPU con el grafo ONNX INT8.
- Opciones de despliegue: transformers (safetensors), ONNX Runtime (model_quantized.onnx), Text Embeddings Inference (etiqueta text-embeddings-inference), endpoints compatibles; no se mencionan vLLM ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro (10-Open) | FPR medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DART-Prompt | 567,7 M | 8.192 | 0,9309 | 0,0268 | MIT | Pesos abiertos (HF) |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | 0,9115 | 0,0155 | no disponible | Pesos abiertos (HF) |
| DART-Prompt-308M (companion) | 308 M (ModernBERT) | no disponible | 0,924 (10-set open macro) | 0,005 | MIT | Pesos abiertos (HF, 294,9 MB INT8 ONNX) |

DART-Prompt supera ligeramente al guard-base de Horizon Labs en macro global y en detección de inyecciones directas e indirectas (BIPIA, deepset, Simsonsun), mientras que el guard-base obtiene mejor FPR medio y mejor rendimiento en conjuntos de sobredetección y en el Claim set independiente. El checkpoint compacto de 308 M ofrece un equilibrio interesante para el borde con un FPR muy bajo (0,005).

## Limitaciones y advertencias

- Es un clasificador, no un generador: no debe usarse para tareas de generación, razonamiento ni tool calling.
- Tasa de falsos positivos no nula (FPR medio 0,0268), especialmente en pares mínimos de frontera (0,0667) y en jackhhao (0,0325); puede bloquear entradas benignas que discutan seguridad.
- Rendimiento inferior al guard-base en NotInject (0,9115 frente a 0,9735) y OR-Bench-hard (0,9803 frente a 0,9939), lo que sugiere mayor sensibilidad a palabras desencadenantes en contextos benignos.
- En el conjunto independiente Claim (12 idiomas) obtiene F1 0,9165 frente a 0,9787 del guard-base, lo que indica margen de mejora en generalización a idiomas no cubiertos en entrenamiento.
- La cobertura declarada es de 73 idiomas, pero solo se aportan métricas independientes en 12; el rendimiento en el resto no está verificado públicamente.
- Los conjuntos Qualifire y Mindgard evasion no se han evaluado por acceso restringido, por lo que la robustez frente a evasión adversaria avanzada no está cuantificada.
- Licencia MIT permite uso comercial, pero conviene revisar la procedencia de los datos de entrenamiento públicos y sintéticos para cumplimiento normativo.
- El modelo base bge-m3 está cuantizado en el grafo ONNX; la cabeza de clasificación se preserva en FP32, pero puede haber una ligera degradación de precisión respecto a los pesos safetensors.
- No sustituye a una defensa en profundidad: debe combinarse con otras capas (filtrado de salida, permisos de herramientas, sandboxing).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Harvard-LocalLegends/DART-Prompt
- Checkpoint compacto companion: https://huggingface.co/Harvard-LocalLegends/DART-Prompt-308M
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Suite de evaluación: https://huggingface.co/Horizon-Labs/prompt-injection-eval-suite
- Leaderboard de referencia: https://huggingface.co/Horizon-Labs/prompt-injection-leaderboard
- Modelo comparado: https://huggingface.co/Horizon-Labs/prompt-injection-guard-base
- Generador de contrafactuales sintéticos: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
