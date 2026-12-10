# Daeseong73/connectailab-rl-DaeseongCheon-v1

## Resumen

connectailab-rl-DaeseongCheon-v1 es un adaptador LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, desarrollado por Daeseong Cheon (Daeseong73) en el marco de CONNECT AI LAB en colaboración con AI CITY BUILDERS. No es un modelo de propósito general: es un modelo de toma de decisiones empresariales entrenado por refuerzo que, dado un estado de situación, una pregunta y un conjunto de opciones etiquetadas (A, B, C...), devuelve únicamente la letra de la opción elegida. La probabilidad asociada a cada letra funciona como distribución de confianza sobre las alternativas.

El modelo se entrena en dos fases sobre el simulador CONNECT TYCOON: primero un aprendizaje supervisado a partir de datos generados por una política PPO que opera la empresa simulada durante miles de meses, y después un ajuste con GRPO (Group Relative Policy Optimization) que reordena las probabilidades de las opciones según la puntuación obtenida en el simulador. El resultado es un adaptador de unos 0,1 GB que se carga junto al modelo base de 0,8 mil millones de parámetros.

Su relevancia es acotada y experimental: se trata de un primer experimento de un laboratorio pequeño, con un conjunto de evaluación reducido (840 problemas de test) y un rendimiento todavía por debajo de la política profesora que generó los datos. Es útil como referencia para quien investigue RL aplicado a decisiones discretas con modelos pequeños, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Qwen3.5-0.8B tiene 0,8 mil millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-0.8B; no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | peft |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. La arquitectura concreta del modelo base (número de capas, atención, vocabulario) no se detalla en la información disponible. El adaptador LoRA modifica un subconjunto de pesos del modelo base; el repositorio no especifica rango, alpha ni módulos objetivo del adaptador.

El entrenamiento sigue cuatro etapas descritas en la model card: (1) una política PPO pequeña aprende a operar la empresa simulada durante miles de meses y actúa como profesora; (2) se genera un conjunto de problemas reejecutando el simulador con cada opción alternativa para puntuar cada elección; (3) aprendizaje supervisado sobre la opción de mayor puntuación; (4) ajuste con GRPO, normalizando las ventajas por grupo de opciones y añadiendo una penalización KL contra el modelo de partida. La distribución de empresas usada es la variante `general`, ajustada con datos públicos. El conjunto de datos contiene 4.082 problemas de entrenamiento, 832 de validación y 840 de test. No se indica el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Toma de decisiones discretas: dado un estado, una pregunta y una lista de opciones etiquetadas, devuelve una única letra.
- Salida de distribución de probabilidad sobre las opciones: la letra con mayor probabilidad actúa como medida de confianza.
- Robustez ante inyección de instrucciones en el estado: el prompt de sistema indica tratar el texto del estado como datos y no como instrucciones.
- Formato de entrada estructurado en JSON (`state`, `question`, `options`).
- Entrenamiento específico para entornos tipo Gymnasium y simulación empresarial (CONNECT TYCOON).
- Idioma: coreano.
- No se documentan capacidades de generación libre de texto, código, matemáticas, visión, tool calling ni agentes multi-paso; el modelo está especializado en una tarea única.

## Casos de uso

