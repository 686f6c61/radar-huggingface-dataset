# Dohyeon-Lee-02/SkillVLA-checkpoints

## Resumen

SkillVLA-checkpoints es un repositorio de puntos de control (checkpoints) de entrenamiento del proyecto SkillVLA, que incluye tanto las líneas base pi0.5 como los propios modelos SkillVLA. Lo publica el usuario Dohyeon-Lee-02 en Hugging Face bajo la librería lerobot, y su propósito es permitir inspeccionar o reanudar ejecuciones de entrenamiento en otra máquina. No se trata de un modelo listo para usar en producción, sino de un volcado del árbol de salida del entrenamiento con pesos, configuraciones y estados del optimizador.

Los modelos incluidos son modelos visión-lenguaje-acción (VLA) orientados a robótica. Según la model card, todos los checkpoints derivan de `lerobot/pi05_base`, un modelo que combina PaliGemma con un experto de acción basado en Gemma, y los checkpoints de SkillVLA incorporan además pesos de visión DINOv3 (`facebook/dinov3-*-pretrain-lvd1689m`). El entrenamiento se realizó sobre el conjunto de datos LIBERO.

El repositorio es relevante ahora para investigadores en robótica y aprendizaje por imitación que quieran reproducir o continuar experimentos con arquitecturas VLA, pero conviene subrayar que no hay información publicada sobre parámetros, contexto, benchmarks ni idiomas, y que el tamaño del repositorio (unos 2696,6 GB) lo hace inadecuado para descarga casual. Las condiciones de licencia son derivadas y acumulativas: se aplican los términos de Gemma y la licencia de DINOv3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA); base pi0.5 (PaliGemma + experto de acción Gemma) con pesos de visión DINOv3 en los checkpoints SkillVLA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma-terms-of-use-and-dinov3-license (otra; ver LICENSE.md, NOTICE y LICENSE-DINOv3.md) |
| Formato de pesos | no disponible (el repositorio contiene `pretrained_model/` y `training_state/` en el árbol de salida de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura de partida es pi0.5, una política visión-lenguaje-acción que combina un modelo de visión-lenguaje PaliGemma con un experto de acción basado en Gemma. Sobre esta base, los checkpoints de SkillVLA añaden pesos de visión DINOv3, presumiblemente para reforzar la representación visual empleada por la política. No se detalla en la información disponible si se trata de un transformer denso, de una mezcla de expertos o de una arquitectura híbrida, ni el número de parámetros o la longitud de contexto.

El entrenamiento se realizó sobre el conjunto de datos LIBERO (Liu et al., 2023, CC BY 4.0), un benchmark de transferencia de conocimiento para aprendizaje robótico a lo largo de la vida. El repositorio incluye, por cada ejecución, el subdirectorio `pretrained_model/` con pesos, configuraciones de política y entrenamiento y estadísticas de normalización, y el subdirectorio `training_state/` con el estado del optimizador, del planificador, del generador de números aleatorios y el paso alcanzado, lo que permite reanudar el entrenamiento. No se especifica el número de tokens, la composición detallada del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Control robótico mediante políticas visión-lenguaje-acción: el modelo recibe observaciones visuales e instrucciones en lenguaje y produce acciones.
- Aprendizaje por imitación sobre tareas del benchmark LIBERO.
- Reanudación e inspección de entrenamientos gracias a los estados de optimizador y planificador incluidos.
- Uso como línea base pi0.5 para comparar con los modelos SkillVLA.
- Capacidades de razonamiento lingüístico y de tool calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo de razonamiento, audio, etc.): no disponible en la información proporcionada.

## Casos de uso

- Reproducción de experimentos en robótica: un grupo de investigación puede descargar una ejecución concreta y reanudar el entrenamiento en otro clúster gracias a `training_state/`, que guarda el estado del optimizador, del planificador, del generador aleatorio y el paso alcanzado.
- Comparación de líneas base: los checkpoints pi0.5 permiten evaluar el rendimiento de la base frente a los modelos SkillVLA bajo las mismas condiciones de datos (LIBERO) y de configuración.
- Investigación en representaciones visuales: al incorporar pesos DINOv3, los checkpoints SkillVLA sirven para estudiar el efecto de sustituir o complementar el codificador visual de PaliGemma en tareas de manipulación.
- Desarrollo de políticas para manipulación robótica: los pesos pueden cargarse con la librería lerobot para ejecutar políticas entrenadas en entornos simulados de LIBERO y analizar su comportamiento.
- Auditoría de entrenamiento: la estructura del repositorio permite inspeccionar configuraciones de política y entrenamiento, estadísticas de normalización y estados intermedios, útil para depurar divergencias o problemas de convergencia.
- Base para ajuste fino posterior: un equipo puede partir de un checkpoint intermedio en lugar de entrenar desde cero, ahorrando cómputo, siempre que respete las condiciones de las licencias Gemma y DINOv3.
- Docencia y formación: el árbol de salida bien estructurado facilita explicar el ciclo completo de entrenamiento de un modelo VLA con datos reales de un benchmark conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño de los pesos de pi0.5 y DINOv3, que no se especifica.
- GPU recomendadas: no disponible. Por el tipo de modelo (VLA con codificador visual y experto de acción), se requerirían GPU con suficiente memoria para cargar los pesos completos, pero no hay cifras publicadas.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (2696,6 GB) corresponde a múltiples checkpoints y estados de entrenamiento, no necesariamente al peso de un único modelo.
- Opciones de despliegue: la librería indicada es lerobot; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el marco habitual para políticas VLA.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SkillVLA-checkpoints | no disponible | no disponible | no disponible | Gemma Terms of Use + DINOv3 License | Hugging Face (repo de checkpoints) |
| pi0.5 (`lerobot/pi05_base`) | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas VLA de robótica | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo empaquetado para uso directo: es un árbol de checkpoints de entrenamiento, con pesos, configuraciones y estados, pensado para inspección o reanudación.
- El repositorio ocupa aproximadamente 2696,6 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables.
- Licencia derivada y acumulativa: se aplican los Gemma Terms of Use (incluida la Prohibited Use Policy) y la DINOv3 License; las publicaciones que usen los pesos DINOv3 deben reconocer DINOv3.
- Restricciones de uso comercial: no detalladas en la información disponible; deben consultarse los términos de Gemma y la licencia DINOv3 antes de cualquier uso en producción.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información proporcionada; en políticas VLA el riesgo se manifiesta como acciones incorrectas o inseguras más que como texto inventado.
- Limitaciones de contexto e idioma: no disponible.
- Entrenado sobre LIBERO, un benchmark de simulación; no hay evidencia publicada de transferencia a robots reales.
- No se han publicado benchmarks, por lo que no es posible validar su rendimiento frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dohyeon-Lee-02/SkillVLA-checkpoints
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Modelo base pi0.5 en LeRobot: https://huggingface.co/lerobot/pi05_base
- Pesos DINOv3 de referencia: https://huggingface.co/facebook/dinov3-*-pretrain-lvd1689m
- LIBERO (Liu et al., 2023): referencia citada en la model card, sin enlace directo en la información disponible.
