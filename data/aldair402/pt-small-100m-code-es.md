# Aldair402/pt-small-100m-code-es

## Resumen

pt-small-100m-code-es es un modelo de lenguaje base de aproximadamente 100 millones de parámetros entrenado desde cero por el desarrollador independiente Aldair402. Utiliza una arquitectura tipo Llama con atención de consultas agrupadas (GQA), embeddings rotatorios (RoPE), activación SwiGLU, normalización RMSNorm y pesos atados entre la capa de entrada y la de salida, junto con un tokenizador propio de 32.000 entradas. El modelo se distribuye en formato safetensors bajo licencia "other" y biblioteca transformers.

El modelo se ha entrenado con unos 498 millones de tokens, con una composición del 70 % de código (derivado de microsoft/rStar-Coder synthetic_sft, CC-BY-4.0) y un 30 % de español (HuggingFaceFW/fineweb-2 spa_Latn, ODC-BY). El entrenamiento se realizó en fp16 sobre 2 GPUs Tesla T4, combinando los optimizadores Muon y AdamW, y alcanzó una pérdida final de entrenamiento de aproximadamente 2,0. La relevancia del proyecto reside en demostrar que es viable entrenar un modelo desde cero con hardware de gama baja y un presupuesto de datos reducido, no en competir con modelos de producción.

Se trata de un modelo base sin alineación ni formato de chat. En la evaluación sobre validación (0,5 % no entrenada) obtiene una perplejidad de 35,86 en español y 4,21 en código, pero marca 0/164 en HumanEval con decodificación greedy, y el autor reconoce que en español tiende a caer en repeticiones. Es, por tanto, un artefacto de investigación y experimentación metodológica más que una herramienta lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (GQA, RoPE, SwiGLU, RMSNorm, pesos atados) |
| Parametros totales | 100.092.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | español y código (según composición del dataset); lista oficial no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con atención de consultas agrupadas (GQA), embeddings rotatorios (RoPE), activación SwiGLU, normalización RMSNorm y pesos atados entre el embedding de entrada y la proyección de salida. Emplea un tokenizador propio de 32.000 entradas, entrenado específicamente para este modelo. Con unos 100 millones de parámetros, se sitúa en la gama pequeña, lo que permite su entrenamiento e inferencia en GPUs de consumo.

El entrenamiento se realizó desde cero sobre aproximadamente 498 millones de tokens, con una mezcla del 70 % de código (microsoft/rStar-Coder synthetic_sft, CC-BY-4.0) y un 30 % de español (HuggingFaceFW/fineweb-2 spa_Latn, ODC-BY). Se utilizaron los optimizadores Muon y AdamW en fp16 sobre 2 GPUs Tesla T4, alcanzando una pérdida final de entrenamiento de aproximadamente 2,0. No se documenta ninguna fase de RLHF, DPO ni ajuste por instrucciones, por lo que el resultado es un modelo base puro. La innovación destacable del proyecto es metodológica: demostrar un pipeline de preentrenamiento completo con hardware de gama baja y un dataset pequeño.

## Capacidades

- Generación de texto autoregresiva en español y en lenguajes de programación, como modelo base sin ajuste por instrucciones.
- Continuación de código tras un docstring o contexto previo, aunque con la limitación documentada de generar una nueva función `def main()` en lugar de completar el cuerpo de la función existente.
- Modelado de lenguaje y cálculo de perplejidad sobre texto en español y código.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al español y al código; no se documentan otros idiomas.
- No incluye modo de razonamiento (thinking mode), visión, audio ni otras capacidades especiales.
- No está alineado ni presenta formato de chat.

## Casos de uso

- Investigación sobre preentrenamiento de bajo coste: sirve como referencia reproducible para estudiar pipelines de entrenamiento desde cero con 2 GPUs T4 y un dataset de menos de 500 millones de tokens.
- Experimentación con tokenizadores propios: permite evaluar el impacto de un tokenizador de 32.000 entradas entrenado específicamente sobre una mezcla de código y español.
- Estudio de la mezcla de datos código/español: útil para analizar cómo afecta una proporción 70/30 a la perplejidad en cada dominio (4,21 en código frente a 35,86 en español).
- Base para ajuste fino supervisado: al ser un modelo base pequeño, puede servir como punto de partida para experimentos de SFT o DPO en entornos con recursos limitados.
- Pruebas de infraestructura de despliegue: su tamaño de 100 millones de parámetros y su repo de 0,4 GB lo hacen adecuado para validar pipelines con transformers, text-generation-inference o endpoints compatibles antes de escalar a modelos mayores.
- Docencia y divulgación: permite ilustrar de forma práctica las fases de tokenización, preentrenamiento y evaluación de un modelo de lenguaje sin requerir hardware especializado.
- Evaluación comparativa de metodologías de optimización: la combinación de Muon y AdamW en fp16 sobre T4 constituye un caso de estudio para investigar estabilidad y convergencia.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un conjunto de validación del 0,5 % no entrenado:

| Metrica | Resultado |
|---|---|
| Perplejidad español | 35,86 |
| Perplejidad código | 4,21 |
| HumanEval (164 problemas, greedy) | 0/164 (0,0 %) |

El autor indica que no existe una línea base comparable y que estas cifras no permiten determinar si el modelo supera a otros de tamaño similar. El resultado de HumanEval se atribuye a que el modelo, tras el docstring, genera una nueva función `def main()` que lee de stdin (formato de rStar-Coder) en lugar de completar el cuerpo de la función, lo que constituye una debilidad real del modelo en ese formato y no un fallo del arnés de ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 100 millones de parámetros, en fp16 ocuparía aproximadamente 0,2 GB de pesos, y en fp32 unos 0,4 GB, a lo que habría que sumar el estado de la caché KV y el overhead del runtime.
- GPU recomendadas: el modelo se entrenó en 2 × Tesla T4 en fp16, por lo que cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no se publican requisitos oficiales.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag endpoints_compatible) y, previsiblemente, llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta su disponibilidad.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos en la información proporcionada. El propio autor indica que no hay línea base comparable todavía. Como referencia cualitativa, se trata de un modelo base de ~100M parámetros, sin alineación, con contexto no especificado y licencia "other", por lo que su comparación directa con modelos base pequeños ampliamente documentados (por ejemplo, de la familia Llama o Qwen en tamaños similares) requeriría ejecutar evaluaciones propias que no se han publicado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pt-small-100m-code-es | 100.092.672 | no disponible | other | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat ni está alineado: es un modelo base, por lo que no responde a instrucciones de forma fiable.
- En español cae en repeticiones según el propio autor, lo que degrada la calidad de las muestras generadas.
- Riesgo elevado de alucinación y de generación incoherente, inherente a un modelo base de 100M parámetros con 498M tokens de entrenamiento.
- Rendimiento nulo en HumanEval (0/164) en el formato evaluado, por lo que no es adecuado para generación de código funcional en producción.
- La licencia es "other", sin términos comerciales claros; debe revisarse antes de cualquier uso comercial.
- La longitud de contexto no está documentada, lo que impide planificar casos de uso con contextos largos.
- El dataset de entrenamiento es pequeño y presenta problemas reconocidos por el autor, lo que limita la generalización.
- No se documentan sesgos específicos, pero un corpus de código y web en español sin filtrado explícito puede arrastrar sesgos de las fuentes originales.
- No apto para producción sin un ajuste fino y una evaluación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aldair402/pt-small-100m-code-es
- Dataset de código: https://huggingface.co/datasets/microsoft/rStar-Coder (referencia citada en la model card)
- Dataset de español: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2 (referencia citada en la model card)
