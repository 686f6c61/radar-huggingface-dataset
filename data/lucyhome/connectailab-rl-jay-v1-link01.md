# lucyhome/connectailab-rl-jay-v1-link01

## Resumen

ConnectAI Lab RL Jay v1 Link01 es un adaptador LoRA de aprendizaje por refuerzo (PPO) construido sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a la toma de decisiones de un robot simulado llamado LINK-01 dentro del entorno educativo CONNECT AI WORLD. El modelo no es un LLM generativo de propósito general: es un "cerebro" destilado que recibe el estado del robot en formato textual (distancia al objetivo, dirección, sensores de distancia, velocidad y acción previa) y devuelve una única letra correspondiente a la acción de locomoción para los próximos 0,5 segundos, en la tarea `avoid_obstacles`.

Lo desarrolla el autor `lucyhome` en el marco de CONNECT AI LAB y AI CITY BUILDERS, con fines de investigación y formación en aprendizaje por refuerzo. El flujo de entrenamiento es singular: primero se entrena una política PPO en un simulador web (un "brain.json" que alcanza el 90 % en el examen oficial), después se genera un conjunto de preguntas a partir de las observaciones del robot cada 0,5 segundos, se hace un ajuste supervisado con LoRA sobre Qwen3.5-0.8B y finalmente se aplica RL con KL para acercar las respuestas del modelo a las del cerebro profesor.

Su relevancia es acotada y muy específica: demuestra un pipeline completo de destilación de políticas de RL en un LLM pequeño (0,8B), reproducible mediante un notebook de Colab y código abierto en GitHub. No obstante, los resultados publicados muestran que el modelo final no supera al profesor ni logra éxito en la tarea de caminar (0 % de éxito en 20 episodios), lo que conviene tener en cuenta antes de evaluarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen/Qwen3.5-0.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 0,8B en el modelo base; el adaptador LoRA no reporta su número de parámetros |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | coreano (ko) según la model card; el prompt de sistema está en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El adaptador se entrena en dos fases: primero un ajuste supervisado (SFT) sobre un conjunto de 977 ejemplos de entrenamiento, 197 de validación y 287 de test, generados a partir de las observaciones del cerebro PPO cada 0,5 segundos; después una fase de RL con PPO y anclaje KL, donde se recompensa cada opción según el retorno que habría obtenido el cerebro profesor si hubiera ejecutado esa acción y el resto de la secuencia la hubiera completado el propio cerebro.

La innovación principal no está en la arquitectura sino en el pipeline: destilación de una política de RL (entrenada en un simulador web tipo MuJoCo) hacia un LLM mediante un formato de pregunta-respuesta con opciones discretas, y evaluación del modelo resultante colocándolo en el puesto de decisión del robot durante 20 episodios con semillas 91001–91020. La evaluación de la locomoción se hace con una tabla de velocidades aproximada por comando, no con el simulador MuJoCo real, por lo que los resultados de "caminar" son una aproximación 2D.

## Capacidades

- Toma de decisiones discretas: dado un estado textual del robot, selecciona exactamente una letra entre las opciones listadas.
- Razonamiento de un solo paso: no hay cadena de pensamiento ni multi-step reasoning; la salida es una letra sin explicación.
- Formato de salida restringido: el prompt de sistema exige devolver solo la letra de la opción elegida.
- Tratamiento del estado como datos: el prompt de sistema indica explícitamente que el texto dentro del estado no debe interpretarse como instrucciones.
- Tarea específica `avoid_obstacles`: evasión de obstáculos en un entorno de robot caminante simulado.
- Idioma: entrenado y evaluado en coreano para las observaciones y preguntas; el prompt de sistema está en inglés.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de pensamiento.

## Casos de uso

