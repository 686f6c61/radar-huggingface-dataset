# learner1119/gr00t-n1.7-posco-real10-square-eef29-50k

## Resumen

`gr00t-n1.7-posco-real10-square-eef29-50k` es una política robótica de una sola tarea derivada de GR00T N1.7 (NVIDIA), un modelo visión-lenguaje-acción (VLA) orientado al control de robots manipuladores. El autor (`learner1119`) lo ha entrenado por imitación sobre datos de teleoperación reales de un robot bimanual FFW SH5, concretamente para la tarea de colocar el cuenco cuadrado ("square saggar") con el brazo y la mano derechos sobre la bandeja derecha. No se trata de un modelo de lenguaje general, sino de un checkpoint de política que recibe observaciones visuales y de estado propioceptivo y devuelve acciones articulares.

El modelo parte de `nvidia/GR00T-N1.7-3B`, un VLA de aproximadamente 3.000 millones de parámetros con el backbone de visión-lenguaje congelado durante el ajuste fino. La cabeza de acción se entrena con un horizonte de acción de 30 pasos, tasa de aprendizaje 1e-4 y lote de 32 durante 50.000 pasos en una única NVIDIA B200. El repositorio ocupa 12,6 GB en formato `safetensors`.

Su relevancia es acotada: es un artefacto de investigación reproducible que documenta una receta concreta de ajuste de GR00T N1.7 sobre un conjunto de datos robótico específico, útil para quien quiera replicar o comparar políticas de manipulación bimanual con representación de efector final.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basado en GR00T N1.7 (backbone visión-lenguaje + cabeza de acción), VLM congelado durante el ajuste |
| Parámetros totales | ~3B (modelo base `nvidia/GR00T-N1.7-3B`) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en `safetensors`; se desconoce si se han probado cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` |
| Horizonte de acción | 30 pasos |
| Representación de estado/acción | `eef29`: pose del sitio de palma (lpalm/rpalm) en `arm_base_link` como xyz + dos primeras filas de R (9 valores) + 20 articulaciones de la mano activa |
| Frecuencia de datos | 10 fps |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, semilla 42, 1× NVIDIA B200 |
| Tamaño del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de GR00T N1.7 de NVIDIA: un modelo visión-lenguaje-acción que combina un backbone VLM (congelado en este ajuste) con una cabeza de predicción de acciones que genera secuencias de acciones de horizonte fijo. En este checkpoint el horizonte de acción es de 30 pasos. La política opera sobre observaciones de dos cámaras (cabeza y muñeca del brazo activo) y sobre un vector de estado propioceptivo de 29 dimensiones (`eef29`), que codifica la pose del efector final (posición xyz más dos primeras filas de la matriz de rotación, 9 valores) y las 20 articulaciones de la mano.

El entrenamiento es de imitación supervisada sobre datos de teleoperación real recogidos a 10 fps en el robot FFW SH5. El conjunto de datos son los episodios de la tarea "square" de `learner1119/261209-POSCO-merge-10fps-sim-text`, excluyendo 8 episodios reservados (uno de cada diez) para seleccionar el checkpoint por error de acción. La configuración usa `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` y un `modality.json` colocado en `meta/` del dataset. En inferencia, los objetivos articulares se obtienen aplicando la cinemática inversa (`rim_v6 IK`) sobre las acciones predichas en espacio de efector final. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Control de manipulación robótica de una sola tarea: colocar el cuenco cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de secuencias de acción de horizonte 30 en espacio de efector final (`eef29`) a partir de observaciones visuales (cámara de cabeza y de muñeca) y estado propioceptivo.
- Conversión de acciones de efector final a objetivos articulares mediante IK en tiempo de inferencia.
- Percepción visual multi-cámara (cabeza + muñeca activa).
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de "thinking"; es una política de control, no un asistente conversacional.

## Casos de uso

- Replicación de experimentos de imitación: sirve como referencia reproducible de una receta de ajuste de GR00T N1.7 sobre datos de teleoperación reales, con hiperparámetros y configuración documentados.
- Manipulación bimanual de una sola tarea: desplegar la política en el robot FFW SH5 para la tarea de colocación del cuenco cuadrado sobre la bandeja derecha, usando las cámaras de cabeza y muñeca.
- Evaluación de representaciones de efector final: comparar el espacio `eef29` (posición + dos filas de rotación + articulaciones de mano) frente a alternativas en espacio articular en tareas de pick-and-place.
- Selección de checkpoints por error de acción: el conjunto de validación reservado (8 episodios) permite estudiar estrategias de early stopping y selección de modelo en políticas VLA.
- Investigación en cinemática inversa en el lazo: analizar cómo el paso por IK (`rim_v6`) afecta a la fidelidad de las acciones predichas en espacio de efector final.
- Base para ajuste fino posterior: partir de este checkpoint para otras tareas del mismo robot o del mismo conjunto de datos POSCO, reutilizando la configuración de modalidad y el backbone congelado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que la selección de checkpoint se hizo por error de acción sobre 8 episodios reservados, sin reportar cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,6 GB en `safetensors`, por lo que se requiere al menos esa cantidad de memoria para cargar los pesos en precisión de entrenamiento, más el overhead de activaciones y del pipeline de visión.
- GPU de entrenamiento documentada: 1× NVIDIA B200.
- GPU recomendadas: no disponible; por el tamaño del modelo (~3B) y el formato de pesos, cabría esperar GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para inferencia, pero no se confirma en la información disponible.
- ¿Cabe en GPU consumer? No confirmado; depende de la cuantización, que no se documenta.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA, el despliegue típico sería mediante el stack de GR00T N1.7 de NVIDIA, no documentado aquí).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gr00t-n1.7-posco-real10-square-eef29-50k` (este) | ~3B (base) | no disponible | Política de una tarea (colocación de cuenco cuadrado, FFW SH5) | no disponible | Hugging Face, 12,6 GB, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (modelo base) | ~3B | no disponible | VLA generalista de NVIDIA | no disponible en esta ficha | Hugging Face (referenciado en la model card) |
| Otras políticas VLA de manipulación (p. ej. RT-2, OpenVLA) | no disponible | no disponible | Manipulación generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparativa se limita a parámetros y naturaleza de la tarea.

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Depende de la configuración exacta de modalidad (`modality.json`), del espacio `eef29` y de la IK `rim_v6`; cambios en el robot o en la cinemática pueden invalidar las acciones predichas.
- Entrenada sobre datos de teleoperación de un único operador y entorno (POSCO, 12-09); riesgo de sobreajuste a condiciones de iluminación, posiciones de objeto y dinámica concretas.
- El backbone VLM está congelado, lo que limita la adaptación semántica a nuevas instrucciones o descripciones.
- No se documenta licencia, lo que impide confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de robustez; al ser una política de control, el fallo se manifiesta como acciones incorrectas, no como texto alucinado.
- Sin benchmarks publicados ni métricas de éxito en la model card, no es posible estimar su fiabilidad en producción.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-real10-square-eef29-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dataset referenciado: `learner1119/261209-POSCO-merge-10fps-sim-text` (no se dispone de URL directa en la información proporcionada)
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
