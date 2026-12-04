# Lingardxus/qwen-oft-dom

## Resumen

Qwen-OFT for DOM es una política vision-language-action (VLA) desarrollada por Lingardxus para la manipulación dinámica de objetos: un brazo robótico Franka Panda debe recoger y colocar objetos que siguen moviéndose mientras la política infiere. El modelo parte del backbone Qwen3-VL-4B-Instruct y añade una cabeza de acción MLP que predice un chunk completo de acciones en un único forward pass (decodificación paralela). Se ha ajustado fino sobre los datos de entrenamiento del benchmark Dynamic Object Manipulation (DOM), publicado junto con DynamicVLA.

La relevancia del modelo es doble. Por un lado, es el checkpoint DOM evaluado en el artículo EAI² (HPCA 2027), una infraestructura de co-evaluación hardware-algoritmo-robot para el diseño de aceleradores de IA encarnada. Por otro, sigue el diseño Qwen-OFT de StarVLA, lo que lo convierte en una referencia reproducible para investigar políticas VLA sobre un backbone VLM moderno de 4.500 millones de parámetros.

El checkpoint publicado corresponde a la época 4 de entrenamiento y se distribuye en safetensors con licencia Apache 2.0. El repositorio ocupa 9,1 GB e incluye el `config.json` con las estadísticas de normalización de acciones y estado, además de un marcador `COMPLETE` que EAI² verifica antes de cargar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM Qwen3-VL-4B-Instruct con cabeza de acción MLP (diseño Qwen-OFT de StarVLA) |
| Parametros totales | 4.503.438.895 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Modalidad | vision-language-action (dos cámaras + instrucción de tarea) |
| Estado de entrada | posición del efector final y rotación Euler, 6-D |
| Acción de salida | chunk de 20 acciones relativas de 7-D (pose y pinza) |
| Frecuencia de datos | 25 fps en entrenamiento; tick de simulador de 40 ms en DOM (Isaac Sim) |
| Checkpoint publicado | época 4 |
| Tamano del repo | 9,1 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseño Qwen-OFT de StarVLA: un backbone Qwen3-VL-4B-Instruct que procesa dos fotogramas consecutivos de dos cámaras junto con la instrucción de tarea, y una cabeza de acción MLP inicializada desde cero que emite un chunk de 20 acciones relativas de 7 dimensiones (pose y pinza) en un solo forward pass. La decodificación paralela del chunk es la innovación clave frente a políticas autorregresivas, ya que reduce la latencia de inferencia, algo crítico en manipulación dinámica donde el objeto se mueve durante la inferencia.

El ajuste fino se realizó sobre los datos de entrenamiento del benchmark DOM de DynamicVLA, con tasa de aprendizaje de 1e-5 para el VLM y 1e-4 para la cabeza de acción, con warm-up y decay. El batch fue de 512 (32 GPUs × 16). El checkpoint liberado corresponde a la época 4. El `config.json` incluye las estadísticas de normalización de acciones y estado, así como la procedencia del entrenamiento, lo que facilita la reproducibilidad.

## Capacidades

- Generación de acciones robóticas de manipulación: predice chunks de 20 acciones relativas de 7-D (pose y pinza) para un brazo Franka Panda.
- Percepción visual multi-cámara: procesa dos fotogramas consecutivos de dos cámaras para estimar el estado dinámico de la escena.
- Comprensión de instrucciones en lenguaje natural: la instrucción de tarea se pasa al backbone VLM.
- Manipulación dinámica: diseñado específicamente para objetos que se mueven durante la inferencia.
- Decodificación paralela de acciones: un único forward pass emite el chunk completo, reduciendo latencia.
- Integración con EAI²: verificación de artefactos (lista de ficheros, tamaños y hashes SHA-256) antes de la carga.
- No se documentan capacidades de tool calling, agentes multi-paso, audio ni modos de razonamiento explícito en la información disponible.

## Casos de uso

