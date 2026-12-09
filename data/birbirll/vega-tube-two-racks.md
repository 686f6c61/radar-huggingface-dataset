# birbirll/vega-tube-two-racks

## Resumen

Vega-U + Wuji Hand two-rack tube transfer policy es una política de visión-lenguaje-acción (VLA) desarrollada por LIDAR para una tarea de manipulación diestra simulada: transferir un tubo de centrífuga de un soporte a otro. El modelo controla la parte superior de un robot humanoide Vega-U equipado con manos Wuji Hand 2, usando únicamente el brazo izquierdo (7 grados de libertad) y la mano izquierda (20 grados de libertad). Se trata de un fine-tuning del modelo base openpi pi0.5, que a su vez se construye sobre PaliGemma.

La tarea es concreta y medible: coger un tubo de un agujero de una gradilla (verde o azul, colocadas en posiciones aleatorias sobre la mesa) e insertarlo en un agujero de la otra gradilla, con tolerancias estrictas de 6 grados de inclinación y 1,8 mm de desviación axial. El modelo recibe dos vistas RGB (cámara de cabeza a 224x126 y cámara de muñeca a 224x224), el estado de 54 articulaciones y una instrucción textual por etapa, y emite bloques de 32 objetivos articulares absolutos a 30 Hz.

Es relevante como ejemplo de política VLA aplicada a manipulación diestra de precisión en simulación, con un pipeline completo de entrenamiento por imitación (1.134 demostraciones generadas por un profesor scriptado en Isaac Sim 6.0.1 / Isaac Lab) y evaluación cerrada sobre 96 layouts aleatorios. No obstante, es un artefacto de investigación: solo se ha validado en simulación, no en robot real, y depende de un runner externo que calcula parte de las instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en openpi pi0.5, construida sobre PaliGemma |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en formato JAX/Orbax, no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (las instrucciones de entrenamiento estan en ingles) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma) |
| Formato de pesos | JAX/Orbax (`params/`), con `norm_stats.json` en `assets/vega_tube_two_racks/` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo del base `pi05_base` de openpi, una política VLA que combina un backbone de visión-lenguaje (PaliGemma) con un cabezal de acciones. La entrada interna es de 50 dimensiones para estado y acciones (se excluyen las articulaciones de abducción MCP de índice, medio, anular y meñique de la mano derecha, que el servidor devuelve como 0), mientras que el robot expone 54 articulaciones. Los brazos se predicen de forma relativa al estado actual y las manos en posiciones absolutas. La salida es un chunk de 32 objetivos articulares futuros a 30 Hz; el runner ejecuta 8 y vuelve a consultar, y consulta inmediatamente cuando cambia la instrucción.

El entrenamiento consistió en 15.000 pasos con batch size 256, learning rate con warmup de 1.000 pasos hasta 5e-5 y decaimiento coseno hasta 5e-6, con EMA de pesos. Se aplicó aumento de color en ambas cámaras (sin recorte ni rotación) y se omitió el estado del prompt en el 30 % de las muestras. Los datos son 1.134 demostraciones grabadas por un profesor scriptado en la misma simulación (1.184 registradas, 50 reservadas para validación), muestreadas aproximadamente como 36 % picking, 49 % placing y 15 % releasing. Las demostraciones cubren posiciones de gradilla, pares de agujeros y direcciones (verde a azul y azul a verde) aleatorizados.

## Capacidades

- Control de manipulación diestra: genera objetivos articulares de 54 dimensiones para brazo y mano izquierdos, con precisión milimétrica en inserción de tubos.
- Percepción visual multimodal: procesa dos vistas RGB simultáneas (cámara de cabeza y cámara de muñeca) junto con el estado propioceptivo.
- Seguimiento de instrucciones en lenguaje natural: ejecuta tres formas de instrucción fijas (pick, place, release) con nombres de agujero por letra y número.
- Razonamiento multi-etapa: la tarea se descompone en tres hitos (S1 coger, S2 asentar, S3 soltar y retirar) con transiciones gestionadas por el runner.
- Integración con planificación externa: el servidor de políticas calcula el vector "Rel" a partir de "Pocket" y el estado, combinando información del runner con la predicción del modelo.
- No soporta tool calling, function calling, agentes generales, ni capacidades multilingües más allá de las instrucciones en inglés para las que fue entrenado.

## Casos de uso

