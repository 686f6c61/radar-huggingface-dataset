# Choiszt/Context-for-VLA-Planner-27B

## Resumen

Choiszt/Context-for-VLA-Planner-27B es un modelo de planificacion para robotica desarrollado por Choiszt (Shuai Liu y colaboradores) como parte del trabajo "What Should a Planner Tell an Action Model? An Empirical Study of Context Conditioning in Vision-Language-Action Models" (arXiv:2612.23105). Se trata de un fine-tuning supervisado de Qwen/Qwen3.5-27B, con 27.000 millones de parametros, orientado a generar descripciones estructuradas del estado del entorno y del siguiente paso a ejecutar, que despues consume una politica vision-language-action (VLA) separada para predecir acciones motoras.

El modelo resuelve un problema concreto de desacoplamiento en sistemas roboticos: en lugar de que la politica VLA razone directamente sobre imagenes y estado, el planner produce un bloque de texto estructurado (tarea, subobjetivo, siguiente accion, movimiento, desplazamiento, progreso, memoria, estado, layout y robot) que la politica lee como contexto. Es relevante porque los autores demuestran que esta condicion por contexto mejora sustancialmente el exito en tareas simuladas frente a baselines de solo instruccion.

El checkpoint se publica en Hugging Face con pipeline image-text-to-text, licencia Apache 2.0 heredada de Qwen3.5-27B y pesos en safetensors. El repo ocupa 54,7 GB y el modelo esta entrenado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-27B, pipeline image-text-to-text) |
| Parametros totales | 27B (segun nombre del modelo y base Qwen3.5-27B; tamano no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de Qwen3.5-27B; el campo de licencia en HF no esta disponible) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer multimodal de 27.000 millones de parametros. Choiszt congela el codificador de vision y actualiza el resto de parametros mediante fine-tuning supervisado durante una epoca sobre 34.338 puntos de llamada balanceados entre los conjuntos LIBERO, RoboMME y RoboCasa365. Cada punto se escribio en dos formatos. Los objetivos son textos generados por reglas y auditados, no etiquetas humanas libres.

El entrenamiento empleo un tamano de lote efectivo de 32, tasa de aprendizaje maxima de 1e-5, 5% de warmup y decaimiento coseno, seleccionando el checkpoint con menor perdida de validacion. No se menciona RLHF ni DPO en la informacion disponible. Una innovacion destacable del diseno es que el planner opera de forma iterativa: en cada llamada recibe la instruccion de tarea, un mosaico de camaras actual y, en llamadas posteriores, el mosaico anterior y su propia salida previa. En entrenamiento el texto previo provenia de la referencia; en despliegue el planner lee su propia salida, lo que introduce propagacion de errores entre llamadas.

## Capacidades

- Generacion de texto estructurado para planificacion robotica: produce una frase de tarea seguida de campos como subgoal, next, motion, displacement, progress, memory, status, layout y robot.
- Razonamiento multimodal sobre mosaicos de camaras (vista frontal y vista de muneca).
- Comprension de contexto temporal: compara el mosaico actual con uno anterior para estimar movimiento y progreso.
- Generacion en dos formatos (texto plano y formato de codigo mediante la instruccion "Please output code format.").
- Condicionamiento de politicas VLA: la salida se disena para ser leida por modelos como PI-0.5 y GR00T.
- Capacidad conversacional y de tool calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: si, mediante llamadas iterativas cada N pasos de control (2 en LIBERO, 6 en RoboCasa365, 10 en RoboMME).
- Capacidades multilingues: solo ingles.

## Casos de uso

- Planificacion de manipulacion robotica simulada en RoboMME: el planner recibe mosaicos de camara y la instruccion de tarea, y genera un bloque de contexto cada 10 pasos de control que la politica VLA lee para decidir acciones. Es adecuado porque fue entrenado especificamente sobre este formato y demostro 50,0% de exito cerrado con PI-0.5 frente a 15,7% del baseline de solo instruccion.
- Planificacion en RoboCasa365: el planner genera contexto cada 6 pasos de control con formato de ocho campos, util para tareas de manipulacion domestica simulada.
- Planificacion en LIBERO: genera bloques con los campos scene, progress y holding cada 2 pasos de control, orientado a tareas de manipulacion de objetos.
- Generacion de descripciones de estado para entrenamiento de politicas VLA: el planner puede usarse para producir textos de contexto que sirvan como datos de entrenamiento de politicas downstream.
- Evaluacion offline de calidad de planificacion: comparar campos generados contra referencias para medir subgoal, progress, memory, displacement y object status.
- Investigacion en condicionamiento por contexto: el modelo sirve como componente de referencia para estudiar como el texto estructurado afecta el rendimiento de politicas VLA.
- Prototipado de pipelines de robotica en simulacion: integrado en bucles de control donde la politica VLA consume el bloque de texto mas reciente.

