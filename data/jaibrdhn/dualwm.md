# jaibrdhn/DualWM

## Resumen

DualWM es un modelo del mundo (world model) condicionado por acciones para manipulación robótica, desarrollado por Jai Bardhan, Elizaveta Isianova, Josef Sivic y Vladimir Petrik en el Czech Institute of Informatics, Robotics and Cybernetics (CIIRC) de la Universidad Técnica de Praga. Su particularidad es que una única red de difusión genera vídeo futuro y, en la misma llamada, predice las características DINOv2 de los fotogramas futuros, lo que permite planificar en espacio de características hacia una imagen objetivo.

El modelo parte de Stable Video Diffusion (SVD) y se afina sobre el conjunto DROID (72.300 episodios de manipulación con brazo Franka Panda), incorporando la condicionante de acción de Ctrl-World. La red UNet, el codificador de acciones y la cabeza DINO suman 1,54 mil millones de parámetros en precisión float32 (pesos EMA). Se distribuyen dos checkpoints: uno con tres vistas (dos cámaras exteriores y la de muñeca) y otro solo con cámara exterior.

Es relevante porque unifica generación de vídeo y planificación en espacio latente con los mismos pesos, reduciendo la necesidad de modelos separados para simulación visual y control basado en objetivos, y porque publica resultados cuantitativos de alcance de objetivos sobre DROID.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusión condicionada por acción (base SVD, condicionante de Ctrl-World) con cabeza DINOv2 de predicción de características |
| Parametros totales | 1,54 B (UNet + codificador de acciones + cabeza DINO, pesos EMA en float32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 6 fotogramas de historial (0,8 a 4,8 s atrás) más el fotograma actual a 5 Hz; salida de 4 fotogramas (0,8 s) |
| Tipos de cuantizacion | no disponible (checkpoints en float32; el código carga en bf16 en CUDA) |
| Idiomas soportados | no disponible (condicionamiento por texto CLIP, sin evaluación multilingüe publicada) |
| Licencia | Stability AI Community License (stable-video-diffusion-community) |
| Formato de pesos | safetensors (dualwm_3view_118k.safetensors, dualwm_exterior_118k.safetensors) |

## Arquitectura y entrenamiento

El backbone es la UNet de SVD condicionada por acción de Ctrl-World, con condicionamiento textual mediante CLIP. La entrada son seis fotogramas de historial y el fotograma actual a 5 Hz, cada vista a 192 x 320 píxeles (latente de 4 x 24 x 40, con las vistas apiladas en altura), junto con acciones de 7 dimensiones por fotograma: pose absoluta del efector final en el marco base del robot (posición y ángulos de Euler) y pinza, escaladas a [-1, 1] según los percentiles 1 y 99 de DROID. La salida son los cuatro fotogramas siguientes (un bloque de 0,8 s) y, por celda latente, las características DINOv2-B/14 de cada fotograma de la ventana con una confianza.

La cabeza DINO es una pirámide de características sobre los cuatro bloques del decodificador de la UNet, con una compuerta de copia en las cámaras exteriores; su estimación se realimenta como 769 canales de entrada por celda durante el muestreo (realimentación de banda amortiguada para sigma en [1, 20]). El entrenamiento parte de los pesos EMA de un modelo Ctrl-World entrenado sobre DROID durante 80.000 pasos desde SVD, y se continúa durante 38.000 pasos más sobre los 72.300 episodios de entrenamiento de DROID: un nodo de 8 GPU H200, lote global 32, AdamW (tasa 1e-5 para la UNet y 1e-4 para la cabeza DINO), bf16, EMA 0,9995, semilla 2234. La función de pérdida combina la pérdida EDM con 0,05 veces una pérdida coseno ponderada por confianza frente a las características DINOv2 de los fotogramas reales decodificados, con dos pasadas por paso, historial DINO de los fotogramas de contexto y dropout de contexto de píxeles. El modelo solo exterior ve una cámara exterior por muestra, elegida al azar.

## Capacidades

- Generación de vídeo futuro condicionado por acciones de robot (4 fotogramas, 0,8 s) a partir de historial de 6 fotogramas más el actual.
- Predicción de características DINOv2-B/14 del futuro en una sola llamada a la red, con estimación de confianza por celda latente.
- Planificación en espacio de características hacia una imagen objetivo (goal-image planning) usando el pronóstico DINO de la primera llamada de denoising.
- Condicionamiento textual mediante codificador CLIP.
- Procesamiento multi-vista: dos cámaras exteriores más cámara de muñeca en el checkpoint de tres vistas; una cámara exterior en el checkpoint exterior.
- Control condicionado por poses del efector final y estado de la pinza (acciones de 7 dimensiones).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento.

## Casos de uso

- Planificación de manipulación hacia un objetivo visual: dado un fotograma objetivo, el modelo pronostica características DINOv2 del futuro y se optimiza la secuencia de acciones para minimizar la distancia en espacio de características, con errores de acción de 1,5 cm (tres vistas) o 2,6 cm (exterior) en tareas de tela.
- Simulación visual de políticas robóticas: generar vídeo de los próximos 0,8 s bajo acciones candidatas para evaluar trayectorias antes de ejecutarlas en el robot real, aprovechando la condición de acción de 7 dimensiones.
- Evaluación offline de políticas en DROID: usar el modelo como entorno predictivo para medir el alcance de objetivos de políticas existentes sobre episodios retenidos de DROID sin necesidad de ejecución física.
- Investigación en world models para robótica: servir como base para experimentos de planificación en espacio latente, comparando la predicción DINO frente a la generación de píxeles con los mismos pesos.
- Generación de datos sintéticos de manipulación: producir secuencias de vídeo condicionadas por acciones para aumentar conjuntos de entrenamiento de políticas en escenarios cercanos a DROID.
- Control asistido en laboratorio: integrar el pronóstico DINO como señal de verificación de objetivos en un bucle de control de un brazo Franka Panda, siempre fuera de entornos críticos de seguridad.
- Análisis de multi-vista: comparar el checkpoint de tres vistas frente al exterior para estudiar el efecto de la cámara de muñeca en la precisión de planificación (1,5 cm frente a 2,6 cm en tela).

## Benchmarks y rendimiento

Resultados publicados en la Tabla 1 del artículo: error de acción E (cm, menor es mejor) de planes en bucle abierto para alcance de objetivos offline sobre DROID.

| Planificador | Tela | Otras tareas | Subtareas (multi-bloque) |
|---|---|---|---|
| DualWM (solo exterior) | 2,6 | 3,7 | 11,1 |
| DualWM (tres vistas) | 1,5 | 2,5 | 12,3 |

No se han publicado en la información disponible resultados de benchmarks estándar de lenguaje o visión (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los checkpoints pesan 12,3 GB en el repositorio y el código carga en bf16 en CUDA, por lo que se requiere una GPU con al menos ~16 GB de VRAM para el UNet y los codificadores auxiliares (SVD autoencoder, CLIP y DINOv2), aunque la cifra exacta no está publicada.
- GPU recomendadas: el entrenamiento se realizó en 8 GPU H200; para inferencia se espera que funcione en GPU de datacenter (A100, H100) y potencialmente en GPU de consumo de gama alta, sin datos confirmados.
- Cabe en GPU de consumo: no disponible (no se documenta).
- Opciones de despliegue: el código oficial (github.com/Jai2500/dualwm) con `build_model` y descarga desde Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DualWM | 1,54 B (UNet + acción + cabeza DINO) | 6 fotogramas de historial + actual, salida de 4 fotogramas | World model de manipulación con planificación DINO | Stability AI Community License | Hugging Face (jaibrdhn/DualWM) y GitHub |
| Ctrl-World | no disponible en la información | no disponible | World model condicionado por acción sobre SVD | no disponible | base del entrenamiento de DualWM |
| Stable Video Diffusion (base) | no disponible en la información | imagen a vídeo | Generación de vídeo | Stability AI Community License | stabilityai/stable-video-diffusion-img2vid |

No se dispone de datos de otros world models comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre DROID (brazo Franka Panda y configuración de cámaras de DROID); las predicciones se degradan fuera de las escenas, el robot y las colocaciones de cámara de DROID.
- Las predicciones empeoran en horizontes largos; el error en subtareas multi-bloque es de 11,1 a 12,3 cm frente a 1,5-3,7 cm en tareas de un bloque.
- Es un artefacto de investigación, no apto para control en entornos críticos de seguridad.
- Licencia Stability AI Community License: existen restricciones de uso comercial que deben consultarse en LICENSE.md y NOTICE antes de cualquier despliegue productivo.
- No se documentan evaluaciones de sesgos, alucinación ni cobertura multilingüe; el condicionamiento textual usa CLIP sin evaluación publicada.
- El modelo solo genera 0,8 s de vídeo por llamada; planificar horizontes mayores requiere encadenar bloques con el consiguiente aumento de error.
- Solo se ha evaluado en episodios retenidos de DROID, en simulación y en un único robot real.

## Enlaces

- Hugging Face: https://huggingface.co/jaibrdhn/DualWM
- Artículo arXiv: https://arxiv.org/abs/2612.29191
- Página del proyecto: https://jaibardhan.com/dualwm/
- Código en GitHub: https://github.com/Jai2500/dualwm
- Modelo base: https://huggingface.co/stabilityai/stable-video-diffusion-img2vid
