# aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9

## Resumen

`aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9` es un checkpoint de una política de visión-lenguaje-acción (VLA) denominada PicoVLA-D, afinada mediante aprendizaje por refuerzo con el algoritmo PPO sobre una recompensa dispersa de entrega ("sparse delivery reward"). El modelo parte de una política previa entrenada por clonación de comportamiento (behavioral cloning) y corresponde a la variante con factor de descuento gamma 0,9 tras 60 iteraciones de PPO, según se deduce del sufijo del identificador.

El repositorio pertenece al usuario `aegean-ai` y se publica bajo licencia Apache 2.0. Los metadatos del Hub indican 915.853 parámetros en los pesos, lo que sitúa al modelo en la categoría de políticas ligeras orientadas a control robótico o agentes encarnados, no a generación de texto general. Es relevante para quienes investigan el ajuste fino de políticas VLA con RL y necesitan checkpoints reproducibles de ablaciones concretas (gamma, iteraciones).

La información pública disponible es muy limitada: la model card apenas contiene una tabla con una entrada `history` de siete valores, sin detallar arquitectura, datos de entrenamiento ni resultados. Esta ficha documenta lo que se puede verificar y marca explícitamente como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action), tipo PicoVLA-D; detalles internos no disponibles |
| Parametros totales | 915.853 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones publicadas no indicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se describe como un afinado de PicoVLA-D mediante PPO contra una recompensa dispersa de entrega, partiendo de una política de clonación de comportamiento. La variante corresponde a gamma 0,9 y a 60 iteraciones de PPO, según el nombre del checkpoint. No se especifica en la información disponible el backbone visual, el codificador de lenguaje, la cabeza de acciones, el número de tokens de contexto ni la composición del dataset de demostraciones usado en la fase de clonación.

Tampoco se detallan hiperparámetros de PPO (learning rate, tamaño de batch, coeficiente de clipping, número de épocas por iteración) ni la forma exacta de la recompensa dispersa de entrega. La model card incluye únicamente una tabla con una fila `history` cuyo valor es una lista de siete elementos, sin etiquetas ni unidades, por lo que no es interpretable como curva de entrenamiento.

## Capacidades

- Política de visión-lenguaje-acción orientada a tareas de manipulación o navegación con recompensa de entrega (según la descripción del autor).
- Afinado con PPO sobre recompensa dispersa, lo que sugiere capacidad de optimizar objetivos de tarea a largo plazo en entornos con recompensas escasas.
- Punto de partida de clonación de comportamiento: hereda las capacidades de imitación de la política base PicoVLA-D.
- Generación de texto general, razonamiento, código, matemáticas, tool calling, agentes multi-paso y capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think), visión general, audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por refuerzo para políticas VLA: el checkpoint sirve como referencia reproducible de una ablación concreta (gamma 0,9, 60 iteraciones) para comparar curvas de recompensa frente a otras variantes del mismo autor.
- Reproducción de experimentos de PPO sobre recompensa dispersa: al publicarse los pesos en safetensors, se puede cargar la política y evaluar su comportamiento en el entorno de entrega original si el autor lo libera.
- Punto de partida para ajuste fino adicional: al provenir de clonación de comportamiento y estar afinado con RL, puede utilizarse como inicialización para nuevas rondas de PPO con otras recompensas o factores de descuento.
- Evaluación de estabilidad de PPO: comparar este checkpoint con otras variantes gamma del mismo autor para medir sensibilidad al descuento en tareas de entrega.
- Integración en pipelines de simulación robótica: cargar la política en un simulador compatible con la interfaz de acciones de PicoVLA-D para generar rollouts y analizar tasas de éxito.
- Docencia y formación: ejemplo práctico de cómo se estructura un checkpoint de RL sobre una política de imitación, útil en cursos de robótica y RL aplicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una fila `history` con una lista de siete valores sin etiquetas, por lo que no se puede extraer ninguna métrica de rendimiento verificable.

## Requisitos de hardware

- VRAM estimada para inferencia: con 915.853 parámetros en precisión completa (FP32) los pesos ocupan aproximadamente 3,7 MB; en FP16 unos 1,8 MB. El consumo real dependerá del codificador visual y del entorno de simulación, no disponibles.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para los pesos; el cuello de botella será el simulador o el entorno de evaluación.
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño reducido de los pesos.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política VLA de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9 | 915.853 | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otras variantes gamma de PicoVLA-D del mismo autor | no disponible | no disponible | no disponible | no disponible | presumiblemente en el mismo perfil de Hugging Face |
| Políticas VLA de mayor escala (p. ej. familias OpenVLA, RT-2) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- La model card es mínima: no documenta arquitectura, datos de entrenamiento, hiperparámetros ni métricas, lo que dificulta la reproducibilidad.
- El campo `history` de la model card contiene una lista de siete valores sin etiquetas; no debe interpretarse como curva de recompensa ni como métrica de éxito.
- Al ser una política afinada con PPO sobre recompensa dispersa, es esperable sensibilidad a la recompensa y posible sobreajuste al entorno de entrenamiento; no hay datos publicados que lo confirmen o descarten.
- No se especifican sesgos, idiomas ni dominios de aplicación; no se recomienda su uso fuera del entorno para el que fue entrenado.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento declarado.
- El repositorio tiene 36 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se indica pipeline en el Hub, por lo que las herramientas automáticas de inferencia no lo reconocerán como tarea estándar.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-gamma0p9
- Perfil del autor en Hugging Face: https://huggingface.co/aegean-ai
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
