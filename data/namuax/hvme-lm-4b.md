# namuax/hvme-lm-4b

## Resumen

hvme-lm-4b es un modelo de lenguaje especializado en razonamiento causal desarrollado por namuax, construido como un ajuste fino mediante LoRA (r=16) sobre Qwen/Qwen3.5-4B y posteriormente fusionado con el modelo base. Forma parte de hvme, un toolkit de razonamiento causal en el que un motor externo calcula cada cantidad causal y el modelo se limita a leer la pregunta y llamar a dicho motor mediante tool calling. Su funcionamiento es inseparable del bucle de herramientas: el modelo escribe las variables, el grafo y las probabilidades de la pregunta como argumentos de una llamada a herramienta, el motor calcula la respuesta y el modelo responde a partir del resultado.

El modelo resuelve el problema de que los LLM generalistas son poco fiables en inferencia causal formal (grafos causales, SCM binarios, conjuntos de ajuste, declaraciones de independencia). En lugar de intentar que el modelo "sepa" calcular, hvme delega el cómputo en un motor determinista y entrena al modelo para formular correctamente las consultas. Con 4.205.751.296 parámetros, licencia Apache-2.0 e idiomas inglés y coreano, es la variante ligera de la familia (existe un hvme-lm-9b con la misma interfaz de herramientas).

Es relevante ahora porque demuestra un patrón de diseño práctico: modelos pequeños especializados en orquestar herramientas deterministas en lugar de memorizar procedimientos. Sus resultados en benchmarks causales (CaLM-lite 0.887, CLadder 150 0.880, Gym held-out 0.992) son notables para un modelo de 4B, aunque solo son válidos en modo herramienta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino LoRA r=16 fusionado |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de vLLM con --max-model-len 8192) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de 4.2B parámetros, y se ajusta mediante LoRA con rango 16 sobre trayectorias de uso de herramientas verificadas por el motor (SFT). Las trayectorias provienen de los generadores de hvme Gym, en formas superficiales en inglés y coreano. Cada etiqueta de entrenamiento la calcula el motor causal, no un modelo profesor ni anotación humana, y no se emplea ningún ítem de benchmark para el entrenamiento. Las trayectorias se someten a rejection sampling: solo se conservan aquellas cuyo resultado de herramienta y respuesta final coinciden con el motor.

La versión interna es v2.18e (2026-11-18), que añade 400 trayectorias ETT en inglés como replay sobre v2.18 para corregir una regresión en ETT. El modelo expone tres herramientas definidas en `hvme.lm.tools.TOOLS` (`causal_engine`, `causal_graph`, `causal_discovery`), que se pasan a través de la plantilla de chat. El modo de razonamiento está desactivado (`enable_thinking=False`); si la model card menciona etiquetas think, en esta configuración no se activan. La innovación principal no es arquitectónica sino de diseño: separar el cálculo causal determinista (motor) de la interpretación del lenguaje natural (modelo).

## Capacidades

- Llamada a herramientas (tool calling) para el motor causal hvme: genera argumentos estructurados con variables, grafo y probabilidades.
- Razonamiento causal formal: SCM binarios, grafos causales, conjuntos de ajuste, declaraciones de independencia condicional, cálculo de efectos causales.
- Descubrimiento causal mediante la herramienta `causal_discovery`.
- Generación de texto conversacional heredada de Qwen3.5-4B.
- Capacidades multilingües limitadas a inglés y coreano.
- Respuesta a partir del resultado devuelto por el motor (no cálculo interno).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido en esta variante.

## Casos de uso

