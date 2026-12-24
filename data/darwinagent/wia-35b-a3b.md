# darwinagent/WIA-35B-A3B

## Resumen

WIA-35B-A3B es un modelo de lenguaje de tipo *world model* desarrollado por el proyecto World Intelligence Agent (WIA) y publicado en Hugging Face por el usuario `darwinagent`. Se trata de un Mixture-of-Experts (MoE) con 35.505.251.456 parámetros totales y aproximadamente 3.000 millones de parámetros activos, inicializado a partir del backbone Qwen3.5-35B-A3B. Su función no es la conversación generalista, sino predecir observaciones condicionadas por acciones en entornos digitales: Android, MCP, sistemas operativos de escritorio, búsqueda, ingeniería de software (SWE), terminal y web.

El modelo se entrena con un pipeline específico denominado WIA: preentrenamiento continuado (WIA-CPT), ajuste supervisado solo sobre observaciones (WIA-SFT) y refuerzo con GSPO orientado a *world model* (WIA-WM). Según la model card, está pensado para evaluación de world models y como entorno sintético para el entrenamiento de agentes y la previsión de acciones en tiempo de inferencia (*test-time action lookahead*), y explícitamente no como asistente conversacional de propósito general.

Su relevancia actual radica en que ocupa una categoría poco poblada: modelos abiertos de predicción de observaciones para agentes, evaluados con un benchmark propio (WIA-Bench) en condiciones dentro y fuera de distribución. En la comparativa publicada por el propio proyecto, WIA-WM-35B-A3B alcanza un promedio de 55,72 (OOD) y 65,04 (ID) frente a, por ejemplo, 46,01 y 45,47 de su backbone Qwen3.5-35B-A3B, lo que supone una mejora sustancial del orden de nueve a veinte puntos en la misma arquitectura y tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre backbone Qwen3.5 (`qwen3_5_moe_text`); sin chain-of-thought |
| Parametros totales | 35.505.251.456 |
| Parametros activos | ~3.000 millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`); no se detallan más idiomas |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 71,0 GB) |

## Arquitectura y entrenamiento

La arquitectura es un Mixture-of-Experts de tipo transformer, heredada del backbone Qwen3.5-35B-A3B, con 35,5 miles de millones de parámetros totales de los que solo unos 3.000 millones se activan por token. El modelo está etiquetado como "No Cot" (sin cadena de pensamiento), es decir, genera la predicción de observación directamente en lugar de emitir un razonamiento intermedio antes de la respuesta. Esta elección encaja con su papel de simulador de entorno: el objetivo es producir la observación siguiente dado un estado y una acción, no exponer un proceso deliberativo.

El entrenamiento consta de tres fases según la model card: WIA-CPT (preentrenamiento continuado sobre datos del dominio de world modeling), WIA-SFT (ajuste supervisado únicamente sobre observaciones) y WIA-WM (refuerzo basado en GSPO aplicado al world model). No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de RLHF o DPO distintas del refuerzo mencionado. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. Sí se indica que la variante de 122B-A10B emplea una configuración distinta, solo con RL y con un esquema de RL diferente.

## Capacidades

- Predicción de observaciones condicionadas por acción en siete dominios: Android, MCP, OS de escritorio, Search, SWE, Terminal y Web.
- Modelado de entornos digitales como *world model*: dado un estado y una acción del agente, genera la observación resultante.
- Uso como entorno sintético para entrenamiento de agentes y para *test-time action lookahead* (previsualizar las consecuencias de acciones candidatas antes de ejecutarlas).
- Generación de texto en inglés, con etiqueta `text-generation` en el pipeline de Hugging Face.
- Integración con el ecosistema `transformers` y con endpoints compatibles (`endpoints_compatible`).
- Modo sin cadena de pensamiento (No Cot) de forma predeterminada.
- No está diseñado como asistente conversacional generalista; las capacidades de chat, tool calling, visión o audio no se describen en la información disponible.

## Casos de uso

- Evaluación de world models en investigación: usar WIA-Bench (ID y OOD) para medir la fidelidad con la que el modelo anticipa observaciones en los siete dominios; el modelo está declarado explícitamente para este fin y proporciona una línea base abierta frente a modelos propietarios.
- Simulación de entorno para entrenamiento de agentes: generar transiciones sintéticas (acción propuesta → observación) que permitan entrenar políticas de agente sin necesidad de ejecutar cada paso en un dispositivo o servicio real, reduciendo costes y latencia de entorno durante el bucle de aprendizaje.
- *Action lookahead* en tiempo de inferencia: antes de que un agente ejecute una acción sobre Android, terminal o web, consultar al modelo la observación prevista y descartar las acciones cuya consecuencia modelada resulte no deseada.
- Preentrenamiento de agentes de búsqueda y web: cuando el entorno real es lento o tiene coste por consulta, el modelo puede generar observaciones plausibles de resultados de búsqueda o páginas que sirvan como datos de entrenamiento adicionales.
- Desarrollo de agentes de escritorio y OS: utilizar las predicciones del modelo para verificar si un clic, un cambio de foco o una operación de fichero produce el efecto esperado en el estado de la interfaz modelada, alimentando bucles de planificación con verificación.
- Generación de trazas sintéticas para pipelines de ingeniería de software y terminal: producir observaciones de salida de comandos y parches así como secuencias de estado para ampliar datasets de entrenamiento de agentes SWE/Terminal donde los datos reales son escasos.

## Benchmarks y rendimiento

Resultados de WIA-Bench OOD (escala 0–100, evaluado con DeepSeek-V4-Pro; `Avg` ponderado por muestras y `MAvg` media macro sobre siete dominios), extraídos de la model card:

| Grupo | Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Propietario | GPT-5.6-sol | 49,39 | 45,75 | 59,70 | 39,99 | 58,61 | 63,63 | 55,00 | 53,58 | 53,15 |
| Propietario | Claude-Opus-4.8 | 48,98 | 53,97 | 63,02 | 39,10 | 58,15 | 57,93 | 55,26 | 53,40 | 53,77 |
| Open source | Qwen-AgentWorld | 47,43 | 42,63 | 64,21 | 45,02 | 56,31 | 57,22 | 53,68 | 52,87 | 52,36 |
| Qwen3.5 (backbone) | Qwen3.5-35B-A3B | 47,09 | 42,69 | 56,59 | 32,03 | 45,70 | 49,80 | 49,55 | 46,01 | 46,21 |
| WIA-WM | WIA-WM-27B | 50,51 | 52,53 | 63,42 | 46,36 | 59,92 | 60,73 | 54,52 | 55,45 | 55,43 |
| WIA-WM | **WIA-WM-35B-A3B** | 48,76 | 43,72 | 63,86 | 51,33 | 59,19 | 62,52 | 54,95 | 55,72 | 54,90 |
| WIA-WM | WIA-WM-122B-A10B | 50,59 | 40,00 | 64,71 | 58,18 | 60,46 | 64,62 | 53,59 | 57,35 | 56,02 |

Resultados de WIA-Bench ID (misma escala y evaluador):

| Grupo | Modelo | Android | MCP | OS | Search | SWE | Terminal | Web | Avg | MAvg |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Propietario | GPT-5.6-sol | 43,62 | 61,02 | 33,08 | 50,66 | 53,11 | 59,96 | 62,38 | 52,04 | 51,98 |
| Propietario | Claude-Opus-4.8 | 41,59 | 59,08 | 33,00 | 63,50 | 56,46 | 65,91 | 66,21 | 55,76 | 55,11 |
| Open source | Qwen3.8-max | 41,18 | 58,32 | 32,39 | 61,00 | 51,06 | 65,09 | 65,82 | 54,06 | 53,55 |
| Qwen3.5 (backbone) | Qwen3.5-35B-A3B | 37,50 | 56,75 | 32,21 | 39,15 | 41,76 | 50,03 | 61,36 | 45,47 | 45,54 |
| WIA-WM | WIA-WM-27B | 43,21 | 67,74 | 35,28 | 88,54 | 66,24 | 80,85 | 73,84 | 66,41 | 65,10 |
| WIA-WM | **WIA-WM-35B-A3B** | 43,49 | 67,45 | 34,39 | 89,30 | 64,18 | 76,36 | 71,86 | 65,04 | 63,86 |
| WIA-WM | WIA-WM-122B-A10B | 41,44 | 64,33 | 33,01 | 86,66 | 57,74 | 71,43 | 66,21 | 61,16 | 60,12 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) para este modelo. Los datos anteriores evalúan predicción de observaciones con un juez LLM (DeepSeek-V4-Pro), no la calidad de generación generalista.

## Requisitos de hardware

- Los pesos completos en safetensors suman 35,5 mil millones de parámetros; el repositorio ocupa 71,0 GB, de modo que la inferencia en precisión nativa (BF16) requiere del orden de 71 GB de VRAM más el overhead de activaciones.
- Estimación orientativa: en BF16, una GPU de 80 GB (A100 80GB, H100 80GB) es el mínimo práctico para una única tarjeta con margen; en cuantización de 8 bits, aproximadamente 36–40 GB, lo que encaja en una RTX 5090 (32 GB) no, pero sí en A6000 48 GB o H100; en esquemas de 4 bits, cerca de 18–20 GB, potencialmente en una RTX 4090 (24 GB) si se dispone de un GGUF o checkpoint cuantizado equivalente.
- No se ha indicado en la información disponible cuáles son los formatos cuantizados publicados ni los requisitos exactos del autor, por lo que las cifras anteriores son estimaciones de conversión y no datos verificados del repositorio.
- El backend nativo es `transformers`; su integración con vLLM, SGLang, llama.cpp, Ollama o TGI no está confirmada en la documentación disponible. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints gestionados.
- Al ser un MoE con ~3.000 millones de parámetros activos por token, el coste computacional por token debería ser inferior al de un denso de 35B, pero la memoria de pesos permanece igual al tamaño total si no se cuantiza ni se usa offloading.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Parámetros activos | Contexto | Etiqueta WIA-Bench OOD Avg / ID Avg | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| WIA-WM-35B-A3B | 35,5B | ~3B | no disponible | 55,72 / 65,04 | no disponible | Pesos abiertos en HF |
| Qwen3.5-35B-A3B (backbone) | 35,5B | ~3B | no disponible | 46,01 / 45,47 | no disponible | Pesos abiertos en HF |
| WIA-WM-27B | 27B (denso o no detallado) | n/a | no disponible | 55,45 / 66,41 | no disponible | Pesos abiertos en HF |
| Qwen-AgentWorld | no detallado | no detallado | no disponible | 52,87 / 52,51 | no disponible | Pesos abiertos en HF |
| DeepSeek-V4-Pro | no detallado | no detallado | no disponible | 50,73 / 50,76 | open source (según informe) | Pesos abiertos en HF |

La comparación muestra que WIA-WM-35B-A3B supera a su backbone Qwen3.5-35B-A3B en todas las métricas del WIA-Bench, tanto ID como OOD, y que una variante más pequeña y densa (WIA-WM-27B) rinde en el mismo rango de puntuaciones con un macro-average ligeramente superior en ID (65,10 frente a 63,86), lo que puede ser relevante si se busca minimizar el tamaño total de pesos.

## Limitaciones y advertencias

- El modelo no es un asistente conversacional de propósito general: la propia model card advierte que está orientado a evaluación de world models y a simulación, no a chat.
- Solo se documenta inglés como idioma; el comportamiento multilingüe no está evaluado.
- El entrenamiento está centrado en predicción de observaciones sobre siete dominios de agentes (Android, MCP, OS, Search, SWE, Terminal y Web), por lo que fuera de esos entornos las observaciones generadas pueden ser poco fiables.
- La licencia no está declarada en el Hub; queda pendiente confirmar condiciones de uso comercial antes de desplegar en producción.
- Los resultados de WIA-Bench están evaluados con un juez LLM (DeepSeek-V4-Pro) y sobre un benchmark propio del proyecto, lo que introduce un sesgo probable hacia el estilo y criterio del propio autor del informe; no son directamente comparables con benchmarks estándar MMLU/HumanEval/GSM8K.
- No se informa de la longitud de contexto soportada, datos de entrenamiento ni tokenizador, lo que complica dimensionar entornos de configuración y evaluar deriva de comportamiento a larga secuencia.
- La variante de 122B-A10B se entrenó con un esquema distinto (solo RL), lo que evidencia la heterogeneidad de la familia; no debe asumirse equivalencia entre escalas.
- No hay evidencia en la información disponible sobre sesgos, alucinación o robustez frente a entradas adversarias en los dominios objetivo; el uso como entorno sintético de entrenamiento puede amplificar los sesgos del modelo si se reutiliza sin filtrado.

## Enlaces

- [Hugging Face: darwinagent/WIA-35B-A3B](https://huggingface.co/darwinagent/WIA-35B-A3B)
