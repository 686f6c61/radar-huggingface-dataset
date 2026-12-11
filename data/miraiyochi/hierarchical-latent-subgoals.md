# Miraiyochi/hierarchical-latent-subgoals

## Resumen

`Miraiyochi/hierarchical-latent-subgoals` es un conjunto de pesos de políticas jerárquicas para robótica basadas en imitación, publicados por Takahiro Morimoto (Miraiyochi, inc.) como material de reproducción del extended abstract del workshop UniReps 2026 titulado "Predicted Future Latents as Subgoals: Hierarchical Policies Outperform Flat Policies Beyond the Training Goal Distance". No es un modelo de lenguaje: es un par de políticas (jerárquica y plana) entrenadas sobre los entornos PushT y LIBERO-Long para control robótico condicionado a objetivos.

La propuesta técnica es una política jerárquica de dos niveles construida con flow matching y sin búsqueda en tiempo de inferencia. Cada 16 pasos de entorno, el nivel superior genera, en el espacio latente de un codificador visual congelado, el latente de la observación esperada 16 pasos hacia delante; el nivel inferior toma ese latente como subobjetivo y emite los siguientes 8 acciones. Cada checkpoint jerárquico se acompaña de una política plana entrenada con los mismos datos y con el número de parámetros ajustado a menos del 0,1 %, lo que permite una comparación controlada.

Su relevancia es experimental: el trabajo sostiene que las políticas jerárquicas superan a las planas cuando la distancia al objetivo excede la vista durante el entrenamiento. El repositorio incluye pesos, configuraciones, registros de entrenamiento y particiones de datos fijas para PushT, además de los pesos de LIBERO-Long.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política jerárquica de dos niveles con flow matching; nivel superior genera latentes futuros como subobjetivos, nivel inferior genera acciones |
| Parametros totales | 74.846.727 (jerárquica LIBERO-Long) frente a 74.854.568 (plana LIBERO-Long); PushT no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; horizonte de 16 pasos de entorno para el subobjetivo y 8 acciones por llamada al nivel inferior |
| Tipos de cuantizacion | No disponible; pesos en precisión de entrenamiento (`.pt`) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural como tarea principal; LIBERO usa instrucciones codificadas con T5-base congelado) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (checkpoints EMA), más `model_configs.json`, `language.json` y ficheros `SHA256SUMS` |

## Arquitectura y entrenamiento

La política jerárquica combina dos niveles de flow matching. El nivel superior opera sobre el espacio latente de un codificador visual congelado y produce el latente previsto a 16 pasos; el nivel inferior consume ese latente como subobjetivo y genera un bloque de 8 acciones. No se emplea búsqueda en tiempo de prueba, de modo que la inferencia es una pasada directa por ambos niveles. En PushT el codificador congelado es un ViT-tiny tipo LeWorldModel (Hi-LeWM); en LIBERO-Long se usa V-JEPA 2 ViT-L junto con T5-base congelado para las instrucciones de lenguaje.

El entrenamiento es de imitación (behavior cloning con flow matching) sobre datos de demostración. Los checkpoints de PushT se entrenaron con 30k actualizaciones y distancias de objetivo de entrenamiento d ∈ {25, 50, 75} en la reproducción principal, y d ∈ {25, 50, 75, 100, 150} en la extensión `pusht_train150`, que es la configuarión reportada en el paper. LIBERO-Long se entrenó también con 30k actualizaciones y semilla 42. Cada checkpoint jerárquico tiene su pareja plana con parámetros igualados al 0,1 %, lo que aísla el efecto de la jerarquía frente a la capacidad del modelo.

## Capacidades

- Generación de acciones robóticas condicionadas a un objetivo en entornos de manipulación 2D (PushT) y de manipulación con instrucciones de lenguaje (LIBERO-Long, suite `libero_10`).
- Predicción de latentes futuros en el espacio de un codificador visual congelado, usados como subobjetivos intermedios.
- Planificación implícita en dos escalas temporales: subobjetivo cada 16 pasos y bloque de 8 acciones.
- Ejecución sin búsqueda en tiempo de prueba, lo que reduce el coste de inferencia frente a métodos de planificación con rollout.
- Condicionamiento por instrucciones de lenguaje en LIBERO mediante embeddings de T5-base congelado.
- Generalización a distancias de objetivo mayores que las vistas en entrenamiento (d = 100 y 150 en PushT), que es la hipótesis central del trabajo.
- No soporta tool calling, function calling, agentes de texto, visión general ni audio; no es un modelo multimodal de propósito general.

## Casos de uso

