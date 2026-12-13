# GleefulWash/pi05_so101_model_5b

## Resumen

model_5b es un modelo de vision-lenguaje-acción (VLA) obtenido por ajuste fino de pi0.5, el modelo de Physical Intelligence, para el brazo robótico SO-101. Lo publica el usuario GleefulWash en Hugging Face y está pensado para controlar un brazo de bajo coste a partir de dos cámaras (muñeca y frontal), la posición de seis articulaciones y una instrucción en lenguaje natural. El modelo predice 50 posiciones futuras de las articulaciones a 30 fps, lo que permite ejecutar políticas de manipulación en bucle cerrado sobre hardware real.

El ajuste se realizó con LeRobot 0.7.0 durante 24.000 pasos (batch de 6, LoRA con r=32) sobre 142 demostraciones del dataset so101_5_objects, partiendo de una versión anterior del mismo autor (model_5). El repositorio contiene el modelo completo fusionado en la raíz (4.143.404.816 parámetros según los safetensors, 9,8 GB) y los adaptadores LoRA de cada checkpoint en `adapters/step_*`.

Su relevancia es práctica: demuestra el flujo completo de ajuste de un VLA de tipo pi0.5 sobre un brazo SO-101 con recursos modestos (LoRA) y publica métricas honestas de generalización. Los resultados son limitados: en 78 demostraciones posteriores con disposiciones nuevas, el error medio de la garra predicha es de 3,3 grados por articulación y la instrucción correcta produce la predicción más cercana al objeto correcto solo el 38 % de las veces (azar: 20 %), lo que indica que a menudo ignora la frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-lenguaje-acción pi0.5 (transformer multimodal con cabecera de acciones; detalles internos no disponibles) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible; entrenado con instrucciones en inglés |
| Licencia | gemma (términos de uso de Gemma) |
| Formato de pesos | safetensors (modelo fusionado y adaptadores LoRA) |

## Arquitectura y entrenamiento

El modelo es un VLA de la familia pi0.5, la arquitectura de Physical Intelligence para control robótico basada en un modelo de visión-lenguaje que emite secuencias de acciones. La entrada son dos cámaras a 640x480 (muñeca y frontal), seis posiciones articulares en grados (garra de 0 a 100) y una frase; la salida son 50 posiciones futuras de las articulaciones a 30 fps. El ajuste se hizo con LeRobot 0.7.0 mediante LoRA de rango 32 sobre el modelo base GleefulWash/pi05_so101_model_5, con 24.000 pasos y batch de 6, sobre 142 demostraciones del dataset GleefulWash/so101_5_objects. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

El modelo se entrenó con cinco frases exactas: "pick up the tape", "pick up the blue box", "pick up the red box", "pick up the blackk box" (con la errata incluida) y "pick up the juice box". La mayoría de las disposiciones del dataset se grabaron con una sola frase, lo que explica el bajo acierto en la selección del objeto por instrucción. El repositorio incluye el modelo completo fusionado en la raíz y los adaptadores LoRA de cada checkpoint en `adapters/step_*`, que requieren los pesos del modelo base y la lista de cámaras y normalización del `config.json` de este repositorio.

## Capacidades

- Control robótico de manipulación: genera 50 posiciones futuras de las articulaciones a 30 fps a partir de dos cámaras, el estado de las articulaciones y una instrucción.
- Seguimiento de instrucciones de agarre limitado a cinco objetos y cinco frases concretas (cinta, caja azul, caja roja, caja negra, caja de zumo).
- Percepción visual multimodal con dos vistas simultáneas (muñeca y frontal) a 640x480.
- Ejecución en bucle cerrado sobre un brazo SO-101 real mediante LeRobot.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes ni modo de pensamiento.
- Capacidades multilingües: no disponibles; las instrucciones de entrenamiento están en inglés.

## Casos de uso

