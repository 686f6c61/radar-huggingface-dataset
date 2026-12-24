# Crispy02th/arika-gemma4-e4b-lora

## Resumen
Arika Gemma4 E4B LoRA (identificador `Crispy02th/arika-gemma4-e4b-lora`) es un fine-tuning publicado por el usuario Crispy02th el 24 de diciembre de 2026 sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, una variante de Gemma 4 (familia E4B) cuantizada en 4 bits para entrenamiento con Unsloth. Corresponde a un adaptador LoRA entrenado con TRL y empaquetado en formato safetensors compatible con transformers y con endpoints de text-generation-inference.

El modelo resuelve un caso muy concreto: aplicar un ajuste personalizado sobre una base preentrenada ya instruida (sufijo `-it`), evitando el coste de entrenar el modelo completo. Es relevante como ejemplo de flujo de trabajo de bajo coste con Unsloth —el autor declara un entrenamiento 2x más rápido— y como artefacto ligero (0,2 GB de repositorio) que puede servirse junto al modelo base.

Se trata de un modelo experimental, sin métricas publicadas, sin datos de entrenamiento detallados y con cero descargas, por lo que debe tratarse como una prueba de concepto y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, variante E4B); se aplica un adaptador LoRA sobre el modelo base |
| Parametros totales | no disponible (el modelo base se identifica como E4B; el número exacto no está documentado en la información disponible) |
| Parametros activos | no disponible (no se confirma que la familia E4B sea MoE en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El modelo base está preparado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El artefacto es un ajuste LoRA sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, es decir, un adaptador de bajo rango añadido a una instancia cuantizada en 4 bits mediante bitsandbytes de un modelo Gemma 4 variante E4B ya instruido. El entrenamiento se realizó con la librería TRL sobre el stack de Unsloth, según los tags del repositorio y la mención explícita en la model card. El autor indica que el entrenamiento fue 2x más rápido gracias a Unsloth.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO, SFT adicional u optimizaciones técnicas específicas (decodificación especulativa, atención lineal y similares). Tampoco se indica el rango de LoRA ni los hiperparámetros del ajuste. El tamaño del repositorio (0,2 GB) es consistente con un adaptador de bajo rango más metadatos, no con un modelo completo.

## Capacidades
- Generación de texto en inglés, heredada del modelo base Gemma 4 E4B instruct.
- Ajuste personalizado aplicado mediante LoRA, orientado a un dominio o comportamiento concreto, aunque el autor no especifica cuál.
- Compatibilidad con librería transformers y con text-generation-inference, según los tags del repositorio.
- Capacidades de razonamiento, código, matemáticas, tool calling, uso de agentes, visión o audio: no disponible (no se documentan en la información proporcionada; dependen del modelo base y deben verificarse contra la model card de `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`).
- Capacidades multilingües: solo inglés declarado en el campo `language`.

## Casos de uso
- Prueba de concepto de fine-tuning con Unsloth: cargar el adaptador sobre el base 4-bit y verificar que la inferencia reproduce el comportamiento esperado, útil para validar un pipeline de ajuste antes de escalar a modelos mayores.
- Aplicaciones de nicho en inglés: al tratarse de un LoRA personal sobre una base instruct, encaja en tareas de dominio acotado (por ejemplo, tono, formato de respuesta o terminología específica) donde no se justifica rein-entrenar el modelo completo.
- Prototipado con presupuesto de VRAM reducido: la base en 4 bits más un adaptador de 0,2 GB permite experimentos en GPU de consumo, algo relevante para desarrolladores individuales.
- Servicio ligero tras desplegar el base con vLLM o TGI y cargar el adaptador como módulo LoRA, útil para pruebas internas de integración con APIs compatibles con OpenAI.
- Evaluación comparativa de adaptadores: servir distintas variantes LoRA sobre el mismo base para comparar respuestas sobre un mismo conjunto de prompts.
- Docencia y formación técnica: ejemplo reproducible de publicación de un adaptador en el Hub con el flujo Unsloth + TRL, sin necesidad de recursos de entrenamiento grandes.
- Integración de snapshot: conservar el adaptador como registro de experimentación y versionado de ajustes sobre el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; el modelo base está cuantizado en 4 bits (bnb-4bit) y el adaptador ocupa 0,2 GB, por lo que la inferencia debería ser viable en GPU de consumo con suficiente VRAM para la base en 4 bits más el estado de la atención (la cifra exacta depende de la longitud de contexto, no documentada).
- GPU recomendadas: no disponible en la información proporcionada; para el modelo base de 4 bits se espera funcionamiento en RTX 4090, A100, H100 o GPUs con más de 8 GB de VRAM, pero sin datos del autor.
- Cabe en consumer GPU: sí, previsiblemente en GPUs de gama media-alta con la base en 4 bits, aunque no hay especificación oficial.
- Opciones de despliegue: transformers (etiqueta explícita), text-generation-inference (etiqueta `endpoints_compatible`), vLLM con soporte LoRA, y compatibilidad con el ecosistema Unsloth; llama.cpp/Ollama no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crispy02th/arika-gemma4-e4b-lora | LoRA sobre E4B 4-bit (total exacto no disponible) | no disponible | sin benchmarks publicados | apache-2.0 | Hub de Hugging Face (0 descargas) |
| unsloth/gemma-4-E4B-it-unsloth-bnb-4bit (modelo base) | E4B cuantizado 4-bit | no disponible | no disponible aquí | apache-2.0 | Hub de Hugging Face |
| Otros adaptadores LoRA sobre Gemma 4 publicados en el Hub | variables | no disponibles | sin benchmarks comparables | variable | Hub de Hugging Face |

La comparativa cuantitativa no es posible con la información disponible, ya que no hay benchmarks ni especificaciones detalladas del adaptador ni del base.

## Limitaciones y advertencias
- Modelo experimental: 0 descargas y 0 likes en el Hub, publicado el mismo día de su creación; no hay evidencia de validación comunitaria.
- Sin datos de entrenamiento: se desconoce el dataset, el tamaño de la muestra, el número de épocas y el rango del LoRA, lo que impide evaluar sobreajuste o generalización.
- Solo inglés declarado; el rendimiento en castellano no está garantizado.
- Riesgo de alucinación inherente a modelos de ~4B parámetros efectivos y no medido en este adaptador.
- Al ser un LoRA, requiere cargar el modelo base (`unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`) y aplicar el adaptador; no es un modelo autónomo.
- Licencia apache-2.0 declarada por el autor; conviene verificar que los términos del modelo base Gemma permiten la redistribución del adaptador bajo esa licencia antes de uso comercial.
- No se documentan sesgos conocidos ni límites de contexto; no hay evaluación de seguridad.
- No hay garantía de compatibilidad con herramientas propietarias del base (tool calling, vision o agentes) tras aplicar el adaptador.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Crispy02th/arika-gemma4-e4b-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
