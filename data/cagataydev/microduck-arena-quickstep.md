# cagataydev/microduck-arena-quickstep

## Resumen
Quickstep es una política de control robótico entrenada para la competición MicroDuck Arena (modalidad "Sock Heist" de 6 m), un entorno de simulación de locomoción bípeda con fases de arranque, frenado y reinicio. Lo desarrolla el usuario cagataydev y se publica como modelo ONNX dentro del ecosistema `microduck`/`mjlab` de Hugging Face, con pipeline declarado `robotics`. Su resultado oficial en la Arena es de 5,154 s de media sobre las cinco salidas estándar, con 5/5 finalizaciones.

Técnicamente no es un modelo de lenguaje, sino un controlador de política (policy) que, en cada paso de control, toma la orientación del cuerpo, los ángulos articulares, los objetivos previos y el comando actual, y devuelve una acción. La política combina una tabla de pares estado-acción grabados de simulaciones en Linux y Apple silicon con un controlador PPO de respaldo ("Dash Force", paso 2000) cuando el estado no cae dentro del radio de 0,003 del vecino más cercano. El repositorio tiene un tamaño declarado de 0,0 GB y no incluye model card de tipo LLM, idiomas ni licencia explícita.

Su relevancia ahora es acotada: sirve como referencia reproducible de una política de competición en simulación, con artefactos de evaluación, réplicas de vídeo y comparativas estadísticas frente a otros participantes. No es un modelo de propósito general ni un modelo de lenguaje.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control (lookup de pares estado-acción + controlador PPO de respaldo "Dash Force", paso 2000) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (se distribuye como ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento
La política se entrenó con `mjlab` sobre Hugging Face Jobs, con controladores separados para Dash, Brake, Stride, Dash Force y Flight. Las combinaciones nuevas de aceleración, frenado y reinicio se validaron en MuJoCo, y las búsquedas de entropía cruzada ajustaron los objetivos articulares cerca del reinicio y durante el cruce de meta. La política almacena pares estado-acción exitosos procedentes de simulaciones en Linux y Apple silicon, incluida la fase inicial de pie.

En inferencia, el ONNX recibe orientación del cuerpo, ángulos articulares, objetivos previos y el comando actual, y recupera una acción grabada si la distancia ponderada es inferior a 0,003; en caso contrario delega en el controlador PPO "Dash Force" entrenado hasta el paso 2000. El comando de avance seleccionado es de 0,20 m/s y se trata como entrada de control independiente de la velocidad real. El entorno incluye una fase de frenado de 0,4 s antes de permitir un desplazamiento de hasta 30 mm en la pausa del "giant".

## Capacidades
- Control de locomoción bípeda en simulación para una carrera de 6 m con paradas y reinicios.
- Gestión de cinco salidas estándar y de secuencias de luz no familiares (conjunto "fresh").
- Frenado controlado con deriva acotada (21,2–28,4 mm medidos en Linux según la salida).
- Reinicio rápido tras la señal verde (38,5 cm recorridos en los 0,4 s posteriores al verde en la salida analizada, frente a 25,2 cm de Lights Out).
- Ejecución determinista y portable vía ONNX, con resultados equivalentes entre Linux y Apple silicon en las salidas evaluadas.
- No dispone de generación de texto, tool calling, agentes, capacidades multilingües ni visión.

## Casos de uso
- Evaluación reproducible de políticas de competición: el repositorio incluye `evaluation.json`, `official.json`, `field-check.json` y `replication.json`, lo que permite reproducir la puntuación oficial y las comparativas pareadas con intervalos bootstrap de 10.000 muestras.
- Investigación en control de locomoción con paradas y reinicios: sirve como línea base para estudiar el compromiso entre deriva durante la pausa y tiempo de reinicio, con datos por salida (por ejemplo, 28,4 mm de deriva en la salida 1).
- Integración en pipelines de simulación robótica: al ser un ONNX con entradas bien definidas (orientación, ángulos, objetivos previos, comando), puede cargarse en runners de MuJoCo/mjlab para pruebas de regresión.
- Comparación de métodos de entrenamiento: el enfoque híbrido lookup + PPO de respaldo permite analizar cuánto aporta la memoria de estados frente a la política pura, comparándolo con "Lights Out".
- Validación de robustez ante secuencias de luz no familiares: el conjunto "fresh" de 1.024 salidas permite medir generalización y penalizaciones por fallo (40 s por miss).
- Docencia y demostraciones de control: los vídeos y manifiestos incluidos (`replay.mp4`, `film.json`, `manifest.json`) facilitan reproducir la carrera en local y explicar el comportamiento de la política.

## Benchmarks y rendimiento
Resultados oficiales y comparativas publicados en la model card (menor es mejor; un fallo cuesta 40 s):

| Política | Oficial (s) | Media anterior (s) | Finalizaciones | Media fresh (s) | Finalizaciones |
|---|---:|---:|---:|---:|---:|
| rumezhak | 4,755 | 7,6115 | 1.017 | 7,5402 | 1.017 |
| HlibPlakhtii | 4,770 | 7,6115 | 1.017 | 7,5402 | 1.017 |
| **Quickstep** | 5,154 | 7,6105 | 1.021 | 7,6251 | 1.019 |
| GinDuck | 4,753 | 27,0319 | 1.024 | 26,9086 | 1.024 |
| alinalabaz | 4,752 | 40,0000 | 0 | 40,0000 | 0 |
| jrubiosainz | 4,753 | 40,0000 | 0 | 40,0000 | 0 |
| Lights Out (anterior) | 5,196 | 7,6975 | 1.018 | 7,6354 | 1.018 |

Desglose por salida en Linux frente a Lights Out:

| Salida | Lights Out, Linux (s) | Quickstep, Linux (s) | Quickstep, Apple (s) | Deriva bajo vigilancia, Linux (mm) |
|---|---:|---:|---:|---:|
| 1 | 5,035 | 4,995 | 4,995 | 28,4 |
| 2 | 5,440 | 5,435 | 5,435 | 24,9 |
| 3 | 5,115 | 5,075 | 5,080 | 26,9 |
| 4 | 5,210 | 5,095 | 5,095 | 21,3 |
| 5 | 5,180 | 5,170 | 5,170 | 21,2 |

Otros datos: validación separada con 128/128 finalizaciones y media de 7,483 s; en el conjunto fresh Quickstep quedó 3.º de 6 por puntuación media con penalizaciones; diferencia pareada frente al mejor rival de +0,0009 s (IC 95 %: -0,1957 a +0,2088) en el conjunto anterior y -0,0849 s (IC 95 %: -0,2778 a +0,1153) en el fresh.

## Requisitos de hardware
- VRAM estimada: no disponible; el artefacto es un ONNX de política de control y el repositorio declara 0,0 GB, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; la model card menciona ejecución en Apple silicon y en Linux, sin especificar GPU.
- GPU de consumo: no disponible; el cuello de botella es la simulación física (MuJoCo/mjlab), no la inferencia de la política.
- Opciones de despliegue: runtime ONNX (por ejemplo, ONNX Runtime) dentro del runner de la Arena o de un entorno MuJoCo/mjlab local; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles; los tiempos publicados (5,154 s oficiales, 7,483 s de media en validación) son tiempos de carrera simulada, no de inferencia.

## Comparativa con modelos similares
| Política | Oficial (s) | Media fresh (s) | Finalizaciones fresh | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Quickstep | 5,154 | 7,6251 | 1.019 | no disponible | ONNX público en Hugging Face |
| Lights Out (prior, mismo autor) | 5,196 | 7,6354 | 1.018 | no disponible | ONNX público en Hugging Face |
| rumezhak | 4,755 | 7,5402 | 1.017 | no disponible | Réplica en el Space de la Arena |
| HlibPlakhtii | 4,770 | 7,5402 | 1.017 | no disponible | Réplica en el Space de la Arena |
| GinDuck | 4,753 | 26,9086 | 1.024 | no disponible | Réplica en el Space de la Arena |

Nota: las políticas rivales se comparan a través de sus réplicas en la Arena; no se dispone de sus fichas de modelo ni de sus licencias.

## Limitaciones y advertencias
- Ámbito muy restringido: solo resuelve la tarea "Sock Heist" de 6 m en simulación; no es transferible a otros entornos ni a robots reales sin validación adicional.
- Dependencia de la memoria de estados: la política recupera acciones grabadas con un umbral de distancia de 0,003; fuera de esa vecindad depende del controlador PPO de respaldo, cuyo comportamiento no se detalla.
- Generalización limitada: en el conjunto fresh de salidas no familiares quedó 3.º de 6, con 1.019/1.024 finalizaciones y media de 7,6251 s, peor que rumezhak y HlibPlakhtii.
- Incertidumbre estadística: los intervalos pareados incluyen cero en ambos conjuntos (-0,1957 a +0,2088 s y -0,2778 a +0,1153 s), por lo que la ventaja frente al mejor rival no está establecida; además, los intervalos no corrigen la selección del mejor competidor entre cinco.
- Licencia no disponible: no se especifican términos de uso comercial ni de redistribución; debe consultarse con el autor antes de cualquier uso en producción.
- Sin información de sesgos, alucinación o multilingüismo: no aplica al tratarse de un controlador, pero tampoco se documentan riesgos de seguridad física en caso de traslado a hardware real.
- Resultados dependientes del entorno: las puntuaciones oficiales solo las fija la Arena; las cifras locales (Linux, Apple silicon) pueden variar con la versión del runner y del simulador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-quickstep
- Réplica oficial en la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MABNHY75K67Q3XE9GCSS
- Revisión de competición: https://huggingface.co/cagataydev/microduck-arena-quickstep/tree/cc2bddf248875c21ad924041b8df78718ba04709
- Política ONNX: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/policy.onnx
- Manifiesto: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/manifest.json
- Datos de evaluación: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/evaluation.json
- Resultados oficiales: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/official.json
- Comprobación de campo: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/field-check.json
- Réplica estadística: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/replication.json
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/SHA256SUMS
- Vídeo de la carrera: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/race.mp4
- Vídeo de repetición: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/replay.mp4
- Detalles del film: https://huggingface.co/cagataydev/microduck-arena-quickstep/blob/main/film.json
- Modelo anterior Lights Out: https://huggingface.co/cagataydev/microduck-arena-lights-out
