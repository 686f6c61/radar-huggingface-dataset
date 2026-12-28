# L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt

## Resumen

Inkling-2-Mini-heretic-NVFP4-Basalt es un empaquetado en formato Basalt del modelo Inkling-2-Mini-heretic, una edición "uncensored" (abliterated, con los mecanismos de rechazo suprimidos) del Inkling 2 Mini de Thinking Machines Lab. Se trata de un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 3.400 millones activos, con 24 capas de las cuales las 12 centrales se ejecutan tres veces, que acepta texto e imágenes en entrada. El modelo base fue editado por yanauto con Heretic 2.1.0 sobre las proyecciones de salida de atención en BF16 (21 de las 24 modificadas) y este paquete lo convierte a NVFP4/MXFP8 mediante Basalt 0.10.0 sin calibración.

La relevancia de esta ficha está en dos rasgos: por un lado, una ventana de contexto nativa de 1.048.576 tokens, poco habitual en modelos de este tamaño; por otro, el requisito estricto de GPU NVIDIA Blackwell y del motor Basalt compilado con la familia `inkling2`. El paquete pesa 19,61 GB e incluye en un único fichero los pesos, el codificador de visión y el drafter DSpark para decodificación especulativa.

Es un modelo orientado a despliegue experimental en hardware Blackwell (RTX PRO 6000 u equivalentes), no a consumo en GPU convencionales. La ficha documenta sus especificaciones, las métricas publicadas por el conversor y las advertencias de uso derivadas de la edición sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) con 24 capas; las 12 centrales se ejecutan tres veces (recursión de capas). Codificador de visión y drafter DSpark incluidos |
| Parametros totales | 26,4 mil millones (26.4B) |
| Parametros activos | 3,4 mil millones (3.4B) |
| Longitud de contexto | 1.048.576 tokens nativos; prompt más largo probado: 133.120 tokens nominales (143.445 según el recuento del motor) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, capas 0-19), MXFP8 (expertos enrutados, capas 20-23), Q8_0 (proyecciones BF16 convertidas), BF16 (cabecera de salida, embeddings, codificador de visión, drafter) y FP32 (normas, router, sesgos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack (`Inkling-2-Mini-heretic-NVFP4-MX8.basalt`, 19.606.374.312 bytes) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines Lab, una arquitectura MoE de 26,4B parámetros con 3,4B activos y 24 capas, en la que las 12 capas centrales se recorren tres veces. Thinking Machines Lab lo distribuyó en un único formato: expertos enrutados de las capas 0-19 en NVFP4, los de las capas 20-23 en MXFP8 y el resto en BF16 o FP32. Sobre ese checkpoint, yanauto aplicó Heretic 2.1.0 para editar las proyecciones de salida de atención en BF16, cambiando 21 de las 24 citadas, con el objetivo de eliminar los mecanismos de rechazo (edición "abliterated"). No se indica en la información disponible qué datos de entrenamiento, número de tokens ni métodos de alineación (RLHF/DPO) se emplearon en el modelo original.

La conversión a Basalt se realizó con `convert.py` de Basalt 0.10.0 sin calibración y con ajustes por defecto. Las únicas pérdidas de precisión añadidas son la cuantización a Q8_0 de las proyecciones BF16 (incluidas las 21 editadas) y el redondeo a Q8_0 de la cabecera de salida durante la carga; los expertos conservan los códigos y escalas de bloque originales, calculándose una escala FP32 por matriz NVFP4. El paquete incluye además el codificador de visión y el drafter DSpark, que se activa por defecto y actúa como decodificación especulativa para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activo por defecto; la intensidad del pensamiento se puede reducir, pero no desactivar por completo.
- Procesamiento de imagen y texto en entrada (pipeline `image-text-to-text`), con codificador de visión incluido en el peso; probado con una imagen pequeña de un solo color respondida correctamente.
- Llamada a herramientas (tool calling / function calling) con una media de 84,7 sobre 100 en tool-eval-bench en tres ejecuciones (88,7 a temperatura 0,6 con reglas de seguridad en el prompt de sistema); el modelo original obtiene 91,0.
- Decodificación especulativa mediante el drafter DSpark, activada por defecto.
- Contexto extremadamente largo: 1.048.576 tokens nativos.
- Modelo sin rechazo (refusal-ablated): 1 rechazo en 100 según dos jueces, frente a 81 y 90 del modelo original.
- No se documentan capacidades de audio ni de agente multipaso evaluadas de forma independiente.

## Casos de uso

- Análisis de documentos extensos: la ventana de 1.048.576 tokens permite cargar libros técnicos, expedientes o logs completos sin trocear, manteniendo razonamiento a lo largo de todo el contexto.
- Llamada a herramientas en flujos de automatización: el modelo soporta function calling con una puntuación media de 84,7/100 en tool-eval-bench, adecuada para orquestar APIs y agentes sobre datos estructurados.
- Generación de código y resolución de problemas algorítmicos: obtuvo 98,8% en HumanEval, por lo que puede integrarse en asistentes de programación o pipelines de evaluación de código.
- Razonamiento científico y matemático: 83,8% en GPQA Diamond y 97,0% en los primeros 200 problemas de GSM8K permiten usarlo en asistentes de análisis técnico y tutorización especializada.
- Procesamiento de imagen y texto combinados: el pipeline `image-text-to-text` con codificador de visión permite describir imágenes, extraer información de captures o realizar preguntas sobre documentos escaneados, aunque la validación publicada se limita a una prueba unitaria.
- Investigación sobre ediciones abliteradas: la métrica de fidelidad frente al propio checkpoint editado (KLD medio 0,0032; mismo top-1 en 97,65%) lo hace útil para comparar comportamiento refusivo frente al modelo original con la misma arquitectura.
- Despliegue en clúster con NVIDIA Blackwell: la memoria medida (19.518 MiB tras carga en RTX PRO 6000 Blackwell) permite planificar infraestructura de inferencia para prompts de hasta 133k tokens nominales.

## Benchmarks y rendimiento

Resultados publicados en la model card del conversor (ejecuciones únicas salvo tool calling y velocidad, con tres ejecuciones):

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 83,8% (166 de 198) | Razón y ciencias |
| GSM8K (primeros 200 problemas de test) | 97,0% | Sin diferencia medible frente al modelo original |
| HumanEval | 98,8% | Sin diferencia medible frente al modelo original |
| tool-eval-bench | 84,7/100 de media; 88,7 a temperatura 0,6 con reglas de seguridad | Modelo original: 91,0 |
| Refusals (jueces) | 1 rechazo en 100 con cada uno de dos jueces | Modelo original: 81 y 90 |
| Fidelidad frente al checkpoint editado | KLD medio 0,0032; mismo top-1 97,65% | — |
| Velocidad (llama-benchy 0.4.0) | No se reporta cifra de tokens/s en la información disponible | Prompt de 133.120 tokens nominales |
| Memoria | 19.518 MiB VRAM tras carga; 40.838 MiB al final de la prueba de velocidad | RTX PRO 6000 Blackwell, 96 GB |

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria: el motor Basalt debe compilarse con la familia `inkling2` (probado en 0.10.0) y requiere Blackwell para NVFP4/MXFP8.
- Memoria medida en RTX PRO 6000 Blackwell (96 GB): 19.518 MiB de VRAM tras carga y 40.838 MiB al final de la prueba de velocidad con prompts de 133.120 tokens nominales. La RAM del sistema no se midió.
- No cabe en GPUs de consumo (RTX 4090/5090 u otras): el peso del paquete es de 19,61 GB y el escenario validado requiere Blackwell con al menos 96 GB de VRAM. No hay variante de 8 bits disponible.
- Requisito de software: Basalt con `BASALT_MODELS` incluyendo `inkling2` (o `all`, valor por defecto en el Dockerfile de Basalt).
- Opciones de despliegue: únicamente el motor Basalt; no se documentan compatibilidades con vLLM, llama.cpp, Ollama o TGI en la información disponible. Existe una versión GGUF del modelo editado (yanauto/Inkling-2-Mini-heretic-GGUF) para otros motores, aunque las métricas aqui descritas corresponden al paquete Basalt.
- Latencia y throughput: no disponibles (solo se reporta uso de memoria al final de la prueba de velocidad y la longitud del prompt).

## Comparativa con modelos similares

| Modelo | Parametros / activos | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-heretic-NVFP4-Basalt (este) | 26,4B / 3,4B | 1.048.576 tokens | GPQA Diamond 83,8%; GSM8K 97,0%; HumanEval 98,8%; tool-eval-bench 84,7 | Apache-2.0 | Pack Basalt, requiere Blackwell + Basalt `inkling2` |
| jesdga/Inkling-2-Mini-Basalt (pack stock de Thinking Machines Lab) | 26,4B / 3,4B | 1.048.576 tokens | No se reportan cifras en la información disponible | no disponible | Pack Basalt oficial del autor de Basalt |
| yanauto/Inkling-2-Mini-heretic-GGUF | 26,4B / 3,4B | no disponible | No se reportan cifras en la información disponible | no disponible | GGUF para motores alternativos |
| yanauto/Inkling-2-Mini-heretic-full | 26,4B / 3,4B | no disponible | No se reportan cifras en la información disponible | no disponible | Variante con todos los expertos editados |
| Modelo original Inkling 2 Mini (Thinking Machines Lab) | 26,4B / 3,4B | 1.048.576 tokens | GPQA Diamond 83,8%; GSM8K 97,0%; HumanEval 98,8%; tool-eval-bench 91,0; rechazos 81/90 por 100 | no disponible | Publicado solo en NVFP4/MXFP8/BF16/FP32 (un único formato) |

Comparativas externas (otros modelos MoE de tamaño similar de distintos fabricantes) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored" (abliterated): la edición elimina la mayoría de rechazos, lo que incrementa el riesgo de generar contenido sensible o inapropiado en producción; requiere filtros y reglas de seguridad propias (el propio conversor observa mejora de tool calling con reglas de seguridad en el prompt).
- Riesgo de alucinación propio de un MoE grande con contexto extremadamente largo; la ventana de 1M no garantiza calidad en toda su extensión (solo se probó velocidad a 133.120 tokens nominales).
- No se documentan idiomas soportados; evaluar antes de usarlo en entornos multilingües.
- Dependencia de hardware estricta: solo NVIDIA Blackwell y motor Basalt con soporte `inkling2`. Sin Blackwell no ejecuta; sin alternativa GGUF documentada para las cuantizaciones descritas.
- Pérdida de rendimiento en tool calling frente al original (84,7 vs 91,0), atribuible probablemente a la edición abliterada.
- La conversión añade cuantización Q8_0 a las proyecciones BF16 (incluidas las editadas) y la cabecera se redondea a Q8_0 en carga; la fidelidad frente al propio checkpoint editado es alta (KLD 0,0032) pero no nula.
- Modo "thinking" activado por defecto; no se puede desactivar completamente, lo que afecta a latencia y consumo.
- La validación de visión es mínima: una sola prueba con imagen simple, sin benchmark de imagen.
- Confirmar la compatibilidad de licencia Apache-2.0 en el uso derivado, dado que el modelo base fue editado por terceros (yanauto) sobre una edición de Thinking Machines Lab y este pack es una conversión independiente no avalada por ninguna de las partes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/L3Digital/Inkling-2-Mini-heretic-NVFP4-Basalt
- Modelo base editado: https://huggingface.co/yanauto/Inkling-2-Mini-heretic
- Versión GGUF del modelo editado: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-GGUF
- Variante con todos los expertos editados: https://huggingface.co/yanauto/Inkling-2-Mini-heretic-full
- Pack Basalt oficial del modelo stock: https://huggingface.co/jesdga/Inkling-2-Mini-Basalt
- Motor Basalt (repositorio): https://github.com/jesdga95/basalt
- Documentación del modelo en Basalt: https://github.com/jesdga95/basalt/blob/v0.10.0/docs/models/inkling2.md
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del conversor: https://huggingface.co/L3Digital
