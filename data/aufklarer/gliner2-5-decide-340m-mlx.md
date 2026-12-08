# aufklarer/GLiNER2.5-Decide-340M-MLX

## Resumen

GLiNER2.5-Decide-340M-MLX es la conversión al formato MLX del modelo fastino/GLiNER2.5-Decide, un extractor de información basado en un encoder DeBERTa-v3-large con las cabezas propias de GLiNER2 para clasificación y extracción de spans. No es un modelo generativo: dada una entrada de texto y un esquema de etiquetas, devuelve una probabilidad por etiqueta (clasificación de etiqueta única) o fragmentos literales del texto original (extracción de entidades). La conversión la firma el usuario aufklarer y está pensada para inferencia nativa en Apple Silicon mediante el módulo GLiNER de speech-swift.

El interés práctico del modelo reside en su especialización: sustituye a un LLM en tareas de enrutamiento y extracción con un coste computacional mínimo (340M parámetros, FP32) y una latencia de milisegundos en hardware de consumo. En una máquina Apple M5 Pro, la mediana de una petición completa de clasificación con seis etiquetas es de 11,1 ms y la de extracción con dos etiquetas, 12,6 ms, con un pico de memoria de 2,55 GB.

Los pesos se han convertido sin reentrenamiento desde el checkpoint upstream (revisión 7ee5da4c), y la fidelidad respecto al modelo PyTorch original es alta: en 24 casos de referencia las etiquetas, spans y offsets coinciden, con una diferencia máxima de confianza de 0,0005. La licencia es Apache-2.0, lo que facilita su uso comercial, aunque el soporte lingüístico se limita al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DeBERTa-v3-large con cabezas de span y clasificación GLiNER2 |
| Parametros totales | 340M (cifra del modelo upstream) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens codificados (esquema y texto juntos) |
| Tipos de cuantizacion | FP32 (float32 en pesos y activaciones); el repo solo publica la variante FP32 |
| Idiomas soportados | Inglés |
| Licencia | Apache-2.0 (pesos); MIT para el código de conversión gliner2-mlx |
| Formato de pesos | safetensors (weights.safetensors, 1.945,8 MB); tokenizer.json Unigram con tokens de esquema GLiNER |
| Precisión | FP32 |
| Hash SHA-256 de pesos | 463550909d8def2a009eaeca3b19628fea3c831abd99bf561d2002ecd6e96361 |
| Tamaño del repositorio | 1,9 GB |
| Librería | MLX |
| Pipeline | text-classification (también token-classification / NER) |

## Arquitectura y entrenamiento

El modelo combina un encoder DeBERTa-v3-large con las cabezas de GLiNER2, que operan sobre representaciones de span y sobre la clasificación de etiquetas. La entrada es un par formado por el texto y un esquema de etiquetas; el modelo puntúa cada etiqueta o localiza los fragmentos del texto que corresponden a cada una. La ventana efectiva es de 512 tokens codificados, contando conjuntamente el esquema y el texto, lo que condiciona el diseño de los prompts de etiquetas en producción.

Esta versión MLX es una conversión de pesos sin reentrenamiento, realizada a partir del checkpoint upstream fastino/GLiNER2.5-Decide en la revisión 7ee5da4c2415e32259bcdc0b1a7367c32ce8d6f6. No se documentan en la información disponible los detalles del dataset de entrenamiento original, el número de tokens, ni si hubo fases de ajuste con RLHF o DPO. La innovación técnica relevante de esta ficha es la propia conversión a MLX, que permite ejecutar el modelo de forma nativa en Apple Silicon con fidelidad prácticamente idéntica al original (diferencia máxima de confianza de 0,0005 frente a una puerta de 0,001). La conversión sigue el trabajo gliner2-mlx de Andrew Chen Wang, publicado bajo licencia MIT.

## Capacidades

