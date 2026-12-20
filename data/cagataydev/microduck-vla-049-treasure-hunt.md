# cagataydev/microduck-vla-049-treasure-hunt

## Resumen

MicroDuck VLA 049 (Treasure Hunt) es una política de visión-lenguaje-acción (VLA) experimental desarrollada por el usuario cagataydev, entrenada desde cero mediante imitación supervisada para controlar un robot simulado MicroDuck en tareas de navegación de punto a punto. El modelo recibe una imagen cenital RGB de 48 × 48 píxeles y una instrucción en inglés (por ejemplo, "Stop above the red disc") y predice un waypoint planar junto con una confianza de movimiento, que el controlador anfitrión traduce en comandos para la marcha VelStand congelada.

Se trata de un modelo muy pequeño (unos 20.420 parámetros según la model card, aunque los metadatos del Hub reportan 25.028), compuesto por un codificador convolucional que aprende máscaras por color y una GRU que procesa la instrucción, selecciona la característica visual y emite el desplazamiento. Su relevancia es metodológica: demuestra que un controlador mínimo entrenado con 192.000 ejemplos sintéticos generados en 2.000 pasos sobre una NVIDIA A10G puede resolver con fiabilidad una tarea acotada de navegación en simulación (32/32 ensayos superados, distancia final media de 4,2 cm).

El alcance está deliberadamente restringido: gramática inglesa mínima, cuatro colores sintéticos, vista cenital calibrada con el robot enmascarado y sin validación en hardware real. Es un experimento de investigación en simulación, no un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Codificador convolucional (máscaras por color) + GRU para instrucción y selección de característica visual; salida de waypoint planar y confianza de movimiento |
| Parámetros totales | 20.420 (model card); 25.028 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: imagen 48 × 48 RGB + instrucción tokenizada de gramática restringida) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (gramática mínima restringida) |
| Licencia | MIT (código y pesos originales); el simulador incluido arrastra CC BY-NC-SA 4.0 por la geometría del robot Pollen Robotics |
| Formato de pesos | safetensors (librería PyTorch) |

## Arquitectura y entrenamiento

El modelo es una política VLA de alta nivel: solo píxeles RGB y texto tokenizado llegan a la red. Un codificador convolucional aprende una máscara para cada color del suelo; una GRU lee la instrucción, selecciona la característica visual correspondiente y predice un offset planar más una probabilidad de permiso de movimiento (umbral de 0,60). El host convierte el desplazamiento predicho en velocidad y guiñada usando el rumbo del robot y acciona la marcha VelStand congelada a 50 Hz; el simulador MuJoCo integra a 200 Hz y el host solicita waypoints a 10 Hz.

El entrenamiento es imitación supervisada desde cero con objetivos auxiliares de máscara y lenguaje. El generador de escenas produce cuatro discos de colores en el suelo (tres en la variante Lost and Found) y una imagen cenital de 48 × 48 que cubre un cuadrado de 1,8 m alrededor del robot, alineada con los ejes del mundo. Se generaron 192.000 ejemplos de entrenamiento en 2.000 pasos sobre una NVIDIA A10G; la validación seleccionó el paso 1.600. No se documenta RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Predicción de waypoint planar (desplazamiento) a partir de imagen cenital RGB y una instrucción corta en inglés.
- Decisión binaria de movimiento (moverse o quedarse quieto) con umbral de confianza de 0,60.
- Comprensión de instrucciones con verbos y sustantivos de un vocabulario restringido ("above", "below", "left", "right", colores de disco).
- Segmentación implícita por color mediante máscaras aprendidas en el codificador convolucional.
- Integración con el controlador VelStand congelado para la locomoción del robot simulado.
- No soporta tool calling, function calling, agentes multi-paso, visión general, audio ni razonamiento libre.

## Casos de uso

