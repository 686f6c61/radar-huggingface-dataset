# lpettingill/microduck-bow

## Resumen

Microduck Bow es una política de control robótico en formato ONNX desarrollada por el usuario lpettingill, entrenada mediante aprendizaje por refuerzo para que un robot bípedo tipo pato (plataforma Microduck de Pollen Robotics) ejecute la habilidad de inclinarse hacia delante, mantener la postura y volver a erguirse. La tarea se construyó a partir del entorno "sit-and-stand" del repositorio `microduck_rl` de Pollen Robotics, sustituyendo la acción de sentarse por una reverencia (bow).

El modelo es una política de red neuronal que recibe 65 observaciones y emite 15 acciones a 50 Hz, con un normalizador integrado dentro del propio fichero `policy.onnx`. Se entrenó con 4.096 entornos simulados en paralelo durante 2.000 rondas en una GPU en la nube usando mjlab (MuJoCo). Es relevante porque demuestra un flujo completo de RL sim-a-real para un robot de bajo coste, con una tasa de éxito del 97,7 % en simulación y evidencia en vídeo de ejecución en hardware real, aunque todavía con discrepancias entre ambos dominios.

El repositorio es muy reciente (creado y actualizado el 29 de diciembre de 2026), no tiene descargas ni likes, y se publica bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico (arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política sin ventana de contexto; 65 observaciones por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, normalizador incluido) |

Datos adicionales de la interfaz: 65 observaciones de entrada, 15 acciones de salida, frecuencia de control de 50 Hz. La primera componente del comando actúa como señal de pose mantenida (1 = reverencia, 0 = volver a estar de pie).

## Arquitectura y entrenamiento

Se trata de una política de reinforcement learning entrenada en simulación con mjlab (MuJoCo) sobre el entorno de "sit-and-stand" de `microduck_rl` (Pollen Robotics), modificado para sustituir el sentarse por una reverencia. El bucle de entrenamiento levantó 4.096 patos simulados en paralelo durante 2.000 rondas en una GPU alquilada en la nube. La función de recompensa premia coincidir con la pose objetivo, mantener ambos pies apoyados en el suelo y moverse a un ritmo establecido, de modo que apresurarse no aporta puntos.

Los datos de seguimiento indican que la habilidad de reverenciar se aprendió rápido: ya funcionaba en el 93 % de los intentos hacia la ronda 200, y el resto del entrenamiento se dedicó principalmente a reducir las caídas. Curiosamente, no se utilizó la última ronda: la ronda 1800 obtuvo resultados ligeramente mejores que la ronda 1999. No se menciona uso de RLHF, DPO ni datos de trayectorias humanas; el entrenamiento es puramente de RL en simulación. La política se exportó a ONNX con el normalizador embebido, de forma que el despliegue consume observaciones en bruto.

## Capacidades

