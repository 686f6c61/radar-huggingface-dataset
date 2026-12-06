# chenbuchen/PilotAgent-Qwen3-VL-8B

## Resumen

PilotAgent-Qwen3-VL-8B es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario chenbuchen, especializado en visualización científica de datos mediante Python. El modelo se ha entrenado con aprendizaje por refuerzo agéntico multi-turno (GRPO) usando la librería `verl` sobre 2 GPU NVIDIA B300, siguiendo un bucle iterativo de escritura de código, renderizado headless e inspección visual del resultado para refinar la figura generada.

Se trata por tanto de un checkpoint de investigación orientado a una tarea muy concreta: dado un objetivo de visualización, el modelo genera código Python (presumiblemente basado en matplotlib u otras librerías), ejecuta el renderizado sin interfaz gráfica, inspecciona la imagen resultante y corrige el código en sucesivas iteraciones hasta alcanzar el resultado deseado. Esta capacidad de "ver y corregir" es lo que distingue al modelo de un generador de código estático.

Con 8.767.123.696 parámetros (aproximadamente 8,77 mil millones) y un repositorio de 17,5 GB en safetensors, el modelo hereda la arquitectura y ventana de contexto de Qwen3-VL-8B-Instruct, si bien el autor no detalla estas especificaciones en la model card. Es relevante ahora porque ejemplifica una tendencia creciente: el uso de RL agéntico con feedback visual para tareas de ingeniería donde la verificación del resultado es inherentemente multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda de Qwen3-VL-8B-Instruct; detalles no disponibles) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible (heredada de Qwen3-VL-8B-Instruct, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal con capacidad de procesar texto e imágenes, y se ajusta mediante aprendizaje por refuerzo agéntico multi-turno con el algoritmo GRPO (Group Relative Policy Optimization) implementado en la librería `verl`. El entrenamiento se realizó sobre 2 GPU NVIDIA B300, un dato relevante porque indica que el proceso de RL requirió hardware de gama muy alta, aunque el modelo resultante sea de 8,77 mil millones de parámetros.

El bucle de entrenamiento descrito en la model card es explícitamente iterativo: el agente escribe código Python, lo ejecuta en un entorno headless (sin pantalla), renderiza la visualización resultante, inspecciona visualmente la imagen generada y refina el código en función de lo observado. El dataset utilizado se publica como `chenbuchen/ChartVis` en Hugging Face. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases adicionales de SFT o DPO más allá del GRPO.

La innovación técnica principal es el uso de la inspección visual como señal de recompensa dentro del bucle de RL, lo que entrena al modelo para autocorregir errores de visualización (etiquetas solapadas, escalas incorrectas, colores ilegibles) que un generador de código de un solo paso no detectaría.

## Capacidades

- Generación de código Python para visualización científica de datos (gráficos, figuras, plots).
- Razonamiento agéntico multi-turno: planifica, ejecuta, observa el resultado y refina.
- Inspección visual de imágenes renderizadas para detectar defectos en la figura.
- Renderizado headless: el modelo está entrenado para trabajar en entornos sin interfaz gráfica.
- Capacidades multimodales heredadas de Qwen3-VL-8B-Instruct (comprensión de imagen y texto).
- No se especifica en la información disponible soporte explícito de tool calling o function calling más allá del bucle de ejecución de código.
- Capacidades multilingües: no disponibles en la model card.

## Casos de uso

- Generación automática de figuras para publicaciones científicas: el modelo recibe una descripción o un dataset y produce código Python que renderiza la figura, la inspecciona y corrige solapamientos de etiquetas o escalas antes de entregar el resultado final.
- Pipelines de informes automatizados: integrado en un sistema que genera informes periódicos, el modelo puede producir gráficos consistentes y verificar visualmente que cada figura es legible antes de incluirla en el documento.
- Asistente de análisis exploratorio de datos: dado un DataFrame, el agente propone visualizaciones, las renderiza, detecta problemas (ejes truncados, leyendas confusas) y las refina de forma autónoma.
- Corrección de código de plotting existente: el modelo puede recibir un script de matplotlib que produce una figura defectuosa, ejecutarlo, inspeccionar la salida y proponer una versión corregida.
- Docencia y formación en visualización: el bucle de refinamiento del modelo sirve como ejemplo didáctico de cómo iterar sobre una figura hasta que sea correcta y legible.
- Evaluación de calidad de visualizaciones: el modelo puede actuar como revisor automático que inspecciona figuras generadas por otros sistemas y señala defectos visuales concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (MMLU, HumanEval, GSM8K ni métricas específicas de visualización) ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 17,5 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para uso cómodo.
- En cuantización de 8 bits: alrededor de 9 GB de pesos, viable en GPU de 16 GB.
- En cuantización de 4 bits: alrededor de 5 GB de pesos, viable en GPU consumer de 8-12 GB (aunque la cuantización no está publicada por el autor y habría que generarla).
- GPU recomendadas: A100 40/80 GB, H100, o RTX 4090 (24 GB) para fp16. El entrenamiento se realizó en 2x NVIDIA B300, hardware no necesario para inferencia.
- Cabe en GPU consumer: sí, en RTX 4090 en bf16 y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: vLLM (soporte de Qwen3-VL a confirmar según versión), transformers con `Qwen3VLForConditionalGeneration`, llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PilotAgent-Qwen3-VL-8B | 8,77 B | no disponible | RL agéntico para visualización | no disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | ~8 B | no disponible en esta ficha | Multimodal generalista | según Qwen | Hugging Face |
| Alternativas de generación de código para plotting | no disponible | no disponible | Generación de código de un solo paso | varía | varía |

La comparación directa con el modelo base Qwen3-VL-8B-Instruct es la más relevante: PilotAgent añade el bucle agéntico de refinamiento visual, pero hereda todas las limitaciones y capacidades generales del base. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a visualización científica de datos; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sesgos: no documentados en la model card; al heredar de Qwen3-VL-8B-Instruct, arrastra los sesgos del modelo base y del dataset ChartVis.
- Riesgo de alucinación: el bucle de inspección visual mitiga errores de figura, pero no garantiza corrección semántica de los datos representados.
- Licencia no especificada: no se indica la licencia del checkpoint, lo que impide evaluar su uso comercial con seguridad. Habría que consultar la licencia del modelo base Qwen3-VL-8B-Instruct.
- Idiomas no documentados: se desconoce si el ajuste conserva el multilingüismo del base.
- Contexto no documentado: la ventana de contexto efectiva tras el ajuste no se especifica.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes de uso en producción.
- Requiere un entorno de ejecución de código aislado y seguro para el bucle agéntico; el sandboxing es responsabilidad del integrador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chenbuchen/PilotAgent-Qwen3-VL-8B
- Repositorio de código: https://github.com/chenqaq123/PilotAgent
- Dataset ChartVis: https://huggingface.co/datasets/chenbuchen/ChartVis
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
