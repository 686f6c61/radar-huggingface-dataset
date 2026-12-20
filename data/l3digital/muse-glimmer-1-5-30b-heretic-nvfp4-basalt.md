# L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt es un empaquetado en formato Basalt (NVFP4) del modelo Muse-Glimmer-1.5-30B-Heretic de synthetic0x, una edición "abliterated" (reducción de rechazos) del modelo multimodal Muse Glimmer 1.5 30B de Meta. Se trata de un modelo denso de 30.000 millones de parámetros con 52 capas y torre de visión, capaz de procesar entradas de imagen y texto. La conversión la ha realizado L3Digital, que ha cuantizado los pesos de texto a NVFP4 mediante GPTQ post-entrenamiento y los ha empaquetado junto con la torre de visión de Meta y el drafter DFlash 2 NVFP4 en un único archivo autónomo de 19,3 GB.

La relevancia de este paquete radica en que permite decodificación especulativa dentro del motor Basalt sin necesidad de un segundo archivo, y está orientado a GPUs NVIDIA Blackwell. La edición de synthetic0x modifica exactamente 104 matrices de texto (proyecciones `self_attn.o_proj` y `mlp.down_proj` en las 52 capas), dejando intactos el resto de tensores, incluida la torre de visión y el embedding. La cuantización NVFP4 de los pesos de texto es propia de L3Digital y sigue un recetario distinto al de la release NVFP4 oficial de Meta, que empleó cuantización en el bucle de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + torre de visión) |
| Parametros totales | 30B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala E4M3 cada 16 valores y escala FP32 por tensor); W4A4 para MLP gate/up/down con escalas de entrada estáticas; W4A16 para atención q/k/v/o/gate, embedding y output head; normas en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`, archivo único de 19,3 GB); requiere Basalt v0.10.0 o superior con soporte `museglimmer` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con 52 capas y una torre de visión integrada, lo que lo habilita para tareas image-text-to-text. La edición Heretic de synthetic0x aplica una modificación de reducción de rechazos que altera únicamente 104 matrices de texto (las proyecciones de salida de atención y de bajada del MLP en cada una de las 52 capas), verificada tensor a tensor contra la release BF16 de Meta: los otros 1.332 tensores, incluidos embedding, output head y toda la torre de visión, son idénticos.

La cuantización NVFP4 se realizó con NVIDIA Model Optimizer 0.49.0 en modo post-entrenamiento con GPTQ, bloque de 128 y damping de 0,01, sobre 512 bloques de 2.048 tokens (1.048.576 tokens) extraídos de cuatro conjuntos de datos públicos. El proceso tardó 70 minutos en una GPU de 96 GB. La torre de visión se tomó sin cambios de la release NVFP4 de Meta (MXFP8 para atención y segunda capa MLP, NVFP4 para primera capa MLP, BF16 para adaptador y proyección), al igual que el tokenizer, la plantilla de chat y los archivos de configuración. El drafter DFlash 2 NVFP4 de Meta se incrusta sin modificar para permitir decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto).
- Procesamiento de imágenes mediante torre de visión integrada.
- Decodificación especulativa nativa gracias al drafter DFlash 2 embebido en el paquete.
- Capacidad de conversación multi-turno con plantilla de chat incluida.
- Edición "uncensored/abliterated": reducción de rechazos en las respuestas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistencia visual en atención al cliente: el modelo puede recibir capturas de pantalla o fotos de producto junto con texto para resolver consultas, aprovechando la torre de visión y la ventana de contexto conversacional (longitud exacta no disponible).
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos combinando entrada visual y texto, útil en pipelines de automatización documental.
- Generación de descripciones y etiquetado de imágenes a escala: el paquete único y la decodificación especulativa reducen la latencia en entornos de producción con GPU Blackwell.
- Investigación sobre alineación y edición de modelos: la edición Heretic permite estudiar el efecto de la reducción de rechazos sobre un modelo de 30B con torre de visión intacta, comparando contra la release BF16 original.
- Evaluación de cuantización NVFP4: el paquete sirve como caso de estudio de cuantización post-entrenamiento frente a la cuantización en bucle de Meta, con test de fidelidad incluido en la model card.
- Despliegue en entornos con VRAM limitada: con 18,0 GiB de GPU tras la carga en una RTX PRO 6000 Blackwell, cabe en GPUs profesionales de 24 GB o superiores con margen para caché KV.
- Prototipado de agentes multimodales con Basalt: la integración nativa con el motor Basalt v0.10.0 permite decodificación especulativa sin archivos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las mediciones del autor de la edición (rechazos, MMLU-Pro, divergencia KL, prueba de humo de visión, aceptación del drafter) están en la card de synthetic0x y no se reproducen en este paquete. Tampoco se proporcionan resultados del test de fidelidad de la cuantización NVFP4 de L3Digital.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,0 GiB en GPU tras la carga del paquete (medido en RTX PRO 6000 Blackwell de 96 GB); el consumo de RAM del motor fue de 2,9 GiB. La caché crece con las conversaciones, por lo que contextos largos requieren más memoria.
- GPU recomendadas: NVIDIA Blackwell (RTX PRO 6000 Blackwell, B200, etc.) por el requisito de NVFP4; el paquete necesita una GPU Blackwell.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; el requisito de Blackwell y el tamaño de 19,3 GB sugieren GPUs profesionales o de gama alta con soporte NVFP4.
- Opciones de despliegue: motor Basalt v0.10.0 o superior con soporte de la familia `museglimmer`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la decodificación especulativa con el drafter DFlash 2 está habilitada por diseño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt (este) | 30B | No disponible | NVFP4 propia (GPTQ) | Apache 2.0 | Edición Heretic + torre de visión + drafter DFlash 2 |
| jesdga/Muse-Glimmer-1.5-Basalt | 30B | No disponible | NVFP4 de Meta | Apache 2.0 | Release NVFP4 oficial de Meta reempaquetada, sin edición |
| synthetic0x/Muse-Glimmer-1.5-30B-Heretic | 30B | No disponible | BF16 | Apache 2.0 | Edición Heretic en BF16, modelo base de este paquete |
| Muse Glimmer 1.5 30B (Meta, BF16) | 30B | No disponible | BF16 | Apache 2.0 | Release original de Meta sin edición |

## Limitaciones y advertencias

- La edición "uncensored/abliterated" reduce los rechazos del modelo, lo que puede aumentar la probabilidad de generar contenido inapropiado o no alineado con políticas de seguridad; requiere filtros adicionales en producción.
- La cuantización NVFP4 post-entrenamiento de L3Digital no es la misma que la de Meta (cuantización en bucle); el coste de fidelidad no se ha publicado en la información disponible.
- El paquete solo funciona con el motor Basalt v0.10.0 o superior con soporte `museglimmer` y requiere GPU NVIDIA Blackwell; no es portable a otros runtimes sin conversión.
- La caché de conversación crece con el contexto, por lo que ventanas largas pueden agotar la VRAM disponible.
- No se dispone de información sobre idiomas soportados, sesgos conocidos ni comportamiento en tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el paquete es una conversión independiente no avalada por Meta, synthetic0x ni el autor de Basalt.
- El test de fidelidad de la cuantización no se ha publicado; no hay garantía cuantitativa de la degradación introducida por el redondeo NVFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/L3Digital/Muse-Glimmer-1.5-30B-Heretic-NVFP4-Basalt
- Modelo base (edición Heretic): https://huggingface.co/synthetic0x/Muse-Glimmer-1.5-30B-Heretic
- Motor Basalt: https://github.com/jesdga95/basalt
- Colección de packs Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Pack stock de referencia: https://huggingface.co/jesdga/Muse-Glimmer-1.5-Basalt
