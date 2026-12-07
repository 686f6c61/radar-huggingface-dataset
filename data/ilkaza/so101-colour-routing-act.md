# ilkaza/so101-colour-routing-act

## Resumen

SO-101 Colour Routing ACT es una política de imitación basada en el algoritmo ACT (Action Chunking with Transformers) entrenada con LeRobot v0.6.0 para controlar un brazo robótico de bajo coste SO-101. El modelo resuelve una tarea de manipulación concreta: coger un vaso de cristal transparente que contiene un objeto de color y volcarlo en el cuenco correcto según una regla de enrutamiento por color (objeto naranja al cuenco amarillo, objeto amarillo al cuenco azul). Lo desarrolla el usuario ilkaza y se publica con licencia Apache 2.0.

No es un modelo de lenguaje: es un checkpoint de robótica de 51,7 millones de parámetros que mapea observaciones visuales (cámara de vista general y cámara de muñeca a 30 FPS) a secuencias de acciones del manipulador. Su relevancia está en ser un ejemplo reproducible de extremo a extremo de aprendizaje por imitación sobre hardware asequible, con scripts de entrenamiento y despliegue publicados y una evaluación declarada de 10/10 ensayos exitosos en el montaje en distribución.

El interés práctico para desarrolladores e investigadores es doble: sirve como referencia de pipeline LeRobot (dataset teleoperado, entrenamiento ACT, rollout) y como punto de partida para tareas de clasificación visual y volcado preciso en robótica de sobremesa. La contrapartida es su alcance muy acotado: una sola tarea, un solo entorno y sin resultados de generalización fuera de distribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación de LeRobot |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de robótica, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (pesos safetensors en formato `pretrained_model` de LeRobot) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `pretrained_model` de LeRobot); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

ACT es una política de imitación que predice trozos de acción (action chunks) en lugar de acciones individuales, combinando un codificador visual con un transformer que genera secuencias de comandos de control. En este caso el modelo consume dos flujos RGB (vista general y muñeca) y produce las acciones del brazo SO-101. El checkpoint tiene 51,7 millones de parámetros y se distribuye en el formato `pretrained_model` de LeRobot, cargable directamente con esa librería.

El entrenamiento se realizó durante 5.000 pasos con tamaño de lote 64 sobre una única NVIDIA A100 de 80 GB, y el checkpoint seleccionado para evaluación es el de 1.500 pasos. El dataset de entrenamiento consta de 80 demostraciones teleoperadas (40 con objeto naranja y 40 con objeto amarillo), 71.681 fotogramas a 30 FPS con las dos cámaras RGB. No se documentan en la información disponible técnicas de RLHF, DPO ni aumentos de datos adicionales.

## Capacidades

- Manipulación robótica de pick-and-place: recoger un vaso transparente y volcar su contenido en un cuenco.
- Enrutamiento por color: distingue objeto naranja (destino cuenco amarillo) y objeto amarillo (destino cuenco azul).
- Política visuomotora con dos cámaras: usa vista general y vista de muñeca para localizar vaso, objeto y cuencos.
- Generación de secuencias de acción (action chunking) para control continuo del brazo SO-101.
- Ejecución autónoma de la tarea completa sin intervención humana tras el despliegue.
- Integración nativa con LeRobot para carga del checkpoint y rollout.
- No soporta tool calling, agentes, razonamiento multi-paso simbólico ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Automatización de clasificación por color en líneas de laboratorio: el modelo puede recoger objetos de un vaso y depositarlos en el contenedor asociado a su color, sustituyendo una operación manual repetitiva en montajes de bajo coste con SO-101.
- Banco de pruebas docente de aprendizaje por imitación: sirve para que estudiantes reproduzcan el pipeline completo (teleoperación, dataset, entrenamiento ACT, rollout) con 80 demostraciones y una sola GPU.
- Base para tareas de volcado preciso: el comportamiento aprendido de inclinar un vaso transparente es reutilizable como punto de partida para tareas de vertido en entornos controlados.
- Prototipado rápido de políticas visuomotoras: al estar en formato LeRobot, se puede cargar, evaluar y comparar con otras políticas en el mismo montaje sin reescribir el código de despliegue.
- Investigación en robustez perceptual: permite estudiar cómo afectan cambios de iluminación, fondo o posición de cámara al rendimiento de una política ACT entrenada con 71.681 fotogramas.
- Demostraciones y material divulgativo: con vídeos de proyecto publicados, sirve para mostrar de forma tangible qué logra el aprendizaje por imitación con hardware asequible.
- Evaluación comparativa de checkpoints: el autor seleccionó el paso 1.500 frente al entrenamiento de 5.000 pasos, lo que lo convierte en un caso útil para estudiar sobreajuste y selección de checkpoint en políticas ACT.

