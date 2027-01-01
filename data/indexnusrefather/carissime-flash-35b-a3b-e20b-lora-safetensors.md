# Indexnusrefather/Carissime-Flash-35B-A3B-E20B-LoRA-Safetensors

## Resumen
Carissime-Flash-35B-A3B-E20B-LoRA-Safetensors es un ajuste fino (LoRA fusionado en safetensors) del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored, publicado por el usuario Indexnusrefather. El modelo está orientado a generación de texto creativo y roleplay (RP), entrenado sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT, que la model card describe como 175 millones de tokens de alta calidad.

Arquitectónicamente hereda la estructura del modelo base, identificado por las etiquetas como qwen4_moe (arquitectura Mixture of Experts de la familia Qwen 4), con un total de 35 000 millones de parámetros y aproximadamente 3 000 millones activos por token, según la nomenclatura "35B-A3B" del identificador. La nomenclatura "E20B" del nombre no está documentada en la información disponible.

Su relevancia es limitada y experimental: es una publicación reciente (creada el 1 de enero de 2027) con cero descargas y un único like, sin benchmarks publicados ni documentación técnica detallada. Resulta útil únicamente como referencia para experimentación con ajustes LoRA sobre modelos MoE sin censura orientados a roleplay.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, familia Qwen 4 (tag qwen4_moe); detalles internos no disponibles |
| Parámetros totales | 35B (según la nomenclatura del identificador; no confirmado en la model card) |
| Parámetros activos | ~3B (según la nomenclatura "A3B"; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors, presumiblemente en fp16/bf16 dado el tamaño del repo de 15,8 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA fusionada); librería: transformers |

## Arquitectura y entrenamiento
El modelo es un ajuste fino mediante LoRA sobre el checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez deriva de la familia Qwen 4 con arquitectura Mixture of Experts. La etiqueta qwen4_moe confirma el tipo de arquitectura, pero no se dispone de detalles sobre el número de expertos, el mecanismo de routing, el tamaño de la ventana de atención ni si emplea atención lineal o técnicas híbridas.

El entrenamiento se realizó sobre el dataset Indexnusrefather/DSV-4.1-1017-RP-COT con 175 millones de tokens de alta calidad, según la model card. El sufijo COT del dataset sugiere datos con cadenas de razonamiento (chain-of-thought), aunque no se documenta el formato exacto, si hubo etapas de RLHF o DPO, ni la composición del dataset. Las herramientas mencionadas en los tags son transformers, Unsloth y text-generation-inference, lo que indica un flujo de ajuste con Unsloth y despliegue previsto vía TGI o transformers.

## Capacidades
- Generación de texto creativo y narrativo orientada a roleplay (RP), con etiquetas específicas RP, Roleplay y Creative.
- Diálogo multi-turno en inglés orientado a personajes y roles.
- Razonamiento conversacional presumiblemente derivado del dataset con formato CoT, aunque no documentado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés (en), según los tags.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Prototipado de chatbots de personajes en inglés: el modelo puede mantener conversaciones de rol con contexto multi-turno; su enfoque específico en RP y el ajuste sobre datos CoT lo hacen adecuado para prototipos de personajes interactivos, aunque su ventana de contexto no está documentada.
- Investigación sobre ajustes LoRA en modelos MoE: el checkpoint en safetensors con LoRA fusionada sirve como ejemplo reproducible de cómo aplicar y fusionar LoRA sobre un MoE de 35B con Unsloth.
- Generación de diálogos para narrativa interactiva: útil para escribir guiones de ficción o ramificaciones narrativas en inglés, aprovechando el dataset de roleplay con cadenas de razonamiento.
- Experimentos de des-censura y evaluación de sesgos: al derivar de un modelo "Uncensored", permite estudiar el comportamiento de modelos sin filtros en tareas creativas, con las advertencias correspondientes.
- Base para nuevos ajustes finos: el formato safetensors y la licencia Apache 2.0 permiten reutilizarlo como punto de partida para otros datasets de RP o creativos.
- Generación de texto creativo en pipelines de inferencia con TGI: los tags text-generation-inference y endpoints_compatible indican que está preparado para desplegarse en Text Generation Inference si el hardware lo permite.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: con ~35B parámetros en fp16/bf16, se requieren aproximadamente 70 GB de VRAM solo para pesos; el repo de 15,8 GB sugiere que los pesos podrían estar en una precisión reducida o que el repo excluye parte del checkpoint, pero no está documentado. Con cuantización a 4 bits se estimarían ~18-20 GB; a 8 bits, ~35 GB.
- GPU recomendadas: para fp16, un H100 80 GB o dos A100 40 GB con tensor parallelism; para cuantización 4 bits, una RTX 4090 (24 GB) o A6000 (48 GB).
- ¿Cabe en GPU de consumo? Posiblemente en una RTX 4090 con cuantización de 4 bits (estimación de ~18-20 GB), aunque no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag), Unsloth (tag); llama.cpp/Ollama no están confirmados, pero el formato safetensors requeriría conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Carissime-Flash-35B-A3B-E20B | ~35B (MoE, ~3B activos, según nomenclatura) | No disponible | Apache 2.0 | safetensors | Ajuste RP en inglés; 0 descargas |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | ~35B (MoE) | No disponible | No disponible | no disponible | Modelo base sin censura del que deriva |
| Otros modelos de la familia Qwen 4 | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

No se dispone de información sobre modelos comparables de la misma categoría (roleplay en inglés sobre MoE de ~35B) en los datos suministrados.

## Limitaciones y advertencias
- Sesgos conocidos: el modelo deriva de un checkpoint "Uncensored" y está ajustado para roleplay sin filtros; es probable que reproduzca contenido sensible, sesgos o lenguaje inapropiado, aunque no se documenta explícitamente.
- Riesgo de alucinación: como todo modelo generativo ajustado para creatividad y RP, el riesgo de alucinación es alto fuera de tareas narrativas; no hay evaluaciones publicadas.
- Limitaciones de contexto e idioma: solo se soporta inglés (en) y la longitud de contexto no está documentada.
- Licencia: Apache 2.0 permite uso comercial, pero no se aclara la licencia del modelo base ni del dataset utilizado; conviene verificar la cadena de licencias antes de producción.
- Madurez: publicación con 0 descargas, 1 like y sin benchmarks; no hay evidencia de calidad ni de estabilidad en producción.
- La nomenclatura "E20B" del nombre no está explicada, y los parámetros totales/activos solo se deducen del identificador, no de la model card.
- No hay información sobre tool calling, agentes ni capacidades adicionales; no asumir su existencia.

## Enlaces
- Hugging Face: https://huggingface.co/Indexnusrefather/Carissime-Flash-35B-A3B-E20B-LoRA-Safetensors
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Dataset de entrenamiento: https://huggingface.co/datasets/Indexnusrefather/DSV-4.1-1017-RP-COT
