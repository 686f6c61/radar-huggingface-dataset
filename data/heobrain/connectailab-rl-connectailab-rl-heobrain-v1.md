# heobrain/connectailab-rl-connectailab-rl-heobrain-v1

## Resumen

connectailab-rl-heobrain-v1 es un adaptador LoRA (PEFT) entrenado sobre el modelo base Qwen/Qwen3.5-0.8B, especializado en toma de decisiones dentro de un simulador de gestión empresarial denominado CONNECT TYCOON. Lo desarrolla Heobrain AI, un proyecto de automatización con IA de Corea del Sur, y su función concreta es leer un estado de situación, una pregunta y una lista de opciones, y devolver únicamente la letra de la opción seleccionada. No es un modelo de propósito general, sino un clasificador de decisiones de un solo token de salida.

El modelo se entrena mediante un pipeline en cuatro fases: primero una política pequeña aprende a operar la empresa en el simulador con PPO; después se genera un conjunto de problemas alterando las opciones de cada decisión; a continuación se aplica aprendizaje supervisado sobre las opciones con mayor puntuación; y finalmente se aplica aprendizaje por refuerzo con GRPO, normalizando ventajas por grupo y añadiendo una penalización KL respecto al modelo de partida. El resultado es un adaptador que mejora notablemente la precisión sobre el modelo base en el conjunto de test del simulador.

Es relevante ahora por su enfoque metodológico: demuestra cómo aplicar GRPO y LoRA sobre un modelo pequeño (0,8B parámetros) para una tarea de decisión estructurada, con un coste de entrenamiento e inferencia muy bajo. Está orientado exclusivamente al coreano y a un dominio cerrado, por lo que su utilidad fuera del simulador es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA sobre base de 0,8B; el repo ocupa 0,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato de adaptador LoRA en safetensors) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. La pieza entrenada es un LoRA de bajo rango, por lo que el coste computacional y de almacenamiento es mínimo. La tarea se formula como una clasificación sobre las etiquetas de las opciones (A, B, C...), donde la probabilidad de cada letra se interpreta como la probabilidad de cada elección y el valor máximo como la confianza del modelo.

El entrenamiento sigue cuatro etapas. Primero se entrena una política pequeña con PPO dentro del simulador CONNECT TYCOON durante miles de meses simulados; esta política actúa como profesor. Segundo, se construye un banco de problemas cambiando las opciones de cada decisión y reevaluando el mes completo para asignar puntuaciones a cada opción. Tercero, se hace aprendizaje supervisado imitando la opción con mayor puntuación. Cuarto, se aplica GRPO: se agrupan las opciones de una misma decisión, se normalizan las ventajas dentro del grupo y se añade una penalización KL contra el modelo de partida para evitar el colapso. El conjunto de datos tiene 4.082 ejemplos de entrenamiento, 832 de validación y 840 de test, con una distribución de empresas de tipo general ajustada a datos públicos.

## Capacidades

- Selección de una única opción (una letra) ante un estado, una pregunta y una lista de alternativas.
- Interpretación de la probabilidad de cada letra como probabilidad de elección y del máximo como confianza.
- Toma de decisiones secuenciales en un entorno tipo gymnasium (CONNECT TYCOON).
- Tratamiento del texto dentro del campo `state` como datos, no como instrucciones (según el prompt de sistema recomendado).
- Capacidad multilingüe limitada al coreano.
- No soporta tool calling, function calling, agentes multi-paso ni generación de texto libre más allá de la letra de respuesta.
- No dispone de modo de razonamiento explícito ni de visión o audio.

## Casos de uso

- Simulación de gestión empresarial: el modelo elige la opción óptima en cada decisión mensual del simulador CONNECT TYCOON, lo que permite evaluar políticas de decisión sin intervención humana.
- Investigación en aprendizaje por refuerzo: sirve como referencia reproducible de un pipeline PPO → supervisado → GRPO sobre un modelo pequeño, útil para estudiar estabilidad de entrenamiento y normalización de ventajas.
- Evaluación de políticas de decisión: al devolver probabilidades por opción, permite medir la confianza del modelo y detectar decisiones ambiguas en entornos de simulación.
- Generación de datos sintéticos de decisión: puede emplearse para etiquetar automáticamente nuevos estados del simulador y ampliar el banco de problemas.
- Docencia y divulgación: su tamaño reducido (0,8B más LoRA) permite entrenarlo y desplegarlo en Google Colab, como muestra el notebook incluido por el autor.
- Pruebas de robustez frente a inyección de instrucciones: el prompt de sistema está diseñado para tratar el estado como datos, lo que permite evaluar la resistencia del adaptador a manipulaciones dentro del campo `state`.
- Integración en entornos de decisión estructurada: cualquier tarea con formato estado-pregunta-opciones puede adaptarse, aunque requeriría reentrenamiento del adaptador.

## Benchmarks y rendimiento

| Modelo | Precisión en test | Arrepentimiento (menor es mejor) | Beneficio mensual en simulador | Reducción de pérdidas en transacciones reales |
|---|---|---|---|---|
| Qwen base (antes del entrenamiento) | 31,0% | 2,46 | — | — |
| Aprendizaje supervisado | 72,3% | 2,05 | — | — |
| Aprendizaje por refuerzo (GRPO) | 71,5% | 2,07 | 370.000 wones | 37% (91/177) |

Los resultados son preliminares: la evaluación de operación empresarial corresponde a la media de dos meses no vistos, con muestra pequeña, y el autor indica que el adaptador aún queda por debajo de la política profesora entrenada con PPO en el simulador.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp16 para el modelo base de 0,8B más el adaptador LoRA; en cuantización de 4 bits puede caber en menos de 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU para inferencia puntual.
- Cabe en GPU consumer: sí, en todas las gamas actuales, e incluso en entornos con poca memoria.
- Opciones de despliegue: transformers con PEFT (método indicado por el autor), llama.cpp u Ollama tras fusionar el adaptador con el modelo base, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles. Por el tamaño del modelo, se espera una latencia de milisegundos por decisión en GPU consumer, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-heobrain-v1 | 0,8B + LoRA | No disponible | Decisión estructurada (coreano) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | Generación de texto general | Apache 2.0 | Hugging Face |
| Política PPO del simulador | No disponible (modelo pequeño) | No aplica | Decisión en CONNECT TYCOON | No disponible | No disponible públicamente |

No se dispone de comparativas con otros adaptadores de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo responde con la letra de una opción; no genera explicaciones ni texto libre.
- Entrenado exclusivamente en coreano y en el dominio del simulador CONNECT TYCOON; su generalización fuera de ese entorno no está demostrada.
- Los resultados son preliminares: muestra pequeña (dos meses no vistos) y precisión inferior a la política profesora PPO.
- Riesgo de alucinación limitado por el formato cerrado, pero puede seleccionar opciones inválidas si el estado o las opciones no siguen el esquema esperado.
- El prompt de sistema debe respetarse estrictamente para que el texto del estado se trate como datos y no como instrucciones; de lo contrario, aumenta el riesgo de inyección de instrucciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- No se han publicado datos sobre sesgos, contexto máximo ni comportamiento en producción a mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/heobrain/connectailab-rl-connectailab-rl-heobrain-v1
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- YouTube HeoBrain AI: https://www.youtube.com/@heo-brain
- Sitio de Heobrain: https://heobrain.kr
- AI City Builders: https://www.aicitybuilders.com/robot
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
