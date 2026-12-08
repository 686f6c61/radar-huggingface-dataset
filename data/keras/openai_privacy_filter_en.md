# keras/openai_privacy_filter_en

## Resumen

OpenAI Privacy Filter es un modelo de clasificación de tokens bidireccional desarrollado por OpenAI y distribuido en formato KerasHub por el equipo de Keras. Su función no es generar texto, sino detectar y etiquetar información personal identificable (PII) y secretos dentro de documentos, asignando a cada token una de las 33 clases BIOES que cubren 8 categorías de privacidad: número de cuenta, dirección privada, fecha privada, correo electrónico privado, persona privada, teléfono privado, URL privada y secreto. Al resolver la tarea en una sola pasada forward, resulta apto para saneamiento de datos de alto rendimiento en entornos on-premises.

El preset `openai_privacy_filter_en` es un encoder disperso de mezcla de expertos (MoE) compacto: 8 capas, 128 expertos con enrutamiento top-4, atención bidireccional con banda de 128 tokens y una ventana de contexto de 128.000 tokens. Cuenta con aproximadamente 1.400 millones de parámetros totales (redondeados a 1.500 millones en la model card original) y unos 50 millones de parámetros activos por token, lo que reduce el coste computacional por inferencia pese al tamaño del repositorio.

La relevancia de esta ficha radica en que cubre un nicho poco habitual: modelos de clasificación de PII empaquetados para KerasHub, con API de `predict()` para etiquetado directo y `fit()` para ajuste fino con LoRA a políticas de etiquetas propias. Está pensado como ayuda a la redacción y minimización de datos, no como garantía de anonimización ni de cumplimiento normativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con mezcla de expertos (MoE) dispersa |
| Parametros totales | ~1,40B (1,5B redondeado en la model card original) |
| Parametros activos | ~50M por token (128 expertos, enrutamiento top-4) |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (preset `_en`) |
| Licencia | Apache 2.0 (pesos); Apache 2.0 (código Keras) |
| Formato de pesos | KerasHub (no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura similar a gpt-oss, preentrenada de forma autorregresiva, y posteriormente se convierte en un clasificador de tokens bidireccional. Sobre esa base se aplica un post-entrenamiento con pérdida de clasificación supervisada, de modo que la salida ya no es texto generado sino 33 logits por token que se interpretan como etiquetas BIOES. La atención es bidireccional con una banda de 128 tokens, lo que permite modelar contexto local denso sin el coste cuadrático de una atención completa sobre 128.000 tokens.

La capa MoE cuenta con 128 expertos y enrutamiento top-4, lo que explica la relación entre parámetros totales (~1,40B) y activos (~50M por token). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, el ajuste se realiza con pérdida de clasificación por token. La innovación principal es el cambio de paradigma: un modelo preentrenado generativamente se reconvierte en etiquetador de spans, con una sola pasada forward por documento.

## Capacidades

- Detección y etiquetado de PII en texto: 8 categorías (account_number, private_address, private_date, private_email, private_person, private_phone, private_url, secret).
- Clasificación por token con 33 clases BIOES (O más B/I/E/S por cada categoría).
- Etiquetado en una sola pasada forward, sin generación autoregresiva, lo que reduce latencia.
- Salida de logits por token; con `activation="softmax"` se obtienen probabilidades de confianza por etiqueta.
- Procesamiento por lotes de documentos con `predict()`.
- Ajuste fino con LoRA (`enable_lora(rank=...)`) y `fit()` para adaptar la política de etiquetas a dominios propios.
- Manejo de entradas largas gracias a la ventana de 128.000 tokens (ajustable con `sequence_length` para entradas cortas).
- No soporta tool calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: limitada al inglés en este preset.

## Casos de uso

- Saneamiento de logs antes de almacenamiento: el modelo etiqueta correos, teléfonos y direcciones en cada línea de log en una sola pasada, permitiendo enmascarar antes de escribir en sistemas de logging o SIEM.
- Construcción de prompts seguros: antes de enviar documentos de usuario a un LLM, se ejecuta el filtro para redactar PII y secretos, reduciendo el riesgo de fuga en la cadena de inferencia.
- Indexación y búsqueda corporativa: al indexar documentos internos, el clasificador marca spans sensibles para excluirlos de índices o aplicarles control de acceso.
- Preparación de datasets para fine-tuning: se etiquetan corpus propios y se aplica redacción selectiva antes de entrenar modelos, cumpliendo políticas de minimización de datos.
- Cumplimiento y auditoría de privacidad: se usa como primera capa de revisión para señalar documentos con datos personales y priorizar revisiones humanas, sin sustituir la validación legal.
- Detección de secretos en repositorios y pipelines: la categoría `secret` permite marcar claves API y credenciales en texto (por ejemplo, en logs de CI/CD) antes de su publicación.
- Adaptación a políticas internas: mediante LoRA y `fit()` se reentrena el clasificador para etiquetas propias (por ejemplo, identificadores internos de cliente) sin reentrenar desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con ~1,40B parámetros totales, en fp16 rondaría los 2,8 GB de pesos, más overhead de activaciones y del enrutamiento MoE.
- GPU recomendadas: no especificadas en la información disponible; por tamaño, cabría en GPUs consumer con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB) y en A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: probable por tamaño de pesos, aunque no hay confirmación oficial en la documentación consultada.
- Opciones de despliegue: KerasHub con backends JAX, PyTorch o TensorFlow (según la guía de instalación); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este modelo de clasificación.
- Latencia y throughput: no disponibles; la model card destaca que la clasificación en una sola pasada es "suficientemente rápida para saneamiento de alto rendimiento", sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de clasificación de PII con arquitectura MoE ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- No es una garantía de anonimización ni de cumplimiento normativo; debe usarse como ayuda a la redacción y minimización de datos.
- Solo inglés en este preset (`_en`); el rendimiento en otros idiomas no está cubierto.
- Riesgo de falsos negativos y falsos positivos en la detección de PII y secretos; requiere validación y posible revisión humana.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar sesgos por dominio o demografía.
- El ajuste fino requiere alinear las etiquetas por token con la salida del tokenizador, lo que añade complejidad de ingeniería.
- Licencia Apache 2.0 para pesos y código, según la model card; conviene verificar los términos del repositorio original de OpenAI antes de uso comercial.
- El repositorio ocupa 2,8 GB y no se especifican formatos de cuantización ni pesos en safetensors o GGUF.
- La fecha de creación del repositorio (2026-12-07) y la ausencia de descargas y likes sugieren un artefacto reciente o de disponibilidad limitada; verificar su estado antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/keras/openai_privacy_filter_en
- Modelo original en Hugging Face: https://huggingface.co/openai/privacy-filter
- Repositorio OpenAI Privacy Filter: https://github.com/openai/privacy-filter
- Licencia de pesos: https://github.com/openai/privacy-filter/blob/main/LICENSE
- Licencia de código KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Guía de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guía de publicación de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
- Documentación de Keras: https://keras.app/
- Wikipedia (Keras): https://en.wikipedia.org/wiki/Keras