- Investigación en manipulación diestra simulada: banco de pruebas para evaluar políticas VLA en tareas de inserción de precisión con tolerancias sub-milimétricas, usando el runner y los 96 layouts de evaluación como referencia reproducible.
- Generación de datos sintéticos para imitación: el pipeline de profesor scriptado en Isaac Sim sirve como plantilla para generar demostraciones de tareas análogas (transferencia de objetos entre contenedores) y entrenar políticas derivadas.
- Estudio de transferencia sim-a-real: aunque el modelo no se ha validado en hardware, sirve como punto de partida para experimentos de adaptación de dominio con las mismas cámaras y morfología.
- Benchmark de políticas VLA en robótica de laboratorio: la tarea de transferencia de tubos de centrífuga es representativa de operaciones en entornos de laboratorio automatizado, y el modelo puede usarse como baseline en comparaciones.
- Desarrollo de runners de instrucciones compuestas: el esquema de instrucciones por etapa con parámetros calculados externamente ("Pocket", "Rel") es un ejemplo práctico de cómo desacoplar la percepción del modelo y la geometría del entorno.
- Formación y docencia en robótica: el repositorio de simulación y el checkpoint permiten reproducir el entrenamiento y la evaluación en un entorno controlado, útil para cursos avanzados de aprendizaje por imitación.

## Benchmarks y rendimiento

Evaluación en simulación con rollouts cerrados sobre 96 layouts aleatorios no vistos en entrenamiento, coeficiente de fricción de gradilla 0,3 y modo de inferencia síncrono por defecto. Éxito = alcanzar S3.

| Metrica | Resultado |
|---|---|
| Tubo cogido (S1), agujeros objetivo a ≤15 cm a la derecha del robot | 76 / 82 |
| Asentado en agujero objetivo, soltado y estable 1 s (S3), mismos 82 layouts | 67 / 82 |
| S3, todos los 96 layouts (incluye agujeros más a la derecha) | 73 / 96 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos en tareas estándar (MMLU, HumanEval, GSM8K, etc.), ya que se trata de una política de robótica y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario.
- GPU recomendadas: no especificadas; al ser un modelo JAX/Orbax basado en PaliGemma, se espera que requiera GPU con soporte CUDA y suficiente memoria para el backbone y el cabezal de acciones.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repo (12,4 GB) sugiere que podría requerir GPUs de gama alta o profesional, pero no se confirma.
- Opciones de despliegue: servidor de políticas del repositorio de simulación (rama `tube-pnp`), con formato JAX/Orbax; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de política).
- Latencia y throughput: no disponibles; la frecuencia de control es de 30 Hz con ejecución de 8 acciones por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vega-U two-rack tube transfer (este modelo) | no disponible | no disponible | S3: 73/96 en simulacion | Gemma Terms | Hugging Face, checkpoint JAX |
| openpi pi0.5 base | no disponible | no disponible | no disponible en esta ficha | Gemma Terms | Repositorio openpi |
| Otras politicas VLA de manipulacion (p. ej., RT-2, OpenVLA) | no disponible | no disponible | no disponible | varian | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Solo simulación: entrenado y evaluado en Isaac Sim 6.0.1 / Isaac Lab; no se ha ejecutado en un robot real.
- Dependencia del runner: la instrucción de place requiere la posición objetivo de la mano que calcula el runner del repositorio de simulación a partir de las posiciones de las gradillas; el cambio entre instrucciones usa el conocimiento del simulador sobre la posición del tubo.
- Sensibilidad a las cámaras: depende de la colocación exacta de las cámaras con las que fue entrenado; cambios en montaje o calibración degradan el rendimiento.
- Frases fijas: solo fue entrenado para tres formas de instrucción concretas; no generaliza a paráfrasis.
- Sesgos conocidos: no documentados explícitamente; al ser un modelo entrenado con un profesor scriptado, hereda las limitaciones de las demostraciones sintéticas.
- Riesgo de alucinación: no aplica en el sentido de texto generativo, pero puede producir trayectorias inválidas o fallos de inserción en configuraciones fuera de distribución.
- Limitaciones de contexto o idioma: no se documentan; las instrucciones están en inglés y con formato fijo.
- Restricciones de licencia: es un derivado de Gemma y está sujeto a los Gemma Terms of Use (ai.google.dev/gemma/terms); el uso comercial está condicionado por dichos términos.
- Caveat para producción: no apto para despliegue en robot real sin validación adicional y adaptación del runner; el éxito en simulación (73/96) no garantiza robustez en hardware.

## Enlaces

- Hugging Face: https://huggingface.co/birbirll/vega-tube-two-racks
- Repositorio de simulación (rama `tube-pnp`, tarea `two-racks`): https://github.com/LidarDexManip/vega_pipette_sim_demo/tree/tube-pnp
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- openpi (repositorio del modelo base): no disponible en la información proporcionada
