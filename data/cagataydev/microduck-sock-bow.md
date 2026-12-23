# cagataydev/microduck-sock-bow

## Resumen

`microduck-sock-bow` es un paquete de simulación robótica publicado por el usuario cagataydev dentro del ecosistema MicroDuck (un entorno de simulación y control para un robot pequeño tipo MicroDuck). El repositorio contiene un grafo ONNX raíz que reproduce la temporización de la mandíbula (jaw) de una simulación concreta denominada Bow, junto con trazas angulares, un manifiesto y 22 comprobaciones de cualificación.

El alcance es deliberadamente muy limitado: el propio autor indica que el modelo solo ejecuta la mandíbula en posición de pie ("standing jaw only"), no puede recoger ni colocar un calcetín y carece de aproximación, locomoción, seguimiento de cabeza o detección de agarre. La skill dura 12,08 segundos y se ejecuta a 50 Hz con límites de ángulo de −5° a 22° y 0,017 radianes por paso.

Es relevante ahora únicamente como referencia reproducible de temporización para experimentos de simulación dentro del MicroDuck Sock Challenge; no es un modelo de lenguaje ni un modelo de propósito general, y no se ha validado en hardware real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafo ONNX de control de mandíbula (política de simulación, no red neuronal de lenguaje) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible en los metadatos; el grafo adapta VelStand de Pollen Robotics bajo Apache 2.0 y los recursos visuales usan geometría CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (grafo raíz), con ficheros auxiliares JSON (`manifest.json`, `jaw/trajectory.json`, `jaw/qualification.json`) y vídeo `jaw/replay.mp4` |

## Arquitectura y entrenamiento

No se trata de un transformer ni de un modelo de lenguaje. El artefacto principal es un grafo ONNX que reproduce una trayectoria de ángulos de mandíbula muestreada a 50 Hz durante 12,08 segundos. La trayectoria sigue un perfil con límites de −5° a 22° y una tasa máxima de 0,017 radianes por paso, y el cuerpo ejecuta VelStand con comando de caminata nulo.

El grafo de postura adapta la política VelStand de Pollen Robotics (repositorio `microduck-policies`, commit `df9dd1a8dc0d266234776c71637a34a3da255644`) bajo licencia Apache 2.0. El selector Newton asociado utiliza distancia estimada y tracción simulada para elegir dos rutas de almohadillas, usando el movimiento 444 del conjunto B, mundo 103, como referencia fija de temporización. No se detalla en la información disponible ningún proceso de entrenamiento (número de tokens, RL, DPO u optimización de política), por lo que debe considerarse no disponible.

## Capacidades

- Reproducción determinista de una trayectoria de mandíbula de 12,08 segundos a 50 Hz en simulación.
- Ejecución de la política de postura VelStand con comando de caminata a cero.
- Comprobación de cualificación mediante 22 tests de simulación (pico vacío con 1,3 s de asentamiento y lecturas finales ≤ 4° con postura y retroalimentación válidas).
- Cancelación de la reproducción ante un reset que borre acciones previas.
- Selección de rutas de almohadillas mediante el selector Newton (solo en el visor de simulación).
- No soporta: generación de texto, razonamiento, código, visión, tool calling, agentes, capacidades multilingües, locomoción, seguimiento de cabeza ni detección de agarre.

## Casos de uso

