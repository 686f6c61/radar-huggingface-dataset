# mariambhd/drone-qwen25vl-3b-lora-7class

## Resumen

El modelo `mariambhd/drone-qwen25vl-3b-lora-7class` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base multimodal `Qwen/Qwen2.5-VL-3B-Instruct`, desarrollado por el usuario de Hugging Face mariambhd. Su proposito es el reconocimiento de acciones humanas en secuencias aereas captadas por drones, una tarea de vision por computador con aplicaciones directas en vigilancia, analisis de multitudes y seguridad. El adaptador clasifica cada clip de video en una de siete categorias: attacking, hitting, kicking, clapping, waving, walking y running.

El modelo base Qwen2.5-VL-3B-Instruct es un transformer multimodal de 3.000 millones de parametros desarrollado por Alibaba Qwen, capaz de procesar imagenes y video junto con texto. El adaptador LoRA anade un pequeno conjunto de pesos entrenables que especializan al modelo para la tarea concreta de reconocimiento de acciones, sin necesidad de reentrenar el modelo completo. Esto reduce drasticamente los requisitos de computo y permite desplegar la solucion sobre una GPU de consumo.

La relevancia de este modelo radica en su enfoque practico: utiliza un VLM (vision-language model) de proposito general y lo especializa mediante PEFT para una tarea de video comprension con resultados reportados de 85,00 % de accuracy y 84,66 % de Macro F1 en validacion cruzada de 5 folds por sujeto. Es un ejemplo representativo de como adaptar modelos multimodales abiertos a dominios especificos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-VL-3B-Instruct (transformer multimodal vision-language) |
| Parametros totales | 3.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-VL-3B-Instruct soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje. La especializacion se realiza mediante LoRA, que congela los pesos del modelo base e inserta matrices de bajo rango en las capas de atencion, permitiendo un ajuste eficiente en parametros. El repositorio contiene unicamente el adaptador; el modelo base debe cargarse por separado desde `Qwen/Qwen2.5-VL-3B-Instruct`.

El entrenamiento se orienta al reconocimiento de acciones aereas. Segun la model card, se emplea un muestreo temporal diferenciado por clase: 16 frames para hitting, clapping, walking y running; 8 frames para kicking, attacking y waving. Los frames se redimensionan a 448x252 píxeles antes de introducirse en el modelo. La evaluacion se realiza mediante validacion cruzada de 5 folds por sujeto (subject-wise), lo que evita fuga de informacion entre sujetos de entrenamiento y prueba. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de acciones humanas en video aereo en 7 clases: attacking, hitting, kicking, clapping, waving, walking y running.
- Procesamiento de secuencias de video con muestreo temporal configurable (8 o 16 frames segun la clase).
- Comprension visual multimodal heredada del modelo base Qwen2.5-VL-3B-Instruct (descripcion de imagenes, respuesta a preguntas visuales).
- Generacion de texto y razonamiento multimodal gracias al decodificador de lenguaje del modelo base.
- Soporte de tool calling y function calling heredado del modelo base (no verificado especificamente para el adaptador).
- Capacidades multilingues heredadas del modelo base (no detalladas en la informacion disponible).
- No se documentan capacidades de audio ni modos de pensamiento extendido en la informacion proporcionada.

## Casos de uso

- Vigilancia aerea automatizada: el adaptador permite clasificar en tiempo real acciones como attacking o kicking en secuencias captadas por drones, facilitando la deteccion temprana de incidentes en espacios publicos o recintos.
- Analisis de multitudes y seguridad en eventos: con clases como walking y running, el modelo puede monitorizar flujos de personas y detectar comportamientos anomalos (por ejemplo, carreras en zonas restringidas) en grabaciones aereas.
- Monitorizacion de infraestructuras criticas: drones de inspeccion pueden usar el modelo para identificar actividades humanas no autorizadas (hitting, attacking) cerca de instalaciones sensibles.
- Analisis deportivo y entrenamiento: las clases kicking, running y walking permiten segmentar y etiquetar automaticamente sesiones de entrenamiento grabadas desde el aire, generando estadisticas de actividad.
- Investigacion en vision por computador: sirve como punto de partida para experimentos de reconocimiento de acciones con VLMs y PEFT, permitiendo reproducir el pipeline de entrenamiento y evaluacion con validacion cruzada por sujeto.
- Sistemas de respuesta a emergencias: integrado en plataformas de drones de rescate, puede clasificar acciones de victimas (waving, clapping) para priorizar la atencion en operaciones de busqueda y salvamento.
- Automatizacion de etiquetado de datasets: el adaptador puede pre-anotar clips de video aereo con las 7 clases, acelerando la construccion de datasets supervisados para entrenar modelos especializados.

## Benchmarks y rendimiento

Los unicos resultados publicados en la informacion disponible son los de la evaluacion del adaptador mediante validacion cruzada de 5 folds por sujeto:

| Metrica | Valor |
|---|---|
| Accuracy | 85,00 % ± 7,29 |
| Macro F1 | 84,66 % ± 7,00 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-VL-3B-Instruct requiere aproximadamente 6-8 GB en precision FP16, mas el overhead del codificador visual y el procesamiento de frames. El adaptador LoRA anade una cantidad minima de memoria adicional.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para inferencia comoda; GPUs con 8-12 GB de VRAM pueden ser suficientes en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4080 o RTX 4090, especialmente con cuantizacion del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la libreria `peft` sobre el modelo base en PyTorch. Para produccion se puede servir con vLLM (si soporta el modelo base y el adaptador), TGI o transformers. llama.cpp y Ollama requeririan conversion a GGUF del modelo base y del adaptador, lo cual no esta documentado en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mariambhd/drone-qwen25vl-3b-lora-7class | 3B (base) + LoRA | no disponible | 85,00 % accuracy (5-fold CV) | no disponible | Hugging Face |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | no disponible | no disponible | Hugging Face |
| Otros adaptadores de reconocimiento de acciones aereas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene unicamente el adaptador LoRA; es imprescindible cargar el modelo base `Qwen/Qwen2.5-VL-3B-Instruct` por separado, lo que anade dependencia y complejidad de despliegue.
- La licencia no esta especificada en la informacion disponible, por lo que no se puede confirmar si el uso comercial esta permitido. Es necesario contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- El modelo esta especializado en 7 clases concretas de acciones humanas en video aereo; no es un modelo de proposito general y su rendimiento fuera de ese dominio no esta validado.
- La evaluacion se realizo con validacion cruzada de 5 folds por sujeto, pero no se detalla el tamano del dataset ni la diversidad de condiciones (iluminacion, altitud, angulo de camara), lo que limita la generalizacion a otros entornos.
- El muestreo temporal fijo (8 o 16 frames) y el redimensionado a 448x252 pueden degradar el rendimiento en videos con acciones de duracion muy variable o resoluciones muy distintas.
- Riesgo de alucinacion y sesgos: al heredar el decodificador de lenguaje del modelo base, el adaptador podria generar descripciones incorrectas o sesgadas si se usa en modo generativo en lugar de clasificacion.
- No se documentan sesgos conocidos ni limitaciones idiomaticas especificas en la informacion proporcionada.
- El numero de descargas (13) y likes (0) sugiere que el modelo es reciente y no ha sido ampliamente validado por la comunidad.

## Enlaces

- [Hugging Face: mariambhd/drone-qwen25vl-3b-lora-7class](https://huggingface.co/mariambhd/drone-qwen25vl-3b-lora-7class)
- [Modelo base: Qwen/Qwen2.5-VL-3B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
