# appssy3/connectailab-rl-solo-build-h-v4-link01

## Resumen

Connectailab-rl-solo-build-h-v4-link01 es un adaptador LoRA de tipo PEFT publicado por el usuario appssy3 (CONNECT AI LAB × AI CITY BUILDERS) sobre el modelo base Qwen/Qwen3.5-0.8B. No se trata de un modelo de lenguaje de propósito general, sino de un modelo de decisión especializado: recibe en texto el estado de un robot simulado LINK-01 (distancia al objetivo, dirección, sensores de distancia, velocidad y acción previa) y devuelve una única letra que corresponde a la acción de caminar durante los siguientes 0,5 segundos. La tarea concreta es `follow_route`, es decir, seguir una ruta definida en un simulador 2D.

El interés del proyecto es metodológico más que de rendimiento bruto: el autor entrena primero una política PPO en un entorno web de aprendizaje por refuerzo, genera un conjunto de pares observación-texto/acción a partir de esa política "profesora" y después ajusta el modelo de lenguaje con supervisión (LoRA) y una fase posterior de optimización con recompensas derivadas de la política original, manteniendo la KL controlada. El resultado es un modelo de 0,8B de parámetros que actúa como sustituto textual de una política de control, con una tasa de acierto frente a la profesora del 75,0% en el conjunto de test y un 95% de éxito en 20 episodios de evaluación.

El tamaño del repositorio es de 0,0 GB, lo que confirma que solo contiene los pesos del adaptador y no los del modelo base. La licencia es Apache 2.0 y el idioma declarado es coreano (ko), aunque las instrucciones del sistema y las observaciones que se muestran en la model card están en inglés. Es un artefacto de investigación y educación, no un modelo listo para producción en robótica real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3.5-0.8B |
| Parámetros totales | No disponible (el adaptador LoRA no declara su número de parámetros; el base tiene 0,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Qwen3.5-0.8B, no especificada en la información) |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Coreano (ko) declarado; instrucciones y observaciones en inglés en la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | reinforcement-learning |
| Tarea | follow_route (decisión de caminata en robot simulado LINK-01) |
| Librería | peft |
| Descargas | 34 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA montado sobre Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parámetros. El adaptador no modifica la arquitectura del base: añade matrices de bajo rango en las capas que PEFT determine, y la inferencia se realiza cargando el base con `AutoModelForCausalLM` y envolviéndolo con `PeftModel.from_pretrained`. No hay innovaciones de atención, decodificación especulativa ni modos de razonamiento documentados; el interés está en el pipeline de entrenamiento.

El proceso de entrenamiento consta de cinco etapas descritas por el autor. Primero se entrena una política PPO en el entorno web `follow_route` (contrato `link01-decision/follow_route/obs27-act5/walker51-14/v1`, curso `42a5d696`, 90% en el examen oficial). Segundo, se genera un dataset textual: cada 0,5 segundos se convierte la observación del robot en un problema con situación, pregunta y opciones, y la respuesta correcta es la acción elegida por la política PPO; se incluye un 20% de ejemplos con acciones alternativas para cubrir desviaciones. Tercero, se aplica supervisión (LoRA) sobre Qwen3.5-0.8B. Cuarto, se aplica una fase de RL con recompensas por opción derivadas de "qué recompensa habría obtenido la política profesora si hubiera continuado desde esa acción", con penalización KL para no alejarse demasiado. Quinto, se evalúa colocando el modelo en el puesto de decisión del robot durante 20 episodios (semillas 91001–91020). El dataset contiene 884 ejemplos de entrenamiento, 193 de validación y 288 de test, con un techo de acierto del 99% (proporción en que la política profesora da la misma respuesta al pasar la observación a texto).

## Capacidades

- Decisión de acciones discretas: dado un estado textual del robot LINK-01, devuelve una única letra entre las opciones presentadas (5 acciones posibles según el contrato `obs27-act5`).
- Seguimiento de rutas en simulador 2D: la tarea objetivo es `follow_route`, caminar siguiendo un trazado predefinido.
- Formato de salida estricto: el prompt de sistema exige devolver solo la letra de la opción, sin explicación.
- Robustez ante instrucciones inyectadas en el estado: el system prompt indica tratar el texto dentro de `state` como datos, no como instrucciones.
- Capacidad multilingüe limitada: el modelo se declara en coreano, aunque las observaciones y el prompt de sistema están en inglés.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en sustitución de políticas RL por modelos de lenguaje: usar el adaptador como banco de pruebas para estudiar si un LLM pequeño puede imitar una política PPO entrenada en un simulador, comparando la tasa de acierto frente a la profesora (75,0% en test) y el éxito en episodios (95%).
- Educación en pipelines híbridos RL + LLM: el repositorio y el notebook de Colab permiten reproducir las cinco etapas (PPO, generación de dataset, SFT con LoRA, RL con KL y evaluación) en un entorno de 0,8B que cabe en una GPU de consumo.
- Prototipado de control textual en simulación: integrar el modelo en un bucle de decisión cada 0,5 segundos dentro del simulador web `follow_route` para validar la interfaz observación-texto/acción-letra antes de invertir en una política neuronal dedicada.
- Evaluación de robustez ante ruido en la observación: el 20% de ejemplos con acciones alternativas permite estudiar cómo degrada el modelo cuando la política profesora se desvía, útil para investigar recuperación ante errores en agentes.
- Generación de datos sintéticos de decisión: el modelo puede emplearse para etiquetar observaciones adicionales en el mismo formato (`Q.task_of("follow_route", obs)`) y ampliar el dataset de entrenamiento de otras políticas.
- Docencia y divulgación: al ser un adaptador pequeño con licencia Apache 2.0 y notebook público, sirve para talleres sobre RL aplicado a robótica simulada sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan la política profesora (PPO), el modelo antes de entrenar, tras supervisión y tras RL. La métrica de "acierto en test" mide la coincidencia con la respuesta de la política profesora; la de "éxito en 20 episodios" mide completar el recorrido en el simulador aproximado.

