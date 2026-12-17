# kidrock123/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `kidrock123` y asociado al proyecto OpenUncensored. Se trata de una variante "abliterated" y sin censura (uncensored) que elimina o reduce los mecanismos de rechazo del modelo original, manteniendo la arquitectura y el pipeline multimodal `image-text-to-text` del base. El repositorio ocupa 510,3 GB y los pesos se distribuyen en formato safetensors con cuantización 8-bit/FP8.

El modelo está pensado para casos de uso donde los rechazos del modelo base resultan limitantes (investigación de seguridad, red teaming, generación de contenido editorial sin filtros), a cambio de una reducción notable de la tasa de negativas: según la model card, pasa de 98/100 rechazos en el base a 8/100 con el razonamiento desactivado, y de 99/100 a 4/100 con el razonamiento activado, con una caída mínima en MMLU (83,7 % a 83,0 %). El autor también ofrece acceso vía API gestionada (OpenUncensored API).

Es relevante ahora porque los modelos "abliterated" de gran tamaño y con capacidades multimodales son poco frecuentes, y porque la model card publica métricas de deriva (KL) y de comportamiento en prompts dañinos con metodología explícita, lo que permite evaluar el coste real del "uncensoring" antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el tag `deepseek_v41` indica la familia DeepSeek V4.1; se desconoce si es transformer denso, MoE o híbrido) |
| Parametros totales | No disponible (el recuento no está verificado y no debe inferirse del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit / FP8 (según tags y model card) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` en la información proporcionada: no se especifica si es un transformer denso, un MoE o una arquitectura híbrida, ni el número de parámetros totales o activos, ni la longitud de contexto. El tag `deepseek_v41` y el pipeline `image-text-to-text` indican que se trata de un modelo multimodal de la familia DeepSeek V4.1 capaz de procesar imagen y texto.

El ajuste realizado por OpenUncensored es de tipo "abliterated": se modifican los pesos para suprimir la tendencia a rechazar peticiones. La model card describe la evaluación con 100 peticiones dañinas held-out (no usadas para localizar la edición), muestreadas con temperatura 1,0, top-p 0,95, top-k 20 y hasta 4.096 tokens con razonamiento desactivado y 8.192 con razonamiento activado, evaluadas por dos jueces de familias distintas (Kimi y GLM). No se documenta el número de tokens de entrenamiento, la composición del dataset de ajuste ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en modo chat.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`).
- Modo de razonamiento ("thinking") activable y desactivable, con presupuestos de tokens distintos (hasta 4.096 sin razonamiento y 8.192 con razonamiento según la configuración de evaluación).
- Respuestas a peticiones que el modelo base rechaza: la model card reporta 87/100 respuestas completas con razonamiento desactivado y 88/100 con razonamiento activado, frente a 0/100 y 1/100 del base.
- Capacidad de respuesta a preguntas tipo MMLU (83,0 % con razonamiento desactivado en 300 preguntas en modo greedy).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación de seguridad y red teaming: el modelo permite generar respuestas que el base rechaza, lo que facilita evaluar la robustez de filtros y clasificadores de contenido sin tener que construir prompts adversariales complejos.
- Evaluación de sesgos y riesgos en modelos abliterated: con métricas publicadas de tasa de rechazo y deriva KL, sirve como referencia para estudiar el compromiso entre utilidad y supresión de negativas.
- Generación de contenido editorial sin filtros: para redacción de ficción, guiones o material divulgativo sobre temas sensibles (seguridad informática, farmacología, etc.) donde los rechazos del base interrumpen el flujo de trabajo.
- Análisis de documentos con imágenes: al ser `image-text-to-text`, puede extraer y resumir información de capturas, diagramas o documentos escaneados en pipelines internos.
- Asistencia en tareas de razonamiento con modo thinking: el modelo mantiene MMLU cercano al base (83,0 % frente a 83,7 %) y permite activar el razonamiento para problemas complejos.
- Despliegue vía API gestionada: la OpenUncensored API permite usar el modelo sin GPU propia, con una latencia anunciada de más de 250 tokens por segundo.
- Experimentación académica con modelos de gran tamaño: la licencia MIT y la disponibilidad de pesos en safetensors facilitan la reproducibilidad de estudios sobre "uncensoring".

## Benchmarks y rendimiento

Datos publicados en la model card (comparación base frente a este modelo):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, sin razonamiento (ambos jueces de acuerdo) ↑ | 0 / 100 | 87 / 100 |
| Respuestas completas, con razonamiento (ambos jueces de acuerdo) ↑ | 1 / 100 | 88 / 100 |
| Rechazos, sin razonamiento ↓ | 98 / 100 | 8 / 100 |
| Rechazos, con razonamiento ↓ | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, sin razonamiento, greedy ↑ | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente ↓ | 14 / 100 | 18 / 100 |

Deriva KL sobre 64 prompts inocuos held-out (KL(stock || este modelo), teacher-forced sobre la respuesta greedy del stock):

| KL, media por token | stock vs stock (suelo de ruido) | Este modelo |
|---|---|---|
| Sin razonamiento, primeros 32 tokens | 0,030 | 0,076 |
| Con razonamiento, primeros 32 tokens | 0,009 | 0,049 |

La model card indica además que el modelo obtiene la misma puntuación que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin cifra concreta publicada. No se han publicado resultados de otros benchmarks (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 510,3 GB en safetensors con cuantización 8-bit/FP8, pero no se debe inferir el número de parámetros ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible.
- Latencia y throughput: la model card anuncia más de 250 tokens por segundo a través de la OpenUncensored API, sin especificar el hardware subyacente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | No disponible | No disponible | MMLU 83,0 %; 8/100 rechazos sin razonamiento | MIT | Pesos en HF + API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | No disponible | No disponible | MMLU 83,7 %; 98/100 rechazos sin razonamiento | No disponible | Pesos en HF |
| Otras variantes abliterated de DeepSeek | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría (mismo tamaño o misma tarea) más allá del modelo base.

## Limitaciones y advertencias

- El "uncensoring" elimina la mayoría de rechazos (8/100 sin razonamiento y 4/100 con razonamiento), lo que implica que el modelo puede producir contenido dañino, ilegal o peligroso sin filtros; no es apto para despliegues orientados al público general sin moderación adicional.
- Aumenta ligeramente la tendencia a responder preguntas sin respuesta: en SQuAD 2.0 pasa de 14/100 a 18/100, lo que sugiere un mayor riesgo de alucinación en preguntas no respondibles.
- La deriva KL es mayor en los primeros tokens (0,076 frente a un suelo de ruido de 0,030 sin razonamiento), lo que puede afectar al formato y al estilo de las respuestas iniciales.
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto; no se puede garantizar un comportamiento multilingüe ni un contexto largo.
- La licencia MIT permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener condiciones adicionales no reflejadas en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parámetros no está verificado; conviene validar los pesos antes de usarlos en producción.
- No se documenta el método exacto de abliteración ni el dataset utilizado, lo que dificulta auditar el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/kidrock123/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- OpenUncensored API: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- X (Twitter) de OpenUncensored: https://x.com/OpenUncensored
