# andrijazz-adaption/adaption_table_image_to_latex

## Resumen

`adaption_table_image_to_latex` es un adaptador LoRA entrenado sobre el modelo base `google/gemma-4-31B-it` mediante supervisión fina (SFT) con la plataforma AutoScientist de Adaption Labs. Su propósito declarado es la conversión de imágenes de tablas a código LaTeX, una tarea relevante para pipelines de digitalización documental, publicaciones académicas y sistemas de extracción estructurada de información.

El adaptador se publica como un repositorio PEFT de 0,2 GB, con pesos en safetensors y configuración LoRA de rango 16 sobre los módulos de atención (`q_proj`, `v_proj`, `k_proj`, `o_proj`). El modelo base es un transformer de 31 000 millones de parámetros con capacidades multimodales (necesarias para procesar la imagen de entrada), aunque la model card no detalla la arquitectura interna de Gemma 4.

La relevancia de este adaptador es acotada: se trata de un ajuste especializado de un modelo grande, con un conjunto de entrenamiento pequeño (1 923 filas) y una distribución de dominios muy sesgada hacia código (93 %). No se han publicado resultados numéricos de benchmarks ni detalles sobre el proceso de evaluación más allá de referencias a gráficos no incluidos en el texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/gemma-4-31B-it` |
| Parámetros totales | 31B (modelo base); adaptador LoRA de rango 16 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos del adaptador en safetensors; el base admite cuantización estándar de transformers) |
| Idiomas soportados | inglés (`en`) |
| Licencia | other (heredada del modelo base; consultar términos de Gemma 4) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 (`lora_alpha` 32, `lora_dropout` 0,1) aplicado a las proyecciones de query, value, key y output del modelo base Gemma 4 de 31B. El entrenamiento se realizó con SFT en formato chat, con `train_on_inputs` desactivado, learning rate de 3e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,1, weight decay 0,05 y una única época. El batch size se fijó a "max" y se ejecutaron 5 evaluaciones intermedias.

El conjunto de entrenamiento consta de 1 923 filas "adaptadas" con una distribución de dominios muy desequilibrada: código 93 %, matemáticas 4 %, análisis y visualización de datos 1 %, educación académica 1 % y ciencia 0 %. Esta composición sugiere que el dataset original de tablas se transformó o filtró hacia ejemplos con contenido mayoritariamente de código, lo que puede afectar a la generalización en tablas de otros dominios. No se especifica el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Conversión de imágenes de tablas a código LaTeX, tarea principal para la que fue entrenado.
- Procesamiento multimodal de entrada (imagen + texto) heredado del modelo base Gemma 4.
- Generación de texto y razonamiento general, limitado por el alcance del ajuste.
- Soporte de conversaciones multi-turno en formato chat (el pipeline de ejemplo usa mensajes con roles).
- Capacidades de código, dado el sesgo del dataset de entrenamiento hacia ese dominio.
- No se documenta soporte explícito de tool calling, function calling, agentes o modos de razonamiento extendido en la model card.
- Idiomas: únicamente inglés declarado.

## Casos de uso

- Digitalización de tablas académicas: el adaptador recibe una imagen de una tabla extraída de un PDF o escaneo y devuelve el código LaTeX correspondiente, listo para insertar en un documento científico o un repositorio de preprints.
- Extracción estructurada en pipelines de datos: integrado en un flujo de OCR + conversión, permite transformar tablas de informes en LaTeX para su posterior parseo a CSV, JSON o bases de datos.
- Publicación técnica automatizada: generación de fragmentos LaTeX para documentación interna o manuales a partir de capturas de tablas de hojas de cálculo.
- Reconstrucción de tablas en artículos reproducibles: conversión de tablas de papers a LaTeX para replicar resultados en entornos como arXiv o JMLR.
- Asistencia a investigadores: el modelo puede integrarse en herramientas de edición científica que acepten imágenes y devuelvan código listo para compilar con pdflatex.
- Preprocesado para análisis de datos: al estar sesgado hacia código, encaja bien en tablas con valores numéricos o expresiones técnicas, aunque su rendimiento en tablas puramente textuales no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre un conjunto de test retenido in-distribution y otro específico de dominio, con gráficos de win rates y métricas de entrenamiento, pero no se incluyen cifras numéricas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para el modelo base en precisión completa (bf16): aproximadamente 62 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se requieren 80 GB o más para inferencia cómoda.
- Cuantización a 8 bits: en torno a 31 GB de VRAM; a 4 bits: en torno a 16-18 GB, lo que permite ejecución en GPUs consumer de gama alta.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; RTX 4090 (24 GB) viable con cuantización 4 bits; RTX 3090/4080 con cuantización agresiva y contexto reducido.
- El adaptador LoRA en sí ocupa 0,2 GB y puede fusionarse con el base (`merge_and_unload`) para reducir latencia.
- Opciones de despliegue: transformers + PEFT (documentado), vLLM y TGI para servir el modelo fusionado, llama.cpp/Ollama si se generan pesos GGUF a partir del modelo fusionado (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_table_image_to_latex | 31B (base) + LoRA r16 | no disponible | Tabla imagen → LaTeX | other | Hugging Face |
| google/gemma-4-31B-it | 31B | no disponible | Modelo multimodal general | Gemma terms | Hugging Face |
| Alternativas especializadas en tabla→LaTeX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de conversión tabla-imagen a LaTeX en la documentación proporcionada.

## Limitaciones y advertencias

- Dataset de entrenamiento muy sesgado hacia código (93 %), lo que puede degradar el rendimiento en tablas de dominios científicos, financieros o educativos.
- Solo se declara soporte de inglés; el comportamiento en tablas con contenido en otros idiomas no está evaluado.
- Tamaño de entrenamiento reducido (1 923 filas, 1 época), con riesgo de sobreajuste y generalización limitada.
- No se han publicado métricas numéricas de evaluación; los gráficos de win rates no permiten cuantificar la calidad real.
- Licencia "other" heredada del modelo base Gemma 4: es imprescindible revisar los términos de uso comercial de Gemma antes de desplegar en producción.
- Riesgo de alucinación inherente al modelo base, especialmente en tablas con celdas ambiguas, celdas combinadas o estructuras complejas.
- El adaptador está pensado para fusión con el base; su uso sin fusionar añade latencia y requiere PEFT en el stack.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/andrijazz-adaption/adaption_table_image_to_latex
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaption Labs: https://adaptionlabs.ai
