# Lucasgitguy-co/Xiaomi-OCR-0-CORD-LoRA-GGUF

## Resumen

Xiaomi-OCR-0 CORD LoRA GGUF es un adaptador LoRA en formato GGUF para el modelo de visión-lenguaje Xiaomi-OCR-0 de Xiaomi Research, orientado a la extracción estructurada de datos de recibos y tickets de compra siguiendo el esquema del dataset CORD v2 de NAVER CLOVA. El adaptador lo publica el usuario independiente Lucasgitguy-co y no procede del equipo original del modelo base.

El modelo base Xiaomi-OCR-0 es un modelo image-text-to-text de 5.411.328 parámetros totales (aproximadamente 5,4 millones), lo que lo sitúa en la categoría de modelos extremadamente pequeños para tareas OCR especializadas. El adaptador LoRA tiene rango 8, alpha 16 y cubre 186 capas del modelo de lenguaje, con un tamaño de fichero de 0,011 GB (unos 11 MB) en cuantización F16.

La relevancia de esta ficha es acotada: se trata de un adaptador experimental, publicado sin métricas formales de evaluación en la model card, que modifica el comportamiento del modelo base para que responda con claves del esquema CORD. El propio autor advierte de que las salidas JSON son a menudo malformadas y de que el adaptador mezcla claves en chino en respuestas a prompts de solo texto, lo que limita seriamente su uso en producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base image-text-to-text (Xiaomi-OCR-0); el adaptador es un fichero LoRA de rango 8 |
| Parametros totales | 5.411.328 (modelo base, dato de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en F16 (0,011 GB); el modelo base se distribuye en GGUF Q4_K_M y mmproj bf16 en el repo de prithivMLmods |
| Idiomas soportados | no disponible (el autor advierte de mezcla de claves en chino en prompts de solo texto) |
| Licencia | Apache-2.0 (adaptador y modelo base); datos CORD v2 bajo CC BY 4.0 |
| Formato de pesos | GGUF (adaptador LoRA); el base en GGUF Q4_K_M y mmproj bf16 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 16 aplicado sobre 186 capas del modelo de lenguaje de Xiaomi-OCR-0. Se entrenó originalmente en MLX sobre una base Xiaomi-OCR-0 cuantizada a 4 bits y después se convirtió a PEFT mediante el script `mlx_lora_to_peft.py`, que transpone las matrices A y B y fija alpha = escala 2,0 × rango 8 = 16. Posteriormente se convirtió a GGUF con `convert_lora_to_gguf.py` de llama.cpp (checkout `1b6935b`) contra la revisión `bbd8cf8` de `xiaomi-research/Xiaomi-OCR-0`.

El entrenamiento se realizó sobre el dataset CORD v2 de NAVER CLOVA (CC BY 4.0, no incluido en el repo), orientado a la extracción de campos de recibos con el esquema CORD (menu, sub_total, total, y campos como nm, cnt, price, subtotal_price, tax_price, total_price). No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo RLHF o DPO. El autor probó el adaptador el 2026-11-16 con llama.cpp 1.0.0 (build 12359): con base F16 + LoRA se obtiene exactamente el mismo texto greedy que con un modelo fusionado a mano en 3 prompts de texto de 80 tokens, y difiere del base en dos prompts de recibos; con mmproj F16 y la imagen `receipt.jpg` del repo base, el LoRA cambia la salida a claves CORD (menu, nm, cnt, price), mientras que el base usa sus propias claves. También carga sin errores sobre el Q4_K_M de prithivMLmods.

## Capacidades

- Extracción de datos estructurados de imágenes de recibos y tickets en formato JSON con esquema CORD.
- Respuesta a prompts de imagen con claves CORD (menu, nm, cnt, price, subtotal_price, tax_price, total_price).
- Preservación de valores impresos como cadenas de texto y omisión de campos ausentes, según el prompt recomendado por el autor.
- Inferencia multimodal imagen-texto mediante llama.cpp con `llama-mtmd-cli` y fichero mmproj.
- Compatibilidad con el modelo base Xiaomi-OCR-0 en cuantización Q4_K_M y con mmproj bf16.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni thinking mode.
- Capacidades multilingües no documentadas; el autor advierte de mezcla de claves en chino en respuestas a prompts de solo texto.

## Casos de uso

- Prototipado de extracción de recibos: el adaptador permite experimentar con el esquema CORD sobre un modelo base de 5,4 millones de parámetros en local, útil para validar pipelines de OCR estructurado antes de invertir en modelos mayores.
- Digitalización de tickets en pequeños comercios: con `llama-mtmd-cli`, una imagen de recibo y temperatura 0, se puede obtener un JSON con los campos CORD para alimentar un sistema de contabilidad, siempre con validación posterior del JSON por el riesgo de malformación.
- Investigación sobre adaptadores LoRA multimodales: el repo documenta el flujo completo MLX → PEFT → GGUF, lo que lo convierte en un caso de estudio reproducible para quienes quieran portar adaptadores entre ecosistemas.
- Pruebas de cuantización y despliegue en llama.cpp: sirve para evaluar el comportamiento de un LoRA sobre base Q4_K_M y mmproj bf16 en entornos con recursos muy limitados.
- Generación de datasets sintéticos de recibos: el modelo puede usarse para preetiquetar imágenes de tickets con el esquema CORD, con revisión humana obligatoria por la tasa de JSON malformado.
- Educación y demos: por su tamaño reducido (adaptador de 11 MB y base de 5,4 M de parámetros), es adecuado para demostraciones de extracción de información multimodal en portátiles sin GPU dedicada.
- Automatización de gastos de viaje: extracción de importes y conceptos de tickets para reembolsos, integrada en un flujo con validación de esquema JSON antes de persistir los datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta pruebas cualitativas: equivalencia de salida greedy con un modelo fusionado a mano en 3 prompts de texto de 80 tokens, y cambio de claves de salida a CORD en dos prompts de recibos con mmproj F16.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo base tiene 5,4 millones de parámetros y el adaptador pesa 0,011 GB, por lo que la inferencia cabe en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU con llama.cpp.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: llama.cpp con `llama-mtmd-cli` (probado con la build 12359 de llama.cpp 1.0.0); no se documentan otras opciones como vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xiaomi-OCR-0 CORD LoRA GGUF (este) | 5,4 M (base) + LoRA rango 8 | no disponible | Extracción de recibos CORD sobre Xiaomi-OCR-0 | Apache-2.0 | GGUF en Hugging Face |
| Xiaomi-OCR-0 (base) | 5,4 M | no disponible | OCR multimodal genérico | Apache-2.0 | Hugging Face (xiaomi-research) |
| Xiaomi-OCR-0-Mirage-GGUF | 5,4 M (base) | no disponible | Cuantizaciones del base sin LoRA | Apache-2.0 | GGUF en Hugging Face (Lucasgitguy-co) |
| Xiaomi-OCR-0-CORD-MLX-LoRA | 5,4 M (base) + LoRA | no disponible | Mismo adaptador en formato MLX | Apache-2.0 | MLX en Hugging Face (Lucasgitguy-co) |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el JSON generado es a menudo malformado, por lo que no es apto para producción sin un validador de esquema y reintentos.
- El adaptador mezcla claves en chino en respuestas a prompts de solo texto, lo que indica interferencia del entrenamiento y falta de control lingüístico.
- No hay métricas formales de evaluación (precisión, recall, F1) publicadas en la model card; solo pruebas cualitativas.
- El modelo base es extremadamente pequeño (5,4 millones de parámetros), lo que limita su capacidad de generalización frente a modelos OCR multimodales de mayor tamaño.
- No hay información sobre sesgos, alucinaciones sistemáticas ni comportamiento fuera del dominio de recibos CORD.
- La licencia Apache-2.0 permite uso comercial del adaptador y del base, pero los datos CORD v2 son CC BY 4.0 y no se incluyen en el repo; su uso requiere atribución a NAVER CLOVA.
- El adaptador depende de un repo de terceros (prithivMLmods/Xiaomi-OCR-0-GGUF) para el modelo base en GGUF, ya que no existe una versión oficial de Xiaomi en ese formato.
- La fecha de creación del repo (2026-11-16) y la build de llama.cpp empleada (1.0.0 build 12359) deben verificarse antes de reproducir el flujo, dado que las herramientas de conversión cambian con frecuencia.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-LoRA-GGUF
- Modelo base: https://huggingface.co/xiaomi-research/Xiaomi-OCR-0
- Repo GGUF del base (prithivMLmods): https://huggingface.co/prithivMLmods/Xiaomi-OCR-0-GGUF
- Versión MLX del adaptador: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-CORD-MLX-LoRA
- Cuantizaciones Mirage MLX: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-MLX
- Cuantizaciones Mirage GGUF: https://huggingface.co/Lucasgitguy-co/Xiaomi-OCR-0-Mirage-GGUF
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Herramienta de calibración: https://github.com/Gitguy268/lvw-calibrate
