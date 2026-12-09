# Antajitters/held-out-rules-current-3242-s2-cot

## Resumen

Held-out Rules Current-3242 S2 CoT es un adaptador PEFT/LoRA (no un modelo autónomo fusionado) desarrollado por Antajitters que afina Llama 3.2 3B Instruct para la generación de respuestas sobre un experimento de filtrado de reglas con un grafo de conocimiento del dominio energético. El adaptador se entrena bajo el setup S2, en el que el prompt incluye la pregunta más hasta cinco hechos incompletos del grafo, con los hechos de prueba designados eliminados, de modo que el modelo debe razonar sobre reglas retenidas (held-out) en lugar de memorizar evidencia directa.

La variante CoT supervisa al asistente para que emita una traza en inglés de evidencia, regla y conclusión dentro de etiquetas think, seguida de la respuesta final. El objetivo es la investigación sobre generalización de reglas retenidas, uso del contexto y fidelidad del razonamiento generado, no el uso como asistente general. Se apoya en el modelo base unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit, con un tamaño de repositorio de 0,1 GB y licencia llama3.2.

El interés actual del adaptador es metodológico: publica métricas de rendimiento y de fidelidad del razonamiento (evaluadas con un juez automático GPT) junto con artefactos reproducibles (evaluation_results.json, training_summary.json), lo que permite auditar tanto la precisión como la fidelidad de las trazas generadas. No obstante, sus resultados están acotados al split y al formato de prompt empaquetados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA/PEFT |
| Parámetros totales | no disponible (modelo base Llama 3.2 3B; adaptador LoRA de rango 16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantización | QLoRA de 4 bits en entrenamiento; el adaptador se carga sobre base cuantizada en 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); librería peft |

## Arquitectura y entrenamiento

El adaptador se construye sobre unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit, un transformer decoder-only de 3B parámetros cuantizado en 4 bits. El ajuste se realiza mediante QLoRA de 4 bits con supervisión (SFT), con rango LoRA 16, alpha 32 y dropout 0,05, aplicado a los módulos q, k, v, o, gate, up y down. Se entrenan 3 épocas con semilla 42 sobre 4.190 filas de entrenamiento, con 500 de validación y 1.172 de test, a una longitud máxima de secuencia de 8.192 tokens; el tiempo de entrenamiento registrado es de 1,01 horas.

La innovación metodológica no está en la arquitectura sino en el diseño del experimento: el setup S2 presenta la pregunta junto a hasta cinco hechos incompletos del grafo, eliminando los hechos de prueba, de forma que el modelo debe aplicar reglas retenidas para responder. La variante CoT supervisa la emisión de una traza de evidencia, regla y conclusión dentro de etiquetas think antes de la respuesta final. Se comparó contra una variante No-CoT que responde directamente, y las diferencias medidas CoT menos No-CoT fueron de 3,84 puntos en Hits@Hard, 2,99 en F1, 1,96 en accuracy y 3,02 en precisión.

## Capacidades

- Generación de texto conversacional en inglés sobre el esquema de tarea del experimento (pregunta más hechos de grafo).
- Razonamiento multi-paso guiado: emite una traza de evidencia, regla y conclusión antes de la respuesta final (etiquetas think).
- Filtrado de reglas sobre grafos de conocimiento del dominio energético con hechos incompletos.
- Generalización a reglas retenidas (held-out) en el contexto del split Current-3242.
- Formato de chat compatible con la plantilla de Llama 3.2 Instruct.
- No dispone de tool calling, function calling, visión ni audio documentados.
- No está diseñado como asistente general ni como fuente de consejo factual.

## Casos de uso