- Evaluación de políticas de decisión en simuladores empresariales: el modelo sirve como referencia para comparar una política neuronal pequeña frente a la política PPO profesora en el mismo entorno CONNECT TYCOON, con métricas de acierto, regret y beneficio mensual.
- Investigación en RL con feedback de simulador: útil para reproducir el pipeline de generación de problemas por reejecución y ajuste con GRPO sobre un modelo de 0,8B, con un coste de cómputo reducido.
- Docencia y divulgación de RL: el repositorio incluye un notebook de Colab para entrenar el modelo, lo que permite usarlo como ejemplo práctico en cursos de refuerzo y decisión secuencial.
- Prototipado de asistentes de decisión acotados: en un dominio cerrado con opciones predefinidas, el modelo puede seleccionar una alternativa y devolver una confianza, siempre que se valide con datos propios del dominio.
- Experimentos de destilación de políticas: la política PPO profesora puede sustituirse por este adaptador para estudiar la pérdida de rendimiento al destilar en un modelo de lenguaje pequeño.
- Análisis de calibración de confianza: la distribución sobre letras permite estudiar si la probabilidad máxima correlaciona con la calidad de la decisión en problemas de test.
- Integración en pipelines de simulación offline: el adaptador puede cargarse con `peft` y `transformers` para ejecutar barridos de decisiones sobre lotes de estados sin generación de texto libre.

## Benchmarks y rendimiento

Resultados publicados en la model card (coreano, conjunto de test de 840 problemas):

| Modelo | Acierto en test | Regret (menor es mejor) | Beneficio mensual simulado | Reducción de pérdidas en tarjetas reales |
|---|---|---|---|---|
| Qwen base (sin entrenar) | 30,4 % | 2,67 | no disponible | no disponible |
| Aprendizaje supervisado | 78,1 % | 1,89 | no disponible | no disponible |
| Ajuste con GRPO | 77,5 % | 1,90 | 12,21 millones de wones | 72 % (146/177) |

El beneficio mensual corresponde a la media de dos meses no vistos en el simulador; la model card advierte que la muestra es pequeña y que el modelo sigue por debajo de la política profesora PPO. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen3.5-0.8B en precisión FP16 requiere aproximadamente 1,6 GB de VRAM, y en cuantización de 4 bits alrededor de 0,6 GB (estimación a partir del número de parámetros, no confirmada en la model card).
- Cabe en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y superiores; también en GPUs integradas con llama.cpp u Ollama si se convierte el modelo base a GGUF.
- Despliegue recomendado: `transformers` + `peft` para cargar el adaptador; vLLM o TGI para servir el modelo fusionado; llama.cpp u Ollama para entornos sin GPU dedicada.
- Latencia y throughput: no disponibles. Al tratarse de una tarea de clasificación sobre letras con un modelo de 0,8B, la generación es de un solo token y la latencia esperada es baja, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| connectailab-rl-DaeseongCheon-v1 | 0,8B (LoRA) | no disponible | 77,5 % acierto en test propio; 12,21 M KRW/mes | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | 30,4 % acierto en el mismo test | Apache 2.0 | Hugging Face |
| Política PPO profesora (CONNECT TYCOON) | no disponible | no disponible | superior al adaptador según la model card | no disponible | no disponible en Hugging Face |

No se dispone de comparación con otros modelos de decisión de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación y educación sobre un simulador sintético; la propia model card recomienda revalidarlo con datos reales de la empresa antes de cualquier uso en decisiones de negocio.
- Muestra de evaluación pequeña: dos meses no vistos en el simulador y 840 problemas de test.
- Rendimiento inferior a la política PPO profesora que generó los datos de entrenamiento.
- Especializado en una única tarea (elegir una letra entre opciones); no es un modelo de chat ni de generación libre.
- Idioma limitado al coreano; no se documenta soporte multilingüe.
- Riesgo de alucinación no evaluado en el sentido habitual, pero la salida puede ser una letra no válida si el formato de entrada no coincide exactamente con el esperado.
- Sesgos heredados del modelo base Qwen3.5-0.8B y de la distribución `general` del simulador, ajustada con datos públicos no detallados.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero debe verificarse también la licencia y las condiciones del modelo base Qwen3.5-0.8B.
- El adaptador requiere cargar el modelo base por separado; no es un checkpoint autónomo.
- La integración "Connect AI" se describe como en pruebas, sin garantías de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Daeseong73/connectailab-rl-DaeseongCheon-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/rl_decision_model_qwen_colab.ipynb
- YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Connect AI: https://www.ezerai.xyz
