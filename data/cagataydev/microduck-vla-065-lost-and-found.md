# cagataydev/microduck-vla-065-lost-and-found

## Resumen

MicroDuck VLA 065 "Lost and Found" es un modelo de visión-lenguaje-acción (VLA) de muy pequeña escala desarrollado por el usuario cagataydev, entrenado desde cero mediante imitación supervisada para controlar un robot simulado MicroDuck en MuJoCo. Su tarea es concreta: aproximarse a un marcador de color nombrado en inglés si es visible y permanecer quieto en caso contrario, emitiendo un waypoint planar y una confianza de movimiento a 10 Hz que un controlador externo (la marcha VelStand congelada de Pollen Robotics) convierte en comandos a 50 Hz.

El modelo es un experimento de investigación en simulación, no un sistema listo para producción. Recibe únicamente una imagen RGB cenital sintética de 48 × 48 píxeles y una instrucción tokenizada de vocabulario restringido, y produce un desplazamiento y un umbral de movimiento de 0,60. Con aproximadamente 25.028 parámetros según los metadatos del Hub (20.420 parámetros en el modelo descrito en la model card), es un caso de estudio sobre controladores ligeros entrenados con datos generados, no una alternativa a los VLA de gran escala.

Su relevancia actual es metodológica: demuestra que un controlador de decenas de miles de parámetros, entrenado con 192.000 ejemplos sintéticos en 2.000 pasos sobre una NVIDIA A10G, puede alcanzar 32/32 aciertos en simulación en su tarea acotada, y publica análisis de sensibilidad a entradas, iluminación y oclusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder convolucional (máscaras por color) + GRU para la instrucción, con cabeza de waypoint y confianza de movimiento |
| Parametros totales | 25.028 según metadatos del Hub; 20.420 según la model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (instrucciones de gramática inglesa restringida, sin ventana de contexto documentada) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT para el código y los pesos originales; el simulador incluido incorpora geometría de Pollen Robotics bajo CC BY-NC-SA 4.0 (no comercial) |
| Formato de pesos | safetensors (PyTorch); el repositorio incluye además scripts Python, JSON de pruebas y vídeo de replay |

## Arquitectura y entrenamiento

La política es una red pequeña entrenada desde cero con imitación supervisada y objetivos auxiliares de máscara y lenguaje. Un encoder convolucional aprende una máscara para cada color presente en la escena; un GRU procesa la instrucción tokenizada, selecciona una característica visual y predice un offset planar junto con un permiso de movimiento (umbral 0,60). La entrada es una imagen RGB cenital de 48 × 48 píxeles que cubre un cuadrado de 1,8 m alrededor del robot, alineada con los ejes del mundo, con el robot enmascarado; el generador de escenas produce cuatro discos de color en el suelo (tres en Lost and Found).

El entrenamiento generó 192.000 ejemplos en 2.000 pasos sobre una NVIDIA A10G, con validación que seleccionó el paso 2.000. La salida es un waypoint de alto nivel que requiere el controlador acompañante: el host solicita un waypoint a 10 Hz, convierte el desplazamiento en velocidad y guiñada según el rumbo del robot y acciona VelStand a 50 Hz, mientras MuJoCo integra a 200 Hz. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generación de waypoints planares y decisión binaria de movimiento a partir de imagen RGB cenital e instrucción en inglés.
- Comprensión de instrucciones de una gramática inglesa muy restringida (verbos y nombres de color del conjunto sintético).
- Discriminación de marcadores de color (cuatro colores sintéticos; tres en esta variante).
- Condición de "hold": emite cero comandos de marcha cuando el marcador no es visible.
- Análisis publicado de sensibilidad: pruebas con imágenes desplazadas, prompts desplazados, cambios de brillo y oclusión parcial.
- No soporta tool calling, function calling, agentes multi-paso, visión natural, audio, habla ni captura de cámara en vivo.

## Casos de uso

