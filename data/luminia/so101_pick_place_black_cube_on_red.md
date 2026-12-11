# Luminia/so101_pick_place_black_cube_on_red

## Resumen

so101_pick_place_black_cube_on_red es una política de control robótico entrenada mediante aprendizaje por imitación para el brazo robótico SO-101 (variante del SO-100 de Hugging Face). El modelo resuelve una tarea concreta de manipulación: recoger un cubo negro pequeño y colocarlo sobre un bloque rojo. Lo publica el usuario Luminia en Hugging Face y está pensado para ejecutarse con el framework LeRobot.

No se trata de un modelo de lenguaje ni de un modelo fundacional de propósito general: es un checkpoint de política visomotora que consume imágenes de una cámara de muñeca y produce acciones de control para el robot. Con 51.591.814 parámetros (unos 51,6 millones) y un tamaño de repositorio de 0,2 GB en formato safetensors, es un modelo compacto que cabe holgadamente en cualquier GPU consumer.

Su relevancia es acotada pero ilustrativa: el propio autor indica que la tarea se completa aproximadamente la mitad de las veces y que probó más de 20 arquitecturas de difusión en dos semanas. Sirve como referencia práctica de los límites actuales del aprendizaje por imitación en brazos de bajo coste con una sola cámara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política visomotora para LeRobot; el autor menciona haber probado más de 20 arquitecturas de difusión, sin especificar la final) |
| Parametros totales | 51.591.814 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica mediante una cadena de texto fija) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint final. La model card menciona que el autor entrenó y evaluó más de 20 arquitecturas de difusión (diffusion policies) en un periodo de dos semanas, lo que sugiere que el modelo sigue la línea de políticas generativas de acciones basadas en difusión, habituales en LeRobot para tareas de manipulación. No se especifica el número de capas, el tipo de codificador visual ni el mecanismo de atención empleado.

Tampoco se publican datos sobre el volumen del dataset de demostraciones, la composición de las trayectorias, la resolución de las observaciones ni si se aplicaron técnicas de aumento de datos. La única información de entrenamiento disponible es la configuración de ejecución: brazo SO-101 follower, una cámara de muñeca (so101icspringCamera) a 640x480 y 30 fps, y la instrucción textual "pick up the small black cube and place on the red block.". No se documenta ningún proceso de RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Control visomotor de un brazo robótico SO-101 para una tarea de pick-and-place concreta.
- Procesamiento de una única cámara de muñeca (wrist cam) como entrada visual, a 640x480 y 30 fps.
- Generación de acciones de control en el espacio de articulaciones del robot a partir de observaciones visuales.
- Ejecución de una instrucción de tarea fija en inglés, proporcionada como cadena de texto en el comando de rollout.
- Integración con el framework LeRobot mediante la CLI `lerobot-rollout`.
- No dispone de tool calling, function calling, capacidades de agente, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Demostración educativa de aprendizaje por imitación: el modelo sirve para ilustrar un pipeline completo de LeRobot, desde la recogida de demostraciones hasta el despliegue en un brazo SO-101 real.
- Prototipado de tareas pick-and-place en laboratorio: permite validar la cadena hardware-software (brazo, cámara de muñeca, puerto serie, frecuencia de control) antes de invertir en datasets mayores.
- Benchmark interno de arquitecturas de difusión: al ser un checkpoint publicado con una tasa de éxito declarada del 50 %, sirve como línea base para comparar nuevas políticas sobre la misma tarea y el mismo robot.
- Reproducción de experimentos: el comando de rollout documentado permite replicar la inferencia en un SO-101 físico con una configuración de cámara concreta.
- Formación de investigadores noveles: la simplicidad de la tarea y el bajo coste del hardware hacen que sea un caso de entrada para estudiar el efecto de la cámara única y del número de demostraciones.
- Pruebas de robustez de percepción: al depender solo de la cámara de muñeca, es útil para analizar cómo afectan la oclusión, la iluminación y el color de los objetos a la tasa de éxito.
- No es adecuado para producción, atención al cliente, generación de código ni ninguna tarea de procesamiento de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada por el autor es cualitativa: la tarea se completa aproximadamente la mitad de las veces ("succeeded half the time"), sin especificar el número de ensayos, el protocolo de evaluación ni las condiciones de iluminación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; con 51,6 millones de parámetros en safetensors (0,2 GB de repositorio), la inferencia cabe en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso podría ejecutarse en CPU, aunque no se documenta latencia.
- GPU recomendadas: no especificadas por el autor. Cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente por tamaño de modelo.
- Cabe en GPU consumer: sí, por el reducido número de parámetros.
- Opciones de despliegue: framework LeRobot mediante `lerobot-rollout`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de política).
- Hardware robótico requerido: brazo SO-101 follower, cámara de muñeca (índice 0, 640x480, 30 fps) y conexión serie (el ejemplo usa COM4).
- Latencia y throughput: no disponibles; el comando de ejemplo fija `--fps=30`, lo que indica la frecuencia de control esperada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_pick_place_black_cube_on_red (Luminia) | 51,6 M | Pick-and-place de cubo negro sobre bloque rojo con SO-101 | no aplica | no disponible | Hugging Face, 4 descargas |
| Políticas ACT de LeRobot (referencia del framework) | no disponible | Manipulación con brazos SO-100/SO-101 | no aplica | según checkpoint | Hugging Face / repositorio LeRobot |
| Políticas de difusión de LeRobot (referencia del framework) | no disponible | Manipulación con brazos SO-100/SO-101 | no aplica | según checkpoint | Hugging Face / repositorio LeRobot |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada. La comparación se limita a la categoría (políticas de imitación para brazos de bajo coste) y a la disponibilidad pública.

## Limitaciones y advertencias

- Tasa de éxito declarada de aproximadamente el 50 %; el propio autor manifiesta insatisfacción con los resultados.
- Entrenado para una única tarea y un único robot (SO-101 con cámara de muñeca); no generaliza a otras tareas, objetos ni configuraciones de cámara.
- Dependencia de condiciones visuales concretas (cubo negro, bloque rojo, iluminación del entorno de entrenamiento); no se documenta robustez ante cambios de color, textura o iluminación.
- Licencia no disponible: no puede confirmarse el uso comercial. Conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin documentación sobre sesgos, alucinación (no aplica en el sentido de texto, pero sí en cuanto a fallos de percepción) ni protocolo de evaluación.
- Repositorio con solo 4 descargas y 0 likes: ecosistema de validación mínimo, sin evidencia de replicación independiente.
- No es un modelo de lenguaje: no procesa prompts libres, no razona y no soporta tool calling ni agentes.
- El comando de ejemplo está atado a un puerto serie concreto (COM4) y a un índice de cámara concreto (0), lo que exige adaptación en cada entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Luminia/so101_pick_place_black_cube_on_red
- Framework LeRobot: https://github.com/huggingface/lerobot
- Sitio del autor (Luminia): https://luminia.io/
- Aplicación del autor (Luminia): https://www.luminia-app.com/
- Producto del autor en Amazon: https://www.amazon.fr/luminia-Produit-nettoyage-pour-vitres/dp/B00U2QZVSI