## Benchmarks y rendimiento

| Metrica | Resultado | Baseline / referencia |
|---|---|---|
| Exito cerrado RoboMME (7 tareas, 350 episodios) con PI-0.5 | 50,0% | 15,7% (baseline solo instruccion) |
| Exito cerrado RoboMME con GR00T | 29,4% | 8,6% (baseline solo instruccion) |
| Offline replay RoboMME: subgoal exacto | 76% (1.175 llamadas) | no disponible |
| Offline replay RoboMME: progress exacto | 91% | no disponible |
| Offline replay RoboMME: memory exacto | 43% | no disponible |
| Offline replay RoboMME: displacement exacto | 29% (898 llamadas) | no disponible |
| Offline replay RoboMME: object status exacto | 17% (980 llamadas) | no disponible |
| Memory accuracy en 7 tareas RoboMME (excluyendo las 9 con video de reset no visto) | 69% | no disponible |

Los resultados de exito cerrado se obtuvieron con politicas entrenadas sobre salidas del planner 27B; los baselines de solo instruccion usan el mismo lote conjunto. La comparacion con 9B full-context uso un lote de evaluacion separado. Los datos de replay offline miden coincidencia exacta a nivel de campo con la redaccion y valores de referencia, no exito de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo de 27B en safetensors, la inferencia en precision completa requiere del orden de 54 GB de VRAM, y en cuantizacion de 4 bits del orden de 14-16 GB, pero estos valores no estan confirmados por el autor.
- GPU recomendadas: no disponible. Por tamano, cabria esperar A100 80GB, H100 80GB o varias RTX 4090 en paralelo, pero no hay datos del autor.
- Cabe en consumer GPU: no confirmado; con cuantizacion agresiva podria caber en RTX 4090 (24 GB), pero no hay datos publicados.
- Opciones de despliegue: transformers (libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible. El paper usa decodificacion greedy y genera aproximadamente 400 tokens por bloque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Context-for-VLA-Planner-27B | 27B | no disponible | Planner textual para VLA | Apache 2.0 (heredada) | Hugging Face |
| Qwen3.5-27B (base) | 27B | no disponible | Multimodal generalista | Apache 2.0 | Hugging Face |
| Planner 9B (mencionado en el paper) | 9B | no disponible | Planner textual para VLA | no disponible | no disponible |

El paper menciona una comparacion con un planner de 9B en un lote de evaluacion separado, pero no se proporcionan sus resultados en la informacion disponible. No se han identificado otros planners especificos para VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Propagacion de errores: en despliegue el planner lee su propia salida previa, por lo que un error en una llamada puede arrastrarse a llamadas posteriores.
- Memoria limitada: el campo memory solo coincide con la referencia en el 43% de las llamadas; en 9 tareas RoboMME la referencia describe un video de reset que el planner nunca ve.
- Displacement y object status tienen coincidencia exacta baja (29% y 17% respectivamente), lo que indica imprecision en la estimacion de movimiento y estado de objetos.
- Evaluacion solo en simulacion: los experimentos evaluan manipulacion simulada y no establecen fiabilidad en un robot fisico.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Licencia: Apache 2.0 heredada de Qwen3.5-27B, pero el campo de licencia en la ficha de HF no esta disponible; conviene verificar el archivo LICENSE del repo antes de uso comercial.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no se documenta explicitamente, pero al ser un modelo generativo de texto estructurado puede producir campos plausibles pero incorrectos.
- Dependencia de formato: el modelo requiere usar el mismo formato que la politica downstream vio durante el entrenamiento; un formato incorrecto degrada el rendimiento.
- Tamano del repo: 54,7 GB, lo que implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Choiszt/Context-for-VLA-Planner-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Paper: https://arxiv.org/abs/2612.23105
- Dataset de resultados de evaluacion: https://huggingface.co/datasets/Choiszt/Context-for-VLA-Results
- Ejecuciones de entrenamiento VLA en WandB: https://wandb.ai/choiszt/context-for-vla-paper
