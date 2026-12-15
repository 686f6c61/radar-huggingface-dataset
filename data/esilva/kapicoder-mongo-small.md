# esilva/KapiCoder-Mongo-Small

## Resumen

KapiCoder-Mongo-Small (también conocido como KapiCoder-Stream-Mongo v1.2.0) es un modelo de autocompletado de código de aproximadamente 1.500 millones de parámetros, afinado a partir de Qwen/Qwen2.5-Coder-1.5B por el autor esilva. Su propósito concreto es completar consultas de MongoDB en el cursor del editor (fill-in-the-middle, FIM), incluyendo el caso en el que el cursor está dentro de una llamada `find`, `update` o `aggregate`. Fue diseñado para el editor Kapibara Studio, que le envía el texto anterior y posterior al cursor junto con una cabecera de contexto (`editor-context-v2` con una línea `TARGET FIELDS` que indica los campos y tipos de la colección objetivo).

El modelo se publica como vista previa experimental, con evaluación interna sobre datos sintéticos y sin conjunto ciego escrito por humanos. Su relevancia radica en que demuestra un enfoque muy especializado: un modelo pequeño (1,5 B) que, con un contrato de prompt estructurado, alcanza un 94,92 % de documentos que siguen siendo válidos tras insertar la sugerencia en el caso de cursor dentro de una llamada, frente al 87,8 % de la versión anterior (v3). La arquitectura es la de Qwen2 (transformer decoder-only), con ventana de entrenamiento de 8.000 tokens y licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune de Qwen/Qwen2.5-Coder-1.5B |
| Parámetros totales | 1.543.714.304 (1,5 B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 8.000 tokens (ventana de entrenamiento); longitud máxima nativa de Qwen2.5-Coder no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; no se declaran cuantizaciones GGUF) |
| Idiomas soportados | en, pt |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen2.5-Coder-1.5B |
| Pipeline | text-generation |
| Versión de pesos | v4b (tag `v0.3.0-preview`); v4 en `v0.2.0-preview`; v3 en `v0.1.0-preview` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-1.5B, un transformer decoder-only denso de la familia Qwen2, y se afina mediante fine-tuning supervisado (no se menciona RLHF ni DPO en la información disponible) para la tarea de completado FIM de consultas MongoDB en JavaScript de consola (`ConnectionPool.<conn>.<db>.<collection>.find(...)`, `db.<collection>...`, pipelines de agregación, documentos de actualización, definiciones de índice) y pipelines JSON. El entrenamiento se realizó con una ventana de 8.000 tokens y con el contrato de prompt `editor-context-v2`, que añade a la cabecera de la versión v1 una línea `TARGET FIELDS` con los campos y tipos de la colección objetivo, además de una regla de salida que cierra el objeto interno que la sugerencia deja abierto.

Los datos de entrenamiento son sintéticos (generados por LLM y por gramática), según se indica en la model card; no se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset. El autor señala que se hicieron dos ejecuciones de entrenamiento con semillas distintas y que los pesos publicados corresponden a la primera semilla: con la segunda, las comprobaciones de cursor dentro de llamada frente a v4 caen aproximadamente 1 punto por debajo de v4 (más allá del margen de no inferioridad de 1 punto), mientras que con la semilla publicada no caen. La innovación técnica destacable no está en la arquitectura sino en el contrato de prompt y en el post-procesado v2 que cierra el objeto abierto por la sugerencia.

## Capacidades

- Autocompletado de código FIM en el cursor para consultas MongoDB en JavaScript de consola y pipelines JSON.
- Completado con el cursor dentro de una llamada `find`, `update` o `aggregate` (contrato `editor-context-v2`).
- Sugerencias cortas: el IDE solicita como máximo 128 tokens de continuación.
- Condicionado por esquema: cuando la cabecera incluye `TARGET FIELDS`, el 99,17 % de los campos citados existen en la colección objetivo.
- Idiomas de la model card: inglés y portugués.
- No es un modelo de chat ni un agente: no sigue instrucciones, no mantiene conversaciones, no llama a herramientas (tool calling) y no explica código.
- No ejecuta consultas; solo propone texto.
- No se declaran capacidades de visión, audio, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Autocompletado en IDE para MongoDB Console JavaScript: el editor envía el texto antes y después del cursor más la cabecera `editor-context-v2` con los campos de la colección, y el modelo devuelve hasta 128 tokens de continuación que el editor inserta y post-procesa cerrando el objeto interno.
- Sugerencia de documentos de actualización y filtros `find`: con el cursor dentro de la llamada, el modelo propone operadores legales en su posición (94,83 % en la suite cursor-in-call) y campos existentes en la colección (99,17 % con cabecera completa).
- Generación asistida de pipelines de agregación: el modelo completa etapas de pipeline JSON/JS condicionadas por los campos y tipos declarados en la cabecera, lo que reduce la aparición de nombres de campo inexistentes.
- Definición de índices: el modelo puede proponer definiciones de índice dentro de llamadas de consola, aprovechando el contexto de esquema enviado en la cabecera.
- Integración en editores propios compatibles con `editor-context-v2`: cualquier editor que implemente ese contrato de prompt (texto previo, texto posterior, cabecera con `TARGET FIELDS` y regla de cierre de objeto) puede usar los pesos; los editores que solo hablan `editor-context-v1` deben usar el tag `v0.1.0-preview`.
- Evaluación y prototipado de asistentes de consulta con validación previa: como el modelo no ejecuta consultas, encaja en un flujo donde la sugerencia se valida (parseo del documento, comprobación de campos contra el esquema) antes de ejecutarse en modo de solo lectura.
- Investigación sobre fine-tuning especializado de modelos pequeños: sirve como caso de estudio de cómo un modelo de 1,5 B con un contrato de prompt estructurado y datos sintéticos puede superar a una versión anterior en una tarea acotada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), todos sobre evaluación interna con datos sintéticos:

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| MongoDB autocomplete con cursor dentro de llamada (`editor-context-v2`), suite cursor-in-call v1, n=1200, esquemas reservados | Documento parsea tras insertar la sugerencia (64 tokens, post-procesado v2) | 0,9492 |
| Ídem | Todo operador es legal en su posición (64 tokens, post-procesado v2) | 0,9483 |
| Ídem | Campos citados existen en la colección objetivo (cabecera completa) | 0,9917 |
| FIM autocomplete MongoDB (`editor-context-v1`), split de validación KapiCoder v2c, n=2000 | FIM accuracy (exact match normalizado) | 0,399 |
| Ídem | Exec-valid (el completado parsea y se ejecuta en solo lectura) | 0,5815 |
| FIM autocomplete MongoDB sobre esquemas no vistos (`editor-context-v1`), homologación OOD v1, n=6030 | FIM accuracy (exact match normalizado) | 0,4461 |
| Ídem | Exec-valid | 0,8426 |

