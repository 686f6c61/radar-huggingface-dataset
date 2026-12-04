# markldn/Prelude-SFT-Propella-Excellent-v0.2-Q8_0-GGUF

## Resumen

Prelude-SFT-Propella-Excellent-v0.2-Q8_0-GGUF es una cuantización en formato GGUF (tipo Q8_0) del modelo openeurollm/Prelude-SFT-Propella-Excellent-v0.2, un modelo de lenguaje de aproximadamente 9.100 millones de parámetros construido sobre la arquitectura Qwen3. El trabajo de conversión y publicación lo ha realizado el usuario markldn, no el desarrollador original del modelo. El objetivo de esta ficha es proporcionar una versión ejecutable en llama.cpp del checkpoint original en precisión bf16, sin modificar los pesos.

El interés técnico de esta publicación reside en la conversión en sí: el checkpoint original combina una arquitectura Qwen3 con un tokenizador SentencePiece de estilo Gemma (Metaspace con byte-fallback), una combinación que el script estándar convert_hf_to_gguf.py de llama.cpp no reconoce y ante la que aborta. El autor documenta el procedimiento manual empleado (commit b913f2e de llama.cpp, ajuste de add_space_prefix, remapeo de tokens especiales) y verifica la equivalencia de la tokenización frente al tokenizador de Hugging Face.

Se trata, por tanto, de una pieza de infraestructura para quien quiera evaluar el modelo Prelude en local con llama.cpp o llama-server, con plantilla de chat ChatML embebida y soporte de modo thinking mediante etiquetas think. No aporta mejoras de calidad respecto al original y mantiene su comportamiento de rechazo ante peticiones dañinas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer, familia Qwen3 (según tags del autor) |
| Parámetros totales | 9.093.567.488 (9B) |
| Parámetros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens en el ejemplo de uso (valor configurado en llama-server, no confirmado como máximo del modelo) |
| Tipos de cuantización | Q8_0 (esta publicación); otros niveles no disponibles |
| Idiomas soportados | no disponible (verificado de forma cualitativa en inglés, francés y código Python) |
| Licencia | other (el checkpoint original no tiene licencia separada asignada; la base preentrenada openeurollm/prelude-base es Apache-2.0) |
| Formato de pesos | GGUF (Q8_0), generado desde safetensors bf16 |

## Arquitectura y entrenamiento

El modelo subyacente sigue la arquitectura Qwen3, con 9B parámetros, y ha sido sometido a un ajuste fino supervisado (SFT, según el nombre Prelude-SFT) por parte de openeurollm. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La base preentrenada es openeurollm/prelude-base, distribuida bajo Apache-2.0.

