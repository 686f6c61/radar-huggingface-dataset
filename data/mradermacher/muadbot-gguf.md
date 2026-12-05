# mradermacher/muadbot-GGUF

## Resumen

muadbot-GGUF es la versión cuantizada en formato GGUF del modelo dazednaut/muadbot, publicada por mradermacher, un conocido creador de cuantizaciones para la comunidad de inferencia local. El modelo original es un ajuste fino (fine-tuning) de la familia Gemma 2, tal como indican las etiquetas `gemma2` y `unsloth` presentes en la model card, y cuenta con 27.227.128.320 parámetros totales según los pesos en safetensors. Esto lo sitúa en la categoría de modelos de aproximadamente 27B parámetros, coherente con el tamaño de Gemma 2 27B.

La relevancia de esta ficha reside en que ofrece una vía práctica para ejecutar un modelo de gran tamano en hardware de consumo mediante cuantización GGUF, con opciones que van desde Q2_K (10,5 GB) hasta Q8_0 (29 GB). El repositorio tiene un tamano de 187,5 GB porque incluye todas las variantes de cuantización en un solo lugar. La licencia declarada es Apache 2.0 y el idioma soportado es únicamente inglés.

El modelo está pensado para generación de texto conversacional y se distribuye bajo la librería transformers con compatibilidad con text-generation-inference. No se dispone de información detallada sobre el dataset de entrenamiento ni sobre los benchmarks del modelo original en la información proporcionada, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, según etiquetas) |
| Parametros totales | 27.227.128.320 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card de esta cuantización no describe la arquitectura interna del modelo original. Las etiquetas `gemma2`, `unsloth` y `trl` indican que dazednaut/muadbot es un ajuste fino de un modelo Gemma 2 realizado con Unsloth y TRL, lo que sugiere un entrenamiento supervisado (SFT) y posiblemente optimización con preferencias, aunque no se detalla en la información disponible. Gemma 2 es una familia de transformers decoder-only con atención por ventanas alternas y atención global, pero estos detalles corresponden al modelo base y no se confirman explícitamente para este fine-tuning.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de este ajuste. El trabajo de mradermacher se limita a la cuantización estática del modelo original; la model card indica que las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicación.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta `conversational`.
- Ajuste fino orientado a un caso de uso concreto (muadbot), aunque no se detalla su especialización en la información disponible.
- Compatibilidad con text-generation-inference y transformers.
- Ejecución local mediante llama.cpp y derivados gracias al formato GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (16,7 GB) y Q5_K_M (19,5 GB) permiten ejecutar un modelo de 27B en GPUs con 24 GB de VRAM, como la RTX 4090, usando llama.cpp u Ollama.
- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno, aunque la longitud de contexto no está documentada y conviene validarla empíricamente antes de usarla en producción.
- Evaluación de fine-tunes de Gemma 2: investigadores que quieran comparar el comportamiento de dazednaut/muadbot frente al Gemma 2 base pueden usar estas cuantizaciones para pruebas rápidas sin necesidad de descargar los pesos completos en fp16.
- Inferencia en servidores con CPU: las variantes Q2_K (10,5 GB) y Q3_K_S (12,3 GB) permiten ejecución en memoria RAM en máquinas sin GPU dedicada, a costa de una pérdida de calidad notable.
- Integración en pipelines con text-generation-inference: la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia estándar, útil para desplegar el modelo tras una API interna.
- Experimentación con cuantizaciones de distinto nivel: el repositorio incluye once variantes, lo que facilita estudios comparativos de calidad frente a tamano (por ejemplo, Q4_K_S frente a Q6_K) en el mismo modelo.
- Fine-tuning adicional o destilación: al estar bajo Apache 2.0, el modelo puede servir como base para nuevos ajustes, aunque el formato GGUF no es el adecuado para reentrenar y habría que partir del modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización:
  - Q2_K: ~10,5 GB
  - Q3_K_S: ~12,3 GB
  - Q3_K_M: ~13,5 GB
  - Q3_K_L: ~14,6 GB
  - IQ4_XS: ~15,0 GB
  - Q4_K_S: ~15,8 GB
  - Q4_K_M: ~16,7 GB
  - Q5_K_S: ~19,0 GB
  - Q5_K_M: ~19,5 GB
  - Q6_K: ~22,4 GB
  - Q8_0: ~29,0 GB
- GPU recomendadas: para Q8_0 se necesita una GPU con al menos 32 GB (A100 40 GB, H100, RTX A6000); para Q4_K_M y Q5_K_M basta una RTX 4090 (24 GB) o similar; para Q3_K_S cabe en GPUs de 16 GB como la RTX 4080.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) para cuantizaciones hasta Q6_K; en RTX 4080/4070 Ti Super (16 GB) para Q3_K_S o IQ4_XS con offloading parcial.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (según etiqueta), transformers con soporte GGUF, y servidores compatibles con la API de OpenAI (`endpoints_compatible`).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| muadbot-GGUF (este) | 27,2B | no disponible | Apache 2.0 | GGUF | Fine-tune de Gemma 2, solo inglés |
| Gemma 2 27B (Google) | 27B | 8K (modelo base) | Gemma Terms of Use | safetensors, GGUF | Modelo base original; contexto y licencia difieren |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |
| Qwen 2.5 32B | 32B | 128K | Apache 2.0 | safetensors, GGUF | Mayor contexto y multilingüe |

La comparación con Gemma 2 27B es la más directa, ya que muadbot deriva de ella, pero la licencia Apache 2.0 de este fine-tune es más permisiva que los términos de Gemma. Los datos de contexto y rendimiento de muadbot no están disponibles, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; no se debe esperar un rendimiento fiable en castellano u otros idiomas.
- No se documentan la longitud de contexto ni el dataset de entrenamiento, lo que dificulta evaluar su comportamiento en tareas de contexto largo o dominios específicos.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamano; no hay datos de evaluación que lo cuantifiquen.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K) degradan la calidad de forma notable; para producción se recomienda Q4_K_M o superior.
- El modelo original es un fine-tune de autor único (dazednaut) con muy poca tracción (45 descargas, 0 likes en la cuantización), por lo que carece de validación comunitaria.
- Aunque la licencia es Apache 2.0, conviene verificar que el modelo base Gemma 2 permite la relicenciación; los términos de Gemma pueden imponer restricciones adicionales que un cambio de licencia no elimina automáticamente.
- No hay información sobre sesgos conocidos ni sobre el proceso de alineación del fine-tune.
- El repositorio ocupa 187,5 GB; descargar todas las variantes no es necesario, pero conviene planificar el almacenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/muadbot-GGUF
- Modelo base: https://huggingface.co/dazednaut/muadbot
- Página de descargas del cuantizador: https://hf.tst.eu/model#muadbot-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
