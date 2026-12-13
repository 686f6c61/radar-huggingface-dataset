# fxxrdder/Qwen2.5-VL-7B-Instruct

## Resumen

Qwen2.5-VL-7B-Instruct es un modelo multimodal de tipo visión-lenguaje desarrollado por el equipo Qwen de Alibaba. Esta ficha corresponde a la reproducción publicada por el usuario fxxrdder en Hugging Face, que redistribuye los pesos del modelo oficial bajo licencia Apache 2.0. El modelo resuelve tareas de comprensión conjunta de imagen, vídeo y texto: reconocimiento de objetos, lectura de documentos y gráficos, localización visual mediante cajas delimitadoras y puntos, y actuación como agente visual capaz de operar interfaces de escritorio y móvil.

La arquitectura combina un codificador visual ViT optimizado con atención por ventanas, SwiGLU y RMSNorm, junto con el modelo de lenguaje Qwen2.5 de 7B parámetros. Incorpora resolución dinámica y muestreo dinámico de FPS para vídeo, con un mRoPE actualizado en la dimensión temporal que permite localizar momentos concretos dentro de secuencias de más de una hora. El repositorio contiene 8.292.166.656 parámetros en formato safetensors y ocupa 16,6 GB.

Es relevante porque ofrece, en un tamaño de 7B, capacidades de agente visual y comprensión de documentos que en la generación anterior requerían modelos mayores, con licencia Apache 2.0 permisiva para uso comercial. La model card declara únicamente inglés como idioma soportado, aunque el modelo base oficial de Qwen2.5-VL es multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: ViT con atención por ventanas + LLM Qwen2.5, mRoPE con alineamiento temporal absoluto |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas en el repo) |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un diseño de dos torres: un codificador visual ViT aligerado y eficiente, al que se le incorpora atención por ventanas para acelerar entrenamiento e inferencia, y que adopta SwiGLU y RMSNorm para alinearse estructuralmente con el LLM Qwen2.5. La fusión multimodal se realiza mediante mRoPE extendido a la dimensión temporal con identificadores y alineamiento de tiempo absoluto, lo que permite al modelo aprender secuencias temporales y velocidad, y en última instancia localizar momentos específicos en vídeo. El entrenamiento emplea resolución dinámica y muestreo dinámico de FPS en la dimensión temporal, de modo que el modelo procesa vídeo a distintas tasas de muestreo.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El modelo es la variante instruction-tuned de 7B de la familia Qwen2.5-VL, que incluye versiones de 3B, 7B y 72B. Entre las innovaciones destacables figuran la localización visual en múltiples formatos (cajas delimitadoras y puntos con salida JSON estable), la generación de salidas estructuradas para facturas, formularios y tablas, y la capacidad de actuar como agente visual dirigiendo herramientas en entornos de escritorio y móvil.

## Capacidades

- Comprensión visual general: reconocimiento de objetos comunes (flores, aves, peces, insectos) y análisis de textos, gráficos, iconos y layouts dentro de imágenes.
- Comprensión de documentos: lectura de documentos, gráficos de barras y tablas, con salidas estructuradas para facturas y formularios.
- Localización visual: generación de cajas delimitadoras y puntos con coordenadas y atributos en JSON estable.
- Comprensión de vídeo largo: procesa vídeos de más de una hora y localiza segmentos relevantes indicando el momento concreto.
- Capacidad de agente visual: razonamiento y dirección dinámica de herramientas, con uso de ordenador y de teléfono.
- Razonamiento matemático sobre imágenes: resolución de problemas matemáticos visuales (MathVista, MathVision).
- Generación de texto y conversación multi-turno en formato instruct.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües: la model card solo declara inglés.
- Capacidades especiales: modo de agente visual, salidas estructuradas y localización temporal en vídeo.

## Casos de uso

- Digitalización de facturas y formularios: el modelo extrae el contenido de escaneos y devuelve salidas estructuradas con coordenadas y atributos, adecuado para pipelines financieros y comerciales donde se requiere JSON estable.
- Análisis de documentos técnicos y gráficos: lectura de DocVQA e InfoVQA con resultados de 95,7 y 82,6 respectivamente, útil para extraer datos de informes, manuales y paneles de control.
- Automatización de atención al cliente con imágenes: el usuario envía capturas de pantalla o fotos de productos y el modelo responde en conversación multi-turno identificando el problema y los elementos relevantes.
- Agente de automatización de interfaz (RPA visual): con ScreenSpot en 84,7 y MobileMiniWob++ en 91,4, puede localizar botones y campos en pantallas de escritorio y móvil para dirigir flujos de automatización.
- Indexación y búsqueda de momentos en vídeo: gracias a la localización temporal, permite encontrar el instante exacto de un evento en grabaciones de más de una hora, útil en archivística, medios y vigilancia.
- Asistencia en educación matemática: resolución de problemas matemáticos planteados en imagen (MathVista 68,2) para tutores automatizados que interpretan el enunciado visual.
- Control de calidad visual en producción: inspección de imágenes industriales con localización de defectos mediante cajas delimitadoras y salida JSON para integrar en sistemas de gestión.

## Benchmarks y rendimiento

Resultados de benchmarks de imagen publicados en la model card:

