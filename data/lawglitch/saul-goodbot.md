# LawGlitch/Saul-Goodbot

## Resumen

Saul-Goodbot es un modelo de clasificación de tokens (token classification) especializado en redacción de datos personales (PII redaction), desarrollado por el usuario LawGlitch. Se trata de un fine-tuning del checkpoint base Wismut/nym-pii-multilingual, que a su vez se construye sobre la arquitectura ModernBERT, un transformer encoder de última generación optimizado para tareas de comprensión y etiquetado de secuencias.

El modelo resuelve el problema de detectar y anonimizar información personal identificable en textos multilingües, un requisito habitual en pipelines de cumplimiento normativo (RGPD, HIPAA) y en el procesamiento previo de datos para entrenamiento de otros modelos. Con 307,5 millones de parámetros y una ventana de contexto que hereda de su base ModernBERT, es relevante ahora porque combina una arquitectura moderna y eficiente con licencia Apache 2.0 permisiva, lo que facilita su integración en entornos de producción sin restricciones comerciales.

El repositorio se distribuye en formato safetensors y ONNX (10,6 GB en total), lo que permite tanto la inferencia con frameworks estándar de PyTorch/Transformers como el despliegue optimizado en runtimes de ONNX. El modelo ha registrado 552 descargas desde su publicación en diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) para clasificación de tokens |
| Parámetros totales | 307.540.237 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX cuantizado (según metadatos del Hub) |
| Idiomas soportados | multilingüe (según tags; idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |
| Modelo base | Wismut/nym-pii-multilingual |
| Tarea (pipeline) | token-classification |
| Tamaño del repositorio | 10,6 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a ModernBERT, un transformer encoder que sustituye la attention tradicional por mecanismos de atención lineal y rotary positional embeddings, con una ventana de contexto larga por diseño (aunque el valor concreto para este checkpoint no está documentado). Al ser un modelo de clasificación de tokens, la cabeza de salida asigna una etiqueta BIO (o similar) a cada token de la secuencia de entrada para localizar entidades de tipo PII.

El modelo parte del checkpoint Wismut/nym-pii-multilingual y ha sido fine-tuneado sobre un dataset propio del autor, del cual no se proporcionan detalles de composición, número de tokens, técnicas de entrenamiento (RLHF, DPO no aplican típicamente a token classification) ni hiperparámetros. El checkpoint publicado corresponde a `/kaggle/working/saul_goodbot_redact_model/best_checkpoint`, lo que sugiere un entrenamiento realizado en Kaggle. No se documentan innovaciones técnicas adicionales más allá del uso de ModernBERT como backbone.

## Capacidades

- Detección y etiquetado de entidades de información personal identificable (PII) a nivel de token.
- Redacción y anonimización de textos antes de su procesamiento o almacenamiento.
- Clasificación de secuencias multilingüe (heredada del tag `multilingual`).
- Salida compatible con el pipeline `token-classification` de Hugging Face Transformers.
- Exportación a ONNX para inferencia optimizada en producción.
- No soporta generación de texto, razonamiento, tool calling, agentes, visión ni audio: es exclusivamente un modelo de etiquetado.
- No incluye modo de pensamiento ni capacidades conversacionales.

## Casos de uso

- Cumplimiento del RGPD en pipelines de datos: el modelo identifica nombres, direcciones, documentos de identidad y otros datos personales en textos antes de almacenarlos o compartirlos, permitiendo aplicar una redacción automática con etiquetas a nivel de token.
- Preprocesamiento para entrenamiento de LLMs: en la construcción de datasets, se utiliza para eliminar PII de corpus multilingües antes de usarlos en fine-tuning, reduciendo riesgos legales y de privacidad.
- Atención al cliente automatizada: integrado como paso previo a un sistema de chatbots, redacta datos sensibles de los mensajes de usuario antes de que lleguen a logs o a modelos downstream.
- Despliegue en entornos con requisitos de latencia: la versión ONNX permite inferencia por lotes sobre grandes volúmenes de documentos en infraestructura CPU o GPU, al ser un encoder de 307 M de parámetros.
- Anonimización de expedientes en el sector legal y sanitario: el modelo etiqueta entidades personales en informes y transcripciones para su publicación o cesión de terceros.
- Integración en pipelines de CI/CD y flujos de ingesta documental: se puede invocar mediante el pipeline de Transformers o un runtime ONNX dentro de un servicio de preprocesamiento documental, aplicando redacción antes de almacenar los documentos en un data lake.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,25 GB solo para pesos (307,5 M × 4 bytes), más activaciones y memoria del runtime; en FP16/BF16 el rango baja a ~0,65 GB de pesos.
- La versión ONNX cuantizada reduce aún más el consumo de memoria, aunque el tamaño exacto no está documentado.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090 o RTX 3060 pueden ejecutar el modelo con holgura.
- Cabe en GPU de consumo popular: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 (8 GB) o incluso GPUs de gama baja con 4 GB si se usa ONNX cuantizado o FP16.
- Opciones de despliegue: Hugging Face Transformers (pipeline `token-classification`), ONNX Runtime, `optimum[onnxruntime]`, TGI (para encoders) y vLLM para tareas de embedding/classification en versiones recientes; llama.cpp y Ollama no son aplicables por no ser un modelo GGUF generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saul-Goodbot (LawGlitch) | 307,5 M | no disponible | PII redaction (token classification) | Apache 2.0 | Hugging Face |
| Wismut/nym-pii-multilingual | no disponible | no disponible | PII redaction multilingüe | no disponible | Hugging Face |
| ModernBERT-base | ~149 M | 8192 | Encoder generalista | Apache 2.0 | Hugging Face |
| DeBERTa-v3-large NER | ~435 M | 512 | NER/PII (fine-tunes habituales) | MIT/Apache según checkpoint | Hugging Face |

Nota: el modelo base Wismut/nym-pii-multilingual es la referencia directa; otros fine-tunes de NER/PII sobre encoders como DeBERTa o RoBERTa son alternativas de la misma categoría, pero los datos concretos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, pero al ser un fine-tuning sobre un dataset no descrito, el riesgo de sesgo por composición del corpus es relevante y no auditable.
- Existe riesgo de falsos positivos y falsos negativos en la redacción de PII; en entornos regulados se recomienda validación humana o doble pasada.
- No se especifican los idiomas concretos cubiertos, solo el tag genérico `multilingual`; conviene validar el rendimiento en el idioma objetivo antes de producción.
- La longitud de contexto máxima no está documentada; ModernBERT soporta contextos largos, pero el fine-tune podría estar limitado al máximo de la arquitectura base.
- La licencia Apache 2.0 permite uso comercial sin restricciones, incluyendo modificación y redistribución, siempre que se conserve el aviso de licencia.
- El checkpoint proviene de `/kaggle/working/...`, sin model card detallada ni documento de evaluación; la trazabilidad del entrenamiento es limitada.
- El tamaño del repositorio (10,6 GB) es superior al peso del modelo en un solo formato, probablemente por incluir múltiples formatos (safetensors + ONNX) o variantes; conviene revisar qué ficheros se descargan.
- No debe usarse para tareas distintas a la clasificación de tokens (generación, razonamiento, tool calling).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LawGlitch/Saul-Goodbot
- Modelo base: https://huggingface.co/Wismut/nym-pii-multilingual
- Paper de ModernBERT (arquitectura base): https://arxiv.org/abs/2412.13663 (referencia general de la arquitectura)
- No se han encontrado enlaces adicionales (papers, demos, repos) en la información proporcionada.
