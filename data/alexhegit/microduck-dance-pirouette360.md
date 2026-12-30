# alexhegit/microduck-dance-pirouette360

## Resumen

MicroDuck DancePirouette360 es una política de control para robots (policy de reinforcement learning) publicada por el usuario alexhegit en Hugging Face. Su objetivo es ejecutar un baile o giro de 360 grados ("pirouette") en la plataforma robótica MicroDuck, recibiendo observaciones de 61 dimensiones y emitiendo 14 acciones de control a 50 Hz. Se distribuye como un fichero ONNX y su caso de uso principal es la inferencia de control en bucle cerrado sobre el robot simulado o físico.

El repositorio es un espejo ("mirror") del modelo mantenido oficialmente en la colección `alexhegit/microduck-policies`, bajo el identificador `pirouette360-hd1910-unilab-v1`. El propio autor indica que las nuevas versiones se publicarán en la colección y que este repositorio se mantiene en línea para las entradas existentes de la "Arena". El fichero `policy.onnx` de este repositorio tiene el mismo SHA-256 que el ONNX de la versión mantenida.

Por su naturaleza, no es un modelo de lenguaje ni multimodal: no genera texto, no tiene ventana de contexto en el sentido habitual y no procesa idiomas. Es una red neuronal de política entrenada por refuerzo para una tarea motora concreta, lo que condiciona toda su ficha técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política de reinforcement learning exportada a ONNX (topología de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

Se trata de una política entrenada mediante aprendizaje por refuerzo (etiqueta `reinforcement-learning`) para la plataforma MicroDuck. La model card especifica el contrato de inferencia: frecuencia de control de 50 Hz, `delay=1`, `scale=1.0`, sin filtro de paso bajo, comando de instrucción todo a ceros, y mapeo de observación `obs[1,61]` a acciones `actions[1,14]`. La referencia "HD1910 BAM" aparece asociada al modelo, pero su significado no se detalla en la información disponible.

No se proporciona en la información disponible el número de parámetros, la arquitectura interna de la red (tipo de capas, activaciones), el algoritmo de RL empleado, el simulador o entorno de entrenamiento (el nombre `unilab-v1` sugiere un entorno Unilab, pero no se confirma), ni el volumen de pasos o episodios de entrenamiento.

## Capacidades

- Control motor a 50 Hz para la plataforma robótica MicroDuck: consume observaciones de 61 elementos y produce 14 acciones por paso.
- Ejecución de una habilidad locomotora concreta: un giro o pirouette de 360 grados ("pirouette360").
- Inferencia en formato ONNX, ejecutable con runtimes ONNX estándar (ONNX Runtime, etc.).
- Cumplimiento de un contrato de inferencia explícito (delay=1, scale=1.0, sin filtrado, instrucción a ceros), lo que facilita la reproducibilidad en entornos de evaluación.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación en "Arena" de políticas MicroDuck: el repositorio se mantiene específicamente para dar servicio a las entradas existentes de la Arena, de modo que un evaluador puede cargar `policy.onnx` con el mismo hash que la versión mantenida.
- Control en simulación robótica: integrar el ONNX en un bucle de simulación a 50 Hz para reproducir el giro de 360 grados y medir métricas de seguimiento de la habilidad.
- Despliegue en robot físico MicroDuck: usar la política como controlador de bajo nivel respetando el contrato (obs de 61 dimensiones, 14 acciones, delay=1), siempre que el entorno de ejecución replique exactamente esas condiciones.
- Benchmarking comparativo de políticas: al compartirse el mismo SHA-256 que la versión oficial `pirouette360-hd1910-unilab-v1`, sirve para comparar resultados entre ejecuciones sin ambigüedad de versión.
- Docencia y experimentación con RL robótico: ejemplo reproducible de política exportada a ONNX con contrato de inferencia documentado, útil para estudiar el pipeline observación-acción en control continuo.
- Integración en pipelines de inferencia ONNX: al ser un único fichero ONNX, se puede embeber en servicios o scripts que ejecuten el modelo con ONNX Runtime sin dependencias de frameworks de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0.0 GB (redondeado), lo que indica un fichero ONNX muy pequeño, compatible con CPU y con cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por el tamaño del artefacto, no se requieren aceleradores de gama alta; una ejecución en CPU debería ser viable a 50 Hz, aunque no hay datos de latencia confirmados.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, pero no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es la vía natural al distribuirse como ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el contrato exige 50 Hz (20 ms por paso) en el bucle de control, pero no se aportan mediciones reales.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-dance-pirouette360 (este) | Política RL ONNX para MicroDuck | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face (espejo) |
| pirouette360-hd1910-unilab-v1 | Política RL ONNX para MicroDuck (versión mantenida) | no disponible | no aplica | no disponible | apache-2.0 (según repositorio padre) | Hugging Face, alexhegit/microduck-policies |
| Otras políticas de la colección microduck-policies | Políticas RL ONNX para MicroDuck | no disponible | no aplica | no disponible | no disponible | Hugging Face |

La única comparación directa documentada es con la versión mantenida `pirouette360-hd1910-unilab-v1`, de la que este repositorio es espejo con idéntico SHA-256. No se dispone de datos de otros modelos comparables.

## Limitaciones y advertencias

- Es un espejo: el autor indica que las nuevas versiones se publican en `alexhegit/microduck-policies`; este repositorio puede quedar desactualizado.
- El contrato de inferencia es estricto: cualquier desviación en frecuencia (50 Hz), `delay=1`, `scale=1.0`, ausencia de filtro de paso bajo, instrucción a ceros o dimensiones de observación (61) y acción (14) puede invalidar el comportamiento.
- No hay información sobre sesgos, robustez ante perturbaciones, dominio de generalización (simulación frente a robot físico) ni degradación fuera de distribución.
- No se documentan parámetros, arquitectura interna ni datos de entrenamiento, lo que dificulta auditar el modelo.
- La licencia apache-2.0 permite uso comercial y modificación con atribución, pero el modelo está diseñado para una plataforma y una tarea específicas; su uso fuera de ese contexto no está validado.
- No apto para tareas de lenguaje, visión u otras capacidades generales; cualquier expectativa de ese tipo es incorrecta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alexhegit/microduck-dance-pirouette360
- Colección de políticas mantenidas: https://huggingface.co/alexhegit/microduck-policies
- Versión mantenida `pirouette360-hd1910-unilab-v1`: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/pirouette360-hd1910-unilab-v1
- ONNX de la versión mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/pirouette360-hd1910-unilab-v1/pirouette360-hd1910-unilab-v1.onnx
