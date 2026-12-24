# Jahirrrr/Klyra-350M-Decision

## Resumen

Klyra-350M-Decision es un modelo de decisión de tipo "System One" de 350 millones de parámetros, desarrollado por Polyvor Labs (publicado bajo el usuario Jahirrrr en Hugging Face) mediante fine-tuning de LiquidAI/LFM2.5-350M. En lugar de generar JSON o texto libre, el modelo evalúa un contexto estructurado y una pregunta cerrada en un único forward pass con `max_tokens=1`, devolviendo probabilidades calibradas sobre tres primitivas tipadas: Noul (sí/no binario), Choice (selección única de hasta 26 opciones) y Score (rúbricas ordenadas de 2 a 9 niveles con puntuación esperada continua).

La relevancia del modelo radica en su enfoque: al apoyarse en logits restringidos a un único token y en escalado de temperatura post hoc por modo, en lugar de una cabeza de clasificación personalizada, puede ejecutarse directamente en transformers, vLLM, llama.cpp, Ollama y LM Studio. El autor declara resultados SOTA para modelos por debajo de 400M en el split público de JevBench (231 ítems), con un 59,3 % de precisión global y una latencia mediana de 53,6 ms en una sola GPU.

Los pesos se publican en formato safetensors (1,4 GB de repositorio) y existen cuantizaciones GGUF Q8_0 y Q4_K_M en un repositorio separado. La licencia es lfm1.0 ("other") y el modelo está entrenado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM2 (base LiquidAI/LFM2.5-350M) |
| Parametros totales | 354.483.968 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 y Q4_K_M (GGUF, en repositorio separado) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (etiqueta "other" en el Hub) |
| Formato de pesos | safetensors (transformers); GGUF para llama.cpp/Ollama |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M y se ajusta como modelo de decisión de un solo paso: en lugar de una cabeza de clasificación adicional, utiliza los logits de tokens candidatos restringidos (etiquetas `Y`/`N` para Noul, `A`–`Z` para Choice y `1`–`9` para Score) en un único forward pass sin tokens de texto generados. El entrenamiento emplea pérdida solo sobre los tokens de completado (completion only loss), suavizado de etiquetas ligero (0,05) y escalado de temperatura por modo almacenado en `decision_config.json`, lo que mantiene las probabilidades calibradas (ECE 0,1375; Brier 0,5389 según el autor).

No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor indica una evaluación con 0 % de solapamiento de 13-gramas sobre los 231 ítems públicos de JevBench.

## Capacidades

- Clasificación binaria calibrada (primitiva Noul): juicios sí/no para guardrails, detección de PII, cumplimiento de políticas y comprobaciones en pipelines RAG.
- Clasificación de selección única (primitiva Choice): hasta 26 opciones, con distribución completa de probabilidades y nivel de confianza; pensada para enrutado de modelos o agentes.
- Evaluación por rúbrica ordenada (primitiva Score): escalas de 2 a 9 niveles con puntuación esperada continua y distribución por nivel.
- Inferencia en un único forward pass con `max_tokens=1`, sin generación de texto libre.
- Compatibilidad con servidores OpenAI-compatible con logprobs (vLLM, llama-server) mediante `klyra_decision.py` y `decision_config.json`.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Tool calling, agentes multi-paso, visión, audio: no disponibles en la información proporcionada (el modelo es un clasificador de decisión, no un generador conversacional).

## Casos de uso

- Guardrails de entrada y salida en producción: usar la primitiva Noul para filtrar contenido que incumple políticas o contiene PII antes de llegar a un LLM principal, aprovechando la latencia de 53,6 ms por decisión.
- Enrutado de consultas entre modelos o agentes: con la primitiva Choice (hasta 26 opciones) se puede clasificar cada petición y dirigirla al modelo o flujo adecuado en una sola pasada.
- Verificación de recuperación en RAG: evaluar con Noul si un fragmento recuperado responde a la pregunta del usuario o si el contexto es suficiente antes de invocar al generador.
- Moderación de contenido con umbral calibrado: la escala Score (2 a 9 niveles) permite graduar la severidad de una infracción y aplicar umbrales operativos ajustables.
- Evaluación automática de respuestas de LLM: puntuar respuestas generadas con rúbricas ordenadas y obtener una puntuación esperada continua para rankings o A/B tests.
- Scoring de leads o tickets en atención al cliente: clasificar prioridad o intención con probabilidades calibradas para ordenar colas de trabajo.
- Clasificación de triaje en pipelines de datos: etiquetado rápido de documentos o registros en categorías cerradas con cuantización Q4_K_M en hardware modesto.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split público de JevBench (231 ítems: 48 easy, 72 standard, 111 hard), autoevaluado:

