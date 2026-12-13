# axel-darmouni/ascension-qwen06-kl512

## Resumen

Ascension-qwen06-kl512 es un adaptador LoRA de rango 16 entrenado sobre el modelo base Qwen/Qwen3-0.6B, desarrollado por axel-darmouni en el contexto de la competición White Circle Halo. El adaptador no es un modelo de propósito general: está diseñado específicamente para imitar la distribución de acciones legales que produce el agente AlphaDefect Ironclad EMA v24782 en el videojuego Slay the Spire 2 (versión 0.114.0). El problema que aborda es la transferencia de política de decisión desde un agente profesor hacia un modelo pequeño, mediante destilación por imitación sobre un conjunto reducido de decisiones.

El entrenamiento se realizó con 512 decisiones, una época, 64 pasos de optimización, tasa de aprendizaje 0.0001 y semilla 42, manteniendo el modelo base congelado. En la evaluación sobre 256 decisiones de desarrollo extraídas de ocho partidas, el modelo base coincidió con el profesor 75 veces y el adaptador 90 veces, siempre restringiendo la respuesta a identificadores de acciones legales. Se trata, por tanto, de un artefacto de investigación experimental con un alcance muy acotado y sin evaluación fuera de ese dominio.

La relevancia de esta ficha es principalmente metodológica: ilustra un flujo de destilación de política con LoRA sobre un modelo de 0,6 mil millones de parámetros, con un conjunto de datos pequeño y una métrica de imitación claramente delimitada. No debe confundirse con un modelo conversacional ni con una versión afinada de Qwen3-0.6B para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer decoder-only Qwen/Qwen3-0.6B |
| Parametros totales | No disponible (adaptador PEFT; el modelo base Qwen3-0.6B tiene 0,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre Qwen/Qwen3-0.6B, un transformer decoder-only de la familia Qwen3. El modelo base se mantuvo congelado durante todo el entrenamiento y el adaptador debe cargarse con PEFT sin fusionar, según indica el autor, usando la revisión fijada del modelo base (c1899de289a04d12100db370d81485cdf75e47ca). El entrenamiento se ejecutó en una GPU Hyperbolic H200 con el framework Halo 1.3.1.

Los datos de entrenamiento provienen del conjunto axel-darmouni/ascension-transfer-512, compuesto por 512 decisiones de juego, con una época, 64 actualizaciones del optimizador, tasa de aprendizaje 0.0001 y semilla 42. El objetivo es la distribución sobre acciones legales del agente profesor AlphaDefect Ironclad EMA v24782 en Slay the Spire 2 v0.114.0. No se menciona uso de RLHF, DPO ni decodificación especulativa; la innovación técnica se limita a la destilación por imitación con restricción al conjunto de acciones legales.

## Capacidades

- Predicción de la siguiente acción legal en el contexto de decisiones del personaje Ironclad en Slay the Spire 2 v0.114.0.
- Imitación de la distribución de política del agente profesor AlphaDefect Ironclad EMA v24782.
- Restricción de la respuesta a identificadores de acciones legales, tal como aplica el evaluador del autor.
- No se ha evaluado para chat general, otros personajes del juego ni otras tareas.
- No hay evidencia de soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento extendido.
- No hay información sobre capacidades de generación de texto libre, código o matemáticas en el contexto de este adaptador.

## Casos de uso

- Investigación en destilación de política: el adaptador sirve como ejemplo reproducible de cómo un LoRA de rango 16 sobre un modelo de 0,6 mil millones puede aproximar la política de un agente profesor con 512 muestras, útil para estudiar la eficiencia de la imitación con datos escasos.
- Evaluación de imitación restringida: permite medir la coincidencia entre la acción predicha y la acción del profesor sobre un panel de decisiones de desarrollo, con la restricción de acciones legales ya implementada en el evaluador.
- Prototipado de agentes para Slay the Spire 2: puede integrarse como componente de decisión de bajo coste en un pipeline de experimentación sobre el personaje Ironclad, siempre que se respete la versión del juego y el conjunto de acciones legales.
- Estudio de sesgos de imitación: al comparar las 75 coincidencias del base frente a las 90 del adaptador, se puede analizar qué tipos de decisiones mejora la destilación y cuáles no.
- Docencia y divulgación: sirve como caso práctico de uso de PEFT y LoRA en un dominio acotado, con métricas explícitas y limitaciones declaradas por el autor.
- Reproducción de experimentos: el conjunto de datos público y la configuración fija (semilla 42, 64 pasos, lr 0.0001) permiten replicar el entrenamiento y contrastar resultados.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador |
|---|---|---|
| Coincidencias con el profesor en 256 decisiones de desarrollo (8 partidas) | 75 | 90 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que la métrica mide imitación y no proporciona estimación de tasa de victoria en el juego.

## Requisitos de hardware

- El adaptador en sí ocupa 0,0 GB según el tamaño del repositorio, por lo que el coste de almacenamiento es despreciable.
- La inferencia requiere cargar el modelo base Qwen/Qwen3-0.6B, de 0,6 mil millones de parámetros; la VRAM estimada para el base en precisión completa ronda los 2,4 GB en FP16, aunque no se dispone de cifras oficiales en la información proporcionada.
- GPU recomendadas: no disponible en la model card; el entrenamiento se realizó en una H200, pero la inferencia del adaptador es de bajo coste.
- Por su tamaño, el modelo base cabe previsiblemente en GPU de consumo (RTX 3060, RTX 4060, RTX 4090), aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: PEFT con la revisión fijada del modelo base, sin fusionar el adaptador, según indica el autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de la misma categoría (adaptadores de destilación de política para Slay the Spire 2) ni resultados de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El adaptador está entrenado únicamente para decisiones cortas y restringidas del personaje Ironclad en Slay the Spire 2 v0.114.0; no se ha evaluado para chat general ni para otros personajes.
- La métrica de evaluación mide imitación del profesor, no tasa de victoria ni calidad de juego real.
- El conjunto de entrenamiento es muy reducido (512 decisiones, una época, 64 pasos), lo que limita la generalización.
- Riesgo de sobreajuste al agente profesor AlphaDefect Ironclad EMA v24782 y a la versión concreta del juego.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución en la model card.
- La licencia Apache 2.0 permite uso comercial, pero el alcance real del adaptador es experimental y acotado; no se recomienda su uso en producción fuera del dominio evaluado.
- Es imprescindible usar la revisión fijada del modelo base y cargar el adaptador con PEFT sin fusionar, tal como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/axel-darmouni/ascension-qwen06-kl512
- Modelo base Qwen/Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B/tree/c1899de289a04d12100db370d81485cdf75e47ca
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/axel-darmouni/ascension-transfer-512
