# kiteml/g1-sonic-tables-policy-e30

## Resumen

G1 SONIC apple-to-plate, policy E30 es un ajuste fino del modelo fundacional de robótica GR00T N1.7-3B de NVIDIA, publicado por Kite (kiteml) para el robot humanoide Unitree G1. El modelo resuelve una tarea concreta de manipulación: coger una manzana y colocarla sobre un plato, tanto en una mesa rectangular como en una mesa redonda. Utiliza los tokens de movimiento SONIC v1.1 (embodiment `UNITREE_G1_SONIC`), lo que lo vincula a la pila de control de NVIDIA para humanoides.

Se trata de una política visuomotora de 3.144 millones de parámetros entrenada sobre 3.104 episodios del dataset `kiteml/g1-sonic-tables-apple`, partiendo de un checkpoint anterior de G1 SONIC entrenado con datos de escritorio de oficina. El entrenamiento consistió en 30.000 pasos con batch de 16. Los pesos se distribuyen en float32 (11,7 GB) y la política se ejecuta en bfloat16.

Su relevancia es doble: por un lado, demuestra el flujo de trabajo de ajuste fino de GR00T N1.7 sobre un humanoide comercial concreto; por otro, publica una evaluación cuantitativa en dos simuladores (MuJoCo e Isaac Sim) con intervalos de confianza, algo poco habitual en políticas robóticas de nicho. Es importante subrayar que el checkpoint es exclusivamente de simulación y no se ha probado en un robot físico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional visuomotor de NVIDIA; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 3.144.016.000 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en float32; inferencia en bfloat16 |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7-3B, el modelo fundacional de robótica de NVIDIA para control de humanoides. La información proporcionada no detalla la arquitectura interna (composición de capas, mecanismo de atención, integración de visión y acción), por lo que no es posible describirla con precisión. La política consume observaciones de la cámara de cabeza (`ego_view`, 640×480) y emite chunks de acción; en la evaluación se solicitó un chunk cada 15 pasos (0,3 s) con una latencia de aproximadamente 205 ms.

El entrenamiento partió de un checkpoint previo de G1 SONIC entrenado con datos de escritorio de oficina (denominado Start-20k en el informe) y se ajustó durante 30.000 pasos con batch de 16 sobre los 3.104 episodios del dataset `kiteml/g1-sonic-tables-apple`. Los datos de entrenamiento derivan de `nvidia/Arena-G1-Static-PickNPlace-Task` (CC-BY-4.0), con tokens de movimiento de SONIC v1.1. No se indica en la información disponible si hubo RLHF, DPO u otras fases de alineamiento, ni el número total de tokens o composición detallada del dataset más allá del número de episodios.

## Capacidades

- Manipulación visuomotora pick-and-place: coger una manzana y colocarla sobre un plato en mesa rectangular o mesa redonda.
- Control de un humanoide Unitree G1 mediante tokens de movimiento SONIC (embodiment `UNITREE_G1_SONIC`).
- Generalización a disposiciones aleatorias no vistas (held-out random layouts) dentro de la misma tarea.
- Ejecución en dos simuladores: MuJoCo e Isaac Sim.
- Generación de chunks de acción a 15 pasos (0,3 s) con latencia de unos 205 ms.
- No se han documentado capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento; es un modelo específico de robótica.

## Casos de uso

- Investigación en manipulación con humanoides: servir como punto de partida reproducible para estudiar el ajuste fino de GR00T N1.7 sobre el Unitree G1 con tokens SONIC, usando el dataset y el informe públicos.
- Evaluación comparativa de simuladores: ejecutar la misma política en MuJoCo e Isaac Sim para medir la brecha de sim-a-sim (64% frente a 59% de colocaciones correctas en 300 episodios) y calibrar pipelines de validación.
- Benchmark de políticas pick-and-place: usar las métricas publicadas (colocación estricta del 21% en MuJoCo y 18% en Isaac Sim) como referencia para comparar nuevas políticas sobre la misma tarea y dataset.
- Prototipado de tareas de mesa en laboratorio: probar la política sobre layouts capturados de fotos reales de laboratorio (78% de colocaciones en el layout de la foto 1) antes de invertir en despliegue físico.
- Generación de datos sintéticos y aumentación: emplear la política como generador de trayectorias en simulación para ampliar datasets de entrenamiento de otros modelos.
- Docencia y divulgación en robótica: ilustrar el ciclo completo de ajuste fino, evaluación con intervalos de confianza y publicación de resultados en un caso concreto y acotado.

