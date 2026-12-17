# litert-community/OvisOCR3

## Resumen

OvisOCR3 es un modelo vision-language especializado en OCR y comprensión de documentos, desarrollado originalmente por ATH-MaaS y redistribuido por la comunidad litert-community en formato LiteRT-LM para ejecución local en dispositivos Android. Está construido sobre Qwen3.5-0.8B, lo que lo sitúa en la categoría de modelos compactos (sub-1B) capaces de correr íntegramente en el teléfono sin conexión a la nube.

El modelo resuelve tareas de extracción de texto en imágenes, reconocimiento de tablas, fórmulas matemáticas y extracción de campos clave (key information extraction) a partir de fotografías de documentos, recibos o páginas escaneadas. Su relevancia radica en que ofrece OCR de calidad en un paquete de 1,31-1,34 GB ejecutable en CPU o GPU de móviles de gama alta (Snapdragon SM8850, Tensor G6), con tiempos de inferencia de 9-25 segundos por página según dispositivo y backend.

La distribución incluye dos variantes cuantizadas en int8: una para CPU (compatible con múltiples dispositivos Android) y otra optimizada para la GPU del Snapdragon Galaxy S26. El contexto máximo es de 4096 tokens y soporta inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base: Qwen3.5-0.8B) |
| Parametros totales | No disponible (modelo base de 0,8B; cuantizado a int8) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | int8 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) |
| Tamano del repositorio | 2,7 GB |
| Variantes | `OvisOCR3_int8.litertlm` (CPU, 1,31 GB); `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` (GPU Snapdragon S26, 1,34 GB) |
| Runtime minimo | LiteRT-LM 0.19.0 |
| Capacidades declaradas | Vision: si; audio: no; thinking: no |

## Arquitectura y entrenamiento

OvisOCR3 se construye sobre Qwen3.5-0.8B, un transformer multimodal de 0,8 mil millones de parámetros, adaptado para tareas de OCR y parsing de documentos. La distribución de litert-community es una conversión cuantizada a int8 del modelo original ATH-MaaS/OvisOCR3, empaquetada en el formato `.litertlm` de Google para ejecución on-device mediante LiteRT-LM.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco documenta innovaciones arquitectónicas específicas más allá del pipeline vision-language estándar. El modelo está marcado como stateful en el manifiesto LiteRT-LM, con temperatura por defecto de 0.0 (decodificación determinista).

## Capacidades

- OCR de texto en imágenes: extracción de texto de fotografías de documentos, páginas escaneadas y recibos.
- Parsing de documentos a Markdown: tarea `document_markdown` que convierte imágenes de páginas en texto estructurado.
- Reconocimiento de tablas: detección y extracción de contenido tabular.
- Reconocimiento de fórmulas matemáticas: identificación de ecuaciones en documentos.
- Extracción de campos clave (KIE): tarea `kie_fields` con lista de claves configurable (por ejemplo, `store_name`, `date`, `total`, `currency` en recibos).
- Comprensión vision-language: pipeline `image-text-to-text` con prompts en lenguaje natural.
- Multilingüe limitado: inglés y chino.
- No soporta tool calling, agentes multi-paso ni modo thinking (declarado como `false` en el manifiesto).

## Casos de uso

- Digitalización de recibos y tickets en móvil: el modelo extrae campos estructurados (`store_name`, `date`, `total`, `currency`) de fotografías de recibos mediante la tarea `kie_fields`. Es adecuado porque el paquete de 1,31 GB cabe en un teléfono Android y se ejecuta en CPU sin conexión, con tiempos de 10-25 segundos por imagen.
- Escaneo de documentos a Markdown: conversión de páginas impresas a texto estructurado con la tarea `document_markdown`, útil en apps de notas o gestores documentales offline.
- Extracción de tablas de informes: el modelo reconoce y transcribe tablas en imágenes, aplicable a facturas, balances o informes financieros fotografiados.
- Reconocimiento de fórmulas en apuntes científicos: identificación de ecuaciones en páginas de libros o apuntes manuscritos, aunque la model card advierte de fallos en muestras de caligrafía y derivaciones manuscritas.
- Procesamiento de documentos en entornos sin conectividad: al ejecutarse íntegramente en el dispositivo con LiteRT-LM, es apto para escenarios de campo, zonas sin cobertura o requisitos de privacidad donde los datos no deben salir del teléfono.
- Integración en apps Android mediante la API Kotlin de LiteRT-LM: la model card documenta una app que ejecutó el modelo en CPU de un Snapdragon Galaxy S26 con LiteRT-LM Android 0.20.0 para extraer campos de un recibo polaco.
- Prototipado en escritorio con Python: el script `ocr_ovisocr3.py` permite ejecutar el modelo en un ordenador con Python 3.10+ y litert-lm 0.20.0 para validar extracciones antes de portar a móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta métricas internas de fidelidad y latencia:

