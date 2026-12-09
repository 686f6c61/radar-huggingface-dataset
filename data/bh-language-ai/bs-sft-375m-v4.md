# BH-Language-AI/bs-sft-375m-v4

## Resumen

bs-sft-375m-v4 es un modelo de lenguaje de 442,5 millones de parámetros (denominado comercialmente como "375M") desarrollado por BH-Language-AI mediante entrenamiento desde cero (*from-scratch*) y posterior ajuste supervisado (SFT). Está especializado en bosnio, con soporte secundario de inglés, y se distribuye bajo licencia Apache 2.0 con pesos en safetensors compatibles con la librería transformers. Su interés principal reside en ser un modelo pequeño, entrenado íntegramente para un idioma de bajos recursos, con capacidades declaradas de tool calling, clasificación, normalización de diacríticos y variantes dialectales (ijekavica).

El modelo parte de una base de 375M entrenada por el mismo autor y se afina sobre 34.693 ejemplos SFT que cubren seis tareas: tool_call (36 herramientas), clasificación, ijekavica, reading (cloze), diacríticos y topic. La arquitectura es un transformer denso de 24 capas con dimensión oculta de 1024 y vocabulario de 65.536 tokens (tokenizer `bs-65k`). La ventana de contexto es de solo 1.024 tokens, lo que acota drásticamente sus aplicaciones reales.

Es relevante ahora como referencia de lo que un modelo de menos de 500M parámetros puede y no puede hacer en un idioma minoritario: obtiene resultados sólidos en clasificación y topic (89,6% y 77,0% respectivamente) pero fracasa en tareas que requieren contexto largo o razonamiento complejo (reading cloze al 0,44%). El autor lo desaconseja explícitamente para chat en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (24 capas, d=1024, vocab 65.536) |
| Parametros totales | 442.549.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | Bosnio (bs), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un transformer denso decoder-only de 24 capas con dimensión de modelo 1.024 y vocabulario de 65.536 tokens. El modelo se entrena desde cero (no es un fine-tuning de un modelo existente) y posteriormente recibe un ajuste supervisado sobre 34.693 ejemplos que cubren seis tareas: tool calling con 36 herramientas, clasificación, variante ijekavica, reading tipo cloze, inserción de diacríticos y clasificación de topic. El tokenizer propio `bs-65k` define los tokens especiales `<pad>`=0, `<s>`=1, `</s>`=2 y `<unk>`=3.

No se documenta en la información disponible el número de tokens de preentrenamiento, la composición del corpus base, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas como decodificación especulativa o atención lineal; el modelo se presenta como una arquitectura estándar ajustada para tareas concretas en bosnio.

## Capacidades

- Generación de texto en bosnio e inglés, con foco en tareas de instrucción acotadas.
- Tool calling / function calling sobre un conjunto de 36 herramientas definidas (43,33% de acierto en BosnianBench v3.0).
- Clasificación de texto (89,60% de acierto en el benchmark del autor).
- Clasificación de topic/temática (76,96% en topic_sib200).
- Manejo de la variante dialectal ijekavica (74,75%).
- Inserción/restauración de diacríticos (34,14%, correcto en aproximadamente un tercio de los casos).
- Reading tipo cloze: capacidad prácticamente inexistente (0,44%).
- No se documenta soporte de visión, audio, modo de razonamiento explícito ni capacidades de agente multi-paso.

## Casos de uso

