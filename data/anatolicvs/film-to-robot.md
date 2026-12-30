# anatolicvs/film-to-robot

## Resumen

Film to robot es un paquete de artefactos publicados en Hugging Face por el usuario anatolicvs que acompaña a un cuaderno (notebook) de un flujo real2sim: a partir de un vídeo grabado con un móvil se reconstruyen gaussianas 3D con 3DGRUT-ArtiFixer, se traslada la escena a MuJoCo junto con un robot y se permite interactuar con el entorno y dar órdenes en lenguaje natural al brazo robótico. El repositorio no contiene un modelo de lenguaje generativo propio, sino el conjunto de pesos y utilidades necesarios para reproducir el experimento: una red de control del brazo (`arm.safetensors`), adaptadores LoRA para Qwen3-VL-4B que interpretan órdenes (`orders.safetensors`), un inpainting LaMa y la escena del robot Stanford TidyBot.

El interés es relevante ahora porque muestra un pipeline completo de real2sim2real de código abierto en el que un sistema de imitación aprende tareas de manipulación a partir de una sola grabación de móvil, con resultados medidos en simulación: 96 de 100 tareas nuevas resueltas en la mesa del vídeo, 200 de 200 tras el entrenamiento frente a 2 de 200 sin él, y 83 de 84 órdenes sencillas comprendidas.

