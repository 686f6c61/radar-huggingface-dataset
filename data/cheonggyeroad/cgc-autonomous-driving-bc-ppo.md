# CheonggyeRoad/cgc-autonomous-driving-bc-ppo

## Resumen

`CheonggyeRoad/cgc-autonomous-driving-bc-ppo` es un checkpoint de política para conducción autónoma entrenado mediante una combinación de imitación (Behavioral Cloning) y ajuste fino con PPO con penalización KL. Lo publica el usuario CheonggyeRoad dentro de un proyecto de simulación de un autobús autónomo sobre la ruta Cheonggyecheon-ro, usando SUMO como entorno de simulación. No es un modelo de lenguaje: es una política de control continuo que mapea observaciones de 67 dimensiones a dos acciones continuas (aceleración y cambio de carril).

El modelo parte de una política de BC preentrenada (`s5_student.pt`) de la etapa 5 del entorno y se ajusta durante 250 000 pasos con PPO manteniendo una penalización de divergencia KL respecto a la política de imitación, lo que busca mejorar la estabilidad de conducción y la respuesta ante paradas de autobús y semáforos sin alejarse demasiado del comportamiento demostrado. El checkpoint final es `step250k.pt`.

Su relevancia es acotada pero concreta: documenta un pipeline completo de reinforcement learning aplicado a conducción autónoma en simulación, con un entorno reproducible (SUMO, etapa 5), métricas de evaluación sobre 100 episodios (87 % de finalización de ruta, 3 colisiones) y licencia MIT. El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y un tamaño de 0.0 GB según la API de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control; no se especifica red neuronal, capas ni dimensiones ocultas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observación de 67 dimensiones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | MIT |
| Formato de pesos | Checkpoint de PyTorch (`step250k.pt`), cargable con `torch.load` |
| Dimension de observacion | 67 (`float32`) |
| Dimension de accion | 2 (`float32`): aceleracion y cambio de carril |
| Modo de inferencia | Determinista |
| Entorno | SUMO, escenario Cheonggyecheon-ro etapa 5 |
| Pipeline declarado | reinforcement-learning |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (número de capas, tamaño de capas ocultas, tipo de red, funciones de activación). Lo que sí documenta es el procedimiento de entrenamiento en dos fases: primero Behavioral Cloning sobre el entorno de la etapa 5, que produce la política `s5_student.pt`; después, ajuste fino con PPO durante 250 000 pasos usando esa política como inicialización y manteniendo una penalización de divergencia KL frente a la política de BC. Este esquema (KL-PPO con anclaje a la política de imitación) es habitual para evitar que el agente se desvíe hacia comportamientos que el simulador premia pero que degradan la conducción realista.

El entorno de entrenamiento y evaluación es SUMO con la configuración `CGC_STAGE=5 OBS_SCAN=0 STOP_FIX=0 PLACE_FIX=0 CGC_THROUGH_VPH=400`. Cada paso de simulación equivale a 0,5 s y cada episodio tiene un máximo de 3600 pasos (1800 s). El escenario incluye una demanda de tráfico de 400 vehículos por hora en la vía principal, 400 peatones por hora y 6 pasajeros a bordo. Los escenarios cubiertos en la etapa 5 son paradas de autobús, semáforos en intersecciones, vehículos que se incorporan, zonas escolares y mezcla con motocicletas. Durante la evaluación el Safety Shield está en modo monitor, es decir, sin intervención forzada, de modo que la política controla el vehículo por sí sola.

## Capacidades

- Control continuo de conducción: genera aceleración y cambio de carril a partir de una observación de 67 dimensiones.
- Percepción estructurada del entorno: la observación incluye velocidad y posición del vehículo propio, cinco carriles por delante y por detrás con los vehículos circundantes, estado del semáforo frontal, peatones en paso de cebra, distancia a la parada de autobús e información de zona escolar.
- Respuesta a paradas de autobús y semáforos: el ajuste con PPO se orienta explícitamente a mejorar el rendimiento en paradas y señales.
- Gestión de tráfico mixto: escenarios con incorporaciones, vehículos que se cruzan y motocicletas.
- Política determinista: la misma observación produce siempre la misma acción, lo que facilita la reproducibilidad en evaluación.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni multimodalidad; no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas de conducción en simulación: cargar `step250k.pt` en el simulador SUMO con la configuración de la etapa 5 y ejecutar los 100 episodios de validación (semillas 900300 a 900399) para reproducir el 87 % de finalización de ruta y las 3 colisiones reportadas.
- Línea base para experimentos de RL: usar esta política como referencia frente a variantes de PPO sin penalización KL, o frente a la política de BC pura `s5_student.pt`, para medir el efecto del ajuste fino de 250 000 pasos.
- Estudio de la penalización KL en imitación más RL: el checkpoint permite analizar cómo la restricción KL frente a la política de BC afecta a la estabilidad y a la tasa de colisiones en un entorno de tráfico con demanda fija de 400 vehículos por hora.
- Investigación sobre zonas escolares y peatones: el escenario incluye zona escolar y 400 peatones por hora, por lo que sirve para estudiar el comportamiento de la política ante usuarios vulnerables en simulación.
- Generación de datos de entrenamiento: la model card indica que el modelo se usa también para recolección de datos en la etapa 5, de modo que puede emplearse como política de recogida para ampliar el dataset asociado.
- Validación de sistemas de seguridad: al ejecutarse con el Safety Shield en modo monitor, permite medir el comportamiento del controlador sin red de seguridad y comparar después con configuraciones en las que el shield interviene.
- Reproducibilidad de pipelines de conducción autónoma en SUMO: útil como ejemplo documentado de integración entre un simulador de tráfico y un ciclo de entrenamiento BC + PPO.