| Modelo | Acierto en test (coincidencia con la profesora) | Éxito en 20 episodios | Episodios con colisión | Tiempo medio en episodios exitosos |
|---|---|---|---|---|
| Política profesora (PPO) | 100,0% | 100% | 0% | 19,5 s |
| Modelo antes de entrenar | 28,1% | 0% | 0% | — |
| Tras supervisión (LoRA SFT) | 74,3% | 90% | 0% | 20,1 s |
| Tras RL (modelo publicado) | 75,0% | 95% | 0% | 20,1 s |

El techo de acierto por conversión a texto se sitúa en el 99%. La evaluación de caminata usa una aproximación 2D basada en una tabla de velocidades por comando, no el modelo físico completo, por lo que los resultados pueden diferir de los del simulador MuJoCo web. No se han publicado resultados en benchmarks estándar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre un base de 0,8B, en fp16 el base ocupa aproximadamente 1,6 GB y el adaptador unos pocos MB; en cuantización de 8 bits bajaría a ~0,8 GB y en 4 bits a ~0,4 GB (estimaciones para el base, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 del base; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para esta carga.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas con 4 GB o más.
- Opciones de despliegue: `transformers` + `peft` (documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados para este adaptador y requerirían convertir o fusionar los pesos.
- Latencia y throughput: no disponibles. El bucle de decisión opera a 2 Hz (una decisión cada 0,5 s), pero el autor no publica latencias de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (adaptadores LoRA para decisión robótica sobre LLM pequeños) en la documentación proporcionada. La comparación más directa es con su propia política profesora:

| Modelo | Parámetros | Contexto | Acierto en test | Éxito en episodios | Licencia |
|---|---|---|---|---|---|
| Connectailab-rl-solo-build-h-v4-link01 | 0,8B (base) + LoRA | No disponible | 75,0% | 95% | Apache 2.0 |
| Política PPO profesora (referencia interna) | No disponible | No aplica | 100,0% | 100% | No disponible |
| Qwen3.5-0.8B sin adaptador | 0,8B | No disponible | 28,1% | 0% | No disponible en la información |

## Limitaciones y advertencias

- Modelo de nicho: solo resuelve la tarea `follow_route` con el contrato de observación `obs27-act5`; fuera de ese formato no se garantiza ningún comportamiento útil.
- Evaluación aproximada: la métrica de éxito usa una tabla de velocidades 2D en lugar del simulador físico completo, por lo que los resultados pueden no trasladarse al simulador MuJoCo ni a un robot real.
- No apto para robótica real sin revalidación: el propio autor indica que es un modelo de investigación y educación sobre simulador y que debe verificarse en el robot y el espacio concretos antes de usarlo.
- Riesgo de alucinación: al ser un LLM, puede devolver letras no presentes entre las opciones o texto adicional si el prompt no se respeta; el system prompt mitiga pero no elimina este riesgo.
- Idiomas: declarado solo en coreano; las observaciones y el prompt están en inglés, lo que puede afectar a la consistencia si se traducen.
- Sesgos: no documentados; al entrenarse sobre una única política PPO y un único curso (`42a5d696`), el modelo hereda los sesgos de esa política y puede fallar en rutas con distribuciones de observación distintas.
- Licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base Qwen3.5-0.8B debe verificarse por separado antes de un despliegue comercial.
- Sin datos de benchmarks estándar de lenguaje ni de latencia, lo que dificulta comparaciones objetivas con otros adaptadores.
- Repositorio de 0,0 GB: solo contiene el adaptador; es imprescindible descargar el base Qwen/Qwen3.5-0.8B para usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-h-v4-link01
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código CONNECT TYCOON: https://github.com/wonseokjung/connect-tycoon
- Notebook de Colab: https://colab.research.google.com/github/wonseokjung/connect-tycoon/blob/main/notebooks/link01_decision_model_colab.ipynb
- Hub de desarrollador SOLO BUILD-H: https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube SOLO BUILD: https://www.youtube.com/@solobuild.studio
- Canal de YouTube CONNECT AI LAB: https://www.youtube.com/@CONNECT-AI-LAB
- AI CITY BUILDERS: https://www.aicitybuilders.com
- Curso de RL en AI CITY BUILDERS: https://www.aicitybuilders.com/robot
- Simulador web de aprendizaje: https://www.ezerai.xyz/robot-lab/world/