- Investigación en imitación jerárquica: reproducir la comparación controlada entre política jerárquica y plana con parámetros igualados, usando los checkpoints y los registros de entrenamiento incluidos.
- Manipulación robótica 2D con objetivos lejanos: emplear los pesos de `pusht_train150` para tareas PushT donde la distancia al objetivo supera la vista en entrenamiento, escenario en el que la política jerárquica reporta ventaja.
- Benchmarking de políticas en LIBERO-Long: usar los pesos `libero_long/{hierarchical,flat}/ema_030000.pt` como línea base reproducible con instrucciones de lenguaje codificadas por T5.
- Estudio de representaciones latentes: analizar los latentes predichos por el nivel superior en el espacio del codificador congelado para evaluar qué información codifican los subobjetivos.
- Ablación de horizonte: modificar los horizontes de 16 pasos y 8 acciones en el código del repositorio para medir el efecto sobre la tasa de éxito a distintas distancias de objetivo.
- Docencia y divulgación: ilustrar flow matching aplicado a control y políticas jerárquicas con un caso de tamaño reducido (menos de 75 M de parámetros) y datos públicos.
- Reutilización de codificadores: sustituir el codificador visual congelado por otro (por ejemplo, un ViT propio) y reentrenar solo los niveles de política, dado que el codificador no forma parte de los pesos distribuidos.

## Benchmarks y rendimiento

La model card no incluye una tabla de resultados numéricos completa, pero sí reporta la comparación principal en PushT para la reproducción de la semilla 42: la política jerárquica supera a la plana en +24 puntos a d = 100 y +26 puntos a d = 150, frente a +14 y +14 en la ejecución original de la semilla 42 del paper. El paper promedia tres semillas (42, 43, 44), pero esos seis checkpoints no se conservaron. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni métricas de ese tipo, que no aplican a este modelo.

| Metrica | Jerarquica vs. plana (PushT, reproduccion seed 42) |
|---|---|
| Diferencia a d = 100 | +24 puntos |
| Diferencia a d = 150 | +26 puntos |
| Diferencia a d = 100 (seed 42 original) | +14 puntos |
| Diferencia a d = 150 (seed 42 original) | +14 puntos |
| LIBERO-Long | No disponible en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con menos de 75 M de parámetros por política, los pesos caben holgadamente en cualquier GPU consumer, pero el codificador visual congelado (V-JEPA 2 ViT-L en LIBERO, ViT-tiny en PushT) domina el coste de memoria y no se distribuye con este repositorio.
- GPU recomendadas: cualquier GPU con soporte PyTorch; para LIBERO-Long conviene una GPU con al menos 16 GB para cargar V-JEPA 2 ViT-L junto con la política. Para PushT basta una GPU de gama media.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, siempre que se cargue el codificador visual adecuado.
- Opciones de despliegue: PyTorch nativo con el código del repositorio `miraiyochi-ai/hierarchical-latent-subgoals`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la inferencia no usa búsqueda en tiempo de prueba, lo que evita rollouts costosos, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hierarchical-latent-subgoals (este) | ~74,85 M (LIBERO-Long) | Subobjetivo a 16 pasos, 8 acciones por bloque | Jerárquico con flow matching y latentes futuros | MIT | Pesos en HF, codificadores externos |
| Política plana emparejada (incluida en el repo) | ~74,85 M | Acciones directas al objetivo | Flow matching plano | MIT | Pesos en HF |
| Otras políticas de imitación para PushT/LIBERO | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de comparaciones con políticas jerárquicas alternativas (por ejemplo, basadas en RL o en planificadores clásicos) ni con modelos de la misma categoría fuera de la política plana emparejada.

## Limitaciones y advertencias

- Los pesos de la reproducción principal de PushT no son idénticos a los del paper: son una repetición posterior de la semilla 42 y solo reproducen aproximadamente los números por semilla.
- Los seis checkpoints originales de las semillas 42, 43 y 44 del ajuste principal de PushT no se conservaron.
- Los codificadores visuales congelados no se incluyen: el ViT-tiny de PushT está en Zenodo (DOI 10.5281/zenodo.21353240) y V-JEPA 2 ViT-L y T5-base deben descargarse de Hugging Face. Sin ellos los pesos no son ejecutables.
- Las rutas dentro de los ficheros de registro apuntan a las máquinas de entrenamiento y no son portables directamente.
- El alcance es experimental y de reproducción académica: dos entornos concretos (PushT y LIBERO-Long), sin validación en robots reales en la información disponible.
- No hay datos publicados sobre sesgos, alucinación o robustez fuera de distribución más allá de la extensión de distancia de objetivo en PushT.
- La licencia MIT permite uso comercial, pero la idoneidad para producción no está avalada por evaluaciones externas ni por métricas de latencia y throughput.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de generación lingüística.

## Enlaces

- Hugging Face: <https://huggingface.co/Miraiyochi/hierarchical-latent-subgoals>
- Código: <https://github.com/miraiyochi-ai/hierarchical-latent-subgoals>
- Codificador PushT (Hi-LeWM, Zenodo): <https://doi.org/10.5281/zenodo.21353240>
- V-JEPA 2 ViT-L: <https://huggingface.co/facebook/vjepa2-vitl-fpc64-256>
- T5-base: <https://huggingface.co/google-t5/t5-base>