- Clasificación de etiqueta única: devuelve una probabilidad para cada etiqueta del esquema proporcionado, útil para enrutamiento de intenciones.
- Extracción de entidades (NER): devuelve spans del texto original con offsets en UTF-16, no texto generado.
- Esquemas de etiquetas dinámicos: las etiquetas se definen en tiempo de inferencia, sin reentrenamiento.
- Enrutamiento de comandos: clasificación de utterances en categorías como creación de recordatorios, envío de mensajes u otras.
- Extracción de entidades tipadas: personas, horas, fechas y otras categorías declaradas en el esquema.
- Inferencia nativa en Apple Silicon mediante MLX y el módulo GLiNER de speech-swift.
- Interfaz de línea de comandos incluida (speech gliner classify / extract) con salida JSON opcional.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: con un esquema de etiquetas como create_reminder, send_message u other, el modelo clasifica la utterance en 11,1 ms de mediana en un M5 Pro, lo que permite decidir la acción antes de invocar cualquier LLM.
- Extracción de entidades en pipelines de voz a texto: tras la transcripción, el modelo localiza personas, horas y fechas con offsets UTF-16, de modo que el código posterior puede normalizar los valores sin reparsear el texto completo.
- Preprocesado barato antes de un modelo grande: usar GLiNER2.5-Decide para descartar o etiquetar peticiones simples y reservar el LLM generativo solo para los casos que lo requieran, reduciendo coste y latencia.
- Aplicaciones macOS e iOS nativas: al ejecutarse sobre MLX y speech-swift, puede integrarse en apps de Apple Silicon sin servidores externos ni dependencias de Python en producción.
- Anonimización y etiquetado de datos: extracción de menciones de personas u otras categorías sensibles en lotes de texto en inglés para su posterior enmascarado.
- Estructuración de formularios y comandos: clasificación de campos libres en categorías predefinidas y extracción de los valores literales que el usuario ha escrito, manteniendo la trazabilidad al texto original.
- Evaluación y prototipado rápido de esquemas: la CLI con salida JSON permite probar distintos conjuntos de etiquetas sobre un corpus antes de fijar el diseño del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son mediciones de latencia y memoria del autor de la conversión, realizadas en un Apple M5 Pro en reposo, un proceso por variante y el modelo cargado una sola vez, con mediana de peticiones completas incluyendo tokenización (16 casos de enrutamiento con seis etiquetas, 8 casos de extracción con dos etiquetas, cinco llamadas cronometradas tras cinco calentamientos):

| Métrica | Valor |
|---|---|
| Latencia de enrutamiento (mediana) | 11,1 ms |
| Latencia de extracción (mediana) | 12,6 ms |
| Pico de memoria del proceso | 2,55 GB |
| Fidelidad frente a PyTorch upstream (24 casos) | Etiquetas, spans y offsets idénticos; diferencia máxima de confianza 0,0005 (puerta 0,001) |

## Requisitos de hardware

- VRAM/memoria estimada: el pico de proceso medido es de 2,55 GB en FP32; los pesos ocupan 1.945,8 MB.
- Hardware objetivo: Apple Silicon con MLX; las mediciones publicadas corresponden a un Apple M5 Pro.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles para esta conversión MLX; el modelo upstream en PyTorch podría ejecutarse en GPU, pero no se documentan requisitos en la información proporcionada.
- Cabe en equipos de consumo con memoria unificada suficiente (el pico medido de 2,55 GB lo permite en configuraciones de 8 GB o más), siempre que se use el stack MLX.
- Opciones de despliegue: MLX mediante speech-swift (módulo GLiNER) y su CLI `speech gliner`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: 11,1 ms por petición de clasificación y 12,6 ms por petición de extracción en M5 Pro, según la medición del autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiNER2.5-Decide-340M-MLX (este) | 340M | 512 tokens | Clasificación y extracción de spans, MLX | Apache-2.0 | Hugging Face, stack MLX |
| fastino/GLiNER2.5-Decide (upstream) | 340M | 512 tokens | Clasificación y extracción de spans, PyTorch | Apache-2.0 | Hugging Face |
| LLM generativo de propósito general | no disponible | no disponible | Generación de texto con prompting para extracción | variable | variable |

La comparación con LLMs generativos es cualitativa: este modelo no genera texto y está especializado en etiquetado y extracción, por lo que sustituye al LLM en esas tareas concretas con menor latencia y memoria, a costa de perder flexibilidad y cobertura lingüística. No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo inglés: no hay soporte documentado para castellano ni otros idiomas.
- Ventana de 512 tokens compartida entre esquema y texto, lo que limita la longitud de las entradas y el número de etiquetas simultáneas.
- No genera texto: no sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- Las probabilidades son puntuaciones del modelo, no garantías; deben calibrarse o umbralizarse en producción.
- Los spans de entidades son menciones literales: fechas y horas se devuelven como texto y su normalización corre a cargo del código cliente.
- Los offsets son UTF-16, un detalle relevante para integraciones en Swift y para textos con caracteres fuera del plano básico.
- Riesgo de alucinación estructural bajo, al no generar texto, pero pueden aparecer falsos positivos en etiquetas ambiguas o spans solapados.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento original en la información disponible.
- La licencia Apache-2.0 permite uso comercial de los pesos; el código de conversión gliner2-mlx es MIT. Conviene revisar los términos del stack speech-swift por separado.
- Esta conversión está atada a MLX y Apple Silicon; para otros entornos debe usarse el modelo upstream en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/GLiNER2.5-Decide-340M-MLX
- Modelo upstream: https://huggingface.co/fastino/GLiNER2.5-Decide
- Paper de GLiNER2: https://arxiv.org/abs/2507.18546
- Conversión gliner2-mlx: https://github.com/Andrew-Chen-Wang/gliner2-mlx
- speech-swift: https://github.com/soniqo/speech-swift
