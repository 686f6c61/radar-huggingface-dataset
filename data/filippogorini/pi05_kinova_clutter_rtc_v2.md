# FilippoGorini/pi05_kinova_clutter_rtc_v2

## Resumen

pi05_kinova_clutter_rtc_v2 es una política visión-lenguaje-acción (VLA) derivada de π0.5, el modelo de Physical Intelligence, ajustada por Filippo Gorini (Universidad de Génova) para manipulación robótica sobre un brazo Kinova Gen3 de 6 grados de libertad con pinza Robotiq 2F-85. El modelo resuelve una tarea concreta: pick-and-place condicionado por lenguaje en escenarios con clutter (objetos apilados o amontonados), tomando como entrada imágenes de cámara externa y de muñeca, el estado articular y una instrucción en lenguaje natural, y emitiendo secuencias de acciones articulares a 30 Hz.

Técnicamente es un fine-tuning completo del checkpoint base de π0.5, que a su vez se construye sobre PaliGemma 3B (un VLM de Google con backbone SigLIP e imagen a 224 px). El repositorio incluye checkpoints intermedios y finales (de 5.000 a 46.000 pasos) junto con el estado del optimizador, lo que lo hace útil tanto para despliegue como para reanudar entrenamiento. El checkpoint evaluado (30.000) logra 166 de 240 rollouts exitosos (69 %) en el brazo real.