- Análisis causal automatizado en pipelines de datos: el modelo recibe una pregunta en lenguaje natural sobre un grafo causal y genera la llamada al motor, que devuelve el efecto calculado; adecuado porque elimina el error aritmético del LLM.
- Asistentes de investigación en epidemiología o ciencias sociales: interpretación de DAGs y consulta de conjuntos de ajuste con validación determinista del motor, útil para explorar hipótesis antes de un análisis formal.
- Monitorización de consistencia causal: con un rendimiento de 0.98 en la muestra de monitorización de Corr2Cause, puede usarse para detectar inconsistencias entre afirmaciones causales y datos.
- Docencia y formación en inferencia causal: el modelo explicita la estructura (variables, grafo, probabilidades) de cada consulta, lo que sirve como traza pedagógica verificable.
- Integración en herramientas de análisis de datos con vLLM: despliegue como servicio OpenAI-compatible y conexión mediante `HVME_LM_URL` para consultas causales en aplicaciones internas.
- Procesamiento de consultas causales en coreano: con KoCLadder en 0.782, cubre escenarios de análisis en ese idioma, con la cautela de que los conjuntos de evaluación son traducciones automáticas.
- Verificación de supuestos en modelos de decisión: dado un grafo propuesto por un analista, el modelo formula la consulta al motor para comprobar si un conjunto de variables satisface el criterio de ajuste.

## Benchmarks y rendimiento

Resultados publicados en la model card, en modo herramienta (tool mode):

| Benchmark | hvme-lm-4b |
|---|---|
| CaLM-lite | 0.887 |
| CauGym | 0.673 |
| CLadder 150 | 0.880 |
| Gym (held-out) | 0.992 |
| Corr2Cause (muestra de monitorización) | 0.98 |
| KoCLadder (528, media de 3 ejecuciones) | 0.782 |
| KMMLU (muestra) | 0.560 |

No se proporcionan resultados de benchmarks de propósito general (MMLU completo, HumanEval, GSM8K) ni comparaciones numéricas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada: en fp16, aproximadamente 8.4 GB solo para pesos (el repositorio ocupa 8.4 GB), más overhead de activaciones y caché KV; en la práctica, 12-16 GB para contexto moderado.
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090 (24 GB) para fp16 con contexto completo de 8192 tokens.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en RTX 3090 (24 GB); en tarjetas de 12-16 GB requeriría cuantización, que no está documentada oficialmente.
- Opciones de despliegue: vLLM (soportado explícitamente, con `vllm serve` y `--max-model-len 8192`), transformers con `HFProvider` del paquete hvme, y cliente vLLM mediante `hvme[vllm]`. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hvme-lm-4b | 4.2B | 8192 | Razonamiento causal con motor externo | Apache-2.0 | Hugging Face |
| hvme-lm-9b | no disponible | no disponible | Misma interfaz de herramientas, variante mayor | no disponible | Hugging Face (mismo autor) |
| Qwen3.5-4B (base) | 4.2B | no disponible | LLM generalista | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. hvme-lm-9b comparte interfaz de herramientas según la model card, pero no se detallan sus especificaciones ni resultados.

## Limitaciones y advertencias

- El modelo está entrenado para llamar al motor causal hvme y responder a partir de su resultado; sin el bucle de herramientas es solo un Qwen3.5 ajustado y los números de la tabla no aplican.
- Las preguntas de entrenamiento son sintéticas (hvme Gym) y formales: SCM binarios, grafos causales y declaraciones de independencia. La causalidad en texto y de sentido común (causalidad de eventos, explicación causal) es más débil.
- Los conjuntos de evaluación en coreano son traducciones automáticas; una revisión de 74 ítems de KoCLadder fallados solo en coreano encontró 22 errores o ambigüedades de traducción y 52 lecturas incorrectas del coreano correcto (condiciones negadas, "~에 따라 각각" como conjunto de ajuste, paso de conclusión, bucles de repetición).
- Variabilidad entre ejecuciones: hasta unos 8 ítems en CLadder 150 y 2 puntos en KMMLU; diferencias menores son ruido. KoCLadder es media de tres ejecuciones con vLLM.
- Riesgo de alucinación en la formulación de argumentos de herramienta: si el modelo extrae mal las variables o el grafo, el motor calcula correctamente una consulta equivocada.
- No apto para decisiones médicas, legales o de política sin que una persona revise el grafo y los supuestos.
- Idiomas limitados a inglés y coreano; sin soporte documentado de castellano.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre la validez causal recae en el usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/namuax/hvme-lm-4b
- Repositorio hvme: https://github.com/namuax/hvme
- Documentación de herramientas LM: https://github.com/namuax/hvme/blob/main/docs/tools.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