El tamaño del repositorio es de 0,4 GB, la licencia es mixta (`mixed-open-licenses`) y la librería declarada es PyTorch. No se especifican idiomas ni parámetros totales de un modelo base: los componentes son redes específicas (controlador de brazo de 573.520 parámetros, LoRA sobre Qwen3-VL-4B, LaMa).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto de componentes: red de control para brazo robótico (política de imitación, safetensors), adaptadores LoRA sobre Qwen3-VL-4B, red de inpainting LaMa, reconstrucción 3D con Gaussian Splatting (3DGRUT-ArtiFixer) y simulación en MuJoCo |
| Parametros totales | No disponible como modelo único; `arm.safetensors` contiene 573.520 parámetros; LoRA sobre Qwen3-VL-4B (tamaño del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende de Qwen3-VL-4B en la parte de órdenes; no especificado para el controlador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta (`mixed-open-licenses`): Apache-2.0 para pesos propios (`arm*.safetensors`, `orders.safetensors`, `lama.safetensors`), MIT para `film.mp4` (WildRGB-D), MIT/BSD para el robot, y restricciones de NVIDIA para pesos de ArtiFixer (solo investigación y evaluación) |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

El sistema se compone de varias piezas. Por un lado, la red `arm.safetensors` es una política de imitación que controla el brazo del robot Stanford TidyBot en MuJoCo; la model card indica que se entrenaron dos variantes adicionales (`arm_15_to_95cm.safetensors` y `arm_without_mistakes.safetensors`), usadas solo por los programas de test. Por otro lado, `orders.safetensors` contiene adaptadores LoRA para Qwen3-VL-4B entrenados con 2.453 lecciones generadas por Qwen3-VL-8B, de modo que el modelo de lenguaje interprete órdenes más complejas; el script `programs/teach_orders.py` permite volver a entrenarlos. Complementariamente, `lama.py`/`lama.safetensors` implementa LaMa en unas 60 líneas de PyTorch para rellenar huecos en imágenes, y la reconstrucción 3D con gaussianas se realiza con 3DGRUT-ArtiFixer a partir de un vídeo de móvil de 14 segundos con siete objetos.

El entrenamiento de la política de brazo se evalúa en simulación: antes de las lecciones en esa mesa resolvía 2 de 200 tareas y después 200 de 200. Para la comprensión de órdenes, el LoRA se evalúa con 83 aciertos de 84 en órdenes sencillas y 121 de 160 en órdenes más difíciles como "swap the two cups". No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO; no consta ninguna innovación técnica adicional más allá del pipeline real2sim con gaussianas y el ajuste LoRA del modelo de visión-lenguaje.

## Capacidades

- Reconstrucción 3D de una escena de mesa a partir de un vídeo de móvil mediante Gaussian Splatting (3DGRUT-ArtiFixer).
- Simulación física de la escena reconstruida en MuJoCo con el robot Stanford TidyBot.
- Control robótico de brazo para tareas de manipulación (agarrar, mover objetos) mediante la red de imitación.
- Comprensión de órdenes en lenguaje natural sencillas ("put the glass in the corner") y compuestas ("swap the two cups") gracias al LoRA sobre Qwen3-VL-4B.
- Interacción en una ventana en vivo: el usuario puede pasearse por la escena, empujar objetos con el ratón y escribir órdenes al robot.
- Relleno de huecos en imágenes con LaMa para completar zonas no observadas por la cámara.
- Evaluación cuantitativa del rendimiento de la política mediante programas de test incluidos en `programs/`.
- No constan capacidades de generación de texto autónoma, tool calling ni agentes generales fuera del flujo descrito.

## Casos de uso

- Prototipado rápido de robótica de manipulación: grabar una mesa con objetos cotidianos y entrenar una política de agarre en MuJoCo sin disponer de un entorno físico instrumentado, gracias a la reconstrucción con gaussianas y al controlador `arm.safetensors`.
- Evaluación de políticas de imitación en escenas reales reconstruidas: comparar el rendimiento antes y después de entrenar con la variante `arm_without_mistakes.safetensors` y medir aciertos sobre 200 tareas.
- Investigación en real2sim2real: usar el flujo completo (3DGRUT-ArtiFixer -> MuJoCo -> política) para estudiar la transferencia del simulador a robots reales, sabiendo que todos los resultados publicados son en simulación.
- Asistentes de órdenes para robots de mesa: integrar el LoRA `orders.safetensors` sobre Qwen3-VL-4B para interpretar instrucciones del tipo "put the glass in the corner" o "swap the two cups" en aplicaciones domésticas o de laboratorio.
- Docencia y demostraciones interactivas: ejecutar `demo.ipynb` en Colab con GPU A100 para mostrar a estudiantes cómo un vídeo de móvil se convierte en una escena física simulada e interactiva.
- Desarrollo de agentes de manipulación con órdenes compuestas: emplear las 2.453 lecciones de `orders.safetensors` como base para adaptar el modelo de visión-lenguaje a otras tareas de razonamiento espacial con objetos.
- Reconstrucción y visualización de escenas de cocina o mesa: reutilizar `kitchen.safetensors` y los vídeos auxiliares (`film_can.mp4`, `film_glass.mp4`, `film_pear.mp4`) para estudiar reconstrucción y segmentación de objetos.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Tareas nuevas en la mesa del vídeo | 96 de 100 resueltas (objeto movido previamente en cada tarea) |
| Generalización a otras mesas | En 11 de 16 vídeos adicionales, más de 90 de 100 tareas resueltas; en 2 de ellos la mano no pudo sujetar nada |
| Aprendizaje de la política en la mesa | 2 de 200 tareas antes de las lecciones; 200 de 200 después |
| Comprensión de órdenes | 83 de 84 órdenes sencillas; 121 de 160 órdenes difíciles ("swap the two cups") |
| Calidad de imagen (PSNR, 8 fotos no vistas) | 28,4 dB para la habitación; entre 23,1 y 29,4 dB para los objetos |

Todos los resultados proceden de simulación; ningún robot real fue movido.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el cuaderno requiere en Colab la GPU A100 con High-RAM, lo que sugiere que el pipeline completo (gaussianas + MuJoCo + Qwen3-VL-4B con LoRA) necesita memoria de gama alta.
- GPU recomendadas: NVIDIA A100 (opción High-RAM indicada para Colab). No se especifican otras GPU.
- ¿Cabe en GPU de consumo? No consta; el flujo completo probablemente no cabe en una GPU de consumo por la combinación de Qwen3-VL-4B y el entrenamiento de gaussianas, pero no hay datos publicados.
- Opciones de despliegue: el flujo se ejecuta como cuaderno `demo.ipynb` del repositorio `real2sim2real`; MuJoCo como motor de simulación; PyTorch como framework. No consta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la ventana en vivo muestra la imagen a 4 veces la velocidad real mientras el robot trabaja.

## Comparativa con modelos similares

| Modelo / flujo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Film to robot (anatolicvs) | Pipeline real2sim2real (política de brazo + LoRA Qwen3-VL-4B + LaMa + MuJoCo) | 573.520 en `arm.safetensors`; LoRA sobre Qwen3-VL-4B de tamaño no disponible | No disponible | Mixta (Apache-2.0, MIT, BSD, restricciones NVIDIA) | Hugging Face, 0 descargas, 0 likes |
| Qwen3-VL-4B-Instruct | Modelo de visión-lenguaje | 4B | No disponible en esta ficha | Apache-2.0 | Hugging Face (Qwen) |
| 3DGRUT-ArtiFixer | Reconstrucción 3D con gaussianas | No disponible | No disponible | Restricciones NVIDIA (investigación y evaluación) | GitHub nv-tlabs / Hugging Face nvidia |
| LaMa (Suvorov et al.) | Inpainting de imágenes | No disponible | No disponible | Apache-2.0 | GitHub advimman/lama |

No se dispone de otros pipelines real2sim2real comparables en la información proporcionada.

## Limitaciones y advertencias

- El robot solo conoce los objetos presentes en el vídeo y en la pose en que aparecían; si un objeto ha volcado, en general no lo encuentra.
- El agarre depende solo de la fricción; la fricción y los pesos son estimaciones.
- Cada objeto se modela como un cuerpo sólido, de modo que una taza es sólida por dentro.
- Las zonas que la cámara no observó se rellenan con dos redes (inpainting), por lo que la geometría allí es inventada.
- Todos los resultados publicados proceden de simulación; no se ha validado con un robot real.
- El uso de pesos de ArtiFixer está restringido por NVIDIA a investigación y evaluación; las imágenes `live_window.webp` e `invented.jpg` muestran zonas pintadas con esa herramienta y deben tratarse con esa restricción.
- La licencia del conjunto es mixta (`mixed-open-licenses`), con componentes Apache-2.0, MIT y BSD; es necesario revisar la sección "Licences" del README antes de uso comercial.
- No hay información sobre sesgos, idiomas soportados ni cuantizaciones disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/film-to-robot
- Cuaderno y repositorio real2sim2real: https://github.com/anatolicvs/intelligentmachinevision/tree/main/real2sim2real
- 3DGRUT-ArtiFixer: https://github.com/nv-tlabs/3DGRUT-ArtiFixer
- ArtiFixer (NVIDIA): https://huggingface.co/nvidia/ArtiFixer
- MuJoCo: https://github.com/google-deepmind/mujoco
- LaMa: https://github.com/advimman/lama
- Qwen3-VL-4B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Licencias detalladas: https://huggingface.co/anatolicvs/film-to-robot/blob/main/README.md#licences
