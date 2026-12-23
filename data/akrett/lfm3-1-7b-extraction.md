# akrett/LFM3-1.7B-extraction

## Resumen

LFM3-1.7B-extraction es un ajuste fino supervisado (SFT) con LoRA fusionado en pesos FP16 del modelo base LiquidAI/LFM3-1.7B, desarrollado por el usuario akrett. Está especializado en extracción estructurada de documentos a JSON guiada por esquema, entrenado sobre el dataset LiquidAI/structured-extraction y pensado para operar en modo no razonador (etiquetas think desactivadas mediante `enable_thinking=False`).

El modelo resuelve el problema de convertir texto no estructurado (facturas, recibos, formularios) en objetos JSON que cumplen un esquema definido, con una tasa de JSON válido del 100 % en la evaluación publicada sobre el conjunto `test_unseen` (n=20, seed=42). Su relevancia actual radica en que ofrece un modelo de 1,7B parámetros con cuantizaciones GGUF disponibles para despliegue en dispositivos de borde, incluida la referencia del autor a un Arduino UNO Q de 4 GB.

La versión v1.0 es una línea base de una época de entrenamiento; el autor indica que futuras ejecuciones más largas actualizarán la rama `main` y añadirán etiquetas de versión posteriores (v2.0, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Liquid (familia LFM3, código de modelado personalizado incluido en el checkpoint) |
| Parametros totales | 1,7B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF, en el repositorio akrett/LFM3-1.7B-extraction-GGUF) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | lfm1.0 (license: other) |
| Formato de pesos | safetensors (Transformers, con `trust_remote_code=True`); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un modelo de la familia Liquid con código de modelado personalizado que requiere `trust_remote_code=True`. El ajuste se realizó con TRL `SFTTrainer` y PEFT LoRA con rango 16, `lora_alpha=32` y `lora_dropout=0.05` aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3`, posteriormente fusionado con `merge_and_unload()` en pesos FP16.

El entrenamiento consistió en 1 época con tamaño de lote efectivo de 16 (4 × 4 de acumulación de gradientes), tasa de aprendizaje coseno de 2e-4 con 5 % de calentamiento y `max_length=4096`. Se entrenó en modo no razonador (`chat_template_kwargs={"enable_thinking": False}`) sobre el dataset LiquidAI/structured-extraction. No se mencionan datos sobre número total de tokens de entrenamiento ni sobre fases de RLHF o DPO.

## Capacidades

- Extracción estructurada de documentos a JSON guiada por esquema (schema-guided document-to-JSON extraction).
- Generación de texto conversacional mediante plantilla de chat de Transformers.
- Modo no razonador por defecto en el ajuste (`enable_thinking=False`); el autor recomienda pasarlo explícitamente al aplicar la plantilla de chat.
- Soporte multilingüe declarado en 16 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl).
- Compatibilidad con inferencia mediante `llama.cpp` a través de las cuantizaciones GGUF publicadas.
- Compatibilidad con decodificación especulativa según las notas de referencia del repositorio GGUF.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni matemáticas avanzadas en la información disponible.

## Casos de uso

- Extracción de datos de facturas y recibos: el modelo convierte texto de documentos comerciales en JSON conforme a un esquema (proveedor, importe total, moneda), como muestra el ejemplo de la model card con "NORTHSIDE HARDWARE LLC - Total Due: $60.50".
- Procesamiento de formularios en pipelines documentales: al generar JSON válido en el 100 % de los casos evaluados, puede insertarse en flujos de ingesta que validen la salida contra un esquema antes de persistirla en base de datos.
- Despliegue en dispositivos de borde: las cuantizaciones GGUF (Q4_K_M, Q8_0) permiten ejecutar el modelo en hardware limitado, con referencia explícita del autor a un Arduino UNO Q de 4 GB y a Apple Silicon con Metal.
- Extracción multilingüe de documentos: con 16 idiomas declarados, puede aplicarse a documentos en español, francés, alemán, árabe, chino, japonés, coreano, etc., usando el mismo esquema JSON.
- Rellenado de campos en sistemas de gestión documental: el esquema se pasa en el mensaje de sistema y el modelo devuelve los campos requeridos con valores nulos permitidos (`["number", "null"]`, `["string", "null"]`).
- Generación con salida restringida por gramática: la evaluación con `json_schema` constrain en `llama.cpp` muestra 100 % de JSON válido, útil para pipelines donde la salida debe ser parseable sin reintentos.
- Prototipado rápido de extracción en local: el tamaño de 1,7B y las cuantizaciones Q4_K_M permiten ejecutar pruebas en portátiles y estaciones de trabajo sin GPU de datacenter.

## Benchmarks y rendimiento

Evaluación sobre `LiquidAI/structured-extraction`, conjunto `test_unseen`, n=20, seed=42, mediante conversiones GGUF con `llama.cpp` (ctx=4096, temperature=0.0, repeat_penalty=1.1, razonamiento desactivado):

| Precisión / cuantización | JSON válido | Precisión de campos | Coincidencia exacta |
|---|---|---|---|
| F16 (sin restricción) | 100,0 % | 99,6 % | 95,0 % |
| Q8_0 (sin restricción) | 100,0 % | 100,0 % | 100,0 % |
| Q4_K_M (sin restricción) | 100,0 % | 100,0 % | 100,0 % |
| Q4_K_M (`json_schema` restringido) | 100,0 % | 100,0 % | 100,0 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 3,5 GB y los pesos se publican en FP16 y en GGUF F16, Q8_0 y Q4_K_M. El autor cita despliegue en un dispositivo de 4 GB (Arduino UNO Q).
- GPU recomendadas: no se especifican modelos concretos; el autor menciona Apple Silicon con Metal y dispositivos Linux de borde.
- Cabe en GPU de consumo: sí, según las cuantizaciones GGUF publicadas y la referencia a hardware de 4 GB; no se detallan modelos concretos de GPU de consumo.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (pesos safetensors) y `llama.cpp` (GGUF, con soporte de decodificación especulativa y backend Vulkan/OpenCL/Hexagon según las notas del repositorio GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| akrett/LFM3-1.7B-extraction | 1,7B (no verificado) | 4096 | lfm1.0 | Hugging Face (safetensors + GGUF) |
| LiquidAI/LFM3-1.7B (base) | 1,7B (no verificado) | No disponible | lfm1.0 | Hugging Face |
| Alternativas de extracción estructurada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La evaluación publicada se realizó con n=20 y seed=42; el tamaño de muestra es reducido y puede no reflejar el rendimiento en producción.
- El ajuste corresponde a 1 época (línea base v1.0); el autor prevé versiones posteriores con más épocas, lo que sugiere margen de mejora.
- Está entrenado en modo no razonador; usar `enable_thinking=True` puede degradar el comportamiento esperado de extracción.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código de modelado personalizado incluido en el checkpoint.
- La licencia lfm1.0 es "other": deben revisarse las condiciones del enlace de licencia antes de uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación específicas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está orientado a extracción estructurada; su rendimiento en otras tareas (razonamiento abierto, código, matemáticas) no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akrett/LFM3-1.7B-extraction
- Cuantizaciones GGUF: https://huggingface.co/akrett/LFM3-1.7B-extraction-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset de entrenamiento: https://huggingface.co/datasets/LiquidAI/structured-extraction
