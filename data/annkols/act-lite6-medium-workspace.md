# annkols/act-lite6-medium-workspace

## Resumen

ACT Lite6 (medium workspace) es una política de imitación basada en Action Chunking with Transformers (ACT) entrenada para controlar un brazo robótico simulado UFactory Lite6 con pinza de dos dedos en MuJoCo. Desarrollada por el usuario annkols y publicada en Hugging Face bajo el ecosistema LeRobot, resuelve una tarea concreta de manipulación: recoger un cubo rojo de 12 mm y 10 g desde una posición aleatoria en un área de 10 x 12 cm y depositarlo en un objetivo verde fijo, volviendo después a la posición HOME.

El modelo es relevante como ejemplo reproducible de un pipeline completo de aprendizaje por imitación en robótica: 150 demostraciones scriptadas (158.100 fotogramas a 50 Hz), tres cámaras RGB de 256 x 256, estado de 7 dimensiones (6 articulaciones más apertura de pinza) y acción de 7 dimensiones. Con 51,67 millones de parámetros y un repositorio de 0,2 GB, es lo suficientemente ligero para ejecutarse en CPU, lo que facilita la experimentación y la validación de configuraciones antes de trasladar políticas a hardware físico.

No es un modelo de lenguaje: es una política robótica específica de tarea, con un alcance deliberadamente acotado (un cubo, un espacio de trabajo medio, un simulador concreto) y una tasa de éxito declarada del 70% (35/50) sobre semillas de evaluación predefinidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con encoder visual ResNet18 preentrenado en ImageNet y VAE condicional |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política robótica; chunk de 100 pasos de acción, 2 s a 50 Hz) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; ejecución en CPU) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (repositorio LeRobot con configuración ACT, configuración de entrenamiento y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT de LeRobot: un backbone visual ResNet18 inicializado con pesos de ImageNet que procesa tres cámaras RGB (`front`, `top`, `close`) de 256 x 256, un transformer con dimensión 512, ocho cabezas de atención, cuatro capas de encoder y una capa de decoder. Incorpora un VAE condicional con dimensión latente 32 y cuatro capas de encoder VAE, con peso KL de 10. El ensamblado temporal (temporal ensembling) está desactivado. La entrada de estado son seis posiciones articulares en radianes más la apertura normalizada de la pinza (7 dimensiones); la salida son seis objetivos absolutos de posición articular más un comando continuo de fuerza del motor de la pinza (7 dimensiones).

El entrenamiento utilizó 150 demostraciones scriptadas exitosas (158.100 fotogramas a 50 Hz), divididas en 120 episodios de entrenamiento (126.480 fotogramas) y 30 de validación. Se realizaron 80.000 actualizaciones del optimizador con tamaño de lote 16 (aproximadamente 10,12 épocas), AdamW con tasa de aprendizaje 1e-5 tanto para la política como para el backbone, decaimiento de peso 1e-4 y semilla 1000. El chunk de acción es de 100 pasos (`chunk_size=100`, `n_action_steps=100`), es decir, 2 segundos de acciones entre observaciones. La pérdida de validación final reportada es 0,0395, que no equivale a un porcentaje de éxito de tarea.

## Capacidades

- Manipulación robótica simulada de pick-and-place: recoger un cubo de 12 mm y 10 g y colocarlo en un objetivo fijo de 4 cm de lado.
- Política de imitación entrenada por comportamiento clonado con VAE condicional (no requiere coordenadas de objeto ni cinemática inversa scriptada para seleccionar acciones).
- Percepción visual multi-cámara: tres vistas RGB sincronizadas (`front`, `top`, `close`) a 256 x 256.
- Control articular de 6 grados de libertad más comando continuo de fuerza de pinza.
- Ejecución de chunks de acción de 100 pasos (2 s a 50 Hz) entre observaciones.
- Retorno autónomo a la posición HOME tras depositar el cubo.
- Ejecución en CPU mediante el script de rollout de LeRobot.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento; no es un modelo de lenguaje.

## Casos de uso

- Validación de pipelines de aprendizaje por imitación: sirve como referencia reproducible para comprobar que un entorno LeRobot, las estadísticas de normalización y las configuraciones de pre/post-procesado funcionan correctamente antes de entrenar políticas propias.
- Benchmark interno de manipulación en simulación: con una tasa de éxito declarada del 70% sobre 50 semillas fijas (2000-2049), permite comparar cambios de arquitectura, datos o hiperparámetros contra una línea base estable.
- Investigación en chunking de acciones: el modelo usa `chunk_size=100` y `n_action_steps=100` con ensamblado temporal desactivado, lo que lo convierte en un punto de partida controlado para estudiar el efecto del tamaño de chunk y del ensamblado temporal en tareas de pick-and-place.
- Generación de datos sintéticos para entrenamiento posterior: las trayectorias exitosas del rollout pueden servir como demostraciones adicionales o como datos de evaluación para políticas más grandes.
- Docencia y formación en robótica: al ejecutarse en CPU y ocupar 0,2 GB, es adecuado para aulas y talleres donde se enseña el ciclo completo de recogida de datos, entrenamiento y evaluación en MuJoCo.
- Pruebas de regresión de entornos simulados: permite detectar cambios en assets del robot (UFactory Lite6 de MuJoCo Menagerie) o en poses de cámara que degraden el rendimiento de una política ya entrenada.
- Estudio de límites de generalización: el espacio de trabajo acotado (X en [0,20, 0,30] m, Y en [-0,16, -0,04] m) y las condiciones estrictas de éxito (altura > 7 cm, distancia XY <= 14 mm, tolerancia articular de 0,03 rad durante 1 s) lo hacen útil para analizar modos de fallo (no elevar el cubo o soltarlo durante el transporte).

## Benchmarks y rendimiento

El model-index oficial no declara resultados de benchmarks estándar (lista vacía). Los datos de evaluación disponibles provienen de la model card y son específicos de la tarea:

| Metrica | Valor |
|---|---|
| Exito completo de tarea | 35/50 (70%) en semillas 2000-2049 |
| Cubo elevado por encima del umbral | 46/50 |
| Intentos sin elevar el cubo | 4/50 |
| Intentos que elevaron el cubo pero no lo dejaron colocado | 11/50 |
| Errores tecnicos | 0 |
| Duracion maxima por intento | 60 s de simulacion |
| Perdida de validacion final | 0,0395 (no es porcentaje de exito) |

Criterios de éxito: el cubo debe superar 7 cm de altura, terminar a menos de 14 mm de distancia XY del centro del objetivo y a menos de 3 mm de su altura de reposo, y las seis articulaciones del brazo deben estar a menos de 0,03 rad de HOME; las condiciones finales deben mantenerse durante 1 segundo de simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en safetensors, el peso en memoria es de aproximadamente 0,2 GB en precisión de entrenamiento (FP32), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el script de rollout del proyecto carga la política en CPU, por lo que no se requiere GPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de memoria libre (RTX 3060, RTX 4090, etc.), aunque el flujo oficial es CPU.
- Opciones de despliegue: LeRobot ACT con el script `scripts/rollout.py` del proyecto (`uv run python scripts/rollout.py --model models/act-lite6-medium-workspace --task-config configs/task-medium-recording.json --seed 2001 --seconds 60`). No es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles. La evaluación se realizó con episodios de hasta 60 s de simulación a 50 Hz.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia conceptual, la familia ACT de LeRobot incluye políticas con la misma arquitectura entrenadas para otras tareas y robots, pero no se dispone de métricas de esos modelos en esta ficha para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT Lite6 medium workspace (este modelo) | 51,67 M | No aplica | 70% éxito (35/50) en tarea de un cubo | No disponible | Hugging Face, LeRobot |
| Otros modelos ACT de LeRobot | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los resultados son de muestra finita en simulación (50 semillas) y no garantizan éxito en cualquier posición del espacio de trabajo declarado.
- No se establece rendimiento fuera del espacio de trabajo indicado (X en [0,20, 0,30] m, Y en [-0,16, -0,04] m) ni en un robot físico.
- Modos de fallo observados: no elevar el cubo (4/50) y soltarlo o no dejarlo correctamente colocado durante el transporte (11/50).
- Las poses de cámara y la configuración de la tarea deben coincidir con `configs/task-medium-recording.json`; cambiar la escena o usar una configuración de cámara antigua invalida la evaluación.
- El modelo no es un modelo de lenguaje ni de propósito general: no debe usarse con Transformers, vLLM ni herramientas de despliegue de LLM.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- No se han publicado datos sobre sesgos, robustez ante cambios de iluminación, oclusión o variaciones de textura del cubo.
- El ensamblado temporal está desactivado y el chunk de acción es de 2 segundos; cambios en la frecuencia de control o en la latencia de observación pueden degradar el rendimiento.
- La pérdida de validación (0,0395) no debe interpretarse como tasa de éxito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/annkols/act-lite6-medium-workspace
- Repositorio del proyecto (rama single-cube-medium-workspace): https://github.com/annkols/lite6-act-project/tree/single-cube-medium-workspace
- Configuración de la tarea: https://github.com/annkols/lite6-act-project/blob/single-cube-medium-workspace/configs/task-medium-recording.json
- Dataset de entrenamiento: https://huggingface.co/datasets/annkols/lite6-medium-workspace-150
- Paper de ACT: https://arxiv.org/abs/2304.13705
- Documentación de LeRobot ACT: https://huggingface.co/docs/lerobot/act
- Asset del robot Lite6 en MuJoCo Menagerie: https://github.com/google-deepmind/mujoco_menagerie/tree/main/ufactory_lite6