- Clasificación de textos bosnios en pipelines de moderación o enrutado: con un 89,6% de acierto en la tarea de clasificación del benchmark, es adecuado como clasificador ligero siempre que las entradas no superen 1.024 tokens.
- Etiquetado temático de noticias o documentos cortos: el 76,96% en topic_sib200 lo hace viable para categorización de titulares y resúmenes breves.
- Enrutado de intenciones hacia herramientas en asistentes de dominio cerrado: el soporte de tool calling sobre 36 herramientas permite construir un despachador de funciones para un conjunto fijo de acciones, aceptando el 43,33% de acierto como base a mejorar con prompting o ejemplos.
- Normalización dialectal hacia bosnio estándar: la tasa del 74,75% en ijekavica permite usarlo como paso de preprocesado en corpus, con revisión humana posterior.
- Restauración parcial de diacríticos en textos informales: útil como ayuda de edición (un tercio de aciertos) combinada con un diccionario o corrector externo, nunca como único paso.
- Experimentación e investigación en NLP de bajos recursos: sirve como baseline reproducible de 442M parámetros para comparar técnicas de SFT en bosnio, dado que el autor publica predicciones por ítem en el dataset del benchmark.
- Despliegue en entornos con recursos muy limitados: al ser un modelo de menos de 500M, puede ejecutarse en CPU o en GPUs de gama baja para tareas de clasificación por lotes.

## Benchmarks y rendimiento

Resultados publicados por el autor en BosnianBench v3.0 (2.704 ítems):

| Tarea | n | Puntuación | IC 95% |
|---|---|---|---|
| tool_call | 300 | 43,33% | 38,0–48,7 |
| classification | 500 | 89,60% | 87,0–92,2 |
| ijekavica | 400 | 74,75% | 70,5–78,5 |
| reading | 600 | 0,44% | 0,0–0,8 |
| topic_sib200 | 204 | 76,96% | 71,1–82,4 |
| diacritics | 700 | 34,14% | 30,7–37,6 |
| Overall (ponderado) | 2.704 | 47,18 | — |

Referencias del propio autor: elección aleatoria = 5,99; Qwen3-0.6B = 8,49 (escala v2); base 375M del autor = 0,54. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,9 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica cabe en menos de 2 GB.
- En cuantización de 8 bits o 4 bits (si se generan pesos compatibles, no documentados por el autor): por debajo de 0,5 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) e incluso GPUs integradas o CPU para inferencia por lotes; A100/H100 no son necesarias.
- Cabe holgadamente en GPU consumer.
- Opciones de despliegue: transformers (librería declarada, con `custom_code`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF dificulta el despliegue en llama.cpp/Ollama sin conversión previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| bs-sft-375m-v4 | 442,5M | 1.024 | Apache 2.0 | Especializado en bosnio, SFT sobre 34.693 ejemplos |
| Qwen3-0.6B | 0,6B | No disponible en esta ficha | Apache 2.0 | Referencia citada por el autor: 8,49 en escala v2 de BosnianBench |
| Base 375M del autor | ~375M | No disponible | No disponible | Referencia citada: 0,54 en BosnianBench |

La comparación con Qwen3-0.6B no es directa porque el autor usa escalas distintas (v2 frente a v3.0); los valores no son homogéneos. No se dispone de datos de otros modelos bosnios comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que no es apto para chat en producción.
- Contexto de solo 1.024 tokens: inutilizable para documentos largos o conversaciones multi-turno extensas.
- Rendimiento casi nulo en reading cloze (0,44%), lo que refleja incapacidad para tareas que exigen contexto largo o comprensión profunda.
- Diacríticos correctos solo en aproximadamente un tercio de los casos (34,14%).
- Tool calling con un 43,33% de acierto: insuficiente para automatización sin supervisión.
- Solo soporta bosnio e inglés; no se documenta comportamiento en otros idiomas.
- Riesgo de alucinación no cuantificado, pero esperable en un modelo de este tamaño y con contexto tan corto.
- Sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero las limitaciones técnicas hacen desaconsejable su uso en producción sin validación específica.
- El repositorio incluye `custom_code`, lo que requiere `trust_remote_code=True` en transformers y revisión del código antes de ejecutarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BH-Language-AI/bs-sft-375m-v4
- Dataset del benchmark (predicciones por ítem): https://huggingface.co/datasets/BH-Language-AI/bosnianbench
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