- Recogida de objetos en un SO-101: el modelo recibe la vista frontal y de muñeca y emite la trayectoria de la garra para agarrar uno de los cinco objetos entrenados; es adecuado porque la política está ajustada exactamente a ese brazo y esa mesa.
- Investigación en VLA de bajo coste: sirve como punto de partida para estudiar el ajuste con LoRA de pi0.5 sobre hardware asequible, reutilizando los adaptadores publicados y el flujo de LeRobot 0.7.0.
- Reentrenamiento con demostraciones propias: al estar entrenado con una sola calibración, cámara y conjunto de objetos, es un caso típico de ajuste fino sobre demos nuevas antes de usarlo en otro montaje.
- Evaluación de seguimiento de instrucciones: útil para medir la fidelidad al lenguaje en políticas VLA, dado que el autor publica la tasa de acierto por frase (38 % frente al 20 % de azar).
- Prototipado de automatización de picking en laboratorio: con límites de velocidad y supervisión humana, puede probarse en tareas repetitivas de recogida de cajas sobre una mesa.
- Docencia y demostraciones de robótica: el modelo completo y los adaptadores permiten reproducir el entrenamiento y la inferencia paso a paso en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error medio de la garra predicha (78 demos nuevas, disposiciones no vistas) | 3,3 grados por articulación |
| Acierto de la instrucción correcta frente a las demás | 38 % (azar: 20 %) |
| Pasos de entrenamiento | 24.000 (batch 6, LoRA r=32) |
| Demostraciones de entrenamiento | 142 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 4.143 millones de parámetros en safetensors sin cuantizar, los pesos ocupan aproximadamente 8,3 GB en fp16, a lo que hay que sumar el estado de las cámaras y el búfer de acciones.
- GPU recomendadas: no disponibles; por tamaño, una GPU con 16 GB o más de VRAM debería alojar los pesos en fp16, aunque no se confirma en la información.
- Cabe en GPU de consumo: probablemente en modelos con 16 GB o más (por ejemplo, RTX 4080 o 4090), sin dato confirmado por el autor.
- Opciones de despliegue: LeRobot 0.7.0 mediante `PI05Policy.from_pretrained("GleefulWash/pi05_so101_model_5b")`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la salida está definida a 30 fps, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GleefulWash/pi05_so101_model_5b | 4.143.404.816 | no disponible | 142 demos, 24.000 pasos, LoRA r=32 | gemma | Hugging Face |
| GleefulWash/pi05_so101_model_5 (base) | no disponible | no disponible | versión anterior del mismo autor | gemma | Hugging Face |
| SiddharthMaramreddy/pi05_so101_box_tray | no disponible | no disponible | ajuste de pi0.5 para SO-101 con cajas y bandeja | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | modelo base de Physical Intelligence | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para un único brazo, con su calibración, posiciones de cámara, mesa y objetos; se espera que necesite ajuste fino con demostraciones propias para funcionar en otro montaje.
- El modelo a menudo ignora la instrucción: la frase correcta solo produce la predicción más cercana al objeto correcto el 38 % de las veces, y la mayoría de las disposiciones de entrenamiento se grabaron con una sola frase.
- Solo reconoce cinco frases exactas, incluida la errata "pick up the blackk box"; cualquier variación no está cubierta.
- Riesgo de alucinación y de acciones erróneas en el mundo físico: el autor recomienda limitar la velocidad y mantener una mano cerca del botón de parada al ejecutarlo en un brazo real.
- Licencia gemma: se aplican los términos de uso de Gemma, que imponen restricciones al uso comercial; conviene revisarlos antes de desplegarlo en producción.
- No se documentan sesgos, limitaciones de contexto ni idiomas soportados más allá del inglés de las instrucciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GleefulWash/pi05_so101_model_5b
- Modelo base: https://huggingface.co/GleefulWash/pi05_so101_model_5
- Dataset de entrenamiento: https://huggingface.co/datasets/GleefulWash/so101_5_objects
- Modelo antecesor del ajuste: https://huggingface.co/SiddharthMaramreddy/pi05_so101_box_tray
- Modelo base original de Physical Intelligence: https://huggingface.co/lerobot/pi05_base