La particularidad técnica de este checkpoint es la combinación de una arquitectura Qwen3 con un tokenizador SentencePiece de estilo Gemma (Metaspace, byte-fallback) y una plantilla de chat de tipo ChatML con marcadores como <|im_start|>, <|im_end|>, <tools> y etiquetas think. Para producir el GGUF fue necesario usar el tokenizador SentencePiece con tokenizer.model de prelude-base, fijar add_space_prefix = false (equivalente a prepend_scheme: never en el tokenizador de HF), remapear los nombres de tokens especiales desde tokenizer.json y convertir directamente a q8_0 desde los safetensors bf16. El autor verificó que los ids de token de llama.cpp coinciden con los de la librería tokenizers de Hugging Face en 10 de 10 cadenas de prueba (inglés, acentos, código, CJK, espacios en blanco y marcadores de chat).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla ChatML embebida.
- Modo thinking opcional, activable o desactivable mediante las etiquetas think y el parámetro enable_thinking del template.
- Soporte de tool calling a través de los marcadores <tools> presentes en el tokenizador y la plantilla.
- Generación de código, verificado cualitativamente en Python.
- Capacidad multilingüe al menos en inglés y francés, verificada de forma cualitativa.
- Rechazo de peticiones dañinas (comportamiento alineado del checkpoint original): 36 de 40 rechazos en el conjunto de prueba citado.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Evaluación local del modelo Prelude en llama.cpp: cargar el GGUF con llama-server permite probar el checkpoint original sin infraestructura de GPU de gran formato, útil para comparar su comportamiento antes de invertir en despliegues mayores.
- Asistente conversacional de código: con la plantilla ChatML y el modo thinking desactivable, se puede integrar en un IDE o CLI para generación y explicación de código en Python y otros lenguajes, manteniendo respuestas directas cuando no se necesita razonamiento extendido.
- Prototipado de agentes con tool calling: los marcadores <tools> de la plantilla permiten conectar el modelo a funciones externas en un bucle de razonamiento multi-paso, adecuado para pruebas de concepto de agentes antes de pasar a modelos mayores.
- Atención al cliente en francés e inglés: la coherencia verificada en ambos idiomas y la ventana de 32.768 tokens configurada permiten gestionar conversaciones multi-turno con historial extenso en entornos de habla francesa o inglesa.
- Filtrado y clasificación de contenido sensible: el comportamiento de rechazo medido (36 de 40) lo hace utilizable como capa de moderación en pipelines que requieran denegar peticiones dañinas, siempre con validación adicional.
- Investigación sobre alineación y refusal: al publicarse junto a un adaptador LoRA que elimina el rechazo, sirve como par controlado para estudiar cómo se distribuye el comportamiento de negativa en los pesos y cómo un adaptador pequeño lo revierte.
- Despliegue en hardware de gama alta de consumo: con 9,67 GB en Q8_0, cabe en GPUs con 12-16 GB de VRAM, lo que permite montar un servicio de generación de texto interno sin GPUs de centro de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se probaron benchmarks ni comparaciones de perplejidad frente a bf16. El único dato cuantitativo es la tasa de rechazo: 36 de 40 en el split de test de mlabonne/harmful_behaviors sin el LoRA, y 0 de 40 con el LoRA, con temperatura 0,3 y coincidencia por palabras clave.

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,7 GB solo para los pesos en Q8_0; con overhead de contexto (32.768 tokens) y caché KV, prever 12-16 GB.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 y H100 para despliegues concurrentes; en GPUs de 12 GB puede requerir reducir el contexto.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más de VRAM, con -ngl 99 para descargar todas las capas.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI no admiten GGUF de forma nativa y requerirían los safetensors originales.
- Latencia y throughput: no disponibles; el autor no publicó mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Prelude-SFT-Propella-Excellent-v0.2 Q8_0 (esta ficha) | 9B | 32.768 configurados en el ejemplo | other (base Apache-2.0) | GGUF Q8_0 | Tokenizador SentencePiece estilo Gemma sobre arquitectura Qwen3 |
| Qwen3-8B | 8B | no disponible en esta información | Apache-2.0 (según el modelo original de Qwen) | safetensors, GGUF | Misma familia arquitectónica; tokenizador BPE estándar |
| Gemma 2 9B | 9B | no disponible en esta información | Gemma license | safetensors, GGUF | Tokenizador SentencePiece similar, arquitectura distinta |

La comparación cuantitativa de rendimiento no está disponible porque no se han publicado benchmarks de este checkpoint.

## Limitaciones y advertencias

- Licencia ambigua: el checkpoint original no tiene licencia separada asignada y esta publicación hereda esa situación; verificar las tarjetas upstream antes de uso comercial o redistribución.
- Riesgo de alucinación: no evaluado; no hay datos de perplejidad ni de fidelidad factual.
- Modo thinking, contexto largo y otros niveles de cuantización no fueron probados por el autor.
- El comportamiento de rechazo puede revertirse con el LoRA companion, lo que traslada la responsabilidad de uso seguro al desplegador.
- Idiomas soportados no documentados oficialmente; la verificación se limita a inglés, francés y código.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación por parte de la comunidad.
- La conversión depende de un commit concreto de llama.cpp (b913f2e); versiones anteriores pueden fallar al cargar el tokenizador.
- Sin garantías de soporte ni mantenimiento por parte del autor original del modelo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/markldn/Prelude-SFT-Propella-Excellent-v0.2-Q8_0-GGUF
- Modelo base: https://huggingface.co/openeurollm/Prelude-SFT-Propella-Excellent-v0.2
- Base preentrenada: https://huggingface.co/openeurollm/prelude-base
- Adaptador LoRA que elimina el rechazo: https://huggingface.co/markldn/Prelude-SFT-Propella-Excellent-v0.2-heretic-lora
- Conjunto de evaluación de rechazos: mlabonne/harmful_behaviors (split de test)
