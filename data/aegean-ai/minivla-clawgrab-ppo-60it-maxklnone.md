# aegean-ai/minivla-clawgrab-ppo-60it-maxklnone

## Resumen

MiniVLA es un modelo de visión-lenguaje-acción (VLA) de escala muy reducida desarrollado por aegean-ai. La variante concreta `minivla-clawgrab-ppo-60it-maxklnone` es el resultado de un ajuste fino mediante PPO (Proximal Policy Optimization) sobre una política de imitación (behavioral cloning) previa, optimizando una recompensa dispersa de tipo "delivery" en un entorno de manipulación denominado "clawgrab". El sufijo del identificador indica 60 iteraciones de PPO y la desactivación del criterio de parada temprana basado en divergencia KL.

El dato más llamativo es su tamaño: 915.853 parámetros totales según los pesos en safetensors, lo que sitúa al modelo en el rango de menos de un millón de parámetros. Esto lo aleja de los VLA convencionales (que suelen oscilar entre cientos de millones y varios miles de millones de parámetros) y lo posiciona como un experimento de investigación sobre aprendizaje por refuerzo en políticas visuales compactas, no como un modelo de propósito general.

No hay información pública sobre arquitectura interna, datos de entrenamiento, idiomas ni benchmarks. La model card es mínima y solo documenta la receta de ajuste (PPO sobre BC, 60 iteraciones, sin parada temprana por KL). El repositorio no registra descargas ni interacciones, lo que sugiere un artefacto de investigación reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA; se infiere codificador visual + política, sin confirmar) |
| Parametros totales | 915.853 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Por el nombre "MiniVLA" y por el pipeline declarado (visión-lenguaje-acción), se trata de un modelo que mapea observaciones visuales y posiblemente instrucciones en lenguaje a acciones motrices, típicamente en el contexto de robótica manipulativa. El recuento de 915.853 parámetros confirma que es un modelo extremadamente compacto, probablemente con un codificador visual ligero y una cabeza de política.

El entrenamiento descrito en la model card consta de dos fases: primero una política de *behavioral cloning* (imitación supervisada de demostraciones) y después un ajuste fino con PPO contra una recompensa dispersa de entrega ("sparse delivery reward"). La variante `maxklnone` indica que no se aplica parada temprana por divergencia KL, y `60it` que se ejecutaron 60 iteraciones de PPO. No se especifican el número de tokens, la composición del dataset, ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Control visomotor en entornos de manipulación tipo "clawgrab": el modelo genera acciones a partir de observaciones, orientado a tareas de agarre y entrega.
- Aprendizaje por refuerzo con recompensa dispersa: la política fue optimizada para maximizar una señal de recompensa de entrega, lo que sugiere capacidad de completar episodios de tarea sin supervisión densa.
- Ajuste sobre política de imitación: hereda el comportamiento de la política BC y lo refina mediante PPO.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo "thinking".

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: servir como banco de pruebas reproducible de PPO sobre una política BC en una tarea de agarre y entrega, con un modelo lo bastante pequeño para iterar rápido.
- Estudio de recompensas dispersas: analizar cómo una política compacta aprende (o no) con señal de recompensa escasa y sin parada temprana por KL, comparando contra variantes con `maxkl`.
- Ablación de hiperparámetros de PPO: el identificador codifica variantes (iteraciones, criterio KL), lo que facilita experimentos controlados sobre el mismo punto de partida.
- Despliegue en hardware de borde: con menos de un millón de parámetros, el modelo podría ejecutarse en CPU o en microcontroladores con aceleración, útil para prototipos de robots de bajo coste.
- Educación y divulgación: ejemplo didáctico de pipeline completo (BC → PPO) en un VLA mínimo, adecuado para cursos de robótica o RL.
- Baseline para comparativas: referencia ligera frente a VLA de mayor tamaño en tareas de manipulación simples, para medir la relación entre escala y rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una métrica denominada "history" con una lista de 7 valores, sin nombres de métrica ni contexto, por lo que no es interpretable como benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (915.853 parámetros × 4 bytes ≈ 3,7 MB de pesos); el cuello de botella será el codificador visual y el preprocesado, no los pesos.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; una RTX 4090 o A100 no aportan ventaja frente a hardware menor para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al ser un modelo de política para robótica, requeriría un entorno de simulación o un robot real con el pipeline de inferencia del autor (no publicado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (VLA de menos de un millón de parámetros ajustados con PPO sobre recompensa dispersa) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Información pública mínima: la model card no documenta arquitectura, datos, idiomas ni evaluación, lo que impide validar su comportamiento fuera del entorno para el que fue entrenado.
- Especialización estrecha: está ajustado para una tarea concreta ("clawgrab" con recompensa de entrega); no es un modelo de propósito general ni un asistente conversacional.
- Riesgo de sobreajuste a la recompensa: el ajuste con PPO y recompensa dispersa sin parada temprana por KL puede derivar en políticas que exploten la recompensa o pierdan robustez; conviene evaluar en episodios no vistos.
- Sin datos de sesgos ni alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización deficiente a entornos distintos de los de entrenamiento.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Sin descargas ni validación comunitaria: el repositorio no registra uso, por lo que no hay evidencia externa de reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-maxklnone
