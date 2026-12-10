# GinDuck/microduck-tug-of-war-sparring-2-50

## Resumen

microduck-tug-of-war-sparring-2-50 es una política de control entrenada por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje, sino de una política de locomoción y combate (tug-of-war, o tira y afloja) que se ejecuta en el propio robot a 50 Hz, consumiendo observaciones de 61 dimensiones y produciendo 14 acciones. El autor del checkpoint es el usuario GinDuck, que lo publica como su segunda entrada en la competición Microduck Arena.

El modelo se distribuye como un fichero ONNX con el normalizador de observaciones ya incorporado, junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas del daemon de microduck. La política es de tipo "perpetuo": genera una marcha continua que se mantiene hasta que se le indica lo contrario, y se carga en una ranura de política del robot mediante el comando `robotctl`. La model card describe el comportamiento como "retrocede rápido y se mantiene erguido", entrenada contra "patos congelados" de fuerza similar.

El interés de esta ficha es acotado: es un artefacto de investigación en robótica con refuerzo, con muy poca documentación pública, 15 descargas y sin licencia declarada. Resulta relevante para quien trabaje con el ecosistema microduck o quiera reproducir entrenamientos con mjlab, pero no es un modelo de propósito general ni apto para uso comercial sin aclarar antes la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por refuerzo (reinforcement learning), exportada a ONNX; arquitectura de red no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32; no confirmado) |
| Idiomas soportados | no disponible (no aplica; salida de acciones motoras) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en simulación usando mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`), sobre la tarea `Mjlab-TugOfWar-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `tug-sparring-2`, commit `e69386226`. El entrenamiento se lanzó con 4096 entornos en paralelo, un máximo de 100 iteraciones del agente y semilla 1, registrando con TensorBoard bajo el nombre de ejecución `sparring-2`. El checkpoint publicado corresponde al paso 50. La fecha de inicio declarada es 2026-10-31T20:55:38Z.

El autor advierte explícitamente de que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo código, el mismo `uv.lock`, el mismo comando y la misma semilla produce una política comparable, pero no idéntica. El modelo parte de una primera entrada previa del mismo autor y se afina contra "patos congelados" de fuerza similar, lo que sugiere un régimen de sparring contra oponentes fijos. La observación de 61 dimensiones y las 14 acciones a 50 Hz definen la interfaz con el robot; el normalizador de observaciones está embebido en el ONNX, de modo que se alimentan observaciones en crudo. No se detalla en la información disponible la topología de la red (capas, activaciones, número de parámetros) ni el algoritmo concreto de RL empleado.

## Capacidades

- Locomoción continua de tipo "perpetuo": la política genera una marcha que se mantiene hasta que se detiene explícitamente, sin horizonte de episodio fijo.
- Control de equilibrio: la model card indica que el comportamiento entrenado consiste en retroceder rápido manteniéndose erguido.
- Interacción física en tarea de tira y afloja (tug-of-war) contra oponentes congelados de fuerza similar.
- Interfaz de observación de 61 dimensiones y acción de 14 dimensiones a 50 Hz, compatible con el daemon de microduck.
- Normalización de observaciones integrada en el fichero ONNX, lo que simplifica el despliegue (se alimentan observaciones sin procesar).
- Carga en el robot mediante ranuras de política (`robotctl policy load <slot>`).
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción con RL: servir como política de referencia para comparar estrategias de marcha y equilibrio en el microduck, cargándola en una ranura y midiendo estabilidad frente a perturbaciones.
- Competiciones Microduck Arena: participar en la tarea de tug-of-war contra otras políticas congeladas, usando el checkpoint como entrada del autor en la liga.
- Base para afinar políticas propias: al estar entrenada contra oponentes de fuerza similar, puede servir de punto de partida para fine-tuning con nuevos oponentes o condiciones de escena.
- Reproducción de experimentos: el repositorio `microduck-challenges` con el commit y semilla documentados permite reentrenar y comparar la variabilidad entre ejecuciones (no reproducibilidad bit a bit).
- Despliegue embebido en el robot: el formato ONNX con normalizador integrado permite ejecutar la política en el propio microduck a 50 Hz sin preprocesado externo.
- Docencia y divulgación en robótica: ejemplo completo de pipeline sim-a-real (entrenamiento masivo en paralelo con 4096 entornos, exportación ONNX, carga en hardware) para cursos de RL aplicado.
- Evaluación de robustez: probar la política en el robot real frente a empujes, terrenos irregulares o fallos de actuador para caracterizar su margen de estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasas de éxito ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control de tamaño presumiblemente pequeño y exportada a ONNX, se espera que quepa en el propio robot o en hardware embebido, pero no se confirma en la información disponible.
- GPU recomendadas: no disponible para inferencia; para reentrenamiento, la configuración documentada usa 4096 entornos en paralelo, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar), aunque el modelo concreto de GPU no se especifica.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio es de 0.0 GB, lo que sugiere un artefacto muy pequeño, pero no se detalla el hardware mínimo.
- Opciones de despliegue: el daemon de microduck mediante `robotctl policy load <slot>`; el runtime ONNX concreto no se especifica en la información disponible. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso), dato declarado en la model card; no se publican latencias medidas ni throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-tug-of-war-sparring-2-50 (GinDuck) | Política RL para microduck, ONNX | no disponible | no aplica (observación de 61 dimensiones) | no disponible | Hugging Face, 15 descargas |
| Políticas del repositorio microduck-challenges (Pollen Robotics) | Políticas RL de referencia para microduck | no disponible | no aplica | no disponible en la información proporcionada | Repositorio público de GitHub |
| Otras entradas de Microduck Arena | Políticas RL de competición | no disponible | no aplica | no disponible | Leaderboard de QuackPack |

No se dispone de datos numéricos comparativos (recompensa, tasa de éxito, estabilidad) entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial ni redistribución sin aclaración previa del autor.
- Documentación muy escasa: sin arquitectura de red, número de parámetros, métricas de entrenamiento ni evaluación cuantitativa.
- Entrenada contra oponentes congelados de fuerza similar: es probable que generalice mal frente a oponentes mucho más fuertes, más débiles o con comportamientos distintos.
- No reproducibilidad bit a bit: el propio autor advierte que reentrenar con la misma semilla produce pesos distintos; los resultados pueden variar entre máquinas.
- Comportamiento descrito de forma cualitativa ("retrocede rápido y se mantiene erguido"), sin garantías de robustez en el robot real ni en condiciones no vistas.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, los sesgos de datos lingüísticos no aplican, pero sí puede haber sobreajuste a la distribución de simulación del entrenamiento.
- Riesgo de fallo sim-a-real: no se documenta el grado de aleatorización de dominio aplicado, por lo que la transferencia al hardware puede degradarse.
- Sin soporte multilingüe ni de texto: no es adecuada para tareas de NLP, generación de código ni razonamiento simbólico.
- Popularidad muy baja (15 descargas, 0 likes): poca validación externa de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-of-war-sparring-2-50
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (leaderboards y repeticiones 3D): https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas (`docs/policy-manifest.md` en el repositorio del daemon): no disponible como enlace directo en la información proporcionada
