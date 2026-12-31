# manavshrivastava/enterprise-ai-experiments

## Resumen

`manavshrivastava/enterprise-ai-experiments` no es un modelo desplegable, sino un registro de experimentos e índice público que agrupa la "escalera de fine-tuning" (fine-tuning ladder) de Manav Shrivastava para tareas empresariales. El repositorio recoge trabajos tempranos de ajuste fino sobre modelos pequeños (DistilBERT, Qwen2.5-0.5B y Qwen2.5-7B) antes de que se promocionen a modelos evaluados y publicados de forma independiente.

El objetivo declarado es documentar y enlazar una misma tarea de triaje de tickets empresariales resuelta con cinco métodos distintos: fine-tuning completo de DistilBERT, LoRA SFT, LoRA + DPO, exportación GGUF para servicio local y QLoRA sobre 7B. Todos los artefactos se entrenan y evalúan sobre un conjunto de datos sintético pequeño, por lo que las métricas publicadas funcionan como comprobaciones de pipeline, no como afirmaciones de rendimiento en producción.

Es relevante ahora como ejemplo reproducible y transparente de metodología de ajuste fino en el ámbito empresarial: cada nivel de la escalera incluye scripts de entrenamiento o generación, semillas fijas (42), detalles de hardware, épocas y limitaciones explícitas. El repositorio en sí ocupa 0.0 GB y no contiene pesos utilizables, sino enlaces a los repositorios de modelos, datasets y Spaces asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de índice y registro de experimentos, no un modelo con arquitectura propia) |
| Parametros totales | No disponible (los modelos enlazados abarcan desde DistilBERT hasta Qwen2.5-7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en este repositorio (se enlaza una exportación GGUF y una exportación ONNX int8 de 65 MB en los modelos de la escalera) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible en este repositorio (los modelos enlazados incluyen safetensors, GGUF y ONNX int8) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura de modelo propia: es un registro que indexa los distintos niveles de la escalera de fine-tuning. Los modelos referenciados incluyen un DistilBERT ajustado con fine-tuning completo, adaptadores LoRA y LoRA + DPO sobre Qwen2.5-0.5B, una versión GGUF para servicio local de Qwen2.5-0.5B y un ajuste QLoRA sobre Qwen2.5-7B.

La tarea común es el triaje de tickets empresariales (clasificación en categorías como facturación, técnico, cuenta y petición de funcionalidad). El entrenamiento se realiza sobre datos sintéticos: la versión 2 del dataset contiene 5.500 tickets duros sintéticos con 500 de test reservados, y los generadores usan semilla 42. Cada nivel documenta modelo base, filas de datos, épocas, hardware, tiempo de ejecución y limitaciones. No se indica el uso de RLHF; sí se menciona DPO en uno de los niveles (LoRA + DPO).

## Capacidades

- Clasificación y enrutado de tickets empresariales en categorías (facturación, técnico, cuenta, petición de funcionalidad).
- Fine-tuning completo de encoder (DistilBERT) para clasificación de texto.
- Ajuste eficiente en parámetros mediante LoRA y QLoRA sobre modelos Qwen2.5 (0.5B y 7B).
- Ajuste con DPO sobre un adaptador LoRA para alinear las salidas.
- Exportación a GGUF para servicio local y a ONNX int8 (65 MB) para inferencia optimizada.
- Generación de salida en formato JSON, con una validez JSON reportada de 1.000 para el adaptador LoRA v2.
- Puntuación con rúbricas de transcripciones de agentes de voz (familia de tarea secundaria, 1.400 transcripciones sintéticas).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Triaje automático de tickets de soporte: el modelo DistilBERT v2 ajustado clasifica tickets en categorías con una precisión de 0.914 sobre 500 tickets de test, y su exportación ONNX int8 de 65 MB permite desplegarlo con 48,7 ms por ticket para enrutar colas de soporte en tiempo real.
- Servicio local en infraestructura propia con coste controlado: la versión GGUF de Qwen2.5-0.5B permite ejecutar el clasificador en entornos sin GPU dedicada, útil para empresas con requisitos de residencia de datos.
- Comparación de métodos de ajuste fino en un mismo problema: la escalera permite evaluar fine-tuning completo, LoRA, LoRA + DPO, GGUF y QLoRA sobre la misma tarea y dataset, lo que sirve para decidir qué técnica aplicar a problemas internos similares.
- Rama de generación estructurada: el adaptador LoRA v2 logra una validez JSON de 1.000 frente a 0.475 del modelo base, por lo que puede usarse para generar respuestas estructuradas que alimenten sistemas de ticketing o bases de datos sin posprocesado.
- Evaluación de transcripciones de agentes de voz: el dataset de puntuación con rúbricas (1.400 transcripciones sintéticas) sirve de base para entrenar o validar modelos que puntúan la calidad de llamadas de atención al cliente.
- Reproducción de pipelines de entrenamiento: cada nivel incluye script de entrenamiento o generación y semilla 42, lo que permite reproducir el flujo completo en un entorno de I+D antes de escalar a datos reales.
- Demo interactiva para validación con stakeholders: el Space de triaje permite introducir tickets de ejemplo y ver la categoría y la confianza del modelo ONNX int8, útil para presentar el enfoque a equipos de negocio.

## Benchmarks y rendimiento

| Modelo | Metrica | Valor |
|---|---|---|
| DistilBERT ticket triage v2 | Precision sobre 500 tickets de test | 0.914 |
| Baseline TF-IDF (dataset v2) | Precision sobre 500 tickets de test | 0.938 |
| DistilBERT v2 ONNX int8 | Precision sobre primeros 100 filas de test | 0.900 |
| DistilBERT v2 ONNX int8 | Tamano del artefacto | 65 MB |
| DistilBERT v2 ONNX int8 | Latencia por ticket | 48,7 ms |
| Qwen2.5-0.5B LoRA v2 | Precision sobre muestra estratificada de 40 filas de test v2 | 0.950 |
| Qwen2.5-0.5B LoRA v2 | Validez JSON | 1.000 |
| Qwen2.5-0.5B base | Precision sobre la misma muestra de 40 filas | 0.175 |
| Qwen2.5-0.5B base | Validez JSON | 0.475 |

Nota: todos los resultados proceden de datos sintéticos y el propio autor los etiqueta como comprobaciones de pipeline, no como afirmaciones de precisión en producción. El baseline TF-IDF supera al DistilBERT v2 en el conjunto de test de 500 tickets (0.938 frente a 0.914).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el repositorio principal. Como referencia de los modelos enlazados, la exportación ONNX int8 de DistilBERT v2 ocupa 65 MB, por lo que cabe en CPU y en cualquier GPU de consumo; los adaptadores LoRA sobre Qwen2.5-0.5B son ligeros y caben en GPU de consumo; el ajuste QLoRA sobre Qwen2.5-7B requiere cuantización de 4 bits y VRAM de gama alta, aunque el repositorio no publica cifras concretas.
- GPU recomendadas: no disponible en el repositorio. El autor no detalla el hardware usado en esta ficha, aunque indica que cada nivel de la escalera documenta su hardware en su propia model card.
- Cabe en GPU de consumo: la versión DistilBERT ONNX int8 sí; el ajuste QLoRA de 7B requiere cuantización de 4 bits.
- Opciones de despliegue: GGUF (para llama.cpp y Ollama), ONNX int8 y adaptadores LoRA sobre Qwen2.5-0.5B.
- Latencia y throughput estimados: 48,7 ms por ticket para DistilBERT v2 ONNX int8 sobre los primeros 100 tickets de test. No se publican cifras de throughput para el resto de niveles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DistilBERT ticket triage v2 (ONNX int8) | Encoder ajustado | 65 MB (int8) | No disponible | Precision 0.914 (500 tickets) | Apache 2.0 (heredada del repo principal) | Hugging Face |
| Baseline TF-IDF | Clasificador clasico | No aplica | No aplica | Precision 0.938 (500 tickets) | No disponible | Incluido en el benchmark |
| Qwen2.5-0.5B LoRA v2 | LLM ajustado con LoRA | ~0,5B | No disponible | Precision 0.950 y validez JSON 1.000 (40 filas) | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B base | LLM base | ~0,5B | No disponible | Precision 0.175 y validez JSON 0.475 (40 filas) | Apache 2.0 | Hugging Face |

No se dispone de comparaciones frente a modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un registro de experimentos e índice, no un modelo desplegable; no contiene pesos ni pipeline utilizable.
- Todos los resultados se obtienen sobre datos sintéticos y el autor advierte explícitamente de que son comprobaciones de pipeline, no afirmaciones de precisión en producción.
- Los experimentos pueden estar incompletos o haber sido sustituidos por modelos evaluados posteriores de la escalera.
- El baseline TF-IDF (0.938) supera al DistilBERT v2 (0.914) en el conjunto de test de 500 tickets, lo que cuestiona la ventaja del modelo neuronal en esta tarea concreta.
- La comparación del adaptador LoRA v2 se hace sobre una muestra de solo 40 filas, por lo que las cifras tienen alta varianza.
- Solo se soporta inglés; no hay capacidades multilingües declaradas.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- La licencia Apache 2.0 permite uso comercial, pero los modelos enlazados pueden tener condiciones adicionales que deben revisarse en cada repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline asignado, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio principal: https://huggingface.co/manavshrivastava/enterprise-ai-experiments
- Dataset v1 (ticket triage): https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage
- Dataset v2 (5.500 tickets sinteticos): https://huggingface.co/datasets/manavshrivastava/enterprise-ticket-triage-v2
- DistilBERT full fine-tune v1: https://huggingface.co/manavshrivastava/distilbert-ticket-triage
- DistilBERT v2: https://huggingface.co/manavshrivastava/distilbert-ticket-triage-v2
- Qwen2.5-0.5B LoRA SFT v1: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora
- Qwen2.5-0.5B LoRA v2: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-v2
- Qwen2.5-0.5B LoRA + DPO: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-lora-dpo
- Qwen2.5-0.5B GGUF: https://huggingface.co/manavshrivastava/qwen2.5-0.5b-ticket-triage-gguf
- Qwen2.5-7B QLoRA: https://huggingface.co/manavshrivastava/qwen2.5-7b-ticket-triage-qlora
- Dataset de puntuacion de agentes de voz: https://huggingface.co/datasets/manavshrivastava/voice-agent-rubric-scoring
- Demo en vivo: https://huggingface.co/spaces/manavshrivastava/ticket-triage
- Benchmark Space: https://huggingface.co/spaces/manavshrivastava/ticket-triage-benchmark
- Coleccion de la escalera de fine-tuning: https://huggingface.co/collections/manavshrivastava/enterprise-ai-fine-tuning-ladder-6b3213ac16faac3c93e31aae
- Perfil del autor: https://huggingface.co/manavshrivastava
- Sitio personal: https://manavshrivastavagit.github.io
- GitHub: https://github.com/manavshrivastavagit
