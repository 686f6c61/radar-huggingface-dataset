# apirrone/microduck-walk-antoine

## Resumen

microduck-walk-antoine es una política de control robótico publicada por el usuario apirrone en Hugging Face bajo el identificador `apirrone/microduck-walk-antoine`. No es un modelo de lenguaje ni un modelo generativo de propósito general: se trata de un artefacto de inferencia para locomoción de un robot cuadrúpedo de la familia Microduck, exportado en formato ONNX y etiquetado con la librería `microduck`. El repositorio contiene un fichero `policy.onnx` que implementa una función de control directa: recibe un vector de observación de 61 valores y emite 14 consignas de articulación, ejecutándose a 50 Hz.

El modelo resuelve un problema clásico de robótica de patas: transformar el estado sensorial del robot (orientación, velocidades, posiciones articulares, comandos de marcha) en objetivos de posición para las 14 articulaciones de las cuatro extremidades, de forma reactiva y a una frecuencia de control compatible con un bucle de tiempo real. La política procede de la "Microduck Arena", un entorno de publicación de políticas del ecosistema Microduck, según indica la propia model card.

La relevancia de esta ficha es acotada: se trata de un artefacto de muy bajo perfil (20 descargas, 1 like) y con documentación mínima. La model card remite a un `manifest.json` para el contrato completo, pero no aporta información sobre arquitectura interna, datos de entrenamiento, licencia ni idiomas. Cualquier evaluación seria del modelo requiere inspeccionar el ONNX y el manifiesto directamente en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control exportada a ONNX; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; ventana de observación de 61 valores) |
| Tipos de cuantizacion | no disponible (formato ONNX; se desconoce si los pesos están en FP32, FP16 o cuantizados) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |

Especificaciones adicionales del contrato de inferencia:

| Parametro | Valor |
|---|---|
| Entrada | vector de observación de 61 valores |
| Salida | 14 objetivos articulares (joint targets) |
| Frecuencia de control | 50 Hz |
| Librería declarada | microduck |
| Tamaño del repositorio | 0.0 GB (por debajo del umbral de redondeo de Hugging Face) |
| Metadatos adicionales | `manifest.json` en el repositorio (no incluido en la información disponible) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la política. La model card únicamente declara el contrato de entrada y salida (61 observaciones de entrada, 14 objetivos articulares de salida, 50 Hz) y el formato de exportación ONNX. No se especifica si la red es un perceptrón multicapa, una CNN, una política recurrente o un transformer de tamaño reducido; tampoco se documenta el número de capas, el número de parámetros ni las funciones de activación.

Tampoco hay datos sobre el proceso de entrenamiento: no se indica el número de pasos, el simulador utilizado, la composición del dataset de demostraciones, ni si se empleó aprendizaje por refuerzo, imitación o una combinación. La referencia a la "Microduck Arena" sugiere un pipeline de entrenamiento y publicación propio del ecosistema Microduck, pero su funcionamiento no se detalla en la información disponible. El fichero `manifest.json` citado por el autor probablemente contiene parte de este contrato (dimensiones, normalización, orden de las observaciones), pero no se ha proporcionado su contenido.

## Capacidades

