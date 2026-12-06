# dow0w/smolvla-libero-test-time-verifier

## Resumen

El modelo `dow0w/smolvla-libero-test-time-verifier` es un verificador de 5,03 millones de parámetros diseñado para puntuar y seleccionar entre varios candidatos de acción generados por una política SmolVLA congelada en tareas de manipulación robótica del benchmark LIBERO. En cada paso de decisión, la política muestrea K candidatos de chunks de acción, el verificador asigna a cada uno una puntuación de resultado de episodio y se ejecuta el candidato con mayor puntuación, sin modificar los pesos de la política original.

Lo desarrolla el usuario dow0w y se corresponde con el artículo *A Test-Time Verification Model for Robot Manipulation Tasks with Frozen Vision-Language-Action Models*. Su relevancia radica en que mejora la tasa de éxito de una política VLA congelada sin reentrenarla: según la model card, pasa de un 67,6% a un 79,0% de media en 30 unidades de test (12.000 episodios) sobre las cuatro suites de LIBERO.

Un único modelo cubre las 40 tareas de LIBERO (spatial, object, goal y 10), seleccionando la tarea mediante la entrada de lenguaje. Está publicado en Hugging Face con licencia Apache 2.0 y formato safetensors, y su coste de inferencia es bajo: unos 1,05 ms para puntuar K=5 candidatos en una RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Verificador `PaperGate`: proyección de lenguaje + MLP de dinámica con 4 bloques residuales + clasificador de atención sobre estados |
| Parametros totales | 5.032.543 (5.028.969 según desglose de la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa una instrucción y una ventana de 10 pasos de acción) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (las instrucciones provienen del benchmark LIBERO, en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`) con buffers de normalización |

## Arquitectura y entrenamiento

El verificador es un modelo ligero de tres módulos. Una proyección lineal reduce las embeddings de lenguaje de SmolVLA de 960 a 64 dimensiones (61.504 parámetros). Un MLP de dinámica (3.927.972 parámetros) recibe la entrada y predice el cambio del estado robótico de 26 dimensiones para cada uno de los 10 pasos del chunk candidato; los cambios se acumulan sobre el estado actual. Un clasificador de atención sobre estados (1.039.493 parámetros) usa posiciones aprendidas, una capa de self-attention con 8 cabezas y anchura 256, un FFN de 512, pooling con consulta aprendida y una cabeza 256→128→64→1. Las entradas y los cambios de estado predichos se estandarizan con estadísticas fijas almacenadas en el checkpoint (buffers no entrenados).

Las entradas son: estado propioceptivo de 26 dimensiones (8-d de estado dado a la política, 9 posiciones articulares y 9 velocidades articulares), características CLS de DINOv2 ViT-S/14 para las vistas de agente y muñeca (768 dimensiones, 384 por vista), media de las embeddings de tokens de lenguaje de SmolVLA (960 dimensiones) y los primeros 10 pasos de un chunk de acción de 50 (forma 10×7). La salida es un logit por candidato; su sigmoide es la puntuación de resultado de episodio en [0,1], pensada para ordenar candidatos del mismo paso de decisión y no como probabilidad calibrada (error de calibración esperado de aproximadamente 0,1 según el paper).

La model card indica que la sección de entrenamiento está copiada sin cambios y no coincide con el procedimiento descrito en el paper, por lo que los detalles de recolección de datos, número de tokens o uso de RLHF no están disponibles en la información proporcionada. El checkpoint publicado corresponde a la semilla de entrenamiento 0.

## Capacidades

- Puntuación de chunks de acción candidatos de una política SmolVLA congelada para seleccionar el de mayor puntuación en cada paso de decisión.
- Predicción de la evolución del estado robótico de 26 dimensiones a lo largo de 10 pasos de acción.
- Cobertura de las 40 tareas de LIBERO (libero_spatial, libero_object, libero_goal, libero_10) con un único modelo, seleccionando la tarea mediante la instrucción de lenguaje.
- Integración con observaciones de LeRobot LIBERO y con una política SmolVLA cargada, mediante las funciones de `features.py`.
- No modifica los pesos de la política: actúa exclusivamente en tiempo de inferencia como módulo de selección.
- No es un modelo generativo de texto ni un VLA completo; no soporta tool calling, agentes conversacionales ni razonamiento multi-paso en el sentido de los LLM.

## Casos de uso

- Mejora de políticas VLA congeladas en producción: desplegar una política SmolVLA ya entrenada y añadir este verificador para filtrar candidatos de acción sin reentrenar ni ajustar la política, con una mejora documentada de unos 11,4 puntos porcentuales en LIBERO.
- Investigación en verificación en tiempo de test: usar el modelo como componente reproducible para estudiar el efecto de K candidatos, la calibración de puntuaciones y el coste computacional en experimentos de manipulación robótica.
- Evaluación comparativa de políticas: emplear el verificador como referencia para medir la capacidad latente de políticas congeladas en las cuatro suites de LIBERO con semillas y estados iniciales controlados.
- Prototipado en robótica de manipulación: integrar el módulo en bucles de control que necesiten seleccionar entre varias propuestas de acción con un coste de 1,05 ms para K=5 en GPU, adecuado para frecuencias de decisión moderadas.
- Selección de acciones con restricciones de seguridad: ordenar candidatos por puntuación de resultado de episodio antes de ejecutar el chunk, descartando propuestas con baja puntuación en entornos simulados.
- Docencia y reproducción de resultados: el repositorio incluye `verifier.py`, `features.py`, `load.py` y `example.py`, lo que permite reproducir la carga, la comprobación de formas y el protocolo de evaluación descrito en la model card.

## Benchmarks y rendimiento

Resultados del paper en 30 unidades de test (12.000 episodios), tasa de éxito media ± desviación típica:

| Semilla de evaluación | Política bruta | Con verificador (K=5) |
|---|---|---|
| 720000 | 67,7 ± 3,2% | 77,6 ± 2,6% |
| 750000 | 67,5 ± 2,2% | 80,8 ± 2,2% |
| 760000 | 67,5 ± 2,4% | 78,6 ± 1,5% |
| Todas (30 unidades) | 67,6 ± 2,5% | 79,0 ± 2,5% |
| IC 95% de la media | [66,6; 68,5] | [78,1; 79,9] |

Por suite (bruta → verificador): libero_spatial 63,7% → 76,9%, libero_object 88,9% → 95,9%, libero_goal 74,1% → 85,3%, libero_10 43,7% → 57,9%.

Una unidad de test por semilla (400 episodios cada una):

| Semilla | Política bruta | Con verificador (K=5) |
|---|---|---|
| 720000 | 267 (66,8%) | 310 (77,5%) |
| 750000 | 278 (69,5%) | 338 (84,5%) |
| 760000 | 268 (67,0%) | 314 (78,5%) |
| Total (1.200) | 813 (67,8%) | 962 (80,2%) |

Intervalos de Wilson al 95% sobre 1.200 episodios: bruta [65,1; 70,3], verificador [77,8; 82,3]. Diferencia pareada +12,4 puntos porcentuales, intervalo bootstrap al 95% [9,6; 15,2]; test exacto de McNemar p < 0,001 (235 episodios resueltos solo con el verificador, 86 solo por la política bruta). Por suite en estos 1.200 episodios: libero_spatial 63,3% → 75,7%, libero_object 91,0% → 94,7%, libero_goal 71,7% → 87,7%, libero_10 45,0% → 62,7%. Verificadores entrenados con tres semillas alcanzan 80,2%, 79,5% y 80,4% en estas tres unidades de test.

## Requisitos de hardware

- VRAM estimada: muy baja; el modelo tiene 5,03 millones de parámetros (unos 20 MB en fp32) y requiere además cargar DINOv2 ViT-S/14 y la política SmolVLA congelada para generar candidatos, que dominan el consumo.
- GPU recomendadas: RTX PRO 6000 (medición de la model card), A100, H100; cualquier GPU con suficiente memoria para la política SmolVLA y el extractor de características.
- Cabe en GPU de consumo: sí, el verificador por sí solo cabe en cualquier GPU consumer moderna; el requisito real viene de la política y de DINOv2.
- Opciones de despliegue: carga directa con PyTorch mediante `load.py` (`load_verifier`, `score_candidates`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia: 1,05 ± 0,02 ms para puntuar K=5 candidatos en una NVIDIA RTX PRO 6000; un paso de decisión completo tarda 350,6 ± 1,5 ms con verificador frente a 321,3 ± 4,2 ms de la política bruta (media ± desviación típica sobre 100 mediciones). El throughput no se documenta.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de verificación en tiempo de test para políticas VLA en la documentación proporcionada. Como referencia del ecosistema, la política base es SmolVLA (`HuggingFaceVLA/smolvla_libero`), congelada y usada como generador de candidatos, pero no es un verificador y sus especificaciones completas no están disponibles en esta información.

| Modelo | Parámetros | Función | Licencia | Disponibilidad |
|---|---|---|---|---|
| smolvla-libero-test-time-verifier | 5,03 M | Verificador de candidatos sobre política congelada | Apache 2.0 | Hugging Face |
| SmolVLA (`HuggingFaceVLA/smolvla_libero`) | No disponible | Política VLA generadora de acciones | No disponible | Hugging Face |
| Alternativas de verificación | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La puntuación no es una probabilidad calibrada de éxito: el error de calibración esperado es de aproximadamente 0,1, y la puntuación solo debe usarse para ordenar candidatos del mismo paso de decisión.
- El modelo está entrenado y evaluado exclusivamente en LIBERO; no hay evidencia de generalización a otros entornos, robots o tareas fuera de las 40 de LIBERO.
- Depende de la política SmolVLA concreta (`HuggingFaceVLA/smolvla_libero`) y de DINOv2 ViT-S/14; cambiar la política o el extractor de características invalida las entradas esperadas.
- Una sola unidad de test varía unos 2,5 puntos porcentuales, por lo que una evaluación de 400 episodios no basta para comparar dos condiciones.
- La sección de entrenamiento de la model card está marcada por el autor como copiada sin cambios y no coincidente con el procedimiento del paper; los detalles de datos y entrenamiento no están disponibles.
- No se documentan sesgos específicos, riesgos de alucinación en el sentido de los LLM ni restricciones de idioma; la licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre el rendimiento en producción fuera del benchmark.
- El rendimiento medido corresponde a simulación; el comportamiento en robots reales no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dow0w/smolvla-libero-test-time-verifier
- Repositorio de código (recolección de datos, entrenamiento y evaluación): https://github.com/Dowon-Study/recovering-latent-capability-in-frozen-vision-language-action-policies-via-test-time-verification
- Política base SmolVLA: https://huggingface.co/HuggingFaceVLA/smolvla_libero
- Extractor de características DINOv2 ViT-S/14: https://huggingface.co/facebook/dinov2-small
