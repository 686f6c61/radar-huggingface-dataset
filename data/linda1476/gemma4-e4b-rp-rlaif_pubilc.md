# linda1476/Gemma4-E4B-RP-RLAIF_Pubilc

## Resumen

Gemma4-E4B-RP-RLAIF (denominado internamente "Aetheria", revision r5_v2) es un ajuste fino del modelo base google/gemma-4-e4b-it orientado específicamente a rol conversacional (roleplay) en coreano. Lo desarrolla el usuario independiente linda1476 mediante QLoRA sobre la infraestructura de Unsloth, seguido de una fase de alineamiento RLAIF con un enfoque de IA constitucional. El objetivo declarado es mejorar la consistencia de personaje, evitar que el modelo escriba por el usuario y mantener secretos de la trama, reduciendo a la mitad las violaciones de esas reglas respecto al modelo base sin degradar la calidad de la prosa.

El modelo tiene 7.518.069.290 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de ~7.500 millones de parámetros, y se distribuye tanto en formato completo como en un adaptador LoRA (r16/α32) y una cuantización GGUF Q4_K_M de 5.335.275.744 bytes. Está pensado para ejecución local en Ollama con una ventana recomendada de 8192 tokens y parámetros de muestreo concretos (temperature 0.9, top_k 64, top_p 0.95).

Su relevancia es acotada pero clara: cubre un nicho muy específico (roleplay coreano de personaje) con una metodología de alineamiento documentada (RLAIF constitucional) y una evaluación ciega frente a humanos y LLM independientes. No es un modelo de propósito general ni compite en benchmarks académicos; su interés está en el pipeline de ajuste y en el enfoque de evaluación cualitativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste fino QLoRA sobre el modelo base |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; se recomienda num_ctx 8192 en Ollama |
| Tipos de cuantizacion | GGUF Q4_K_M (5.335.275.744 bytes); adaptador LoRA r16/α32 en safetensors |
| Idiomas soportados | coreano (ko) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | safetensors (adaptador), GGUF (Q4_K_M), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-e4b-it, un transformer decoder-only de la familia Gemma 4, y se ajusta mediante QLoRA con Unsloth (adaptador de rango 16 y alpha 32, según la carpeta `adapter/`). Sobre ese ajuste supervisado se aplica una fase de RLAIF basada en IA constitucional: un conjunto de reglas explícitas (consistencia de personaje, prohibición de escribir las acciones o diálogos del usuario, mantenimiento de secretos de la trama) se usa para generar preferencias y alinear el comportamiento del modelo. La model card reporta que esta fase reduce a la mitad las violaciones de la constitución respecto al modelo base.

El entrenamiento está orientado a prosa narrativa en coreano y a diálogo multi-turno con un personaje fijo. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni detalles del proceso de RLHF/DPO más allá de la mención a RLAIF y constitutional-ai. La model card sí señala una debilidad persistente: alucinaciones fuera del contexto de roleplay (por ejemplo, objetos anacrónicos), registradas como objetivo de alineamiento futuro.

## Capacidades