## Benchmarks y rendimiento

La model card reporta una única métrica de evaluación: sobre 100 episodios con semillas 900300 a 900399, en la configuración de la etapa 5 y con Safety Shield en modo monitor, se obtiene un 87 % de finalización de ruta y 3 colisiones. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de finalizacion de ruta | 87 % | 100 episodios, semillas 900300-900399 |
| Colisiones | 3 episodios | Mismas condiciones |
| Safety Shield | Modo monitor (sin intervencion forzada) | Configuracion de evaluacion |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB según la API de Hugging Face y la arquitectura de la red no se documenta, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible. Al ser una política de control para SUMO, el cuello de botella habitual es la simulación de tráfico, no la inferencia de la red.
- Ejecución en GPU de consumo: no se especifica; el checkpoint se carga con `torch.load(..., map_location="cpu")`, lo que sugiere que puede ejecutarse en CPU para inferencia.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`) e integración en el bucle del simulador SUMO. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que cada paso de simulación corresponde a 0,5 s y que un episodio puede alcanzar 3600 pasos.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de la misma categoría (políticas de conducción autónoma entrenadas con BC + PPO en SUMO) con los que establecer una comparación cuantitativa. La única referencia interna es la política de BC preentrenada `s5_student.pt`, que actúa como inicialización y como referencia de la penalización KL, pero no se publican sus métricas de evaluación de forma separada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cgc-autonomous-driving-bc-ppo (`step250k.pt`) | No disponible | No aplica | 87 % finalizacion, 3 colisiones en 100 episodios | MIT | Hugging Face |
| `s5_student.pt` (BC, etapa 5) | No disponible | No aplica | No disponible | No disponible | Referenciado en la model card |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero la política se ha entrenado y evaluado en un único escenario (Cheonggyecheon-ro, etapa 5) con una demanda fija de 400 vehículos por hora y 400 peatones por hora; su comportamiento fuera de esa distribución no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de generalización deficiente: la política es determinista y está ajustada a la configuración exacta `CGC_STAGE=5 OBS_SCAN=0 STOP_FIX=0 PLACE_FIX=0 CGC_THROUGH_VPH=400`. Cambiar cualquiera de esos parámetros invalida las métricas reportadas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto. La model card está redactada en coreano y no se proporciona documentación en otros idiomas.
- Restricciones de licencia: MIT, por lo que se permite uso comercial, modificación y redistribución con atribución y sin garantía. No obstante, al tratarse de un modelo de simulación, su uso en vehículos reales requeriría validación adicional ajena a la licencia.
- Caveats para producción: el repositorio tiene 0 descargas y 1 like, y un tamaño reportado de 0.0 GB, lo que puede indicar que los pesos no están subidos o que la API no los contabiliza; conviene verificar la disponibilidad real de `step250k.pt` antes de integrarlo. La evaluación se hizo con el Safety Shield en modo monitor, sin intervención, y aun así se produjeron 3 colisiones en 100 episodios.
- No se documenta la arquitectura de la red ni el número de parámetros, lo que dificulta auditar el modelo o estimar requisitos de cómputo.
- El modelo depende de SUMO y de la versión concreta del entorno de la etapa 5; no se especifican versiones de SUMO ni del código del simulador.

## Enlaces

- Hugging Face: https://huggingface.co/CheonggyeRoad/cgc-autonomous-driving-bc-ppo
- Dataset asociado: https://huggingface.co/datasets/CheonggyeRoad/Dataset
- Perfil del autor: https://huggingface.co/CheonggyeRoad
