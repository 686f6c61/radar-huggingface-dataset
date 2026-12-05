# gutianheng/HiPR-RF

## Resumen

HiPR-RF es un conjunto de checkpoints de PyTorch publicados por el usuario gutianheng que reproducen un experimento de reconocimiento open-set (open-set recognition) sobre la señal de radiofrecuencia del dataset DroneRFa, orientado a la detección e identificación de drones. No se trata de un modelo de lenguaje ni de un modelo generativo multimodal, sino de una colección de artefactos de entrenamiento por etapas que combinan un encoder contrastivo (Open-RFNet Native), ramas semánticas jerárquicas, un checkpoint JEPA sobre I/Q en crudo con profesor EMA y una proyección de compatibilidad gaussiana con geometría ARPL.

El repositorio (3,4 GB) contiene cuatro ficheros de checkpoint correspondientes a las etapas 1A, 1B, 2-3 y 4 del pipeline; la etapa 5 de ajuste fino conjunto se excluye deliberadamente. Cada fichero es un `state_dict` de PyTorch con metadatos de etapa, descripción, procedencia y SHA-256 del origen, pensado para cargarse con `torch.load(..., map_location="cpu", weights_only=False)` y pasarse al módulo correspondiente del proyecto de código asociado.

La relevancia es acotada pero concreta: ofrece reproducibilidad verificable (semilla 0 y hash del manifiesto) para quien investigue reconocimiento de drones por RF en régimen open-set, un escenario donde el modelo debe rechazar clases no vistas durante el entrenamiento. No hay información sobre parámetros, contexto, idiomas ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline por etapas: encoder contrastivo Open-RFNet Native (etapa 1A), ramas semánticas gruesa/fina jerárquicas con backbone congelado (etapa 1B), JEPA sobre I/Q en crudo con profesor EMA (etapas 2-3) y proyección de compatibilidad gaussiana con geometría ARPL (etapa 4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de señal RF, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con `state_dict` y metadatos; no se distribuyen en safetensors ni GGUF |

## Arquitectura y entrenamiento

El pipeline se organiza en etapas encadenadas. La etapa 1A entrena un encoder contrastivo denominado Open-RFNet Native. La etapa 1B añade ramas semánticas jerárquicas (coarse/fine) manteniendo congelado el backbone Native. Las etapas 2-3 corresponden a un checkpoint JEPA (Joint-Embedding Predictive Architecture) entrenado sobre I/Q en crudo con un profesor EMA, un diseño inspirado en WirelessJEPA. La etapa 4 incorpora una proyección de compatibilidad gaussiana junto con geometría ARPL (Adversarial Reciprocal Points Learning), técnica habitual para reconocimiento open-set. La etapa 5 de ajuste fino conjunto no se incluye en el repositorio.

No se especifican en la información disponible el número de tokens ni la composición del dataset de entrenamiento más allá de que se usa DroneRFa bajo los términos del proveedor. Tampoco se detallan hiperparámetros, tamaño de lote, épocas ni estrategias de aumento de datos. La reproducibilidad se ancla en una semilla fija (0) y un hash SHA-256 del manifiesto (`2aa63309193fc639db11a5343ddc1e3adcb201418d7ef8eecae1ee6929175bb6`), lo que permite verificar la identidad del experimento.

## Capacidades

- Extracción de representaciones contrastivas sobre señales de RF mediante el encoder Open-RFNet Native.
- Clasificación jerárquica con ramas semánticas gruesa y fina sobre el backbone congelado.
- Aprendizaje autosupervisado sobre I/Q en crudo mediante JEPA con profesor EMA.
- Reconocimiento open-set: la geometría ARPL y la proyección gaussiana están diseñadas para separar clases conocidas y rechazar clases no vistas.
- Detección e identificación de drones a partir de sus emisiones de radiofrecuencia.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Investigación en reconocimiento open-set de RF: los checkpoints permiten reproducir el experimento con semilla 0 y verificar el manifiesto mediante su SHA-256, lo que facilita la comparación con variantes propias del pipeline.
- Detección de drones en entornos controlados: el modelo se aplicaría sobre capturas I/Q para clasificar emisiones conocidas y marcar como desconocidas las de drones no presentes en el entrenamiento.
- Evaluación de técnicas ARPL en dominios de señal: la etapa 4 sirve como referencia para estudiar cómo se comporta la geometría de puntos recíprocos cuando las clases se solapan en el espacio de características.
- Estudio de JEPA sobre I/Q en crudo: el checkpoint de las etapas 2-3 permite analizar representaciones autosupervisadas sin depender de etiquetas, útil para trabajos de preentrenamiento en RF.
- Aprendizaje por transferencia: el backbone Native congelado de la etapa 1B puede reutilizarse como extractor de características en tareas de clasificación de señales relacionadas.
- Docencia y divulgación: el pipeline por etapas con checkpoints intermedios es un material didáctico para explicar cómo se compone un sistema open-set desde el preentrenamiento hasta la cabeza de clasificación.
- Auditoría de robustez: al disponer de etapas separadas, se puede aislar qué componente aporta la capacidad de rechazo de clases desconocidas y cuál aporta la discriminación entre clases conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño del backbone Native, que no se especifica en la model card.
- GPU recomendadas: no disponible; al ser checkpoints PyTorch de un pipeline de investigación, se pueden cargar en CPU con `map_location="cpu"` para inspección, y en GPU para inferencia real.
- ¿Cabe en GPU de consumo? No disponible; el tamaño del repositorio (3,4 GB) incluye cuatro checkpoints, pero no equivale al peso de un único modelo en memoria.
- Opciones de despliegue: carga directa con PyTorch (`torch.load`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de reconocimiento open-set sobre RF ni datos de rendimiento que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- No se distribuyen los datos de DroneRFa; el repositorio solo contiene checkpoints, por lo que la reproducibilidad completa exige acceso al dataset bajo los términos del proveedor.
- La etapa 5 de ajuste fino conjunto se excluye intencionadamente, de modo que el pipeline publicado no está completo.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento en dominios distintos al de entrenamiento.
- El rendimiento en escenarios reales de detección de drones (interferencias, multitrayecto, dispositivos desconocidos) no está documentado.
- Licencia MIT: permite uso comercial y modificación, pero conviene citar el dataset DroneRFa y los trabajos upstream (Open-RFNet, WirelessJEPA y ARPL) según indica el autor.
- Al cargar los checkpoints con `weights_only=False` se ejecuta código de deserialización de pickle; conviene hacerlo solo con ficheros de confianza y en entornos aislados.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.

## Enlaces

- Hugging Face: https://huggingface.co/gutianheng/HiPR-RF
- Código del proyecto: https://github.com/gutianheng/dronerfa-open-set-recognition
- Dataset DroneRFa: referenciado en la model card, sin URL directa disponible en la información proporcionada
- Open-RFNet, WirelessJEPA y ARPL: trabajos upstream citados por el autor, sin URL directa en la información proporcionada
