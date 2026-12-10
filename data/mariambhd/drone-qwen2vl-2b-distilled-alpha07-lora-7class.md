# mariambhd/drone-qwen2vl-2b-distilled-alpha07-lora-7class

## Resumen

El modelo `mariambhd/drone-qwen2vl-2b-distilled-alpha07-lora-7class` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base multimodal Qwen2-VL-2B-Instruct de Alibaba Qwen. Lo desarrolla el usuario mariambhd y resuelve un problema muy concreto: el reconocimiento de acciones humanas en vídeo grabado desde drones, clasificando cada clip en una de siete categorías (attacking, hitting, kicking, clapping, waving, walking, running). No es un modelo de propósito general, sino un ajuste fino especializado para una tarea de visión por computador aplicada a vigilancia y análisis de vídeo aéreo.

El adaptador se ha obtenido mediante destilación de conocimiento a nivel de respuesta (hard-label distillation) desde un modelo profesor más grande, Qwen2.5-VL-3B con su propio adaptador LoRA, hacia el estudiante Qwen2-VL-2B. La pérdida combina entropía cruzada contra la etiqueta real y contra la etiqueta del profesor con un peso alpha de 0,7. El resultado es un adaptador ligero que se carga junto al modelo base y que, según la model card, alcanza un 82,50 % de accuracy y un macro F1 de 71,31 % en el conjunto de test, frente al 95,00 % del profesor.

Es relevante por su carácter de ejemplo reproducible de destilación multimodal aplicada a vídeo con recursos limitados: parte de un modelo de 2B parámetros, se entrena sobre 16 o 8 fotogramas por clip redimensionados a 448x252 y promedia 2,70 segundos de inferencia por vídeo. El repositorio es extremadamente pequeño (0,0 GB según Hugging Face, coherente con un adaptador LoRA) y acumula muy pocas descargas e interacciones, lo que refleja su naturaleza experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen2-VL (vision-language) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen2-VL-2B-Instruct tiene 2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el entrenamiento y la inferencia documentada usan fp16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 0.0 GB |
| Fecha de creacion | 2026-11-04 |
| Ultima actualizacion | 2026-11-06 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2-VL-2B-Instruct, un transformer multimodal que procesa imagen y texto con un codificador visual y un decodificador de lenguaje. El ajuste se realiza exclusivamente mediante LoRA en precisión fp16, por lo que los pesos del modelo base permanecen congelados y solo se entrenan las matrices de bajo rango insertadas. La entrada de vídeo se muestrea a 16 fotogramas para las clases hitting, clapping, walking y running, y a 8 fotogramas para kicking, attacking y waving; cada fotograma se redimensiona a 448x252 píxeles.

El entrenamiento emplea destilación de conocimiento a nivel de respuesta con etiquetas duras. El profesor es Qwen2.5-VL-3B combinado con el adaptador `mariambhd/drone-qwen25vl-3b-lora-7class` en fp16, y el estudiante es Qwen2-VL-2B con LoRA. La función de pérdida es `(1 - alpha) * CE(etiqueta real) + alpha * CE(etiqueta del profesor)` con alpha = 0,7, de modo que el estudiante prioriza imitar al profesor pero conserva señal de las etiquetas ground truth. La mejor época según pérdida de validación fue la primera. La partición de datos corresponde al fold 3 de validación cruzada del profesor: sujetos de entrenamiento [1, 2, 5, 6, 7, 9, 10], validación [3] y test [4, 8], con la particularidad de que los sujetos de test no fueron vistos por ninguno de los dos modelos.

## Capacidades

- Clasificación de acciones humanas en vídeo aéreo (grabado desde dron) en siete clases: attacking, hitting, kicking, clapping, waving, walking, running.
- Procesamiento de vídeo multimodal: acepta secuencias de fotogramas junto con una instrucción textual y devuelve la etiqueta de acción.
- Comprensión visual y de lenguaje heredada del modelo base Qwen2-VL-2B-Instruct (descripción de imágenes, respuesta a preguntas visuales), aunque el adaptador está especializado en la tarea de clasificación.
- No se documenta soporte de tool calling ni function calling específico para este adaptador.
- No se documenta capacidad de agentes ni razonamiento multi-paso más allá de lo que ofrece el modelo base.
- No se documenta soporte multilingüe específico ni modo de razonamiento explícito (etiquetas think) en la información proporcionada.

## Casos de uso