- Control bípedo de un robot tipo pato (Microduck): ejecución de la habilidad "bow" (inclinarse hacia delante, mantener la postura y volver a estar de pie).
- Control en bucle cerrado a 50 Hz a partir de 65 observaciones y 15 acciones.
- Ejecución de pose mantenida mediante comando (1 = reverencia, 0 = erguirse), con temporización de 1,8 s para la reverencia y 1,7 s para la recuperación.
- Robustez parcial a perturbaciones de parámetros: en simulación, con peso, fricción y ruido de sensores aleatorizados, logra un 97,7 % de éxito de reverencia y un 2,3 % de caídas sobre 256 intentos.
- Integración con la herramienta de control `duckctl` (`duckctl policy skill bow ...`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Demostración de sim-a-real en robótica educativa: la política sirve como ejemplo reproducible de flujo RL → ONNX → robot físico para prototipar habilidades concretas en la plataforma Microduck.
- Prototipado de habilidades de pose mantenida: el esquema de comandos (1 = reverencia, 0 = erguirse) y las temporizaciones fijas sirven como plantilla para nuevas habilidades que requieran mantener una postura durante un tiempo definido.
- Benchmark de robustez de controladores bípedos: el reparto 97,7 % de éxito / 2,3 % de caídas sobre 256 intentos con randomización de peso, fricción y ruido de sensores proporciona una línea base cuantitativa para comparar controladores en la misma plataforma.
- Investigación sobre la brecha sim-real: los vídeos comparativos (inclinación de ~40° en real frente a ~65° en simulación) sirven de caso de estudio para analizar discrepancias de dinámica y sensórica.
- Evaluación de políticas de RL exportadas a ONNX en un robot de bajo coste: sirve como ejemplo de extremo a extremo, desde el entrenamiento en la nube hasta el despliegue con `duckctl`, incluyendo el diseño de la interfaz de observaciones/acciones.
- Educación en aprendizaje por refuerzo aplicado: los datos de progreso por ronda (93 % de éxito en la ronda 200) y la elección de un checkpoint no final (ronda 1800) ilustran buenas prácticas de selección de modelo y evaluación.

## Benchmarks y rendimiento

Resultados en simulación publicados en la model card:

| Evaluación | Resultado |
|---|---|
| 256 intentos simulados: reverencia, mantener y levantarse | 97,7 % |
| 256 intentos simulados: caídas | 2,3 % |
| Éxito hacia la ronda 200 de entrenamiento | 93 % |

Todas las pruebas partieron de la posición de pie, con peso, fricción y ruido de sensores aleatorizados. En la model card se indica explícitamente que no se probaron empujones, pendientes ni moqueta en simulación. En hardware real la reverencia es más superficial que en simulación (aprox. 40° frente a aprox. 65°) por causas desconocidas. En un caso documentado en vídeo el pato volcó hacia los tres segundos de iniciar la ejecución, sin causa identificada.

No se han publicado resultados de benchmarks estándar de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; se trata de una política de control de baja dimensión (65 observaciones → 15 acciones) exportada en ONNX, por lo que el tamaño del repo indicado es de 0,0 GB y la inferencia se ejecuta en el propio robot o en hardware embebido.
- GPU recomendadas: no disponibles; la model card indica únicamente que el entrenamiento se realizó en una GPU alquilada en la nube (4.096 entornos simulados, 2.000 rondas).
- Cabe en GPU de consumo: el despliegue no está planteado sobre GPU, sino en el robot físico con `duckctl`; no hay datos de requisitos de GPU para inferencia.
- Opciones de despliegue: ONNX (`policy.onnx`) con `duckctl policy skill bow --path ... --command 1,0,0 --duration 1.8 --unwind 0,0,0 --unwind-s 1.7`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: la política corre a 50 Hz en el robot; no se publican latencias adicionales ni throughput de simulación.
- Nota de seguridad en hardware real: la model card recomienda permanecer cerca, usar una superficie blanda y comprobar que los cables de las patas estén bien enchufados, tras un vuelco observado sin causa identificada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único antecedente citado es el entorno `sit-and-stand` de Pollen Robotics en `microduck_rl`, del cual esta política es una variante (cambia el sentarse por una reverencia). No se ofrecen cifras de otros controladores para comparar.

| Modelo | Tipo | Entrada/Salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-bow (lpettingill) | Política RL (ONNX) | 65 obs / 15 acciones | 50 Hz | Apache 2.0 | Hugging Face |
| Entorno sit-and-stand (Pollen Robotics) | Entorno de entrenamiento RL, no política publicada | no disponible | no disponible | Apache 2.0 (código) | GitHub |

## Limitaciones y advertencias

- Discrepancia sim-real: la reverencia real es más superficial (aprox. 40°) que la simulada (aprox. 65°), sin causa identificada.
- Evidencia en hardware muy limitada: solo dos reverencias buenas grabadas, procedentes de un único pato.
- Riesgo de vuelco: en una ocasión el pato volcó aproximadamente a los tres segundos, sin causa conocida; se menciona un conector de tobillo flojo como posible factor relacionado. Se recomienda supervisión, suelo blando y revisar los cables de las patas.
- Generalización no probada: no se evaluaron empujones, pendientes ni moqueta en simulación; la política no se ha validado frente a esos factores.
- Restricción temporal de la interfaz: el segundo tramo del comando (recuperación) no debe acortarse; de lo contrario, el robot recibe el control de su "cerebro normal" estando aún inclinado.
- Normalizador embebido: hay que alimentar observaciones en bruto, ya que el normalizador va dentro de `policy.onnx`.
- Selección de checkpoint: no se usó la última ronda (1999); se eligió la ronda 1800 por rendimiento ligeramente superior. No se detalla el criterio completo de selección.
- Licencia: Apache 2.0 (permite uso comercial y modificación con atribución); no se indica ninguna restricción adicional.
- Datos de idioma y sesgos: no aplican ni están disponibles, al no ser un modelo de lenguaje. No hay número de descargas ni validación por terceros en el momento de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/lpettingill/microduck-bow
- Repositorio de entrenamiento (Pollen Robotics): https://github.com/pollen-robotics/microduck_rl
- Vídeo de ejecución en pato real: https://huggingface.co/lpettingill/microduck-bow/resolve/main/media/real-bow.mp4
- Vídeo de simulación (replay): https://huggingface.co/lpettingill/microduck-bow/resolve/main/replay.mp4
- Gráfica de resultados por ronda: https://huggingface.co/lpettingill/microduck-bow/blob/main/media/results.png
- Gráficas de entrenamiento: https://huggingface.co/lpettingill/microduck-bow/blob/main/media/training.png
- Datos numéricos de entrenamiento: carpeta `results/` del repositorio en Hugging Face