- Control de locomoción de un robot cuadrúpedo Microduck: genera 14 objetivos articulares a partir de 61 observaciones.
- Inferencia reactiva a 50 Hz, adecuada para bucles de control en tiempo real.
- Ejecución en formato ONNX, lo que permite desplegarla con runtimes estándar (ONNX Runtime, TensorRT, OpenVINO) sin dependencia del framework de entrenamiento.
- Política especializada en la tarea de caminar ("walk"), según el nombre del repositorio.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente en el sentido de los LLM.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Locomoción de un Microduck en simulación: cargar `policy.onnx` en un simulador físico (MuJoCo, Isaac Gym, PyBullet) y cerrar el bucle a 50 Hz con las 61 observaciones del robot virtual para validar la marcha antes de desplegar en hardware.
- Despliegue en hardware Microduck: ejecutar la política en la computadora de a bordo del robot mediante ONNX Runtime, alimentando las observaciones del IMU y de los encoders y aplicando los 14 objetivos articulares a los controladores de los motores.
- Referencia base para comparación de políticas: al estar publicada desde la Microduck Arena, sirve como línea base de marcha frente a otras políticas del mismo ecosistema (por ejemplo, variantes de otro autor o de otra sesión de entrenamiento).
- Pruebas de robustez en terreno: evaluar la política con perturbaciones externas (empujes, pendientes, cambios de fricción) en simulación para caracterizar su margen de estabilidad antes de usarla en exteriores.
- Integración en pipelines de evaluación automatizada: al ser un artefacto ONNX autocontenido, se puede incorporar en un banco de pruebas que ejecute episodios de forma desatendida y registre métricas de recompensa, caídas y consumo energético.
- Docencia y experimentación en robótica de patas: usar una política funcional y de pequeño tamaño como punto de partida para estudiar el diseño del espacio de observación (61 dimensiones) y del espacio de acción (14 articulaciones) en un cuadrúpedo de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB según Hugging Face (por debajo del umbral de redondeo), lo que sugiere un modelo de pocos megabytes o menos; en cualquier caso, no se puede calcular una cifra fiable sin inspeccionar el ONNX.
- GPU recomendadas: no disponibles. Para una política de este tamaño, una GPU de gama baja o incluso CPU sería suficiente, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: probablemente sí, dado el tamaño aparente del artefacto, pero no confirmado por el autor.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT, OpenVINO o cualquier runtime compatible con ONNX. La librería `microduck` declarada en los metadatos sugiere un cargador específico del ecosistema.
- Latencia y throughput estimados: la política está diseñada para 50 Hz, es decir, un periodo de 20 ms por inferencia. No se publican latencias medidas ni throughput en hardware concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-walk-antoine | Política de control ONNX (Microduck) | 61 observaciones / 14 articulaciones | 50 Hz | no disponible | Hugging Face (20 descargas) |
| Otras políticas de la Microduck Arena | Políticas de control del mismo ecosistema | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas de locomoción de cuadrúpedos de código abierto (p. ej., familias de legged_gym / Isaac Gym) | Políticas RL para robots tipo ANYmal, Unitree, etc. | Depende del robot y del entorno | Típicamente 50 Hz | Varía según el proyecto | Repositorios públicos de investigación |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada, por lo que la comparativa se limita a aspectos de contrato y disponibilidad.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe arquitectura, entrenamiento, licencia ni idiomas; el contrato completo remite a un `manifest.json` no incluido en la información disponible.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido. Antes de integrarlo en un producto, es imprescindible contactar con el autor o inspeccionar el repositorio.
- Especialización estrecha: la política está entrenada para la tarea "walk" de un robot Microduck concreto; no es transferible a otras morfologías ni a otras tareas sin reentrenamiento.
- Sin garantías de robustez: no se publican evaluaciones de estabilidad, recuperación ante caídas ni comportamiento en terrenos no vistos.
- Riesgo de sobreajuste al simulador: al no documentarse el pipeline de entrenamiento, no se puede descartar una brecha sim-to-real significativa.
- Dependencia de la normalización de observaciones: un orden o una escala incorrectos en las 61 entradas produciría salidas inválidas; es obligatorio respetar el contrato del `manifest.json`.
- Perfil de adopción muy bajo (20 descargas, 1 like): no hay evidencia de uso en producción ni de validación por terceros.
- Sin soporte de lenguaje natural: no debe evaluarse con métricas de LLM (MMLU, HumanEval, GSM8K); no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apirrone/microduck-walk-antoine
- Perfil del autor: https://huggingface.co/apirrone
- Fichero `manifest.json` (referenciado en la model card, dentro del repositorio): https://huggingface.co/apirrone/microduck-walk-antoine/blob/main/manifest.json
- Fichero `policy.onnx` (dentro del repositorio): https://huggingface.co/apirrone/microduck-walk-antoine/blob/main/policy.onnx
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.