Referencias comparativas dadas por el autor en la model card: en cursor-in-call con prompt v2, el documento válido tras la sugerencia es 94,9 % frente a 87,8 % de v3; en homologación OOD con prompt v1, FIM accuracy 44,61 % frente a 45,37 % de v3 y exec-valid 84,26 % frente a 83,07 %. Sin cabecera, solo el 50,0 % de los campos citados existen (v3: 54,5 %). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 3,1 GB solo para pesos (1,54 B parámetros), más overhead de activaciones y KV cache; en la práctica, unos 4-5 GB para contexto moderado.
- En cuantización de 8 bits: aproximadamente 1,6 GB de pesos; en 4 bits, aproximadamente 0,8-1 GB de pesos (estimación a partir del tamaño; el autor no publica cuantizaciones).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM para fp16 en inferencia corta; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son suficientes y sobredimensionadas para este tamaño. Cabe en GPU de consumo.
- Despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en el Hub). No se declaran pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión propia; vLLM no está declarado explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada. La ventana de entrenamiento es de 8.000 tokens y el IDE solicita como máximo 128 tokens por sugerencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KapiCoder-Mongo-Small (v4b) | 1,5 B | 8.000 tokens (entrenamiento) | Autocompletado FIM de MongoDB | Apache 2.0 | Hugging Face, vista previa |
| KapiCoder-Stream-Mongo v3 (`v0.1.0-preview`) | 1,5 B | no disponible | Autocompletado FIM de MongoDB con `editor-context-v1` | Apache 2.0 | Mismo repositorio, tag anterior |
| Qwen/Qwen2.5-Coder-1.5B (base) | 1,5 B | no disponible en esta información | Generación de código general | Apache 2.0 | Hugging Face |

El autor no proporciona comparativas con otros modelos de autocompletado fuera de su propia familia de versiones (v3, v4, v4b). Frente a Qwen2.5-Coder-1.5B, el fine-tune está especializado en MongoDB y no es un modelo generalista de código ni de chat.

## Limitaciones y advertencias

- Estado de vista previa experimental: la model card indica explícitamente que se publica para inspección y comentarios, no para uso en producción.
- Evaluación interna sobre datos sintéticos, sin conjunto ciego escrito por humanos; todos los resultados están marcados como no verificados.
- Requiere el contrato de prompt `editor-context-v2` (cabecera v1 más línea `TARGET FIELDS` y regla de cierre de objeto). Los editores Kapibara Studio sin `editor-context-v2` rechazan este paquete y deben usar el tag `v0.1.0-preview`.
- Sin cabecera de esquema, solo el 50,0 % de los campos citados existen en la colección; conviene validar los nombres de campo antes de ejecutar una sugerencia.
- No es un modelo de chat ni un agente: no sigue instrucciones, no mantiene conversación, no llama a herramientas y no explica código; no ejecuta consultas.
- Dos ejecuciones de entrenamiento con semillas distintas: con la segunda semilla, las comprobaciones de cursor-in-call frente a v4 caen aproximadamente 1 punto por debajo de v4, superando el margen de no inferioridad de 1 punto; los pesos publicados son los de la primera semilla.
- El conjunto de homologación OOD no es completamente independiente de los datos de entrenamiento, según reconoce el propio autor.
- Idiomas declarados: inglés y portugués; no se declara soporte de castellano.
- Licencia Apache 2.0: permite uso comercial, pero el autor advierte de que la versión comercial no implica cualificación de hardware ni de calidad.
- Riesgo de alucinación de campos y operadores si el prompt no sigue el contrato esperado; el post-procesado v2 es necesario para el rendimiento declarado en cursor-in-call.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/esilva/KapiCoder-Mongo-Small
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B
- Tag v0.2.0-preview (v4): https://huggingface.co/esilva/KapiCoder-Stream-Mongo/tree/v0.2.0-preview
- Tag v0.1.0-preview (v3): https://huggingface.co/esilva/KapiCoder-Stream-Mongo/tree/v0.1.0-preview
- Referencia arXiv citada en los tags: arxiv:2409.12186
