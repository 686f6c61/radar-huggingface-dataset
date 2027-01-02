# Loki1001/rankinglab-i

## Resumen

RankingLab I es un prototipo de investigación de código abierto publicado por Lokaranjan Munta (usuario Loki1001 en Hugging Face) para la tarea de predicción de enlaces en grafos temporales, concretamente sobre el conjunto de datos tgbl-wiki-v2 del Temporal Graph Benchmark (TGB). El modelo recibe un editor, un instante de consulta y el historial previo de ediciones, y devuelve una ordenación de un universo fijo de 1.000 páginas candidatas.

A diferencia de los modelos de lenguaje, no contiene ningún componente neuronal ni transformer: es un sistema híbrido compuesto por un almacén determinista de historial, un ranker LightGBM de 100 árboles entrenado con una pérdida listwise ponderada y una cabeza lineal softmax condicional para la predicción de descubrimiento de páginas no visitadas. Los seis ficheros de pesos suman 310.622 bytes en disco y la memoria de despliegue está dominada por el estado temporal y el entorno de ejecución, no por los parámetros del modelo.

Su relevancia radica en que, con un coste computacional mínimo y sin datos externos ni embeddings preentrenados, alcanza un MRR medio en el split de test oficial de 0,8402 (desviación estándar muestral 0,000276), lo que según el autor lo situaría en segunda posición del leaderboard público de tgbl-wiki-v2 a fecha de 31 de diciembre de 2026, entre PagePulse (0,841) y ClockRace (0,835). Es, además, un ejemplo de prototipo con advertencias explícitas sobre reproducibilidad y alcance.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrido no neuronal: almacén determinista de historial temporal + ranker LightGBM de 100 árboles con pérdida listwise ponderada + cabeza lineal softmax condicional |
| Parámetros totales | No aplica (no es un modelo de pesos neuronales). Por ejecución: 3.100 hojas, 3.000 umbrales de partición y 84 slots de coeficientes, incluido relleno |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible. El estado se construye con un flujo de eventos temporales; no hay ventana de tokens definida |
| Tipos de cuantización | No disponible. Los pesos son arrays NumPy de precisión nativa (float32 en la cabeza lineal); no se documentan formatos cuantizados |
| Idiomas soportados | No disponible. El modelo trabaja con identificadores numéricos de editor, página y timestamp, sin texto |
| Licencia | Apache 2.0 |
| Formato de pesos | Arrays NumPy en ficheros `.npz` (`I_110232_0.npz` a `I_110232_4.npz` y `H_110232.npz`), cargados con `allow_pickle=False` |

## Arquitectura y entrenamiento

El modelo combina tres componentes. Primero, un almacén determinista de historial que registra las ediciones observadas (editor, página, timestamp) y libera las observaciones estrictamente anteriores al instante de cada consulta. Segundo, un ranker LightGBM de 100 árboles entrenado con una pérdida listwise ponderada, que ordena el universo fijo de 1.000 páginas candidatas. Tercero, una cabeza lineal softmax condicional («discovery head») que se entrena sobre todas las alternativas no visitadas en los eventos que conducen a páginas nunca vistas por el editor. Las cinco semillas de árbol (`I_110232_0.npz` a `I_110232_4.npz`) se ejecutan por separado con la misma cabeza compartida `H_110232.npz`; la model card advierte explícitamente de que no deben promediarse las cinco ejecuciones para producir un único conjunto de puntuaciones.

El único dato de entrenamiento fueron las primeras 110.232 ediciones oficiales de Wiki v2 (TGB), usando exclusivamente el identificador de editor, el identificador de página y el timestamp. No entraron texto, embeddings preentrenados ni datos externos en el ajuste. Tras 3.000 eventos de calentamiento, el modelo de elección pondera los grupos de repetición por un factor de 1,5. La congelación del entrenamiento corresponde al commit `a42e5e4edbe1aebd74e41e5b9bc86bd9246a993e`. El modelo mide acuerdo con ediciones observadas y no modela motivaciones, calidad ni veracidad.

## Capacidades

- Predicción de enlaces en grafos temporales: ordena un universo fijo de 1.000 páginas candidatas dado un editor, un instante de consulta y el historial de ediciones previas.
- Ranking con modelo de árboles (LightGBM) con pérdida listwise ponderada, con refuerzo de grupos de repetición (factor 1,5 tras 3.000 eventos de calentamiento).
- Predicción de descubrimiento: cabeza lineal softmax condicional entrenada sobre alternativas no visitadas para eventos que llevan a páginas nunca vistas por el editor.
- Procesamiento en flujo temporal: admite consultas ordenadas por timestamp y libera las observaciones estrictamente anteriores a cada consulta.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües: no contiene componente de lenguaje natural.
- No dispone de tool calling ni de soporte de agentes.
- Evaluación reproducible mediante el paquete `py-tgb` 2.3.0 y los negativos oficiales del benchmark TGB.

## Casos de uso

- Investigación en predicción de enlaces temporales: el modelo sirve como línea base reproducible sobre tgbl-wiki-v2, con validación documentada en dos programaciones temporales (timestamps estrictamente anteriores y bloques completos de 200 eventos).
- Comparación de métodos de ranking en grafos temporales: sus cinco semillas con cabeza compartida permiten medir la varianza entre ejecuciones del ranker (desviación estándar muestral en test de 0,000276) frente a otros métodos del leaderboard TGB.
- Desarrollo de sistemas de recomendación de bajo coste: con 310.622 bytes de pesos y sin GPU, puede desplegarse en entornos con memoria limitada donde el estado temporal y el flujo de eventos son el cuello de botella, no el modelo.
- Evaluación de estrategias de liberación de historial: la model card documenta dos programaciones de validación (estricta y por bloques de 200) con objetivos de desarrollo distintos, útil para estudiar el compromiso entre actualidad del estado y rendimiento.
- Banco de pruebas de reproducibilidad numérica: el caso documenta sensibilidad a la acumulación de gradientes float32 en OpenBLAS, con diferencias de 80 de 84 coeficientes en la cabeza de descubrimiento entre hosts, lo que lo convierte en un caso de estudio sobre determinismo en entrenamiento.
- Prototipado educativo de pipelines de ranking temporal: el repositorio incluye un demo sintético (`python -B run.py demo`) y una demo en navegador que permiten recorrer el flujo completo de observación y puntuación sin infraestructura de GPU.

