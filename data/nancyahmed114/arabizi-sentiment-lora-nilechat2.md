# nancyahmed114/arabizi-sentiment-lora-nilechat2

## Resumen

Arabizi Sentiment LoRA on NileChat-4B es un adaptador LoRA de clasificación de sentimiento en tres clases (negativo, neutro, positivo) para texto en arabizi egipcio, es decir, árabe dialectal escrito con caracteres latinos y dígitos (por ejemplo, "3" para la letra ain o "7" para la ha). Lo desarrolla la usuaria de Hugging Face nancyahmed114 y se publica como adaptador PEFT sobre el modelo base MBZUAI-Paris/Nile-Chat-4B, un modelo de lenguaje de 4.000 millones de parámetros orientado a árabe y dialectos egipcios.

El problema que resuelve es concreto: el arabizi es un registro muy informal, sin ortografía normalizada y escasamente representado en los corpus de análisis de sentimiento en árabe estándar. El adaptador ajusta el modelo base para emitir una etiqueta de sentimiento sobre este registro, con una mejora declarada por el autor de 0,781 a 0,909 en macro F1 y de 0,794 a 0,908 en exactitud respecto a la línea base.

Es relevante por su tamaño reducido (repositorio de 0,2 GB, adaptador de rango 8) y por su enfoque de eficiencia: se entrena con cuantización de 4 bits NF4 y se sirve como adaptador sobre el modelo base cuantizado, lo que permite desplegarlo en hardware modesto. La información publicada es escasa: no hay pipeline declarado, ni licencia, ni detalles sobre el conjunto de datos de entrenamiento más allá del esquema de balanceo de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only causal (MBZUAI-Paris/Nile-Chat-4B) |
| Parametros totales | No disponible para el adaptador; modelo base de 4B (4.000 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | 4 bits NF4 con BitsAndBytes (bnb_4bit_quant_type='nf4', compute dtype bfloat16); el adaptador se distribuye en safetensors |
| Idiomas soportados | Árabe (ar), con foco en árabe egipcio en escritura arabizi |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el modelo base se carga aparte |
| Rango LoRA | r=8, alpha=16 |
| Modulos objetivo | q_proj, v_proj |
| Tamano del repositorio | 0,2 GB |
| Etiquetas de salida | 0 = negative, 1 = neutral, 2 = positive |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Nile-Chat-4B, un modelo causal de 4.000 millones de parámetros del que la model card no detalla la arquitectura interna más allá de su naturaleza transformer. El ajuste es un LoRA clásico de bajo rango: r=8, alpha=16, inyectado únicamente en las proyecciones q_proj y v_proj de la atención. El entrenamiento se realizó con cuantización de 4 bits NF4 mediante BitsAndBytes, lo que reduce la huella de memoria del modelo base durante el ajuste.

Los detalles de entrenamiento declarados son cinco épocas con parada temprana y paciencia de 3, junto con un muestreo ponderado por frecuencia inversa calculado automáticamente a partir del recuento de clases del conjunto de entrenamiento, para compensar el desbalance entre negativo, neutro y positivo. No se especifica el número de ejemplos de entrenamiento, la composición del corpus, la procedencia de las anotaciones ni si hubo una fase de alineación adicional (RLHF o DPO); tampoco se documenta ninguna innovación técnica más allá del propio ajuste LoRA.

## Capacidades

- Clasificación de sentimiento en tres clases (negativo, neutro, positivo) sobre texto en arabizi egipcio.
- Manejo de escritura arabizi con dígitos sustitutos de letras árabes, el registro informal típico de redes sociales y mensajería.
- Comprensión de árabe dialectal egipcio heredada del modelo base Nile-Chat-4B.
- Generación de texto conversacional y razonamiento básico heredados del modelo base, aunque el adaptador está especializado en la tarea de clasificación.
- Soporte de tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el adaptador no está entrenado para ello.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento explícito (etiquetas think): no documentado.

## Casos de uso

- Moderación de comentarios en redes sociales egipcias: clasificar en tiempo real comentarios escritos en arabizi como negativos, neutros o positivos para priorizar revisiones humanas o activar respuestas automáticas.
- Análisis de opinión de producto en comercio electrónico regional: procesar reseñas y valoraciones informales de usuarios egipcios que escriben en caracteres latinos y obtener una señal de sentimiento agregada por producto.
- Monitorización de reputación de marca: ingerir menciones en plataformas sociales, clasificarlas con el adaptador y construir series temporales de sentimiento por campaña o por mercado.
- Enrutado en atención al cliente: etiquetar los mensajes entrantes de un chat de soporte para derivar los negativos a agentes humanos y los neutros a respuestas automatizadas, aprovechando el bajo coste del adaptador de 0,2 GB.
- Investigación en lingüística de dialectos: etiquetar corpus de arabizi egipcio para estudios de variación dialectal o para construir conjuntos de datos de sentimiento anotados a escala.
- Enriquecimiento de pipelines de analítica de datos: añadir una columna de sentimiento a volcados de mensajes o tuits en arabizi dentro de un ETL, ejecutando el modelo en 4 bits sobre una GPU de consumo.
- Evaluación comparativa de modelos base: servir como referencia ligera para medir cuánto aporta un ajuste LoRA de rango 8 frente al modelo base sin ajustar en una tarea dialectal concreta.

## Benchmarks y rendimiento

Los únicos datos publicados son los de la model card, medidos sobre un conjunto de evaluación no descrito (no se indica tamaño ni procedencia):

| Metrica | Baseline (Nile-Chat-4B) | Fine-tuned (adaptador LoRA) |
|---|---|---|
| Macro F1 | 0,781 | 0,909 |
| Accuracy | 0,794 | 0,908 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni en otros benchmarks estándar dentro de la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con el modelo base de 4B en 4 bits NF4, el peso ocupa aproximadamente 2-2,5 GB; sumando el adaptador, la caché KV y el overhead de activaciones, un despliegue cómodo requiere del orden de 4-6 GB de VRAM. En bfloat16 sin cuantizar, el modelo base necesitaría unos 8 GB solo para los pesos.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para despliegues de mayor throughput; una RTX 3060 de 12 GB o una RTX 4060 Ti de 16 GB son suficientes para inferencia en 4 bits.
- Cabe en GPU de consumo: sí, en 4 bits cabe en tarjetas de 6-8 GB o superiores, siempre que se use la carga cuantizada que muestra la model card.
- Opciones de despliegue: transformers con BitsAndBytes y PEFT (el flujo documentado por el autor); vLLM y TGI admiten adaptadores LoRA, aunque requerirían convertir el adaptador y verificar compatibilidad con el modelo base; llama.cpp u Ollama requerirían fusionar el adaptador en los pesos y convertir a GGUF, lo que no está documentado por el autor.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nancyahmed114/arabizi-sentiment-lora-nilechat2 | Adaptador LoRA sobre base de 4B | No disponible | Clasificación de sentimiento en arabizi egipcio | No disponible | Hugging Face, 11 descargas |
| MBZUAI-Paris/Nile-Chat-4B (modelo base) | 4B | No disponible | Chat en árabe y dialectos | No disponible en esta ficha | Hugging Face |
| Adaptadores de sentimiento en árabe estándar | Variable | Variable | Sentimiento en árabe formal | Variable | Depende del repositorio |

No se dispone de datos de benchmarks comunes ni de una comparación directa verificable con alternativas de la misma categoría dentro de la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, por lo que no puede confirmarse el uso comercial; es imprescindible verificar también la licencia del modelo base Nile-Chat-4B antes de cualquier despliegue en producción.
- El adaptador está especializado en árabe egipcio en escritura arabizi; su comportamiento en árabe estándar, en otros dialectos o en texto latino convencional no está documentado y probablemente degrade.
- No se especifica el conjunto de evaluación: las métricas de 0,909 de macro F1 y 0,908 de exactitud no son reproducibles ni comparables con otros trabajos sin conocer el test set.
- El desbalance de clases se mitiga con muestreo ponderado, pero no se publican métricas por clase, de modo que el rendimiento en la clase neutra o en casos límite es desconocido.
- Riesgo de alucinación y de deriva conversacional: al ser un modelo generativo adaptado a clasificación, la salida debe restringirse y validarse; no se documenta un formato de prompt ni un esquema de salida estructurada.
- El repositorio tiene 11 descargas y ningún like, sin validación independiente por parte de la comunidad.
- La fecha de creación indicada (2026-08-12) es posterior a la fecha actual en el momento de redactar esta ficha, lo que sugiere un posible error en los metadatos del repositorio.
- El adaptador solo modifica q_proj y v_proj con rango 8; la capacidad de ajuste es limitada y puede no capturar fenómenos lingüísticos complejos del arabizi.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/nancyahmed114/arabizi-sentiment-lora-nilechat2
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de BitsAndBytes: https://huggingface.co/docs/transformers/main/en/quantization/bitsandbytes
