# Antajitters/held-out-rules-current-3242-s4-cot

## Resumen

El modelo `Antajitters/held-out-rules-current-3242-s4-cot` es un adaptador PEFT/LoRA (no un modelo autónomo) desarrollado por el usuario Antajitters sobre `unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit`. Se trata de un ajuste fino supervisado con QLoRA de 4 bits orientado a un experimento académico muy concreto: la generación de respuestas sobre un grafo de conocimiento energético con filtrado de reglas y evaluación de generalización a reglas no vistas (*held-out rules*). No es un asistente de propósito general ni una fuente de asesoramiento factual, sino un artefacto de investigación reproducible.

El adaptador se entrenó para producir una traza de razonamiento en inglés (evidencia, regla, conclusión) dentro de etiquetas think, seguida de la respuesta final. El conjunto de datos del experimento contiene 4.190 filas de entrenamiento, 500 de validación y 1.172 de test, con una longitud máxima de secuencia de 8.192 tokens. El adaptador tiene rango 16, alpha 32 y se aplica sobre las proyecciones q, k, v, o, gate, up y down del transformer base.

Su relevancia es metodológica más que de producto: permite estudiar la fidelidad del razonamiento generado (chain-of-thought) frente a respuestas directas, con métricas de fidelidad evaluadas por un juez automático. Los resultados publicados muestran que la variante CoT obtiene un Hits@Hard del 86,69 % y un F1 macro del 86,93 %, aunque curiosamente rinde ligeramente peor que la variante sin CoT en este setup concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA |
| Parametros totales | 3B (modelo base); el adaptador LoRA no se especifica en numero de parametros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | QLoRA 4 bits en entrenamiento; el adaptador se carga sobre base en 4 bits |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 3B Instruct, un transformer decoder-only de Meta. El método de ajuste es QLoRA de 4 bits (supervised fine-tuning), con rango 16, alpha 32, dropout 0,05 y módulos objetivo q, k, v, o, gate, up y down. Se entrenó durante 3 épocas con semilla 42, una longitud máxima de secuencia de 8.192 tokens y un tiempo de entrenamiento registrado de 3,06 horas. El conjunto de datos está dividido en 4.190 filas de entrenamiento, 500 de validación y 1.172 de test.

La innovación metodológica no está en la arquitectura sino en el protocolo experimental: el setup S4 (condición "oráculo") proporciona a la pregunta la prueba guardada y el contexto S3, dentro de un presupuesto total de 60 hechos. El objetivo de entrenamiento es CoT: el asistente emite una traza de evidencia/regla/conclusión en inglés dentro de etiquetas think, seguida de la respuesta final. El experimento compara esta variante con una sin CoT, midiendo tanto el rendimiento como la fidelidad del razonamiento generado mediante un juez automático (`gpt-5.4-2026-03-05`).

## Capacidades

- Generación de texto en inglés con formato de chat conversacional (requiere aplicar la plantilla de chat del tokenizer).
- Razonamiento estructurado en formato CoT: emisión de trazas de evidencia, regla y conclusión dentro de etiquetas think.
- Respuesta a preguntas sobre un esquema de grafo de conocimiento energético con hechos y reglas.
- Generalización a reglas no vistas (*held-out rules*) dentro del dominio del experimento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible fuera del formato CoT del experimento.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: modo de razonamiento CoT (etiquetas think); sin visión ni audio.

## Casos de uso

- Investigación sobre fidelidad del razonamiento: el adaptador permite comparar trazas CoT generadas frente a respuestas directas y medir tasas de contradicción (8,96 %) y de conclusiones respaldadas (80,72 %) con un juez automático.
- Reproducción de experimentos de generalización a reglas no vistas: sirve como artefacto reproducible para validar el protocolo S4 con presupuesto de 60 hechos y el esquema de chat del experimento original.
- Estudio de filtrado de reglas sobre grafos de conocimiento: el modelo se usa para generar respuestas a partir de subconjuntos de hechos y reglas, permitiendo analizar qué información contextual utiliza realmente.
- Evaluación de metodologías de jueces automáticos: al incluir `evaluation_results.json` y juicios a nivel de afirmación, permite auditar la fiabilidad de evaluadores LLM en tareas de fidelidad.
- Docencia y divulgación sobre QLoRA: el adaptador, pequeño (0,1 GB de repo) y con metadatos de entrenamiento compactos, es un ejemplo práctico de ajuste fino eficiente sobre un modelo de 3B.
- Baseline para comparativas de CoT en dominios estructurados: útil como referencia en estudios que midan si el CoT mejora o degrada el rendimiento en tareas de recuperación y aplicación de reglas.

## Benchmarks y rendimiento

Conjunto de test de 1.172 ejemplos. Las métricas usan la respuesta final tras el CoT generado.

| Metrica | CoT |
|---|---:|
| Hits@Hard | 86,69 % |
| F1 macro | 86,93 % |
| Exactitud exact-set | 76,88 % |
| Precisión macro | 89,66 % |

Diferencias medidas CoT menos No-CoT en este setup: Hits@Hard -2,30 %, F1 -1,91 %, exactitud -2,30 %, precisión -2,04 %.

Fidelidad del razonamiento (juez automático `gpt-5.4-2026-03-05`, proxy, requiere revisión manual):

| Metrica | Valor |
|---|---:|
| Cobertura de formato CoT | 100,00 % |
| Fidelidad a la referencia | 90,38 % |
| Fidelidad al contexto | 55,09 % |
| Tasa de conclusiones respaldadas | 80,72 % |
| Tasa de contradicción | 8,96 % |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 3B en 4 bits requiere aproximadamente 2-3 GB de VRAM para los pesos, más overhead de activaciones y contexto; con 8.192 tokens de contexto conviene reservar 6-8 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el setup en 4 bits; RTX 3060/4060 Ti, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización 4 bits (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090).
- Opciones de despliegue: transformers + peft (carga del adaptador sobre la base en 4 bits), llama.cpp u Ollama si se fusiona y convierte el adaptador a GGUF (no documentado por el autor), vLLM con soporte LoRA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama 3.2 3B + LoRA) | 3B base + adaptador | 8.192 | Investigación sobre reglas held-out y fidelidad CoT | llama3.2 | Hugging Face (repo 0,1 GB) |
| Llama 3.2 3B Instruct (base) | 3B | 128K (según model card oficial) | Asistente general | llama3.2 | Hugging Face / Meta |
| Adaptadores QLoRA de investigación comparables | variable | variable | Ajuste específico de tarea | variable | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Los resultados son específicos del split Current-3242 empaquetado y del formato de prompt del experimento; no establecen capacidad de razonamiento general.
- Los CoT generados son salidas post-hoc y no están garantizados como fieles, incluso cuando la respuesta final es correcta.
- Las puntuaciones de fidelidad dependen de un juez GPT automático y pueden contener error del evaluador.
- En el setup S1 no hay hechos visibles en el prompt, por lo que la fidelidad al contexto queda indefinida.
- El adaptador hereda las limitaciones, licencia y requisitos de uso aceptable de Llama 3.2; el uso comercial está sujeto a dicha licencia.
- Solo soporta inglés y el esquema de chat del experimento original; no es un asistente de propósito general ni una fuente de asesoramiento factual.
- Riesgo de alucinación y de sesgos: no evaluado de forma específica en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Antajitters/held-out-rules-current-3242-s4-cot
- Repositorio fuente (rama de experimentos): https://github.com/jeanpetitY/held-out-rules/tree/tib-rule-filtering-experiments
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-unsloth-bnb-4bit
- Paper, blog o demo adicionales: no disponible