- Generación de texto narrativo y diálogo de personaje en coreano, con estilo de prosa valorado al mismo nivel que el modelo base según la evaluación del autor.
- Roleplay multi-turno con mantenimiento de personaje y de secretos de la trama gracias al alineamiento constitucional.
- Modo de razonamiento (thinking) activado por defecto en el modelo base; la model card indica que en el endpoint `/v1` de Ollama hay que enviar `reasoning_effort: "none"` para obtener contenido, lo que implica soporte de control del esfuerzo de razonamiento.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y uso conversacional estándar.
- Soporte de plantilla Gemma 4 con turnos alternos user/assistant; requiere un turno de usuario vacío si el personaje abre la conversación.
- Capacidades multilingües: limitadas al coreano según los metadatos (language: ko); no se documenta soporte fiable de otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Roleplay de personaje en local: el modelo está ajustado para mantener la voz y las restricciones de un personaje concreto en conversaciones largas; se ejecuta en Ollama con `ollama run hf.co/linda1476/Gemma4-E4B-RP-RLAIF_Pubilc` y los parámetros recomendados (temperature 0.9, top_k 64, top_p 0.95, num_ctx 8192), lo que permite sesiones privadas sin enviar datos a la nube.
- Escritura narrativa asistida en coreano: útil para generar diálogos y escenas con un personaje estable, evitando que el modelo tome decisiones por el autor o el usuario gracias a la regla constitucional de no escribir por el usuario.
- Prototipado de chatbots de personaje para productos de entretenimiento: el adaptador LoRA permite iterar sobre el comportamiento sin reentrenar desde cero, y el GGUF Q4_K_M facilita desplegar una demo en hardware de consumo.
- Evaluación de pipelines de alineamiento: sirve como caso de estudio reproducible de QLoRA + RLAIF constitucional sobre un modelo Gemma 4, con adaptador y Modelfile incluidos.
- Generación de contenido interactivo en coreano para juegos de texto o novelas visuales: el control de secretos de la trama y la consistencia de personaje son requisitos habituales en este tipo de producto.
- Investigación sobre evaluación cualitativa de roleplay: la model card documenta comparaciones ciegas con humanos y con LLM independientes, un método reutilizable para medir calidad de personaje más allá de benchmarks estáticos.
- Fine-tuning posterior: al publicarse el adaptador LoRA (r16/α32) sobre `unsloth/gemma-4-E4B-it`, otro equipo puede continuar el ajuste con sus propios personajes o reglas constitucionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta una evaluación cualitativa del autor: calidad de prosa equivalente al modelo base, violaciones de la constitución reducidas aproximadamente a la mitad y ventaja en evaluaciones ciegas realizadas por humanos y por LLM independientes. No se aportan cifras numéricas de MMLU, HumanEval, GSM8K ni de métricas de roleplay.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 5.335.275.744 bytes (~5,3 GB) en disco, por lo que la inferencia requiere del orden de 6-7 GB de VRAM contando caché KV con contexto de 8192 tokens; en precisión completa (7.518 millones de parámetros) se necesitan aproximadamente 15 GB solo para los pesos.
- GPU recomendadas: RTX 4090, RTX 3090 o RTX 4080 para el GGUF cuantizado; A100 o H100 si se quiere servir el modelo en precisión completa o con mayor concurrencia.
- Cabe en GPU de consumo: sí, con la cuantización Q4_K_M en tarjetas de 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070), siempre ajustando `num_ctx` si la VRAM es justa.
- Opciones de despliegue: Ollama es la vía documentada (con el `Modelfile` incluido y renderer/parser de gemma4); llama.cpp es compatible al usar GGUF. vLLM y TGI no están documentados en la información disponible para este modelo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma4-E4B-RP-RLAIF (este) | 7.518 M | no disponible (recomendado 8192) | Roleplay coreano, RLAIF constitucional | Gemma Terms of Use | Hugging Face, GGUF + LoRA |
| google/gemma-4-e4b-it (base) | ~7.500 M (no confirmado en la información) | no disponible | Propósito general, alineamiento estándar | Gemma Terms of Use | Hugging Face, oficial |
| Alternativas de roleplay de ~7-8B | no disponible | no disponible | Roleplay multilingüe | variable | no disponible |

No se dispone en la información proporcionada de datos verificables de otros modelos de roleplay comparables en coreano, ni de cifras de rendimiento que permitan una comparación cuantitativa. La comparación más sólida es contra su propio modelo base, donde el autor reporta menor tasa de violaciones de personaje y prosa equivalente.

## Limitaciones y advertencias

- Alucinación fuera del contexto de roleplay: la propia model card registra errores como objetos anacrónicos, detectados de forma recurrente en evaluación y pendientes de alineamiento adicional.
- Idioma: el modelo está ajustado y etiquetado solo para coreano; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Sesgos: no se documentan análisis de sesgos en la información disponible; al ser un ajuste de roleplay sobre un modelo base, puede heredar sesgos del base y del corpus de personajes usado.
- Licencia: se rige por los Gemma Terms of Use y la Prohibited Use Policy de Google, con las restricciones de uso comercial y de redistribución que estos términos imponen; conviene revisarlos antes de un despliegue en producción.
- Detalles de uso: la plantilla de Gemma 4 obliga a alternar user/assistant, por lo que una apertura del personaje requiere un turno de usuario vacío; además, el modo thinking está activo por defecto y en el endpoint `/v1` de Ollama es necesario enviar `reasoning_effort: "none"` para recibir contenido.
- Madurez del proyecto: 249 descargas y 0 likes en el momento de la consulta, autor individual y ausencia de benchmarks públicos; no es un modelo con validación externa.
- Contexto: la longitud de contexto real del modelo base no se detalla en la información disponible; el valor de 8192 es una recomendación de ejecución, no una especificación confirmada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/linda1476/Gemma4-E4B-RP-RLAIF_Pubilc
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Base del adaptador (según model card): https://huggingface.co/unsloth/gemma-4-E4B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