- Vigilancia con drones en entornos controlados: el adaptador clasifica clips de vídeo aéreo en las siete acciones entrenadas, lo que permite generar alertas automáticas cuando se detectan conductas como attacking, hitting o kicking en zonas monitorizadas.
- Análisis forense de grabaciones aéreas: dado un vídeo de un dron, se puede segmentar y etiquetar por acción para facilitar la revisión posterior por parte de analistas, con un coste de 2,70 s por clip.
- Monitorización de seguridad en recintos: integrado en un pipeline que extrae fotogramas de cámaras aéreas, el modelo puede etiquetar acciones de personas (walking, running, waving) para detectar anomalías de comportamiento.
- Investigación en reconocimiento de acciones: sirve como referencia reproducible de destilación multimodal sobre un modelo de 2B, útil para experimentar con técnicas de knowledge distillation en vídeo.
- Prototipado de sistemas de alerta temprana: al ser un adaptador ligero sobre un modelo de 2B, puede desplegarse en entornos con recursos moderados para validar casos de uso antes de escalar a modelos mayores.
- Clasificación por lotes de archivos de vídeo de dron: el modelo puede procesar clips de forma secuencial y asignar etiquetas para construir datasets anotados o índices de búsqueda por acción.
- Docencia y demostraciones de PEFT: el adaptador ilustra el flujo completo de cargar un modelo base con `PeftModel.from_pretrained` y aplicar un ajuste especializado, útil en cursos de visión por computador.

## Benchmarks y rendimiento

Resultados en el conjunto de test (sujetos [4, 8]) según la model card:

| Modelo | Accuracy | Macro F1 | Weighted F1 |
|---|---|---|---|
| Profesor (Qwen2.5-VL-3B + LoRA) | 95,00 % | 96,43 % | 95,00 % |
| Estudiante (Qwen2-VL-2B + este adaptador) | 82,50 % | 71,31 % | 79,83 % |

Tiempo medio de inferencia: 2,70 s por vídeo. La propia model card advierte de que el conjunto de test es pequeño (2 sujetos), por lo que las diferencias no son estadísticamente fiables. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al cargar el modelo base Qwen2-VL-2B-Instruct en fp16 junto con el adaptador LoRA, se requiere aproximadamente el espacio de los pesos del modelo base (del orden de varios GB) más el adaptador, que es muy pequeño.
- GPU recomendadas: no especificadas en la información proporcionada. Por el tamaño del modelo base (2B), es plausible su ejecución en GPUs de consumo, aunque no se confirma en la model card.
- Cabe en GPU de consumo: no confirmado; el modelo base de 2B en fp16 es compatible con GPUs consumer de gama alta, pero no hay datos oficiales en la información disponible.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` (Qwen2VLForConditionalGeneration) y `peft` (PeftModel). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,70 s por vídeo de media según la model card, con los fotogramas y el redimensionado indicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2-VL-2B + LoRA) | 2B (base) + LoRA | No disponible | 82,50 % accuracy / 71,31 % macro F1 | No disponible | Hugging Face (adaptador) |
| Profesor (Qwen2.5-VL-3B + LoRA) | 3B (base) + LoRA | No disponible | 95,00 % accuracy / 96,43 % macro F1 | No disponible | Hugging Face (adaptador) |
| Qwen2-VL-2B-Instruct (base sin ajuste) | 2B | No disponible | No evaluado en esta tarea en la información disponible | No disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de reconocimiento de acciones en vídeo aéreo en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de test es muy reducido (2 sujetos), por lo que las métricas de accuracy y F1 no son estadísticamente robustas y pueden no generalizar.
- El adaptador solo reconoce siete clases concretas; cualquier acción fuera de ese conjunto se clasificará erróneamente en una de las siete.
- Depende de un preprocesado muy específico: mismo prompt, mismos recuentos de fotogramas (16 u 8 según la clase) y redimensionado a 448x252. Desviarse de estas condiciones puede degradar el rendimiento.
- La licencia no está especificada, lo que impide confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue en producción.
- No se documentan sesgos conocidos, pero al entrenarse con sujetos concretos y una tarea de vigilancia, puede presentar sesgos demográficos o de contexto no evaluados.
- Riesgo de alucinación inherente al modelo base de lenguaje, aunque la tarea de clasificación cerrada lo reduce.
- No se especifican idiomas soportados ni longitud de contexto; el uso previsto es la clasificación de vídeo, no la conversación.
- El repositorio tiene un tamaño de 0,0 GB y muy pocas descargas (6) e interacciones (0 likes), lo que sugiere un estado experimental y sin validación externa.
- La model card indica que la mejor época fue la primera, lo que puede indicar sobreajuste rápido o un margen de mejora limitado en el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mariambhd/drone-qwen2vl-2b-distilled-alpha07-lora-7class
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Adaptador del profesor: https://huggingface.co/mariambhd/drone-qwen25vl-3b-lora-7class
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
