# fjeanson/mistralai-Mistral-7B-Instruct-v0.3

## Resumen

Esta ficha documenta el repositorio `fjeanson/mistralai-Mistral-7B-Instruct-v0.3`, un espacio alojado en Hugging Face por el usuario `fjeanson` que agrupa pesos con 7.248.023.552 parámetros (unos 7,25 mil millones) y un tamaño de repositorio de 29,0 GB. El contenido de la model card describe en realidad el modelo Mistral-7B-Instruct-v0.3 de Mistral AI, presentado como una versión fine-tuned de Mistral-7B-v0.3 con vocabulario ampliado a 32.768 tokens, soporte del tokenizador v3 y de function calling.

Existe una discrepancia importante en los metadatos: la etiqueta `base_model` y el campo equivalente apuntan a `Qwen/Qwen3-4B-Instruct-2507`, un modelo de Qwen de aproximadamente 4.000 millones de parámetros, incompatible con los 7,25 mil millones declarados en los metadatos del Hub y con la model card de Mistral. Además, las etiquetas mezclan `mistral-common` con `qwen3`, lo que refuerza la sospecha de un repositorio mal etiquetado o duplicado.

El interés práctico de este repositorio es limitado: 89 descargas y 0 likes, licencia Apache-2.0 y librería declarada `vllm`. Para uso en producción conviene acudir al repositorio oficial `mistralai/Mistral-7B-Instruct-v0.3`, ya que esta copia no añade garantías de integridad ni de correspondencia entre nombre, arquitectura y pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según model card de Mistral-7B-v0.3); parámetros exactos de capas y cabezas no disponibles |
| Parametros totales | 7.248.023.552 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (Mistral-7B-Instruct-v0.3 oficial declara 32.768 tokens, pero este dato no figura en el material aportado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el campo idiomas del Hub está vacío) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (también aparece `consolidated.safetensors` en la model card); librería declarada `vllm` |

## Arquitectura y entrenamiento

La model card describe Mistral-7B-Instruct-v0.3 como una versión instruct fine-tuned de Mistral-7B-v0.3, con tres cambios respecto a Mistral-7B-Instruct-v0.2: ampliación del vocabulario a 32.768 tokens, soporte del tokenizador v3 y soporte de function calling. No se detallan en el material disponible el número de capas, dimensiones, mecanismos de atención, volumen de tokens de entrenamiento ni metodologías de alineación (RLHF, DPO u otras).

Los metadatos de ese repositorio, sin embargo, declaran como modelo base `Qwen/Qwen3-4B-Instruct-2507`, lo cual contradice tanto el nombre del repositorio como el número de parámetros (7,25 mil millones). No es posible resolver esta contradicción con la información proporcionada; cualquier despliegue debería verificar la correspondencia entre pesos, tokenizador y plantilla de chat antes de usar el modelo.

## Capacidades

- Generación de texto conversacional e instrucciones multi-turno, según la model card.
- Function calling / tool calling, con ejemplos de uso mediante `mistral-inference` y `transformers` (requiere `transformers` 4.42.0 o superior).
- Uso del tokenizador v3 (`tokenizer.model.v3`) con vocabulario de 32.768 tokens.
- Compatibilidad con `mistral-common` para codificación de peticiones de chat y herramientas.
- Capacidades multilingües: no detalladas en la información disponible.
- Razonamiento, matemáticas, código, visión o audio: no documentados específicamente en el material aportado.

## Casos de uso

- Asistente conversacional con soporte de herramientas: la model card incluye un ejemplo completo de function calling con una función `get_current_weather`, lo que permite integrar el modelo en flujos donde deba invocar APIs externas con parámetros estructurados en JSON.
- Chatbot con plantilla de rol: mediante `transformers.pipeline` con mensajes de sistema y usuario, tal como muestra el ejemplo de "pirate chatbot", se puede desplegar un asistente con instrucciones de estilo.
- Integración en servidores de inferencia con vLLM: el repositorio declara `library_name: vllm` y pesos en safetensors, lo que encaja con despliegue en servicios compatibles con la API de OpenAI.
- Evaluación comparativa de modelos de 7B en entornos de investigación: los 7,25 mil millones de parámetros permiten explorar capacidades de instrucción y tool calling en GPU de gama media.
- Prototipado de agentes con invocación de funciones: el soporte de `Tool`/`Function` en `mistral-common` facilita la definición de esquemas JSON para herramientas.
- Generación de texto en pipelines de transformadores: el ejemplo con `AutoModelForCausalLM` y `apply_chat_template` sirve como base para tareas de generación guiada por plantilla de chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia general para un modelo de 7,25 mil millones de parámetros, la inferencia en FP16 requiere del orden de 14-15 GB de VRAM para pesos, más memoria para caché KV; no obstante, este cálculo no figura en el material aportado.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: `vllm` (declarado en el repositorio), `mistral-inference` (recomendado en la model card), `transformers` (con versión 4.42.0 o superior para function calling). `llama.cpp`, Ollama y TGI no se mencionan en el material.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fjeanson/mistralai-Mistral-7B-Instruct-v0.3 | 7.248.023.552 (metadatos) | No disponible | Apache-2.0 | Hugging Face, 89 descargas, 0 likes |
| mistralai/Mistral-7B-Instruct-v0.3 | No disponible en la información | No disponible en la información | Apache-2.0 (según la card referenciada) | Repositorio oficial de Mistral AI |
| Qwen/Qwen3-4B-Instruct-2507 | No disponible en la información (etiqueta de modelo base) | No disponible | No disponible | Repositorio oficial de Qwen |

La comparación se limita a los datos presentes en el repositorio; no se dispone de resultados de benchmarks ni de especificaciones detalladas de los modelos de referencia.

## Limitaciones y advertencias

- Inconsistencia entre el nombre del repositorio (Mistral-7B-Instruct-v0.3), el número de parámetros (7,25 mil millones) y la etiqueta `base_model` (`Qwen/Qwen3-4B-Instruct-2507`). Verificar los pesos antes de usarlos.
- La model card está copiada de la del modelo oficial de Mistral AI; no describe el contenido real de este repositorio concreto.
- El campo `inference: false` aparece en la model card, aunque la librería declarada es `vllm`.
- La model card menciona una descripción con control de acceso (`extra_gated_description`) y un enlace a la política de privacidad de Mistral AI, lo que sugiere que el texto proviene del repositorio original.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles en los metadatos del Hub.
- Licencia Apache-2.0 declarada, pero la procedencia real de los pesos no está verificada.
- Uso en producción: no recomendado sin validar integridad de pesos, tokenizador y plantilla de chat frente al repositorio oficial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/fjeanson/mistralai-Mistral-7B-Instruct-v0.3
- Modelo base declarado en metadatos: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio oficial referenciado en la model card: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Repositorio oficial de inferencia de Mistral: https://github.com/mistralai/mistral-inference
- Guía de function calling en transformers: https://huggingface.co/docs/transformers/main/chat_templating#advanced-tool-use--function-calling
- Política de privacidad de Mistral AI (citada en la model card): https://mistral.ai/terms/