- Reproducción de referencia en simulación: usar el grafo ONNX para replicar exactamente la temporización de la mandíbula de Bow y comparar políticas propias contra una línea base fija de 12,08 s.
- Validación de controladores de mandíbula: emplear los límites de −5° a 22° y 0,017 rad/paso como especificación de pruebas para controladores candidatos en el simulador MicroDuck.
- Integración en el flujo Teach → Find moves → Hub search: pegar el identificador `cagataydev/microduck-sock-bow`, marcar `sock-bow-jaw-only` y lanzar Simulate para inspeccionar la skill en el dashboard.
- Benchmarking de selectores de ruta: usar el selector Newton y el movimiento 444 (conjunto B, mundo 103) como caso de prueba reproducible para evaluar algoritmos de planificación de almohadillas.
- Docencia y divulgación en robótica: ilustrar con el vídeo `jaw/replay.mp4` y la traza angular cómo se define una skill de mandíbula con asentamiento de 1,3 s y recuperación de postura en el último segundo.
- Test de regresión de simulación: ejecutar las 22 comprobaciones de `jaw/qualification.json` en pipelines de CI para detectar cambios en el entorno o en el grafo que alteren la trayectoria esperada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio incluye 22 comprobaciones de cualificación de simulación (`jaw/qualification.json`), pero no se proporcionan métricas comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el grafo ONNX es de tamaño reducido, por lo que cabe en CPU.
- GPU recomendadas: no disponible; no se requiere GPU para ejecutar el grafo ONNX.
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del artefacto.
- Opciones de despliegue: el propio entorno MicroDuck (dashboard de simulación, visor 3D y selector Newton); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: la trayectoria se reproduce a 50 Hz durante 12,08 s; no se publican medidas de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cagataydev/microduck-sock-bow` | Política de simulación ONNX (mandíbula, postura) | no disponible | no aplica | no disponible (metadatos); componentes Apache 2.0 y CC BY-NC-SA 4.0 | Hugging Face, 0 descargas, 0 likes |
| `pollen-robotics/microduck-policies` (VelStand) | Política de simulación MicroDuck | no disponible | no aplica | Apache 2.0 | Hugging Face |
| `cagataydev/microduck-sock-models` | Conjunto de políticas de simulación y visor 3D | no disponible | no aplica | no disponible | Hugging Face |
| Arc / Edge (mencionados en la model card) | Políticas de simulación del mismo reto | no disponible | no aplica | no disponible | Simulación MicroDuck |

La comparativa se limita al ecosistema MicroDuck; no existen alternativas de propósito general comparables porque el artefacto no es un modelo de lenguaje.

## Limitaciones y advertencias

- El grafo solo ejecuta la mandíbula en postura de pie; no puede recoger ni colocar un calcetín.
- Carece de aproximación, locomoción, seguimiento de cabeza y detección de agarre; el autor recomienda mantener el movimiento deshabilitado.
- No existe validación en hardware real; las rutas de almohadillas no pueden operar un robot físico.
- Ejecutar "Run now" puede activar motores; debe extremarse la precaución en entornos con hardware conectado.
- Un reset que borre acciones previas cancela la reproducción; perder solo la memoria recurrente puede parecer un reinicio limpio y provocar comportamientos inesperados.
- La licencia del repositorio no está declarada en los metadatos; los componentes derivados tienen condiciones distintas (Apache 2.0 para VelStand, CC BY-NC-SA 4.0 para geometría y vídeo), lo que condiciona el uso comercial.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cagataydev/microduck-sock-bow
- Vídeo de reproducción: https://huggingface.co/cagataydev/microduck-sock-bow/resolve/main/jaw/replay.mp4
- Póster: https://huggingface.co/cagataydev/microduck-sock-bow/resolve/main/jaw/poster.jpg
- Manifiesto: https://huggingface.co/cagataydev/microduck-sock-bow/blob/main/manifest.json
- Traza angular: https://huggingface.co/cagataydev/microduck-sock-bow/blob/main/jaw/trajectory.json
- Comprobaciones de cualificación: https://huggingface.co/cagataydev/microduck-sock-bow/blob/main/jaw/qualification.json
- Selector Newton: https://huggingface.co/cagataydev/microduck-sock-bow/tree/main/newton
- Visor 3D del reto: https://cagataydev-microduck-sock-challenge.hf.space/newton/?policy=bow&set=B&world=103&view=3d
- Políticas VelStand de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies/tree/df9dd1a8dc0d266234776c71637a34a3da255644
- Geometría de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Descarga de políticas de simulación y visor 3D: https://huggingface.co/cagataydev/microduck-sock-models