- Investigación en imitación sintética: sirve como banco de pruebas reproducible para estudiar cómo un controlador mínimo aprende a mapear instrucciones a waypoints, con scripts de evaluación y estrés incluidos en el repositorio.
- Navegación de punto a punto en simulación MuJoCo: el modelo se integra con el robot MicroDuck simulado y la marcha VelStand para ejecutar tareas de "acércate y detente" sobre marcadores de color en un área de 1,8 m.
- Estudio de robustez ante iluminación y oclusión: el repositorio incluye pruebas con brillo reducido y franjas de oclusión, útiles para analizar sensibilidad de políticas VLA pequeñas.
- Evaluación de dependencia multimodal: los experimentos de emparejamiento cruzado (imágenes desplazadas frente a prompts desplazados) permiten medir cuánto pesa cada modalidad en la decisión final.
- Docencia y divulgación: por su tamaño (decenas de miles de parámetros) y su código abierto, es un ejemplo manejable para explicar pipelines VLA completos desde la generación de datos hasta la evaluación.
- Prototipado de controladores jerárquicos: el esquema "política de alto nivel + marcha congelada" se puede reutilizar como plantilla para otras tareas de navegación en simulación antes de escalar a modelos mayores.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Ensayos de simulación (approach) | 32/32 superados |
| Ensayos de hold | 0 (no se realizaron) |
| Distancia final media en approach | 4,2 cm |
| Ejemplos sintéticos no vistos (emparejamiento original) | 1.536/1.536 |
| Imágenes desplazadas una posición | 6/1.536 |
| Prompts desplazados una posición | 95/1.536 |
| Iluminación original (con corrección opcional) | 1.536/1.536 |
| Media luminosidad (sin/con corrección) | 202/1.536 · 1.536/1.536 |
| Brillo 40–80 % (sin/con corrección) | 906/1.536 · 1.515/1.536 |
| Franja central de oclusión | 1.329/1.536 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas de la tarea Treasure Hunt.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo tiene decenas de miles de parámetros y una entrada de 48 × 48 píxeles.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una NVIDIA A10G.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: PyTorch (librería declarada); el repositorio incluye scripts `vla_eval.py` y `vla_stress.py` con Python 3.12. La model card advierte que el cargador ONNX estándar del dashboard espera un formato de entrada distinto.
- Latencia y throughput: no disponibles; el host solicita waypoints a 10 Hz y el simulador integra a 200 Hz, pero no se reportan tiempos de inferencia del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MicroDuck VLA 049 (Treasure Hunt) | ~20.420 | Imagen 48 × 48 + instrucción restringida | Navegación a waypoint en simulación | MIT (pesos); simulador CC BY-NC-SA 4.0 | Hugging Face |
| Políticas VelStand de Pollen Robotics | No disponible | No disponible | Marcha del robot MicroDuck | No disponible | Hugging Face (pollen-robotics/microduck-policies) |
| Otros modelos de la colección MicroDuck VLA | No disponible | No disponible | Tareas VLA en simulación | No disponible | Colección en Hugging Face |

No se dispone de datos suficientes para comparar con políticas VLA de mayor escala (por ejemplo, familias tipo RT-2 u OpenVLA); la información proporcionada no incluye sus métricas ni una comparación directa.

## Limitaciones y advertencias

- Alcance muy restringido: solo gramática inglesa mínima y cuatro colores sintéticos; fuera de ese dominio el comportamiento no está garantizado.
- Entradas sintéticas: requiere una vista cenital calibrada con el robot enmascarado y marcadores proyectados en el suelo; no hay cámara en vivo, captura de voz, agarre, evitación de obstáculos ni calibración a una arena real.
- Sin validación en hardware: todos los resultados son de simulación; la model card recomienda explícitamente mantener el experimento en simulación.
- Dependencia de un controlador externo: el modelo solo emite waypoints de alto nivel y necesita la marcha VelStand congelada; no es autónomo.
- Sensibilidad a la iluminación: sin la corrección opcional de exposición, el rendimiento cae drásticamente con media luminosidad (202/1.536). La corrección asume la paleta sintética del suelo.
- Sensibilidad a la oclusión: una franja vertical de seis píxeles reduce los aciertos a 1.329/1.536.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero sí existe riesgo de predicciones de movimiento erróneas fuera de distribución; el umbral de 0,60 mitiga parcialmente los falsos movimientos (0 reportados en las pruebas).
- Restricciones de licencia: los pesos y el código original son MIT, pero el simulador incluido contiene geometría de Pollen Robotics bajo CC BY-NC-SA 4.0 con restricción no comercial; el uso comercial del paquete completo requiere revisar los créditos de componentes.
- Formato de entrada incompatible con el cargador ONNX estándar del dashboard, según advierte la model card.

## Enlaces

- Hugging Face: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt
- Colección MicroDuck VLA: https://huggingface.co/collections/cagataydev/microduck-vla-6b25d25d4f572e3dc34f0d03
- Políticas VelStand (Pollen Robotics): https://huggingface.co/pollen-robotics/microduck-policies
- Repositorio MicroDuck RL de Pollen Robotics: https://github.com/pollen-robotics/microduck_rl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Replay de vídeo: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt/resolve/main/replay.mp4
- Pesos: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt/resolve/main/model.safetensors
- Ensayos: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt/resolve/main/trials.json
- Pruebas de estrés: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt/resolve/main/stress.json
- Métricas de entrenamiento: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt/resolve/main/metrics.json
- Checksums: https://huggingface.co/cagataydev/microduck-vla-049-treasure-hunt/resolve/main/SHA256SUMS
