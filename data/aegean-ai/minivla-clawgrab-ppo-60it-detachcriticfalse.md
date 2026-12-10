# aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse

## Resumen

MiniVLA-clawgrab-ppo-60it-detachcriticfalse es un checkpoint de un modelo de visión-lenguaje-acción (VLA) de escala muy reducida, publicado por el usuario aegean-ai en Hugging Face. Según los datos reales de los pesos en safetensors, el modelo contiene 915.853 parámetros, lo que lo sitúa en el rango de los modelos de política ligeros pensados para control robótico en entornos con recursos limitados, no en el de los grandes modelos de lenguaje.

La model card indica que se trata de un ajuste fino mediante PPO (optimización de política proximal) sobre una recompensa de entrega dispersa, partiendo de una política entrenada previamente por imitación (behavioral cloning). La variante concreta, identificada en el nombre como "detachcriticfalse", corresponde a una configuración en la que el gradiente del crítico no se separa del tronco de la red, un detalle de implementación relevante para quienes reproduzcan el entrenamiento.

El interés del checkpoint es fundamentalmente de investigación: documenta una iteración concreta (60 iteraciones de PPO) dentro de una campaña de ajuste por refuerzo sobre una tarea de manipulación denominada "clawgrab". No hay información publicada sobre benchmarks, idiomas ni pipeline de uso, y el repositorio no registra descargas ni interacciones, por lo que debe tratarse como material experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje-acción, VLA, según el nombre; detalles internos no publicados) |
| Parametros totales | 915.853 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo. Por el nombre (MiniVLA) y por el pipeline de entrenamiento, se trata de una política de visión-lenguaje-acción de tamaño muy reducido (menos de un millón de parámetros) que procesa observaciones visuales y produce acciones, presumiblemente en un entorno de simulación de manipulación robótica. No se detalla el tipo de tronco (transformer, CNN o híbrido), ni la resolución de entrada, ni la dimensionalidad del espacio de acciones.

El entrenamiento consta de dos fases según la model card: primero una política de behavioral cloning y después un ajuste con PPO contra una recompensa de entrega dispersa ("sparse delivery reward"), ejecutado durante 60 iteraciones. La variante "detachcriticfalse" indica que el gradiente del crítico fluye hacia el tronco compartido en lugar de detenerse. La model card solo aporta una tabla con una métrica denominada "history" descrita como "list of 7 values", sin valores numéricos ni curvas de aprendizaje, de modo que no es posible evaluar la evolución del entrenamiento.

## Capacidades

- Control de política para una tarea de manipulación concreta ("clawgrab") en un entorno de simulación, a partir de observaciones visuales.
- Ajuste por refuerzo con PPO sobre recompensa dispersa, lo que sugiere capacidad de aprendizaje de secuencias de acciones con señal de recompensa escasa.
- Punto de partida desde behavioral cloning: puede emplearse como referencia para comparar políticas inicializadas por imitación frente a políticas refinadas por RL.
- No hay evidencia de soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, audio ni agentes conversacionales.

## Casos de uso

- Reproducción de experimentos de RL para robótica: el checkpoint permite comparar la variante con gradiente del crítico acoplado al tronco frente a variantes con crítico separado, dentro de la misma campaña de 60 iteraciones.
- Investigación en aprendizaje por imitación seguido de refinamiento: sirve como ejemplo de pipeline behavioral cloning + PPO en una tarea de entrega con recompensa dispersa.
- Docencia y divulgación: con menos de un millón de parámetros, es un caso manejable para explicar el flujo completo de un VLA y el efecto de decisiones de diseño como el detach del crítico.
- Evaluación de estabilidad de PPO: al ser una iteración intermedia de una campaña, permite analizar la varianza del entrenamiento y la sensibilidad a hiperparámetros.
- Integración en simuladores de manipulación: puede cargarse como política de referencia en un entorno tipo clawgrab para generar trayectorias base.
- Estudio de recompensas dispersas: útil para analizar técnicas de shaping o de crédito de recompensa en tareas donde la señal llega solo al final del episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una tabla con la métrica "history" descrita como "list of 7 values", sin cifras ni comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamaño de 915.853 parámetros (unos 3,7 MB en fp32, 1,8 MB en fp16), más el coste del codificador visual y del entorno de simulación, que no se detalla.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para los pesos; el cuello de botella real será el simulador de robótica asociado.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), e incluso en CPU para la inferencia de la política.
- Opciones de despliegue: carga directa con la librería de transformers o con el framework de entrenamiento original (no especificado); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniVLA-clawgrab-ppo-60it-detachcriticfalse | 915.853 | no disponible | VLA para clawgrab | apache-2.0 | Hugging Face |
| Modelos VLA de gran escala (p. ej. familias OpenVLA o RT-2) | miles de millones | no disponible | control robótico general | variable | pública en algunos casos |
| Políticas ligeras de RL para manipulación | miles a millones | no disponible | tareas específicas | variable | variable |

No se dispone de datos de rendimiento del modelo ni de alternativas directamente comparables dentro de la misma campaña, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo experimental de muy baja difusión (0 descargas, 0 likes) y sin documentación técnica detallada; no debe usarse en producción sin validación propia.
- La model card no describe la arquitectura, los datos de entrenamiento, el entorno de simulación ni el espacio de acciones, lo que impide evaluar su generalización.
- Específico de una única tarea ("clawgrab") y de un único pipeline de recompensa; no se espera transferencia a otras tareas sin reentrenamiento.
- No hay información sobre sesgos, alucinación ni comportamiento fuera de distribución; en un VLA, el riesgo principal es la ejecución de acciones inseguras en entornos físicos.
- La licencia apache-2.0 permite uso comercial, pero la ausencia de garantías y de documentación hace recomendable tratar el checkpoint como material de investigación.
- No se especifican idiomas ni capacidades lingüísticas; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/aegean-ai/minivla-clawgrab-ppo-60it-detachcriticfalse
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este checkpoint.
