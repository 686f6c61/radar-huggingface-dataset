# Jahirrrr/Klyra-350M-Decision

## Resumen

Klyra-350M-Decision es un modelo de decisión de 350 millones de parámetros desarrollado por Polyvor Labs (publicado bajo el usuario Jahirrrr) como un fine-tuning de LiquidAI/LFM2.5-350M. Su propósito no es generar texto libre, sino evaluar en un único forward pass una pregunta cerrada sobre un contexto estructurado y devolver probabilidades calibradas. Es un modelo "System One": resuelve juicios rápidos y deterministas en lugar de razonamiento extendido.

El modelo expone tres primitivas tipadas: Noul (sí/no binario), Choice (selección única entre 2 y 26 opciones) y Score (rúbricas ordenadas de 2 a 9 niveles con puntuación esperada continua). Según la model card, alcanza el estado del arte en la categoría sub-400M sobre el split público de JevBench (231 ítems) con un 59,3 % de precisión global, y se sitúa primero entre los sistemas sub-400M publicados en ese benchmark.

Su relevancia práctica radica en que no requiere una cabeza de clasificación personalizada: usa logits restringidos a un único token candidato y escalado de temperatura post hoc por modo, por lo que funciona directamente en transformers, vLLM, llama.cpp, Ollama y LM Studio. Con 53,6 ms de latencia mediana en una sola GPU, está pensado para routing de agentes, guardrails y evaluaciones de rúbrica de baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (fine-tuning de LiquidAI/LFM2.5-350M) |
| Parámetros totales | 354.483.968 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 y Q4_K_M (GGUF, en repo separado) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (transformers); GGUF en Jahirrrr/Klyra-350M-Decision-GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura LFM2 de LiquidAI y se especializa mediante fine-tuning como clasificador de decisión de un solo paso. En lugar de generar JSON o texto libre, restringe los logits a un conjunto cerrado de tokens candidatos: Y/N para Noul, A–Z para Choice y 1–9 para Score. El entrenamiento emplea pérdida solo sobre los tokens de completado (completion only loss), suavizado de etiquetas ligero (0,05) y escalado de temperatura post hoc por modo almacenado en decision_config.json, lo que mantiene las probabilidades calibradas (ECE 0,1375; Brier 0,5389).

El diseño evita cabezas de clasificación personalizadas, de modo que el modelo es compatible con servidores estándar que exponen logprobs (vLLM, llama-server) y con llama-cpp-python para GGUF. El repositorio incluye klyra_decision.py y decision_config.json como utilidades de inferencia local. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Juicio binario (Noul): guardrails, detección de PII, comprobaciones de política y verificaciones de RAG con probabilidades calibradas de sí/no y veredicto booleano.
- Clasificación de selección única (Choice): routing de modelos o agentes entre 2 y 26 opciones, con opción ganadora, distribución completa de probabilidades y confianza.
- Evaluación por rúbrica (Score): rúbricas ordenadas de 2 a 9 niveles con puntuación esperada continua y distribución por nivel.
- Inferencia de un solo forward pass con max_tokens=1 y cero tokens de texto generado.
- Probabilidades calibradas mediante escalado de temperatura por modo.
- Compatibilidad con logprobs de servidores OpenAI-compatible (vLLM, llama-server) y con llama-cpp-python para GGUF.
- Soporte multilingüe: solo inglés.
- No se indican capacidades de generación de texto libre, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Guardrails en producción: el modelo evalúa en un forward pass si una entrada cumple una política o contiene PII, devolviendo una probabilidad calibrada de sí/no; su latencia de 53,6 ms permite interponerlo en cada petición sin degradar la experiencia.
- Routing de agentes y modelos: con Choice (hasta 26 opciones) se puede dirigir una consulta al modelo, herramienta o agente adecuado, usando la distribución de probabilidades como señal de confianza para escalar a un modelo mayor.
- Verificación de respuestas RAG: Noul permite comprobar si un fragmento recuperado respalda una afirmación antes de mostrarla al usuario, con umbrales ajustables gracias a la calibración (ECE 0,1375).
- Evaluación automática por rúbrica: Score puntúa respuestas generadas en 2 a 9 niveles con puntuación esperada continua, útil para pipelines de evaluación de calidad de texto sin coste de un LLM grande.
- Clasificación de intenciones en atención al cliente: Choice asigna tickets a categorías predefinidas con distribución de probabilidad, y la confianza baja puede derivarse a revisión humana.
- Filtrado de contenido y moderación: Noul actúa como clasificador binario de toxicidad o cumplimiento de políticas en tiempo real, ejecutable incluso en CPU con GGUF Q4_K_M.
- Enrutado en pipelines de CI/CD: como modelo de decisión ligero, puede clasificar si un cambio de código o un informe debe escalarse, sin generar texto.