- Investigación en manipulación dinámica: el modelo sirve como política de referencia para experimentos con el benchmark DOM, permitiendo comparar curvas de éxito frente a latencia en 90 episodios de test.
- Co-evaluación hardware-algoritmo-robot: integrado en EAI², permite explorar el espacio de diseño de aceleradores para IA encarnada midiendo cómo la latencia del hardware afecta la tasa de éxito en tareas dinámicas.
- Reproducción de resultados académicos: al publicarse el checkpoint de la época 4 con hashes verificables, otros grupos pueden reproducir las curvas del artículo EAI² sin reentrenar.
- Desarrollo de políticas VLA sobre backbone VLM: sirve como plantilla para adaptar Qwen3-VL a tareas de control robótico con cabeza de acción MLP y decodificación paralela.
- Simulación robótica en Isaac Sim: el tick de 40 ms del simulador DOM encaja con la frecuencia de entrenamiento de 25 fps, lo que permite probar políticas en un entorno físico simulado antes de transferir a hardware.
- Punto de partida para fine-tuning en tareas de pick-and-place: la cabeza de acción se inicializa desde cero y el backbone ya está adaptado a instrucciones visuales y de lenguaje, lo que reduce el coste de adaptación a nuevos objetos o entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las curvas cerradas de retardo-éxito de este checkpoint sobre los 90 episodios de test de DOM se reportan en el artículo EAI² y su artefacto, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 4.500 millones de parámetros en safetensors (9,1 GB en el repo), la inferencia en precisión nativa requiere aproximadamente 9-10 GB de VRAM solo para los pesos, más memoria para activaciones y el backbone VLM.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs de 16-24 GB en cuantización o precisión reducida; para el entrenamiento original se usaron 32 GPUs con batch 16 por GPU.
- Cabe en GPU de consumo: probable en GPUs con 16 GB o más si se aplica cuantización, aunque no se documentan formatos de cuantización ni requisitos exactos.
- Opciones de despliegue: la model card solo documenta el uso mediante EAI², con el código de inferencia en `third_party/starvla_controlled/` y la descarga vía `huggingface-cli`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El tick del simulador DOM es de 40 ms y los datos de entrenamiento son a 25 fps, pero no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-OFT for DOM (este modelo) | 4.503.438.895 | no disponible | VLA para manipulación dinámica (DOM) | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (modelo base) | ~4.000 millones | no disponible en esta ficha | VLM generalista | Apache 2.0 | Hugging Face |
| DynamicVLA (política del benchmark DOM) | no disponible | no disponible | VLA para manipulación dinámica | no disponible | Repositorio GitHub |

La comparación con otras políticas VLA de manipulación dinámica no está disponible en la información proporcionada. El modelo base Qwen3-VL-4B-Instruct es el punto de referencia natural, ya que este checkpoint añade la cabeza de acción y el ajuste fino sobre DOM.

## Limitaciones y advertencias

- El modelo está especializado en un único entorno y tarea: manipulación dinámica con un brazo Franka Panda en el benchmark DOM. No es un VLM generalista ni un modelo de propósito general.
- No se documentan sesgos conocidos, pero al entrenarse sobre un dataset específico de simulación (Isaac Sim) puede no generalizar a escenas reales sin ajuste adicional.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar acciones incorrectas o inseguras en escenarios fuera de distribución.
- Limitaciones de idioma: no se especifican los idiomas soportados; la instrucción de tarea se procesa a través del backbone Qwen3-VL, pero no hay garantía documentada sobre idiomas distintos del inglés.
- Restricciones de licencia: los pesos son Apache 2.0 y el modelo base también, pero StarVLA es MIT; conviene revisar las condiciones de cada componente si se redistribuye.
- Requiere verificación de artefactos por parte de EAI² (hashes SHA-256) antes de la carga; el uso fuera de EAI² exige replicar esa verificación manualmente.
- El checkpoint es la época 4, no necesariamente la mejor época; la model card no indica si existe una selección por validación.
- Solo se ha publicado un checkpoint y un conjunto limitado de documentación; no hay guía de cuantización ni de despliegue fuera de EAI².

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lingardxus/qwen-oft-dom
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset DOM: https://huggingface.co/datasets/hzxie/DOM
- Repositorio DynamicVLA: https://github.com/hzxie/DynamicVLA
- Página del proyecto DynamicVLA: https://haozhexie.com/project/dynamic-vla
- Artículo DynamicVLA: https://arxiv.org/abs/2601.22153
- Repositorio StarVLA: https://github.com/starVLA/starVLA
- Página del proyecto StarVLA: https://starvla.github.io/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