- Investigación en imitación sintética: servir como línea base reproducible para estudiar cuánto puede aprender una política de ~20.000 parámetros con datos generados, ejecutando `vla_eval.py` y `vla_stress.py` en un entorno Python 3.12 limpio.
- Estudio de robustez de entradas: usar los conjuntos de 1.536 ejemplos no vistos con imágenes o prompts desplazados para medir la dependencia real de cada modalidad (pasa de 1.536 a 88 con imágenes desplazadas y a 383 con prompts desplazados).
- Evaluación de corrección de exposición: aplicar `vla_exposure.py` (duplica la intensidad del recorte cuando la mediana cae por debajo de 0,15) para comparar el rendimiento con iluminación original (1.535 aciertos) frente a media luminosidad (467 sin corrección, 1.535 con corrección).
- Docencia y divulgación de VLA: el vídeo de replay con vista del robot simulado y recorte RGB sintético sirve para explicar el pipeline completo imagen-instricción-waypoint-marcha sin necesidad de hardware.
- Pruebas de oclusión: la franja vertical de seis píxeles permite validar el comportamiento ante obstrucción parcial (1.393 aciertos de 1.536) antes de plantear experimentos con escenas más complejas.
- Integración con la marcha VelStand: como dependencia del host que convierte desplazamientos en comandos a 50 Hz, es un ejemplo funcional de separación entre política de alto nivel y controlador de bajo nivel congelado.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Simulación completa | 32/32 (16 de aproximación, 16 de hold) |
| Distancia final media en aproximación | 4,6 cm (límite de éxito: 8,5 cm) |
| Deriva máxima en hold | 0,1 cm (límite: 2 cm) |
| Ejemplos no vistos, entrada original | 1.536/1.536, 0 movimientos falsos |
| Imágenes desplazadas una posición | 88/1.536, 307 movimientos falsos |
| Prompts desplazados una posición | 383/1.536, 296 movimientos falsos |
| Iluminación original | 1.535/1.536 |
| Media luminosidad (sin/con corrección) | 467 / 1.535 |
| Brillo 40–80 % (sin/con corrección) | 894 / 1.491 |
| Franja central de oclusión | 1.393/1.536 |

Criterios de éxito: aproximación a menos de 8,5 cm del objetivo; hold con cero comandos de marcha y deriva inferior a 2 cm; en ambos casos el eje superior del tronco debe mantenerse por encima de 0,75. No hay pruebas en hardware físico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene ~20.000–25.000 parámetros y procesa imágenes de 48 × 48 píxeles.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el entrenamiento se realizó en una NVIDIA A10G (192.000 ejemplos en 2.000 pasos).
- Cabe en cualquier GPU consumer, e incluso en CPU para inferencia.
- Opciones de despliegue: scripts PyTorch incluidos (`vla_eval.py`, `vla_stress.py`, `vla_policy.py`); el cargador ONNX estándar del dashboard no es compatible con este formato de entrada. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles de forma explícita; el host opera a 10 Hz para waypoints, la marcha a 50 Hz y MuJoCo a 200 Hz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck VLA 065 (este) | ~25.028 (metadatos) / 20.420 (card) | No disponible | Waypoint planar + hold en simulación | MIT (pesos); simulador con componente CC BY-NC-SA 4.0 | Hugging Face |
| Políticas MicroDuck de Pollen Robotics (VelStand) | No disponible | No disponible | Marcha de bajo nivel del robot MicroDuck | No disponible en la información | Hugging Face (dependencia externa) |
| Otros modelos de la colección MicroDuck VLA | No disponible | No disponible | Variantes del mismo experimento | No disponible en la información | Colección de Hugging Face |

No se dispone de datos de benchmarks comparativos con otros VLA de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre una gramática inglesa pequeña y cuatro colores sintéticos; fuera de ese vocabulario el comportamiento no está garantizado.
- Las entradas provienen de marcadores de suelo proyectados; no hay cámara en vivo, captura de voz, agarre, evitación de obstáculos ni calibración a una arena real.
- No hay validación en robot físico; el autor recomienda explícitamente mantener el experimento en simulación.
- Requiere una vista cenital calibrada con el robot enmascarado y el controlador acompañante; el cargador ONNX estándar del dashboard no es compatible.
- La corrección de exposición asume la paleta sintética del suelo; no es una solución general para iluminación real.
- Dependencia de licencia: aunque los pesos y el código original son MIT, el simulador incluido contiene geometría de Pollen Robotics bajo CC BY-NC-SA 4.0, con restricción no comercial; la marcha VelStand es una dependencia separada.
- Riesgo de alucinación no evaluado en el sentido habitual de modelos generativos; el riesgo relevante es emitir movimientos falsos cuando las entradas están desplazadas (hasta 307 sobre 1.536 en la prueba de imágenes desplazadas).
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Políticas MicroDuck de Pollen Robotics (VelStand): https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio de geometría del robot MicroDuck: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Vídeo de replay: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/resolve/main/replay.mp4
- Pesos: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/resolve/main/model.safetensors
- Pruebas completas: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/trials.json
- Pruebas de estrés: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/stress.json
- Métricas de entrenamiento: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/metrics.json
- Scripts de política, entrenamiento y evaluación: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/vla_policy.py, https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/vla_train.py, https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/vla_eval.py, https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/vla_stress.py, https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/vla_exposure.py
- Créditos de componentes: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/licenses/README.md
- Sumas de verificación: https://huggingface.co/cagataydev/microduck-vla-065-lost-and-found/blob/main/SHA256SUMS