## Benchmarks y rendimiento

Resultados en el split público de JevBench (231 ítems: 48 easy, 72 standard, 111 hard), autoevaluados con 0 % de solapamiento de 13-gramas:

| Sistema | Parámetros | All Public (231) | Easy | Standard | Hard (111) |
|---|---|---|---|---|---|
| Klyra-350M-Decision | 350M | 59,3 % | 97,9 % | 56,9 % | 44,1 % |
| Laya | 421M | 58,4 % | no disponible | no disponible | 35,1 % |
| GLiNER2 large | 194M | 58,0 % | no disponible | no disponible | 36,9 % |
| openJev Verdict | 151M | 55,4 % | no disponible | no disponible | no disponible |
| kev 0.5B | 500M | no disponible | no disponible | no disponible | 43,2 % |
| jeff | 400M | no disponible | no disponible | no disponible | 38,7 % |
| Open-Jev 2B | 2B | no disponible | no disponible | no disponible | 41,4 % |

Métricas adicionales: ECE 0,1375, Brier 0,5389, latencia mediana de 53,6 ms en una sola GPU y JevBench Speed Score de 96,8/100. Posición declarada: #1 entre sistemas sub-400M, #37 de 53 global y #31 de 53 en el tier Hard frente a los 52 sistemas de jevbench-v1.2-per-task.json. La model card advierte de que se trata de una autoevaluación sobre split público, no de una puntuación oficial de leaderboard con split sellado.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,7 GB en fp16 (354M parámetros) y alrededor de 0,2–0,4 GB en GGUF Q4_K_M; el repositorio pesa 1,4 GB por incluir pesos en safetensors.
- GPU recomendadas: cualquier GPU con al menos 1–2 GB de VRAM; cabe en RTX 3060, RTX 4090, A100 y H100, y también en GPUs integradas o CPU con llama.cpp.
- Cabe en GPU consumer: sí, con margen amplio; incluso en CPU con cuantización Q4_K_M.
- Opciones de despliegue: transformers, vLLM, llama.cpp, llama-server, llama-cpp-python, Ollama y LM Studio; también servidores OpenAI-compatible que expongan logprobs.
- Latencia y throughput: 53,6 ms de latencia mediana en una sola GPU (JevBench Speed Score 96,8/100); no se indica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | JevBench All Public | JevBench Hard | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Klyra-350M-Decision | 350M | no disponible | 59,3 % | 44,1 % | lfm1.0 | Hugging Face (safetensors + GGUF) |
| Laya | 421M | no disponible | 58,4 % | 35,1 % | no disponible | no disponible |
| GLiNER2 large | 194M | no disponible | 58,0 % | 36,9 % | no disponible | no disponible |
| kev 0.5B | 500M | no disponible | no disponible | 43,2 % | no disponible | no disponible |
| Open-Jev 2B | 2B | no disponible | no disponible | 41,4 % | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Es un modelo de decisión, no un generador: no produce texto libre ni mantiene conversaciones.
- Los resultados de JevBench son una autoevaluación sobre el split público, no una puntuación oficial de leaderboard con split sellado; conviene validar en datos propios.
- La precisión en el tier Hard es del 44,1 %, insuficiente para decisiones críticas sin supervisión humana.
- La calibración (ECE 0,1375) es razonable pero no perfecta; los umbrales de confianza deben ajustarse por caso de uso.
- La licencia lfm1.0 (etiquetada como "other") impone restricciones que deben revisarse antes de uso comercial; no se detallan en la información disponible.
- No se dispone de información sobre sesgos, longitud de contexto ni datos de entrenamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-Decision
- Cuantizaciones GGUF: https://huggingface.co/Jahirrrr/Klyra-350M-Decision-GGUF
- Notas del proyecto: https://research.polyvorlabs.tech
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Benchmark JevBench: https://github.com/fstandhartinger/jevbench
