# muacha/robotum-act-so101-stack-cubes

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica entrenada por el usuario muacha sobre el dataset de simulación `muacha/robotum-sim-so101-stack-cubes`. El modelo resuelve la tarea de apilar cubos ("stack cubes") en entornos simulados y se distribuye a través de la librería LeRobot de Hugging Face. Su particularidad es que se ha entrenado como "embodiment-free": solo consume las tres cámaras de embomask (320×240) y un estado TCP canónico de 20 dimensiones, y predice acciones TCP canónicas (posición + rotación 6D + cierre por brazo) que cualquier robot ejecuta mediante su propia cinemática inversa.

El modelo tiene 51.646.100 parámetros y un tamaño de repositorio de 0,4 GB en formato safetensors. La motivación declarada es la transferencia entre encarnaciones: el mismo checkpoint debería poder ejecutarse tanto en un robot DK-1 como en un SO-101 sin reentrenamiento. Los resultados publicados en la model card, sin embargo, son modestos: 10 % de éxito en la misma encarnación (SO-101) y 0 % en transferencia cero a DK-1, sobre 10 escenas de test retenidas por robot.

Es relevante ahora como ejemplo temprano y reproducible de políticas de imitación agnósticas a la encarnación en el ecosistema LeRobot, y como caso de estudio de las dificultades reales de la transferencia cross-embodiment en manipulación con contacto. No es un modelo para producción: es un artefacto de investigación con métricas de éxito bajas incluso en su dominio nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | 51.646.100 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación; no procesa contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones: en lugar de predecir una única acción por paso, predice un bloque de acciones futuras, lo que reduce el error de compounding y estabiliza el control. En esta variante "embodiment-free", la entrada se compone de tres flujos de cámara embomask a 320×240 y un estado TCP canónico de 20 dimensiones; la salida son acciones TCP canónicas con posición, rotación en representación 6D y señal de cierre por brazo. La conversión a comandos articulares la realiza la IK de cada robot en tiempo de ejecución.

El entrenamiento se realizó sobre las 50 episodios de entrenamiento del dataset `muacha/robotum-sim-so101-stack-cubes`, en simulación, con el robot SO-101 como encarnación de origen. No se documentan en la model card el número de tokens, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en el paradigma de imitación supervisada). La innovación declarada es la representación canónica de estado y acción, que desacopla la política de la morfología del robot; el pipeline completo (embomask + ACT + IK) se ejecuta a 10 Hz o más con tres cámaras en una GPU de portátil RTX A3000.

## Capacidades

- Manipulación robótica de tipo pick-and-place sobre cubos en simulación (tarea de apilado).
- Predicción de chunks de acciones TCP canónicas: posición, rotación 6D y cierre por brazo.
- Consumo de tres cámaras de entrada a resolución 320×240 (flujos embomask).
- Ejecución cross-embodiment mediante IK propia del robot destino (declarada para DK-1 y SO-101).
- Inferencia en tiempo real a 10 Hz o más con tres cámaras en GPU de portátil (RTX A3000).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Investigación en transferencia cross-embodiment: usar el checkpoint como línea base para medir cuánto se degrada una política ACT al cambiar de robot, con el 10 % / 0 % publicado como referencia reproducible.
- Prototipado de pipelines LeRobot: integrar el modelo en el ecosistema LeRobot para validar flujos de entrenamiento, evaluación y despliegue de políticas de imitación en simulación.
- Benchmark de representaciones canónicas de acción: comparar la representación TCP con posición + rotación 6D + cierre frente a alternativas (acciones articulares, deltas cartesianos) en tareas de apilado.
- Docencia y experimentación en robótica de imitación: el tamaño reducido (0,4 GB, 51,6 M de parámetros) y la licencia Apache 2.0 permiten reproducir el entrenamiento y la evaluación en hardware modesto.
- Evaluación de robustez de políticas con contacto: la tarea de apilar cubos exige precisión en el agarre y la colocación; el modelo sirve para estudiar fallos típicos (desalineación, colisiones) en simulación antes de trasladar el pipeline a un robot real.
- Desarrollo de runners de robot real: el repositorio del autor incluye un runner de robot real; el checkpoint puede usarse para probar la cadena completa embomask + ACT + IK sobre un SO-101 físico y medir la brecha sim-to-real.

## Benchmarks y rendimiento

| Ejecutado en | Configuración | Éxito |
|---|---|---|
| dk1 | transferencia cero cross-embodiment | 0 % |
| so101 | misma encarnación (in-embodiment) | 10 % |

Resultados sobre 10 escenas de test retenidas por robot, en simulación, según la model card. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 51,6 M de parámetros (unos 207 MB en fp32, unos 103 MB en fp16); el consumo dominante es el de las tres cámaras y el pipeline de visión, no los pesos.
- GPU recomendadas: el autor reporta inferencia a 10 Hz o más con tres cámaras en una RTX A3000 de portátil; GPUs de gama media como RTX 3060, RTX 4060 o superiores deberían ser suficientes.
- Cabe en GPU de consumo: sí, con amplio margen; también es viable en CPU para pruebas no críticas, aunque la latencia no está documentada.
- Opciones de despliegue: librería LeRobot (formato nativo del checkpoint); el repositorio del autor incluye el pipeline de evaluación y el runner de robot real. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a una política de robótica).
- Latencia y throughput: 10 Hz o más con tres cámaras en RTX A3000, según la model card; no se publican cifras de throughput adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muacha/robotum-act-so101-stack-cubes | 51,6 M | no aplica | 10 % (SO-101), 0 % (DK-1) | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas ACT estándar de LeRobot | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Políticas de imitación cross-embodiment (p. ej. Open X-Embodiment) | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos comparativos verificables de modelos alternativos en la información proporcionada; las filas restantes se indican como no disponibles para no inventar cifras.

## Limitaciones y advertencias

- Rendimiento bajo incluso en su dominio nativo: 10 % de éxito en la misma encarnación y 0 % en transferencia cero a DK-1 sobre 10 escenas de test.
- Entrenado solo en simulación con 50 episodios; la brecha sim-to-real no está cuantificada en la model card.
- La representación canónica TCP depende de que el robot destino tenga una IK fiable y calibrada; errores de calibración degradan directamente la ejecución.
- Sin capacidades de lenguaje, razonamiento ni tool calling; no debe evaluarse con benchmarks de LLM.
- Sesgos conocidos: no documentados; al entrenarse en un único dataset sintético, probablemente hereda la distribución de escenas, iluminación y posiciones de cubos del simulador.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la predicción de acciones inválidas o colisiones, no cuantificado.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental del modelo (métricas de éxito muy bajas) desaconseja cualquier despliegue en producción sin reentrenamiento y validación adicionales.
- Repositorio con 27 descargas y 0 likes en el momento de la consulta; ecosistema de soporte mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-so101-stack-cubes
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-so101-stack-cubes
- Repositorio de código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