| Metrica | Resultado |
|---|---|
| Fidelidad CPU (Snapdragon S26 y Pixel 11 Pro) | 14 de 18 casos coinciden con la respuesta del modelo original dentro de tolerancia |
| Fallos CPU documentados | Recibo pequeño, muestra de caligrafía, página de ecuaciones densas, derivación manuscrita |
| Latencia CPU Snapdragon S26 (párrafo) | 10,1-11,3 s |
| Latencia CPU Snapdragon S26 (página) | 13,2-13,4 s |
| Latencia CPU Pixel 11 Pro (párrafo) | 19,4-21,0 s |
| Latencia CPU Pixel 11 Pro (página) | 23,2-24,5 s |
| Fidelidad GPU con `OvisOCR3_int8.litertlm` | 5 fallos de 18 casos; 3,5-5,4 veces más lento que CPU en Snapdragon S26 |
| CER GPU Snapdragon S26 con variante GPU | Hasta 0,0031 superior a la variante CPU en 12 casos puntuados |
| Latencia GPU Snapdragon S26 (párrafo, con caché) | 9 s |
| Latencia GPU Snapdragon S26 (página, con caché) | 11 s |
| Latencia GPU Snapdragon S26 (sin caché) | 14 s (párrafo), 16 s (página) |
| Memoria residente pico GPU Snapdragon S26 | 1.225-1.295 MiB (variante GPU) frente a 2.890-3.798 MiB (variante CPU) |

## Requisitos de hardware

- VRAM/RAM estimada: la variante CPU requiere 2.890-3.798 MiB de memoria residente pico en Snapdragon Galaxy S26; la variante GPU para Snapdragon reduce el pico a 1.225-1.295 MiB.
- Dispositivos validados: Galaxy S26 (Snapdragon SM8850) y Pixel 11 Pro (Tensor G6, Imagination PowerVR), ambos en Android con LiteRT-LM 0.19.0.
- Backend GPU: la variante `OvisOCR3_int8_gpu_snapdragon_s26.litertlm` solo está validada en la GPU del Snapdragon Galaxy S26. La model card advierte explícitamente de no usar `OvisOCR3_int8.litertlm` en GPU.
- No cabe en GPU de escritorio convencional en el sentido habitual: el formato `.litertlm` está orientado a LiteRT-LM en Android. Para escritorio se usa el script Python con litert-lm 0.20.0, que ejecuta el archivo en CPU.
- Opciones de despliegue: LiteRT-LM (API Python en Android vía `litert-lm-api` en PyPI, API Kotlin para apps Android, y litert-lm 0.20.0 en Python de escritorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; 9-25 segundos por petición según dispositivo, backend y tamaño de imagen.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo base es Qwen3.5-0.8B, y la categoría de comparación sería la de modelos vision-language compactos para OCR on-device (por ejemplo, variantes LiteRT-LM de otros modelos OCR o VLMs sub-1B). No se han encontrado en la información disponible métricas que permitan una comparación cuantitativa con alternativas concretas.

| Aspecto | OvisOCR3 (LiteRT-LM) | Alternativas comparables |
|---|---|---|
| Parametros | Base 0,8B, cuantizado int8 | No disponible |
| Contexto | 4096 tokens | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Despliegue | LiteRT-LM Android / Python | No disponible |

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano ni otros idiomas, aunque la model card menciona una prueba con un recibo polaco en una app Android no publicada.
- Fallos documentados en CPU: recibo pequeño, muestra de caligrafía, página de ecuaciones densas y derivación manuscrita.
- La variante `OvisOCR3_int8.litertlm` no debe usarse en GPU: pierde fidelidad en 5 de 18 casos y es 3,5-5,4 veces más lenta que en CPU en Snapdragon S26.
- La variante GPU solo está validada en el Snapdragon Galaxy S26; no hay garantía en otras GPU Android.
- Contexto máximo de 4096 tokens, insuficiente para documentos muy largos o conversaciones multi-turno extensas.
- Sin soporte de tool calling, agentes ni modo thinking, lo que limita su uso en pipelines complejos.
- Temperatura por defecto 0.0 (determinista); no está pensado para generación creativa.
- Riesgo de alucinación en campos extraídos no presentes en la imagen: la tarea KIE depende de la lista de claves proporcionada y puede devolver valores incorrectos en imágenes de baja calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento originales de ATH-MaaS no están documentados en esta ficha.
- Requiere LiteRT-LM 0.19.0 o superior; litert-lm 0.20.0 en Python exige Python 3.10+.
- El repositorio tiene 481 descargas y 0 likes en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/OvisOCR3
- Modelo base: https://huggingface.co/ATH-MaaS/OvisOCR3
- LiteRT-LM (GitHub): https://github.com/google-ai-edge/LiteRT-LM
- Script de uso en Python: https://github.com/john-rocky/hf-to-litertlm/blob/main/ovisocr3_work/ocr_ovisocr3.py
- Detalles de conversión y validación: https://huggingface.co/litert-community/OvisOCR3/blob/main/DETAILS.md
- Paquete PyPI del runtime: `litert-lm-api` (Android wheel) y `litert-lm==0.20.0` (escritorio)