| Metrica | Klyra-350M-Decision (350M) | Laya (421M) | GLiNER2 (194M) | openJev Verdict (151M) | kev 0.5B (500M) |
|---|---|---|---|---|---|
| Precisión global (%) | 59,3 | 58,4 | 58,0 | no disponible en la info proporcionada | no disponible en la info proporcionada |

Por niveles, el autor reporta: Easy 97,9 %, Standard 56,9 %, Hard 44,1 %. En el nivel Hard (111 ítems) se compara además con models de mayor tamaño: jeff (400M, 38,7 %), Open-Jev 2B (41,4 %) y kev 0.6B (43,2 %). Calibración declarada: ECE 0,1375 y Brier 0,5389. Latencia mediana: 53,6 ms en una sola GPU (JevBench Speed Score 96,8/100).

Nota: se trata de una autoevaluación sobre el split público, no de una puntuación de leaderboard con split sellado. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks estándar de generación en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,4 GB en safetensors (fp16/bf16 según el repo de 1,4 GB) y menos de 1 GB con cuantización Q8_0 o Q4_K_M.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, 4060, 4090, etc.) e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers, vLLM, llama.cpp (llama-cpp-python o llama-server), Ollama, LM Studio.
- Latencia: mediana de 53,6 ms por decisión en una sola GPU según el autor; throughput no disponible.
- Requiere aplicar el escalado de temperatura por modo de `decision_config.json` para obtener probabilidades calibradas.

## Comparativa con modelos similares

| Modelo | Parametros | Precisión JevBench Public | Licencia | Disponibilidad |
|---|---|---|---|---|
| Klyra-350M-Decision | 354M | 59,3 % | lfm1.0 | Hugging Face (safetensors + GGUF) |
| Laya | 421M | 58,4 % | no disponible | no disponible en la info proporcionada |
| GLiNER2 | 194M | 58,0 % | no disponible | no disponible en la info proporcionada |
| kev 0.6B | 600M | 43,2 % (tier Hard) | no disponible | no disponible en la info proporcionada |

Los modelos comparables pertenecen a la familia de modelos de decisión evaluados en JevBench; no hay datos públicos de parámetros, contexto o licencia de esos modelos en la información proporcionada más allá de lo indicado.

## Limitaciones y advertencias

- Idioma: solo inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Uso previsto restringido: es un clasificador de decisión, no un generador; no debe emplearse para redacción o diálogo abierto.
- Riesgo de alucinación reducido al tratarse de logits restringidos, pero las probabilidades dependen del escalado de temperatura; sin `decision_config.json` la calibración no está garantizada.
- La evaluación es una autoevaluación sobre el split público de JevBench, con posible sesgo de sobreajuste al conjunto de evaluación; no hay validación en split sellado.
- Resultados por debajo del 50 % en el nivel Hard (44,1 %), por lo que las decisiones de alta dificultad deben tratarse con umbrales conservadores o revisión humana.
- Licencia lfm1.0: es necesario revisar sus términos antes de uso comercial, ya que se etiqueta como "other" en el Hub.
- Tamaño de contexto no documentado; contextos largos pueden truncarse sin aviso.
- El repositorio es pequeño y reciente (creado el 20-12-2026, 243 descargas, 1 like): soporte comunitario limitado y posibles problemas no detectados en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Jahirrrr/Klyra-350M-Decision
- GGUF: https://huggingface.co/Jahirrrr/Klyra-350M-Decision-GGUF
- Notas del proyecto: https://research.polyvorlabs.tech
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- JevBench: https://github.com/fstandhartinger/jevbench