- Investigación sobre generalización de reglas: permite estudiar si un modelo pequeño puede aplicar reglas que no aparecen explícitamente en el prompt, usando el setup S2 con hechos de grafo incompletos.
- Evaluación de fidelidad del razonamiento: la traza generada en etiquetas think se puede analizar claim por claim con un juez automático para medir si la conclusión está respaldada por la evidencia.
- Comparación CoT frente a No-CoT: sirve como baseline controlado para medir cuánto aporta el razonamiento explícito en tareas de filtrado de reglas (diferencias de 1,96 a 3,84 puntos según métrica).
- Reproducción de experimentos: los artefactos evaluation_results.json y training_summary.json permiten replicar el pipeline con la misma semilla, split y formato de prompt.
- Estudio de uso del contexto en grafos de conocimiento: con hasta cinco hechos incompletos y 8.192 tokens de ventana, se puede analizar cómo varía el rendimiento según la cantidad y calidad de los hechos proporcionados.
- Prototipado de pipelines de razonamiento sobre dominios regulados: como paso intermedio en un sistema mayor que verifique reglas energéticas, siempre con validación humana y sin uso como fuente de consejo factual.
- Análisis de alucinación en cadenas de razonamiento: la tasa de contradicción del 6,57% y la fidelidad al contexto del 7,90% permiten estudiar modos de fallo en trazas post-hoc.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test retenido de 1.172 ejemplos, usando la respuesta final tras la CoT:

| Métrica | CoT |
|---|---:|
| Hits@Hard | 57,68% |
| Macro F1 | 58,44% |
| Exact-set accuracy | 51,28% |
| Macro precision | 59,88% |

Diferencias medidas CoT menos No-CoT:

| Métrica | Diferencia (puntos) |
|---|---:|
| Hits@Hard | 3,84 |
| Macro F1 | 2,99 |
| Exact-set accuracy | 1,96 |
| Macro precision | 3,02 |

Fidelidad del razonamiento (juez automático gpt-5.4-2026-03-05, proxy automatizado):

| Métrica | Valor |
|---|---:|
| Cobertura de formato CoT | 100,00% |
| Fidelidad a la referencia | 24,18% |
| Fidelidad al contexto | 7,90% |
| Tasa de conclusión respaldada | 15,96% |
| Tasa de contradicción | 6,57% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador se carga sobre el modelo base de 3B en 4 bits, lo que permite ejecución en GPUs de consumo; el adaptador en sí ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el base en 4 bits; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares, siempre que se cargue el base en 4 bits.
- Opciones de despliegue: transformers con peft (carga documentada en la model card), llama.cpp/Ollama si se fusiona y convierte el adaptador, vLLM o TGI tras fusionar el adaptador con el base.
- Latencia y throughput estimados: no disponibles; el tiempo de entrenamiento registrado es de 1,01 horas, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Held-out Rules Current-3242 S2 CoT (este) | Base 3B + LoRA r=16 | 8.192 tokens (entrenamiento) | Adaptador de investigación sobre filtrado de reglas con CoT | llama3.2 | Hugging Face (0 descargas) |
| Llama 3.2 3B Instruct (base) | 3B | 128K tokens (modelo base) | Asistente general | llama3.2 | Hugging Face (oficial) |
| Variante No-CoT del mismo experimento | Base 3B + LoRA r=16 | 8.192 tokens | Mismo setup sin traza de razonamiento | llama3.2 | Repositorio del autor |
| Modelos de razonamiento de 3B de propósito general | ~3B | variable | Razonamiento general | variable | variable |

La comparación directa con modelos de razonamiento general no está disponible en la información proporcionada. El comparador más relevante es la variante No-CoT del propio experimento, con diferencias de 1,96 a 3,84 puntos a favor de CoT.

## Limitaciones y advertencias

- Los resultados son específicos del split Current-3242 y del formato de prompt empaquetados; no establecen capacidad de razonamiento general.
- Las CoT generadas son salidas post-hoc y no están garantizadas como fieles, incluso cuando la respuesta final es correcta; la fidelidad al contexto medida es solo del 7,90%.
- Las puntuaciones de fidelidad dependen de un juez automático GPT y pueden contener error del evaluador; se recomienda revisión manual complementaria.
- El setup S1 no tiene hechos visibles en el prompt, por lo que la fidelidad al contexto es indefinida en ese caso.
- El adaptador hereda las limitaciones, la licencia y los requisitos de uso aceptable de Llama 3.2, incluida la licencia llama3.2 para uso comercial.
- Solo soporta inglés (en), lo que limita su uso en entornos en castellano.
- No está diseñado como asistente general ni como fuente de consejo factual; no debe usarse en producción como sistema de recomendación energética sin validación humana.
- Riesgo de alucinación inherente al modelo base de 3B y a la generación de trazas de razonamiento no verificadas.
- No se documentan sesgos específicos más allá de los heredados del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s2-cot
- Código y salidas completas del experimento: https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
