# anatolicvs/diffusion-pusht-rerun-20k

## Resumen

Diffusion-pusht-rerun-20k es una política de imitación basada en modelos de difusión para la tarea robótica PushT del entorno `gym-pusht`. La desarrolla el usuario anatolicvs y se distribuye a través de Hugging Face con la librería LeRobot. El modelo aprende a empujar un bloque en forma de T hasta una posición objetivo a partir de demostraciones, generando secuencias de acciones mediante un proceso de eliminación de ruido de 100 pasos.

La política recibe una imagen de 96 x 96 píxeles y la posición del agente redondo, y produce las siguientes 8 posiciones objetivo. Con 262,7 millones de parámetros, se entrenó durante 20.000 pasos con un lote de 64 sobre el conjunto de datos `lerobot/pusht` (206 episodios, 25.650 fotogramas). El entrenamiento se realizó con un fork de LeRobot mantenido por Rerun que registra curvas de entrenamiento y vídeos de evaluación.

Su relevancia es doble: por un lado, sirve como referencia reproducible de una diffusion policy de imitación en una tarea de manipulación 2D; por otro, documenta de forma explícita el impacto del número de pasos de entrenamiento, ya que con 20.000 pasos alcanza un 33,8 % de éxito frente al 62-63,8 % de la política de referencia entrenada con 200.000 pasos. Es un artefacto útil para investigación y docencia, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion policy (modelo de difusión para generación de secuencias de acciones) sobre codificador visual y estado; 100 pasos de denoising |
| Parametros totales | 262.709.062 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 8 posiciones objetivo; observación de imagen 96 x 96) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.050.862.408 bytes); incluye `config.json` y `config.yaml` (Hydra) |

## Arquitectura y entrenamiento

Se trata de una diffusion policy: un modelo generativo que produce una secuencia de acciones partiendo de ruido y aplicando 100 pasos de eliminación de ruido. La entrada combina una observación visual de 96 x 96 píxeles con la posición del agente redondo; la salida es un horizonte de 8 posiciones objetivo. El repositorio contiene 262,7 millones de parámetros en un único fichero safetensors de aproximadamente 1,05 GB.

El entrenamiento se realizó con el fork `rerun-io/lerobot` en el commit `4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4` (12 de julio de 2024), que añade registro de curvas y vídeos a Rerun. Se usaron 20.000 pasos con lote de 64 y semilla 100000 sobre `lerobot/pusht` (commit `c1df3abeac5765aa90727551dc559f91bb6df247`, rama v1.5), con 206 episodios y 25.650 fotogramas. El entrenamiento fue determinista (kernels deterministas de PyTorch, modo benchmark de cuDNN desactivado) y se ejecutó en una NVIDIA L40S durante 61 minutos, con 13 evaluaciones de 50 episodios. La pérdida final fue de 0,0114 en el paso 19.950 (media de los últimos 20 valores registrados: 0,0216). El entorno de referencia es Python 3.10.22, PyTorch 2.3.1+cu121, rerun-sdk 0.17.0, diffusers 0.27.2 y datasets 2.20.0.

## Capacidades

- Generación de secuencias de acciones para control robótico en la tarea PushT: produce las siguientes 8 posiciones objetivo a partir de la observación actual.
- Percepción visual: procesa imágenes de 96 x 96 píxeles junto con la posición del agente.
- Imitación de demostraciones: aprende la política directamente del conjunto de datos `lerobot/pusht`, sin recompensa explícita.
- Generación por difusión: muestrea trayectorias de acción mediante 100 pasos de denoising, lo que permite modelar distribuciones multimodales de acciones.
- Evaluación en bucle cerrado: se ha validado en `gym-pusht` durante 500 episodios con semillas fijas.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en imitation learning: sirve como línea base reproducible de diffusion policy en PushT, con semilla, comando de entrenamiento y entorno documentados, para comparar variantes de arquitectura o de número de pasos.
- Docencia y tutoriales de LeRobot: el repositorio incluye la lección `imitation_learning/diffusion_pusht_rerun`, lo que permite reproducir el entrenamiento paso a paso con registro en Rerun.
- Estudio del efecto de los pasos de entrenamiento: al compararse con la referencia de 200.000 pasos sobre las mismas 500 semillas, permite analizar la curva de rendimiento frente al coste de cómputo (61 minutos en una L40S frente a un entrenamiento 10 veces más largo).
- Validación de pipelines de evaluación: el protocolo de 500 semillas con intervalos de Wilson y test de McNemar es reutilizable para verificar que un entorno de evaluación reproduce resultados publicados.
- Análisis de infraestructura de registro: el fork de Rerun registra curvas de pérdida, norma del gradiente y vídeos de evaluación, útil para probar herramientas de observabilidad en entrenamientos robóticos.
- Prototipado de control visual 2D: como política que mapea imagen a acciones, puede integrarse en simuladores de manipulación planar para experimentos de control antes de escalar a robots reales.
- Referencia negativa controlada: al tener un rendimiento inferior y estadísticamente distinto (p = 6,6e-20 en McNemar) frente a la referencia, es útil para calibrar detectores de regresión en pipelines de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la tarea PushT, bucle cerrado en `gym-pusht`, sobre 500 episodios con semillas 100000 a 100499:

| Política | Episodios | Tasa de éxito | Recompensa máxima media |
|---|---:|---|---|
| Esta política, 20.000 pasos | 500 | 33,8 % [29,8; 38,1] | 0,850 [0,833; 0,866] |
| `lerobot/diffusion_pusht`, evaluación propia | 500 | 62,0 % [57,7; 66,1] | 0,949 [0,936; 0,963] |
| `lerobot/diffusion_pusht`, su `eval_info.json` | 500 | 63,8 % [59,5; 67,9] | 0,959 [0,947; 0,971] |

En las mismas semillas, 115 episodios tienen éxito con ambas políticas y 136 con ninguna; 54 solo con esta política y 195 solo con la referencia. El test exacto de McNemar da p = 6,6e-20.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 262,7 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,05 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor entrenó en una NVIDIA L40S; para evaluación e inferencia basta una GPU con al menos unos pocos GB de VRAM libre.
- GPU de consumo: sí, cabe en tarjetas tipo RTX 3060/4060 en adelante, siempre que se respete el entorno de software requerido.
- Opciones de despliegue: el código de entrenamiento de `rerun-io/lerobot` (commit `4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4`) con Python 3.10 y las versiones de `env/requirements.lock.txt`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; el autor solo reporta 61 minutos de entrenamiento en una L40S con 13 evaluaciones de 50 episodios.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasos de entrenamiento | Éxito en PushT | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| diffusion-pusht-rerun-20k | 262,7 M | 20.000 | 33,8 % | Apache-2.0 | Hugging Face |
| `lerobot/diffusion_pusht` | no disponible | 200.000 | 62,0 % (evaluación propia) / 63,8 % (reportado) | no disponible | Hugging Face |

No se dispone de datos de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento limitado: con 33,8 % de éxito queda muy por debajo de la referencia de 200.000 pasos (62-63,8 %), con una diferencia estadísticamente significativa (p = 6,6e-20).
- Especialización estrecha: solo resuelve la tarea PushT de `gym-pusht`; no generaliza a otras tareas, entornos ni dominios visuales.
- Dependencia de software antiguo: requiere el código de LeRobot de mediados de 2024 (commit `4e3c0ef`), Python 3.10 y versiones concretas de PyTorch, diffusers, datasets y rerun-sdk; el cargador del fork necesita tanto `config.json` como `config.yaml`.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni otros formatos optimizados, lo que limita su despliegue en herramientas estándar de inferencia.
- Sin datos de sesgo ni de robustez: no se documentan sesgos, comportamiento ante distribución fuera de entrenamiento ni análisis de alucinación (concepto poco aplicable a un modelo de control, pero sí la falta de garantías ante entradas anómalas).
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`; proceden del propio autor.
- Uso comercial: la licencia Apache-2.0 lo permite, pero el código del fork de LeRobot y las dependencias deben cumplir sus propias licencias; conviene revisarlas antes de integrar en producto.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/diffusion-pusht-rerun-20k
- Lección y código del entrenamiento: https://github.com/anatolicvs/intelligentmachinevision/tree/main/imitation_learning/diffusion_pusht_rerun
- Código del fork de LeRobot usado: https://github.com/rerun-io/lerobot/archive/4e3c0ef1b32a2a2c177f30255eb0cf2c1d6bf9f4.tar.gz
- Conjunto de datos: https://huggingface.co/datasets/lerobot/pusht
- Política de referencia: https://huggingface.co/lerobot/diffusion_pusht