Su relevancia es doble: por un lado documenta un caso de transferencia de un VLA preentrenado a una encarnación no vista durante el preentrenamiento (Kinova Gen3), y por otro introduce dos técnicas prácticas de despliegue: chunking en tiempo real en entrenamiento (prefijos de 0 a 9 acciones para ejecución asíncrona) y aumento de latencia de actuación (desplazamiento aleatorio de 140-190 ms en las etiquetas de acciones del brazo). El tamaño del repositorio (491,8 GB) refleja que incluye múltiples checkpoints con estado del optimizador, no solo los pesos finales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π0.5, construida sobre PaliGemma 3B (VLM con SigLIP + transformer de lenguaje) |
| Parámetros totales | no disponible (modelo base PaliGemma 3B; el total exacto de π0.5 no se indica en la información) |
| Parámetros activos | no disponible (no se indica si π0.5 usa arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los checkpoints se distribuyen en precisión de entrenamiento; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles (las instrucciones de prompt del dataset están en inglés, en minúsculas y sin puntuación) |
| Licencia | Gemma Terms of Use (derivado de Gemma vía π0.5/PaliGemma), sujeta a la Gemma Prohibited Use Policy |
| Formato de pesos | no disponible explícitamente; checkpoints de openpi con estado del optimizador (`train_state`) en carpetas por paso |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de π0.5, un VLA que combina percepción visual (cámaras externa y de muñeca, mapeadas a `base_0_rgb` y `left_wrist_0_rgb`) con condicionamiento por lenguaje y un decodificador de acciones que genera chunks de 30 acciones a 30 Hz. La salida son 6 posiciones articulares absolutas en radianes más la apertura/cierre de pinza (umbralizada a abierto/cerrado). La entrada de estado son 6 posiciones articulares más la posición de la pinza. El modelo base es PaliGemma 3B con resolución de imagen de 224 px.

El entrenamiento se realizó sobre el dataset `vla_kinova_gen3_clutter_pick_place_v2`, compuesto por 1.257 episodios obtenidos al editar las 500 demostraciones de la versión v1. Se usó batch size 64, learning rate pico de 2,5e-5, un warmup y decaimiento coseno sobre 55.000 pasos planificados (el run se detuvo en 46.000). Dos innovaciones destacan: el chunking en tiempo real durante el entrenamiento, que entrena al modelo con prefijos de 0 a 9 acciones para permitir ejecución asíncrona, y el aumento de latencia de actuación, que desplaza aleatoriamente las etiquetas de acciones del brazo entre 140 y 190 ms (sin desplazar las de la pinza) para robustecer la política frente a retrasos de control reales.

## Capacidades

- Manipulación robótica condicionada por lenguaje: ejecuta instrucciones como "pick up the red ball and place it in the bowl" sobre un Kinova Gen3 con pinza Robotiq 2F-85.
- Percepción visual multi-cámara: integra una cámara externa y una cámara de muñeca para localizar objetos en escenas con clutter.
- Generación de acciones en chunks: produce 30 acciones por inferencia a 30 Hz (6 articulaciones + pinza), con soporte de ejecución asíncrona mediante prefijos de 0 a 9 acciones.
- Control a nivel articular: emite posiciones articulares absolutas en radianes, no deltas ni velocidades.
- Robustez a latencia de actuación: entrenado con desplazamientos temporales de 140-190 ms en las etiquetas del brazo.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión generalista; el modelo está especializado en la tarea de pick-and-place.

## Casos de uso

- Pick-and-place en entornos desordenados: el modelo está entrenado específicamente para recoger objetos en escenas con clutter y colocarlos en un destino indicado por lenguaje, usando la cámara externa para localizar y la de muñeca para el agarre fino.
- Automatización de líneas de manipulación con Kinova Gen3: sirve como política de referencia para brazos de 6 DoF con pinza Robotiq 2F-85, reduciendo el trabajo de integración al estar ya ajustado a esa encarnación.
- Investigación en transferencia entre encarnaciones: al ser un fine-tuning de π0.5 sobre un brazo no visto en preentrenamiento, es una base para estudiar adaptación de VLAs a hardware nuevo con pocos datos (1.257 episodios).
- Despliegue asíncrono en lazos de control reales: el chunking en tiempo real y el aumento de latencia permiten ejecutar predicciones mientras se recibe la siguiente inferencia, útil en sistemas con cómputo limitado o comunicación con retardo.
- Reentrenamiento y ablación de hiperparámetros: el repositorio incluye checkpoints de 5.000 a 46.000 pasos con estado del optimizador, lo que facilita reanudar entrenamiento, comparar checkpoints (el 45.000 rindió peor que el 30.000 en el brazo real) y estudiar curvas de aprendizaje.
- Docencia y tesis en robótica: el modelo y su dataset asociado constituyen un ejemplo reproducible de fine-tuning de un VLA, con evaluación real documentada (166/240 rollouts exitosos) y advertencias explícitas sobre artefactos de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es el de rollouts reales: el checkpoint 30.000 logró 166 de 240 rollouts exitosos (69 %) en el brazo real, sin diferencia significativa respecto a la política v1 dentro de los intervalos de confianza.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Al derivar de PaliGemma 3B, el backbone VLM requiere del orden de varios GB en precisión de entrenamiento, pero no se documentan cifras.
- GPU recomendadas: no disponible. No se indican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabeza en GPU de consumo: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: el autor indica que los checkpoints se cargan y sirven con su fork de openpi, rama `train_rtc` (https://github.com/FilippoGorini/openpi). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que en general no están orientados a políticas VLA de robótica.
- Latencia y throughput: no se documentan cifras de latencia de inferencia. El control opera a 30 Hz con chunks de 30 acciones, y el entrenamiento contempla retardos de actuación de 140-190 ms.

## Comparativa con modelos similares

| Modelo | Base | Encarnación | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| pi05_kinova_clutter_rtc_v2 | π0.5 / PaliGemma 3B | Kinova Gen3 + Robotiq 2F-85 | Pick-and-place con clutter, condicionado por lenguaje | no disponible | Gemma Terms of Use | Hugging Face (repo de 491,8 GB) |
| π0.5 (Physical Intelligence) | PaliGemma 3B | Multi-encarnación | VLA generalista | no disponible | no disponible en esta información | openpi (GitHub) |
| Política v1 (mismo autor) | π0.5 / PaliGemma 3B | Kinova Gen3 + Robotiq 2F-85 | Pick-and-place con clutter | no disponible | Gemma Terms of Use | Dataset v1 asociado; rendimiento equivalente dentro de intervalos de confianza |

No se dispone de datos de benchmarks comparativos con otros VLAs (OpenVLA, RT-2, etc.) en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de ripple a ~10 Hz: los chunks predichos contienen una oscilación aprendida de los datos (estados articulares publicados a 40 Hz y grabados a 30 Hz) que hace vibrar el brazo; el autor recomienda suavizarlos, por ejemplo con un filtro paso bajo, antes de enviarlos al robot.
- Descalibración del codificador de articulaciones: los datos de entrenamiento provienen de un brazo cuyos codificadores leían ligeramente mal las articulaciones 2-5. Se dan offsets estimados (no medidos) de +0,748°, +0,330°, -3,994° y -0,162°; la corrección propuesta (restar antes de consultar la política y sumar a las predicciones) no ha sido probada y podría no tener efecto.
- Especialización estrecha: el modelo solo ha sido entrenado para pick-and-place con clutter sobre Kinova Gen3; no se documentan capacidades generalistas de VLM, tool calling ni agentes.
- Idiomas: las instrucciones de prompt del dataset están en inglés, en minúsculas y sin puntuación; no se garantiza el comportamiento con otros idiomas o formatos.
- Licencia restrictiva: al ser un derivado de Gemma (vía π0.5/PaliGemma), los pesos están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, con las restricciones de uso comercial que ello implica. Los datasets tienen licencia separada.
- Riesgo de alucinación y fallo en escenas fuera de distribución: no se documentan análisis de sesgos ni de robustez ante objetos, iluminación o disposiciones distintas a las del dataset.
- Checkpoint seleccionado: el 45.000 rindió peor que el 30.000 en el brazo real, lo que sugiere sobreajuste o degradación en etapas tardías; conviene usar el 30.000 como referencia.
- Repositorio muy pesado (491,8 GB) por incluir estado del optimizador en cada checkpoint, lo que complica su descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FilippoGorini/pi05_kinova_clutter_rtc_v2
- Dataset: https://huggingface.co/datasets/FilippoGorini/vla_kinova_gen3_clutter_pick_place_v2
- Fork de openpi (rama `train_rtc`): https://github.com/FilippoGorini/openpi
- Repositorio original de openpi (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
- Modelo base PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