## Benchmarks y rendimiento

| Metrica | MuJoCo | Isaac Sim |
|---|---|---|
| Colocada en el plato, 300 episodios | 64% [58–69] | 59% [53–64] |
| Colocada, layout de foto de laboratorio 1 (100 episodios) | 78% | 78% |
| Estricta (a menos de 3,27 cm del centro del plato) | 21% | 18% |

No se han publicado resultados de benchmarks estándar de lenguaje o razonamiento (MMLU, HumanEval, GSM8K) en la información disponible, ya que se trata de un modelo de robótica.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan 11,7 GB; en bfloat16 se reduce aproximadamente a la mitad (unos 6 GB), aunque el consumo real depende del procesador y de `nvidia/Cosmos-Reason2-2B`, que también debe cargarse.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño y el uso de CUDA, se requiere una GPU NVIDIA con al menos 12-16 GB de VRAM para la configuración en bfloat16.
- GPU de consumo: no confirmado; una RTX 4090 (24 GB) debería ser suficiente por capacidad, pero no hay datos publicados de ejecución en ella.
- Despliegue: Isaac-GR00T en el commit `7b304f9`, con `Gr00tPolicy(embodiment_tag="UNITREE_G1_SONIC", model_path=path, device="cuda")`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 205 ms por chunk de acción de 15 pasos (0,3 s) en la evaluación publicada. Throughput no disponible.
- Requisito adicional: el procesador carga `nvidia/Cosmos-Reason2-2B`, cuya licencia debe aceptarse en Hugging Face.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| kiteml/g1-sonic-tables-policy-e30 | 3.144 M | Pick-and-place manzana-plato, Unitree G1 | NVIDIA Open Model License | Hugging Face |
| nvidia/GR00T-N1.7-3B | no disponible | Modelo fundacional de robótica (base) | NVIDIA Open Model License | Hugging Face |
| Otras políticas G1 SONIC del mismo autor (p. ej. política A del informe) | no disponible | Misma tarea, variante de entrenamiento | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo simulación: el checkpoint no se ha ejecutado en un robot físico, por lo que el rendimiento en el mundo real es desconocido y podría degradarse por la brecha sim-a-real.
- Tarea muy acotada: únicamente pick-and-place de una manzana sobre un plato; no generaliza a otros objetos, tareas ni morfologías.
- Precisión estricta baja: solo el 21% (MuJoCo) y el 18% (Isaac Sim) de los episodios colocan la manzana a menos de 3,27 cm del centro del plato.
- Dependencia de licencias: requiere aceptar la licencia de `nvidia/Cosmos-Reason2-2B` en Hugging Face y cumplir la NVIDIA Open Model License, que impone condiciones para uso comercial.
- Dependencia de versión: el uso documentado fija Isaac-GR00T en el commit `7b304f9`; otras versiones pueden romper la compatibilidad.
- Idiomas: no aplica ni está documentado; no es un modelo de lenguaje.
- Sesgos y alucinación: no hay información publicada sobre sesgos; en robótica, el riesgo equivalente es la ejecución de acciones incorrectas o inseguras, agravado por la ausencia de validación física.
- Sin métricas de robustez ante cambios de iluminación, oclusión o variaciones del entorno distintas de los layouts evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/g1-sonic-tables-policy-e30
- Dataset de entrenamiento: https://huggingface.co/datasets/kiteml/g1-sonic-tables-apple
- Informe con datasets, evaluación y resultados: https://github.com/kite-ml/g1-sonic-tables-report
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Isaac-GR00T (repositorio): https://github.com/NVIDIA/Isaac-GR00T
- Dataset de origen: https://huggingface.co/datasets/nvidia/Arena-G1-Static-PickNPlace-Task
- Tokens de movimiento SONIC v1.1: https://huggingface.co/nvidia/GEAR-SONIC
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Sitio del autor: https://kiteml.com
