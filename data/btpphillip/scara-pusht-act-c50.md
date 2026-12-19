# btpphillip/scara-pusht-act-c50

## Resumen

scara-pusht-act-c50 es un modelo de política robótica basado en ACT (Action Chunking Transformer) entrenado con la librería LeRobot para la tarea Push-T sobre un brazo SCARA de dos ejes. Lo publica el usuario btpphillip en Hugging Face con licencia MIT y un total de 51.609.218 parámetros. El modelo consume observaciones de imagen (cámara cenital a 640x360 y 15 fps) junto con el estado del efector (coordenadas x, y del pusher en milímetros en el marco del brazo) y produce acciones de control para el brazo.

El interés de esta ficha es limitado pero instructivo: se trata de un checkpoint experimental de robótica de bajo coste, entrenado sobre hardware propio (motores paso a paso NEMA17 con placas step_servo basadas en RP2040 + TMC2209 + MT6701 que emulan servos seriales Feetech STS3215) y detenido de forma temprana. El propio autor advierte que nunca se probó adecuadamente sobre el brazo físico y que se conserva únicamente como registro. No es un modelo de lenguaje ni tiene capacidades de generación de texto, razonamiento o código.

Con 58 episodios de entrenamiento, 40.000 pasos y chunk de acción de 50 pasos, el modelo sirve como ejemplo reproducible de un pipeline LeRobot completo para manipulación robótica de dos grados de libertad, pero no debe considerarse listo para producción ni para evaluación de rendimiento seria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) |
| Parametros totales | 51.609.218 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de política por chunk de 50 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer de chunking de acciones que, a partir de observaciones visuales y del estado propioceptivo, predice una secuencia de acciones futuras (chunk de 50 pasos en este caso) en lugar de una única acción. La entrada visual es una imagen cenital de 640x360 capturada a 15 fps mediante un iPhone con Camo; el estado y la acción son la posición x, y del pusher en milímetros en el marco del brazo. El entrenamiento se realizó con LeRobot sobre un SCARA de dos ejes con motores paso a paso NEMA17 (direct-drive/geared), cada uno con una placa step_servo (RP2040 + TMC2209 + MT6701) que emula un servo serial Feetech STS3215, de modo que LeRobot lo controla con su código estándar de bus Feetech.

El checkpoint corresponde a la ejecución `act_pusht150_c50_aug_2026-12-01`, paso 040000, con 58 episodios y aumento de imagen (image augmentation). El autor indica que el entrenamiento se detuvo antes de tiempo y que nunca se probó correctamente sobre el brazo. No se dispone de información sobre número de tokens (no aplica), composición del dataset más allá de los 58 episodios, ni sobre uso de RLHF/DPO (no aplica a un modelo de política). La innovación técnica relevante es el uso de placas step_servo que traducen el protocolo Feetech a motores paso a paso, lo que permite reutilizar el stack de LeRobot sin modificar el código de bus.

## Capacidades

- Control robótico de manipulación para la tarea Push-T sobre un SCARA de dos ejes.
- Predicción de chunks de acción de 50 pasos a partir de observaciones visuales y estado del efector.
- Consumo de imágenes cenitales de 640x360 a 15 fps.
- Entrada de estado/acción en coordenadas x, y en milímetros (marco del brazo).
- Integración nativa con la librería LeRobot y su pipeline de entrenamiento e inferencia.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos LeRobot: el checkpoint permite reproducir el pipeline de entrenamiento ACT con chunk 50 y aumento de imagen sobre Push-T, útil para validar configuraciones antes de entrenar modelos propios.
- Prototipado de hardware de bajo coste: sirve como referencia para montar un SCARA con motores paso a paso NEMA17 y placas step_servo que emulan servos Feetech STS3215, verificando que el bus serial de LeRobot funciona con esa emulación.
- Docencia e investigación en robótica de manipulación: ejemplo concreto de un modelo de política entrenado con 58 episodios y 40.000 pasos, útil para ilustrar el flujo observación-acción con chunking en un entorno controlado.
- Base para fine-tuning en tareas Push-T: al estar en formato safetensors y licencia MIT, puede reutilizarse como inicialización para nuevos entrenamientos con más episodios o distinta configuración de cámara.
- Evaluación de aumentación de imagen: el sufijo `aug` del run permite comparar el efecto del aumento de imagen frente a entrenamientos sin él en la misma tarea.
- Integración en pipelines de simulación o banco de pruebas: puede cargarse en LeRobot para inferencia offline sobre grabaciones, sin necesidad de hardware físico, dado que el autor no lo validó sobre el brazo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo se detuvo antes de tiempo y que nunca se probó correctamente sobre el brazo, por lo que no existen métricas de éxito en la tarea Push-T.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,6 M de parámetros y pesos en safetensors (repo de 0,2 GB), la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente, incluidas RTX 3060, RTX 4090 o superiores, así como A100/H100 si se integra en un pipeline mayor.
- Cabe en GPU consumer: sí, por el tamaño del modelo (51,6 M de parámetros).
- Opciones de despliegue: librería LeRobot (carga nativa del checkpoint); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scara-pusht-act-c50 | 51,6 M | no aplica (chunk de 50 pasos) | Push-T en SCARA de 2 ejes | MIT | Hugging Face (btpphillip) |
| Otros checkpoints ACT de LeRobot | no disponible | no aplica | Manipulación robótica | según checkpoint | Hugging Face (librería lerobot) |
| Políticas Diffusion Policy | no disponible | no aplica | Manipulación robótica | según implementación | Repositorios de investigación |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas concretas; la comparación se limita a categorías generales de políticas robóticas de la misma familia (ACT y Diffusion Policy).

## Limitaciones y advertencias

- El autor advierte que el entrenamiento se detuvo antes de tiempo y que el modelo nunca se probó correctamente sobre el brazo físico; se conserva solo como registro.
- No hay métricas de éxito ni evaluación en la tarea Push-T, por lo que no debe asumirse ningún nivel de rendimiento.
- Entrenado con solo 58 episodios, lo que limita la generalización y la robustez ante variaciones de iluminación, posición inicial o fricción.
- Depende de una configuración de cámara muy específica (iPhone cenital con Camo a 640x360 y 15 fps); cambios en la cámara o en la resolución invalidan la política.
- El espacio de estado/acción está restringido a coordenadas x, y en milímetros en el marco del brazo; no cubre orientación ni fuerza.
- Sesgos conocidos: no disponibles; al ser un modelo de política sobre un entorno concreto, el sesgo relevante es la sobreajuste al setup de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones fuera de distribución ante observaciones no vistas.
- Restricciones de licencia: MIT, permite uso comercial y modificación con atribución; no obstante, el estado experimental del checkpoint desaconseja su uso en producción.
- Caveat importante para producción: no usar sin reentrenamiento y validación sobre el hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/btpphillip/scara-pusht-act-c50
- LeRobot (librería): no se proporciona enlace en la información disponible
- Paper de ACT (Action Chunking Transformer): no se proporciona enlace en la información disponible
- Repositorio del autor o demo: no disponible
