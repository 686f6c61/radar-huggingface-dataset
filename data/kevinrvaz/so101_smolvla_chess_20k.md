# kevinrvaz/so101_smolvla_chess_20k

## Resumen

so101_smolvla_chess_20k es una política robótica de tipo vision-language-action (VLA) entrenada mediante el framework LeRobot de Hugging Face y publicada por el usuario kevinrvaz. Se basa en la arquitectura SmolVLA, un modelo compacto y eficiente presentado en el artículo arXiv:2506.01844, diseñado para ejecutar tareas de manipulación en hardware de consumo con un coste computacional reducido. El modelo está especializado en un único dominio: la manipulación de piezas de ajedrez sobre un tablero mediante un brazo robótico SO-101 equipado con dos cámaras (vista superior y vista de muñeca).

El modelo recibe como entrada el estado articular del robot (vector de 6 dimensiones) y dos imágenes RGB de 480x640 píxeles, y produce como salida un vector de acción de 6 dimensiones que controla el brazo. Se ha entrenado sobre el dataset XvKuoMing/so101_chess_wide, compuesto por 7732 episodios y 813.592 fotogramas a 10 FPS, con tareas que incluyen retirar piezas del tablero y moverlas entre casillas.

Con 450 millones de parámetros y un tamaño de repositorio de 1,2 GB, este modelo es relevante como ejemplo práctico de despliegue de políticas VLA ligeras en robótica de sobremesa, un campo donde los modelos de gran escala resultan prohibitivos por coste y latencia. Su licencia no está especificada, lo que limita su uso comercial directo sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer compacto) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | SO-101 |
| Camaras | top, wrist |
| Entradas | observation.state (6,), observation.images.top (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salidas | action (6,) |
| Dataset de entrenamiento | XvKuoMing/so101_chess_wide (7732 episodios, 813.592 fotogramas, 10 FPS) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura vision-language-action compacta que combina un codificador visual con un transformer ligero para generar acciones motoras directamente a partir de observaciones multimodales. El modelo consume el estado articular del robot y dos flujos de imagen (cámara superior y cámara de muñeca) y produce comandos de acción de 6 grados de libertad. La model card no detalla la composición interna del codificador visual ni el número exacto de capas, y no se especifica si se emplearon técnicas de RLHF, DPO o decodificación especulativa.

El entrenamiento se realizó con LeRobot sobre el dataset so101_chess_wide, que contiene 7732 episodios y 813.592 fotogramas capturados a 10 FPS. Las tareas cubren dos familias de instrucciones: retirar piezas de casillas concretas ("take the piece on d6 off the board") y mover piezas entre casillas ("pick up the piece on g1 and place it on g2"). El nombre del repositorio sugiere un entrenamiento de 20.000 pasos, aunque este dato no se confirma explícitamente en la model card. No se especifica el número total de tokens de entrenamiento ni la composición del dataset más allá de las tareas enumeradas.

## Capacidades

- Manipulación robótica de precisión: retirada de piezas de ajedrez de casillas específicas del tablero.
- Recolocación de piezas entre casillas mediante instrucciones de tipo "pick up ... and place ...".
- Percepción visual multimodal con dos cámaras (vista superior y vista de muñeca) a resolución 480x640.
- Control de un brazo SO-101 con 6 grados de libertad a partir del estado articular.
- Ejecución de instrucciones en lenguaje natural acotadas al dominio del ajedrez (tareas enumeradas en el dataset).
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso ni capacidades multilingües generales.

## Casos de uso

- Automatización de demostraciones de ajedrez robótico: el modelo permite a un brazo SO-101 retirar piezas de casillas concretas, útil para prototipos de robots de ajedrez educativos o de exhibición.
- Investigación en políticas VLA ligeras: sirve como referencia reproducible para comparar el rendimiento de SmolVLA frente a políticas más pesadas en tareas de manipulación de mesa.
- Recolección de datos y evaluación de LeRobot: al estar entrenado con el pipeline estándar de LeRobot, se puede usar para validar flujos de entrenamiento, conversión de datasets y despliegue en hardware de consumo.
- Pruebas de generalización espacial: con 64 casillas cubiertas en las tareas de retirada, permite evaluar la capacidad del modelo de generalizar a posiciones del tablero no vistas exactamente durante el entrenamiento.
- Educación y formación en robótica: adecuado para cursos que enseñan entrenamiento de políticas de imitación con datasets reales y hardware asequible (SO-101).
- Benchmark de latencia en hardware de consumo: al tener 450 millones de parámetros, permite medir tiempos de inferencia en GPUs de gama media para tareas de control a 10 FPS.
- Base para fine-tuning en otras tareas de manipulación: el checkpoint puede servir como punto de partida para adaptar SmolVLA a nuevos dominios con datasets propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 450 millones de parámetros en safetensors (aproximadamente 1,2 GB de pesos en el repositorio), la inferencia en precisión completa requeriría del orden de 2-4 GB de VRAM, aunque este cálculo no está confirmado por el autor.
- GPU recomendadas: no especificadas; SmolVLA se describe como desplegable en hardware de consumo según el artículo de referencia.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del modelo, pero no hay confirmación oficial en la información disponible.
- Opciones de despliegue: LeRobot (librería oficial), con soporte de inferencia en el robot SO-101; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a políticas VLA).
- Latencia y throughput estimados: no disponibles; el dataset se captura a 10 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se confirma el rendimiento real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_smolvla_chess_20k | 450 M | VLA (SmolVLA) | no disponible | no disponible | Hugging Face (kevinrvaz) |
| SmolVLA base | no disponible | VLA | no disponible | no disponible | Hugging Face (paper 2506.01844) |
| OpenVLA | no disponible | VLA | no disponible | no disponible | Hugging Face |
| RT-2 | no disponible | VLA | no disponible | no disponible | No público |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a la categoría y disponibilidad, sin cifras de benchmarks.

## Limitaciones y advertencias

- Licencia no especificada: no se puede garantizar el uso comercial sin aclaración previa del autor.
- Dominio extremadamente acotado: el modelo solo ha sido entrenado para tareas de ajedrez sobre un tablero concreto; no generaliza a otras tareas de manipulación.
- Dependencia del hardware: diseñado específicamente para el brazo SO-101 con dos cámaras en posiciones concretas; no es transferible a otras configuraciones sin reentrenamiento.
- Riesgo de sobreajuste al dataset: con 7732 episodios de un único entorno, la variabilidad de iluminación, fondo y disposición física puede degradar el rendimiento.
- Sin datos de benchmarks: no hay evidencia publicada de tasa de éxito en tareas fuera del dataset de entrenamiento.
- Idiomas no documentados: las instrucciones de tarea están en inglés y limitadas a frases concretas del dataset.
- Riesgo de alucinación motora: como política de imitación, puede generar acciones no válidas ante observaciones fuera de distribución.
- Sin soporte documentado de tool calling, agentes o razonamiento multi-paso.
- Fecha de creación futura (2026-12-11) en los metadatos: posible inconsistencia en el registro del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinrvaz/so101_smolvla_chess_20k
- Dataset de entrenamiento: https://huggingface.co/datasets/XvKuoMing/so101_chess_wide
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Imagen de arquitectura: https://cdn-uploads.huggingface.co/production/uploads/640e21ef3c82bd463ee5a76d/aooU0a3DMtYmy_1IWMaIM.png