| Benchmark | InternVL2.5-8B | MiniCPM-o 2.6 | GPT-4o-mini | Qwen2-VL-7B | Qwen2.5-VL-7B |
|---|---|---|---|---|---|
| MMMU val | 56 | 50,4 | 60 | 54,1 | 58,6 |
| MMMU-Pro val | 34,3 | - | 37,6 | 30,5 | 41,0 |
| DocVQA test | 93 | 93 | - | 94,5 | 95,7 |
| InfoVQA test | 77,6 | - | - | 76,5 | 82,6 |
| ChartQA test | 84,8 | - | - | 83,0 | 87,3 |
| TextVQA val | 79,1 | 80,1 | - | 84,3 | 84,9 |
| OCRBench | 822 | 852 | 785 | 845 | 864 |
| CC_OCR | 57,7 | - | - | 61,6 | 77,8 |
| MMStar | 62,8 | - | - | 60,7 | 63,9 |
| MMBench-V1.1-En test | 79,4 | 78,0 | 76,0 | 80,7 | 82,6 |
| MMT-Bench test | - | - | - | 63,7 | 63,6 |
| MMVet GPT-4-Turbo | 54,2 | 60,0 | 66,9 | 62,0 | 67,1 |
| HallBench avg | 45,2 | 48,1 | 46,1 | 50,6 | 52,9 |
| MathVista testmini | 58,3 | 60,6 | 52,4 | 58,2 | 68,2 |
| MathVision | - | - | - | 16,3 | 25,07 |

Resultados de benchmarks de vídeo:

| Benchmark | Qwen2-VL-7B | Qwen2.5-VL-7B |
|---|---|---|
| MVBench | 67,0 | 69,6 |
| PerceptionTest test | 66,9 | 70,5 |
| Video-MME wo/w subs | 63,3/69,0 | 65,1/71,6 |
| LVBench | - | 45,3 |
| LongVideoBench | - | 54,7 |
| MMBench-Video | 1,44 | 1,79 |
| TempCompass | - | 71,7 |
| MLVU | - | 70,2 |
| CharadesSTA/mIoU | - | 43,6 |

Resultados de benchmarks de agente:

| Benchmark | Qwen2.5-VL-7B |
|---|---|
| ScreenSpot | 84,7 |
| ScreenSpot Pro | 29,0 |
| AITZ_EM | 81,9 |
| Android Control High_EM | 60,1 |
| Android Control Low_EM | 93,7 |
| AndroidWorld_SR | 25,5 |
| MobileMiniWob++_SR | 91,4 |

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 16,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB para imagen y bastante más para vídeo de contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; en consumer, RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con margen ajustado.
- Cabe en GPU consumer: sí, en RTX 4090 con cuantización o BF16 con lotes pequeños; en GPUs de 16 GB (RTX 4080, 4070 Ti Super) requiere cuantización de 8 bits o inferior.
- Opciones de despliegue: transformers (versión reciente con soporte qwen2_5_vl), text-generation-inference (el repo incluye el tag endpoints_compatible), vLLM; llama.cpp y Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMMU val | DocVQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen2.5-VL-7B-Instruct | 8,29B | no disponible | 58,6 | 95,7 | Apache 2.0 | Hugging Face |
| Qwen2-VL-7B | 7B aprox. | no disponible | 54,1 | 94,5 | Apache 2.0 | Hugging Face |
| InternVL2.5-8B | 8B aprox. | no disponible | 56 | 93 | no disponible | Hugging Face |
| MiniCPM-o 2.6 | no disponible | no disponible | 50,4 | 93 | no disponible | Hugging Face |
| GPT-4o-mini | propietario | no disponible | 60 | no disponible | propietaria | API |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; como modelo entrenado con datos web, cabe esperar sesgos de representación no cuantificados.
- Riesgo de alucinación: HallBench avg de 52,9 indica que la alucinación en descripciones visuales sigue siendo un problema relevante; conviene validar salidas en producción.
- Limitaciones de idioma: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado pese a que el modelo base oficial es multilingüe.
- Longitud de contexto: no especificada en la información disponible; para vídeo largo el consumo de memoria crece con la resolución y los FPS muestreados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero esta reproducción concreta (fxxrdder) tiene 0 descargas y 0 likes y no está verificada por el autor original; para producción conviene usar el repositorio oficial Qwen/Qwen2.5-VL-7B-Instruct.
- Requiere transformers compilado desde el repositorio principal para evitar el error KeyError: 'qwen2_5_vl'.
- El procesamiento de vídeo requiere la dependencia qwen-vl-utils con extra decord, no instalable desde PyPI en sistemas no Linux.

## Enlaces

- Repositorio de esta reproducción: https://huggingface.co/fxxrdder/Qwen2.5-VL-7B-Instruct
- Blog oficial de Qwen2.5-VL: https://qwenlm.github.io/blog/qwen2.5-vl/
- Repositorio GitHub oficial: https://github.com/QwenLM/Qwen2.5-VL
- Demo de chat: https://chat.qwenlm.ai/
- Paper Qwen2-VL (arXiv:2409.12191): https://arxiv.org/abs/2409.12191
- Paper Qwen-VL (arXiv:2308.12966): https://arxiv.org/abs/2308.12966
- Paper referenciado (arXiv:2309.00071): https://arxiv.org/abs/2309.00071