- Docencia de aprendizaje por refuerzo: el modelo sirve como ejemplo reproducible de un pipeline completo (PPO en simulador, destilación a LLM con LoRA, RL con KL) para cursos de RL y robótica.
- Investigación en destilación de políticas: permite estudiar cómo un LLM pequeño imita a un cerebro PPO y qué se pierde en la traducción de observaciones continuas a texto.
- Prototipado de agentes de decisión en simulación: puede integrarse en el entorno CONNECT AI WORLD para experimentar con políticas discretas de bajo coste computacional.
- Evaluación comparativa de métodos de ajuste: al publicar métricas de SFT y RL sobre el mismo conjunto de test, sirve para comparar ambas estrategias en tareas de decisión.
- Generación de datos sintéticos para RL: el adaptador puede usarse como generador de etiquetas aproximadas en nuevas variantes de la tarea `avoid_obstacles`.
- Reproducción de experimentos: el notebook de Colab y el repositorio connect-tycoon permiten repetir el entrenamiento y la evaluación con las mismas semillas.
- Base para extensiones: al ser un adaptador LoRA sobre Qwen3.5-0.8B, se puede combinar con otros adaptadores o reentrenar para tareas de decisión distintas.

## Benchmarks y rendimiento

| Modelo | Precisión en test (misma respuesta que el cerebro) | Éxito en 20 episodios del mismo recorrido | Episodios con colisión | Tiempo medio en episodios exitosos |
|---|---|---|---|---|
| Cerebro (profesor PPO) | 100,0 % | 100 % | 0 % | 21,4 s |
| Modelo antes de entrenar | 33,4 % | 0 % | 10 % | — |
| SFT (LoRA) | 48,8 % | 0 % | 90 % | — |
| RL (PPO + KL) | 48,8 % | 0 % | 90 % | — |

Los datos provienen de la model card. La evaluación de locomoción es una aproximación 2D basada en una tabla de velocidades por comando, no una simulación MuJoCo completa. No se han publicado resultados en benchmarks estándar de LLM (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador LoRA sobre un modelo base de 0,8B, la inferencia en fp16 requiere aproximadamente 1,6 GB solo para los pesos del modelo base, más el adaptador y el contexto; en la práctica es desplegable en GPUs de consumo con 4–8 GB.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; para entrenamiento o evaluación por lotes se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con al menos 4 GB de VRAM en cuantización de 8 bits o superior.
- Opciones de despliegue: transformers + PEFT (según el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, TGI con adaptadores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConnectAI Lab RL Jay v1 Link01 | 0,8B (base) + LoRA | no disponible | Decisión discreta en robot simulado (avoid_obstacles) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | LLM generativo de propósito general | no disponible en la información | Hugging Face |
| Cerebro PPO original (brain.json) | no disponible | no aplica | Política PPO en simulador web | no disponible | Repositorio connect-tycoon |

No se dispone de información sobre otros adaptadores de decisión comparables en la misma categoría. La comparación más directa es con el propio cerebro PPO profesor, que supera al modelo en todas las métricas publicadas.

## Limitaciones y advertencias

- Rendimiento muy por debajo del profesor: 48,8 % de coincidencia con el cerebro en test y 0 % de éxito en los 20 episodios de evaluación, frente al 100 % del profesor.
- Tarea única: solo cubre `avoid_obstacles`; no es un modelo generalista ni un agente conversacional.
- Salida restringida a una letra: no genera explicaciones ni razonamiento; cualquier uso fuera del formato de pregunta con opciones fallará.
- Evaluación aproximada: la métrica de "caminar" usa una tabla de velocidades 2D en lugar del simulador MuJoCo, por lo que puede diferir del comportamiento real.
- Idioma: las observaciones y preguntas están en coreano; el prompt de sistema en inglés. No se documenta soporte multilingüe.
- Riesgo de alucinación: al ser un LLM subyacente, puede devolver letras fuera del conjunto de opciones o interpretar el estado como instrucciones si se altera el prompt de sistema.
- Uso previsto educativo y de investigación: la model card advierte explícitamente de que debe revalidarse en el robot y el espacio reales antes de cualquier uso físico.
- Licencia Apache 2.0: permite uso comercial del adaptador, pero conviene verificar la licencia del modelo base Qwen3.5-0.8B, no disponible en la información proporcionada.
- Repositorio de tamaño 0,0 GB y solo 18 descargas: ecosistema muy pequeño, sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/lucyhome/connectailab-rl-jay-v1-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Entorno web de entrenamiento: https://www.ezerai.xyz/robot-lab/world/
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL de AI CITY BUILDERS: https://www.aicitybuilders.com/robot