## Benchmarks y rendimiento

Validación (cinco semillas prespecificadas, pesos lineales compartidos, 23.621 eventos de validación, negativos oficiales de TGB):

| Programación | MRR de validación ± SD muestral | Objetivo de desarrollo |
|---|---:|---:|
| Timestamps estrictamente anteriores | 0,856098 ± 0,000351 | 0,858 (no alcanzado) |
| Bloques completos de 200, estrictamente anteriores | 0,778456 ± 0,000457 | 0,775 (alcanzado) |

Test oficial (evaluación local autorizada de los seis checkpoints congelados, 23.621 consultas, `py-tgb` 2.3.0 y negativos oficiales):

| Semilla de árbol | MRR de test |
|---|---:|
| 0 | 0,8401423514585489 |
| 1 | 0,8402953802202913 |
| 2 | 0,8405862850453798 |
| 3 | 0,8402634277577712 |
| 4 | 0,8398237766348358 |
| Media | 0,8402222442233654 |
| SD muestral | 0,0002760117527497999 |

Desglose por tipo de evento (MRR medio): repetición 0,996542; retorno a otra página ya vista 0,454336; página nueva para un editor conocido 0,081261.

Según la model card, la media de test situaría al modelo en segunda posición del leaderboard público de tgbl-wiki-v2 a 31 de diciembre de 2026, entre PagePulse (0,841) y ClockRace (0,835). El modelo no ha sido enviado ni listado en el leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo no requiere GPU. El consumo dominante es la memoria del proceso para el estado temporal y el entorno de ejecución.
- Memoria observada: aproximadamente 334 MiB de RSS máximo en una repetición de ajuste único en un Xeon Platinum 8573C; 1.494 MiB en validación de cinco ajustes con el evaluador. Son observaciones locales del proceso, no garantías.
- GPU recomendadas: no disponible (no necesita GPU; cualquier CPU x86-64 con NumPy y LightGBM es suficiente).
- ¿Cabe en GPU de consumo? Irrelevante: cabe en CPU y en entornos con menos de 1 GiB de RAM para el modelo aislado.
- Opciones de despliegue: el código de ranking del repositorio fuente con el flujo de historial; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de árboles). Carga de pesos con `allow_pickle=False`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | MRR de test (tgbl-wiki-v2) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| RankingLab I | Híbrido historial + LightGBM + cabeza lineal | 0,8402222442233654 (media de 5 semillas) | Apache 2.0 | Pesos en Hugging Face; no enviado al leaderboard |
| PagePulse | No disponible | 0,841 (según leaderboard citado en la model card) | No disponible | Listado en el leaderboard TGB |
| ClockRace | No disponible | 0,835 (según leaderboard citado en la model card) | No disponible | Listado en el leaderboard TGB |

La model card solo cita esos dos competidores del leaderboard; no incluye parámetros, contexto ni otros datos comparativos de esos métodos.

## Limitaciones y advertencias

- Sesgo por popularidad histórica y actividad: las páginas raras y los editores poco activos se ven desfavorecidos por las características de popularidad y actividad.
- Fuerte sesgo hacia repeticiones: el MRR en repeticiones es 0,996542 frente a 0,454336 en retorno a otra página vista y 0,081261 en página nueva, por lo que el rendimiento depende críticamente del tipo de evento.
- No modela motivaciones, calidad ni veracidad: mide únicamente el acuerdo con ediciones observadas.
- Pesos softmax sin calibrar: las puntuaciones no deben interpretarse como probabilidades.
- Alucinación: no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de predicciones erróneas en páginas nuevas, con MRR de 0,081261 para un editor conocido.
- Restricciones de uso: no debe emplearse para perfilado conductual, decisiones individuales, reidentificación ni extrapolación a otros sitios. Los historiales de eventos deben mantenerse privados.
- Reproducibilidad: el reentrenamiento entre hosts produce coeficientes distintos en la cabeza de descubrimiento (80 de 84 coeficientes difieren, con diferencia absoluta máxima de 0,04707181453704834) por sensibilidad a la acumulación de gradientes float32 en OpenBLAS; la causa completa no está verificada.
- Validación con fuga potencial: las ventanas de entrenamiento se reutilizaron durante el desarrollo y los resultados de validación previos orientaron la investigación.
- Estado del prototipo: borrador de model card del 31 de diciembre de 2026; solo hubo una evaluación local en test y falta replicación independiente y revisión del leaderboard.
- Licencia Apache 2.0: permite uso comercial con atribución y avisos, pero el alcance previsto es exclusivamente investigación en este benchmark.
- No promediar las cinco ejecuciones de árboles para obtener una única puntuación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Loki1001/rankinglab-i
- Código fuente e instrucciones de reproducción: https://github.com/loki1001/rankinglab-i
- Demo sintética en navegador: https://huggingface.co/spaces/Loki1001/rankinglab-i-demo
- Documentación de la tarea Wiki v2 en TGB: https://tgb.complexdatalab.com/docs/linkprop/
- Leaderboard de tgbl-wiki-v2: https://tgb.complexdatalab.com/docs/leader_linkprop/#leaderboard-for-tgbl-wiki-v2