## Benchmarks y rendimiento

| Métrica | Resultado | Contexto |
|---|---|---|
| Tasa de éxito en distribución | 10/10 ensayos | Montaje de enrutamiento por color del proyecto, checkpoint de 1.500 pasos |
| Frecuencia de despliegue | ~7 Hz | Portátil de pruebas, por debajo de los 30 FPS de las demostraciones |
| Pasos de entrenamiento | 5.000 (checkpoint elegido: 1.500) | Lote 64, 1× A100 80 GB |

No se han publicado resultados de benchmarks estandarizados (tipo MMLU, HumanEval o GSM8K) en la información disponible, ni métricas de generalización fuera de distribución.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,668 millones de parámetros en safetensors, la huella de pesos es de aproximadamente 0,2 GB en el repositorio, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte para PyTorch; el entrenamiento documentado usó 1× NVIDIA A100 de 80 GB, pero el tamaño del modelo sugiere que una RTX 4090, RTX 3090 o incluso GPUs de gama media serían suficientes para inferencia.
- Cabe en GPU consumer: sí, por el tamaño del checkpoint; la limitación real es la latencia del bucle de control y las cámaras, no la memoria.
- Opciones de despliegue: LeRobot (formato `pretrained_model`) mediante el script `rollout_act.sh` del repositorio del proyecto; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: aproximadamente 7 Hz en el portátil de pruebas del autor, por debajo de los 30 FPS de captura del dataset.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 Colour Routing ACT (este modelo) | 51,7 M | Enrutamiento por color con brazo SO-101 | no aplica | Apache 2.0 | Hugging Face, formato LeRobot |
| Políticas ACT genéricas de LeRobot | variable según checkpoint | Manipulación diversa | no aplica | según checkpoint | Hugging Face / LeRobot |
| Políticas Diffusion Policy | variable según checkpoint | Manipulación visuomotora | no aplica | según checkpoint | Hugging Face / LeRobot |

No se dispone en la información proporcionada de resultados numéricos de modelos comparables en el mismo montaje, por lo que la comparación cuantitativa de rendimiento queda como no disponible.

## Limitaciones y advertencias

- Alcance muy restringido: entrenado para una única tarea y un único montaje; no hay evidencia de generalización a otros objetos, colores, posiciones o entornos.
- Sin evaluación fuera de distribución: el 10/10 corresponde al montaje en distribución del proyecto; no se documentan pruebas con iluminación, fondo o cámara distintas.
- Sensible a la configuración física: cambios en la posición de las cámaras, el brazo o los cuencos pueden degradar el rendimiento sin aviso.
- Frecuencia de control limitada: los ~7 Hz de despliegue frente a los 30 FPS de las demostraciones implican un desfase entre la política entrenada y la ejecución real.
- Riesgo de fallo físico: al manipular vaso de cristal, un error de la política puede provocar roturas o derrames; se recomienda supervisión y un espacio de trabajo acotado.
- Sin capacidades de lenguaje, tool calling ni razonamiento simbólico: no debe presentarse como un modelo de propósito general.
- Sesgos: no se documentan sesgos sociales, pero el dataset de 80 demostraciones teleoperadas introduce sesgos de estilo y trayectoria del operador.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; conviene revisar las dependencias de LeRobot y del hardware antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ilkaza/so101-colour-routing-act
- Dataset de entrenamiento: https://huggingface.co/datasets/ilkaza/so101-colour-routing
- Repositorio GitHub del proyecto: https://github.com/ilkaza/so101-colour-routing
- Vídeo del proyecto en YouTube: https://youtu.be/A2FqYgL3VR4
