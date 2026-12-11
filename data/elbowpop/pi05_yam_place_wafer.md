# ElbowPop/pi05_yam_place_wafer

## Resumen

`pi05_yam_place_wafer` es un checkpoint de robótica basado en la arquitectura pi0.5 del proyecto openpi de Physical Intelligence, afinado por el usuario ElbowPop sobre el modelo base `pi05_base`. El modelo está especializado en una única tarea de manipulación bimanual: colocar una oblea (wafer) dentro de una caja de muestras utilizando pinzas, sobre un rig I2RT YAM de dos brazos con tres cámaras.

El problema que resuelve es la política visuomotora de extremo a extremo para esa tarea concreta: recibe observaciones de tres cámaras (escena y ambas muñecas a 224 px) y emite acciones en espacio de articulaciones con pinza continua. No es un modelo de propósito general, sino un fine-tuning de 8.500 pasos (batch 32) sobre 67 episodios de teleoperación que suman 23.001 fotogramas.

Es relevante porque ilustra el flujo de trabajo típico de openpi para desplegar políticas pi0.5 en hardware propio: el repositorio incluye un parche (`openpi_yam_215abfb.patch`) que añade la configuración YAM a openpi en el commit 215abfb, además de las estadísticas de normalización con las que fue entrenado. El checkpoint pesa unos 12 GB y se distribuye en formato JAX/orbax con parámetros y assets únicamente, sin estado de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (openpi), política visuomotora de extremo a extremo |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint JAX/orbax en precisión original) |
| Idiomas soportados | no disponible (prompts en inglés en el ejemplo) |
| Licencia | no disponible |
| Formato de pesos | JAX / orbax (parámetros y assets, sin train_state) |
| Entradas | 3 cámaras a 224 px: `cam_high`, `cam_left_wrist`, `cam_right_wrist` |
| Espacio de estado/acción | `[l_joint(6), l_gripper, r_joint(6), r_gripper]` en unidades del YAM (pinza 0-1, 1 = abierta) |
| Tamaño del repo | 12,4 GB |
| Tarea | Colocar la oblea en la caja de muestras con pinzas |
| Prompt de entrenamiento | `place the wafer into sample box using tweezers` |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base`, el checkpoint base de pi0.5 en openpi, y se afina mediante aprendizaje por imitación sobre demostraciones de teleoperación. El entrenamiento se realizó sobre un rig bimanual I2RT YAM con tres cámaras (escena y dos muñecas) a resolución de 224 px, con acciones en espacio de articulaciones y una pinza continua. En total se usaron 67 episodios y 23.001 fotogramas, durante 8.500 pasos con batch de 32.

El repositorio no incluye estado de entrenamiento, solo los parámetros finales y los assets, entre ellos las estadísticas de normalización en `assets/local/<dataset>/` que deben usarse tal cual para que la inferencia coincida con las condiciones de entrenamiento. La configuración de política no existe en el openpi upstream: se aporta un parche que la añade a `src/openpi/training/config.py` en el commit 215abfb. No se detallan en la información disponible innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de acciones motrices bimanuales en espacio de articulaciones a partir de observaciones visuales de tres cámaras.
- Control de pinza continua (apertura normalizada de 0 a 1) para cada brazo.
- Ejecución de una tarea específica de pick-and-place: colocar una oblea en una caja de muestras con pinzas.
- Condicionamiento por prompt de lenguaje; el autor indica que debe usarse exactamente el prompt de entrenamiento.
- Integración con el servidor de políticas de openpi (`scripts/serve_policy.py`).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión general, audio ni multilingüismo.

## Casos de uso

- Automatización de manipulación de precisión en laboratorio: el modelo ejecuta la colocación de obleas con pinzas sobre un rig YAM, adecuado para tareas repetitivas que requieren control fino de pinza continua.
- Prototipado de políticas visuomotoras en openpi: sirve como referencia para adaptar pi0.5 a un robot bimanual propio aplicando el parche de configuración y reentrenando con demostraciones.
- Investigación en aprendizaje por imitación: el checkpoint permite reproducir el pipeline de fine-tuning con 67 episodios y evaluar la sensibilidad al prompt y a las estadísticas de normalización.
- Evaluación de setups de cámaras: al depender de tres vistas concretas, es útil para estudiar el impacto de la configuración visual en el éxito de la política.
- Despliegue en banco de pruebas con servidor de políticas: el script `serve_policy.py` permite levantar el modelo como servicio y conectarlo a un cliente de control del robot.
- Docencia y demostraciones de robótica bimanual: el tamaño manejable (12 GB) y la tarea acotada facilitan montar una demo reproducible en un laboratorio con hardware YAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint ocupa unos 12 GB en formato JAX/orbax, por lo que se requiere al menos esa cantidad de memoria más el margen para activaciones y buffers.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño del checkpoint, se intuye necesidad de GPU de datacenter (A100, H100) o GPUs de consumo con 24 GB o más, sin confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado; probablemente ajustado en tarjetas de 24 GB y holgado en 48 GB o más.
- Opciones de despliegue: servidor de políticas de openpi (`scripts/serve_policy.py`) con JAX; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05_yam_place_wafer | pi0.5 (openpi) | Colocación de oblea en rig YAM | no disponible | no disponible | Hugging Face (12,4 GB) |
| pi05_base (openpi) | pi0.5 | Política base de propósito general | no disponible | según openpi | Upstream openpi |
| Otras configuraciones YAM del mismo autor | pi0.5 (openpi) | Tareas YAM adicionales | no disponible | no disponible | Referenciadas en el parche |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo se ha entrenado para la tarea "place the wafer into sample box using tweezers"; no se espera generalización a otras tareas.
- Dependencia estricta del prompt: el autor exige usar exactamente el prompt de entrenamiento; variaciones pueden degradar el comportamiento.
- Dependencia de las estadísticas de normalización: deben usarse los assets de `assets/local/<dataset>/` incluidos; sustituirlos invalida la inferencia.
- Acoplamiento al hardware: el espacio de estado/acción y las cámaras están definidos para el rig I2RT YAM con tres vistas concretas; no es portable sin adaptación.
- Configuración fuera del upstream: requiere aplicar un parche a openpi en el commit 215abfb; versiones distintas pueden romper la compatibilidad.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin estado de entrenamiento: no es posible reanudar el entrenamiento desde este checkpoint tal cual.
- Sin datos de benchmarks ni de robustez: no hay evidencia publicada sobre tasa de éxito, sensibilidad a iluminación o variaciones de posición.
- Riesgo de sobreajuste a las 67 demostraciones: la diversidad limitada del dataset puede reducir la generalización a condiciones no vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ElbowPop/pi05_yam_place_wafer
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
- Parche de configuración YAM: `openpi_yam_215abfb.patch` incluido en el repositorio del modelo
- Commit de referencia de openpi: 215abfb
