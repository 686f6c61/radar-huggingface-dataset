# assFDASD/logos-250m

## Resumen

Logos 250M es un modelo de lenguaje de aproximadamente 250 millones de parámetros con arquitectura Llama, entrenado desde inicialización aleatoria (from-scratch) por el usuario assFDASD. Emplea un tokenizador BPE a nivel de byte personalizado de 16.384 tokens y una ventana de contexto de 2.048 tokens, según indica su model card. El modelo está orientado a conversación y ha pasado por una fase de DPO (Direct Preference Optimization), lo que sugiere un ajuste posterior para alinear las respuestas con preferencias humanas.

Con 250.385.408 parámetros y un tamaño de repositorio de 6,1 GB, se trata de un modelo pequeño, pensado para experimentación y despliegue en hardware modesto. Su relevancia radica en ser un ejemplo de entrenamiento completo desde cero con tokenizador propio, algo poco habitual en modelos de este tamaño, y en publicar pesos en formatos safetensors y GGUF que facilitan su uso en entornos locales. La información pública disponible es escasa: no se detallan datos de entrenamiento, benchmarks ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parámetros totales | 250.385.408 (~250M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en safetensors y GGUF) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama, un transformer decoder-only con atención causal, según la model card. Se entrenó desde inicialización aleatoria con un tokenizador BPE a nivel de byte propio de 16.384 tokens, lo que implica que el vocabulario no procede de un modelo preentrenado existente. La ventana de contexto es de 2.048 tokens.

El autor indica que el modelo es conversacional y que se aplicó DPO, aunque no se especifican el número de tokens de entrenamiento, la composición del dataset, la duración de las fases de preentrenamiento y ajuste, ni los hiperparámetros. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de texto en inglés con arquitectura Llama.
- Orientación conversacional, reforzada mediante DPO según las etiquetas de la model card.
- Ventana de contexto de 2.048 tokens para conversaciones multi-turno breves.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del inglés.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación educativa con entrenamiento from-scratch: el modelo permite estudiar el ciclo completo de entrenamiento de un LLM pequeño con tokenizador propio, útil en cursos y proyectos de investigación sobre preentrenamiento.
- Prototipado de chatbots locales: con 250M de parámetros y pesos GGUF, puede ejecutarse en portátiles para probar pipelines conversacionales antes de escalar a modelos mayores.
- Generación de texto breve en inglés: adecuado para completar frases, redactar respuestas cortas o generar descripciones en aplicaciones donde el contexto no supere 2.048 tokens.
- Evaluación de técnicas de DPO: al estar etiquetado como modelo ajustado con DPO, sirve como caso de estudio para comparar respuestas antes y después del ajuste por preferencias.
- Despliegue en entornos con recursos limitados: su tamaño permite inferencia en CPU o en GPU de gama baja, útil para demos y pruebas de integración con servidores compatibles con la API de endpoints.
- Base para fine-tuning ligero: al ser pequeño y estar en safetensors, puede adaptarse con LoRA a tareas específicas de inglés en entornos con una sola GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,5 GB para pesos, más overhead de activaciones y KV cache (del orden de 1 GB en total para contexto completo de 2.048 tokens).
- VRAM estimada en cuantización de 4 bits (GGUF): aproximadamente 0,15-0,25 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también cabe en GPU integradas y en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: llama.cpp y Ollama mediante los pesos GGUF; vLLM y TGI para los pesos safetensors; endpoints compatibles según la etiqueta del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Logos 250M | ~250M | 2.048 | no disponible | Hugging Face (safetensors, GGUF) |
| SmolLM-135M | 135M | 2.048 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B | ~500M | 32.768 | Apache 2.0 | Hugging Face |
| Llama-3.2-1B | ~1.200M | 131.072 | Llama 3.2 Community License | Hugging Face |

Los modelos comparables de la misma categoría (LLM pequeños para despliegue local) tienen licencias y contextos mejor documentados, además de benchmarks públicos. Logos 250M destaca por su entrenamiento from-scratch con tokenizador propio, pero carece de datos públicos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al entrenarse desde cero con un dataset no documentado, los sesgos son impredecibles.
- Riesgo de alucinación: alto, propio de un modelo de 250M parámetros sin datos de evaluación publicados.
- Limitaciones de contexto: ventana de 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Limitaciones de idioma: solo inglés; no hay evidencia de soporte para castellano u otros idiomas.
- Restricciones de licencia: la licencia no está especificada, por lo que no se recomienda uso comercial sin confirmación del autor.
- Caveats para producción: ausencia de benchmarks, de documentación de entrenamiento y de garantías de calidad; el modelo tiene 162 descargas y 0 likes, lo que indica una validación comunitaria mínima.
- El pipeline no está definido en el Hub, lo que puede complicar la integración automática con herramientas que dependen de ese metadato.

## Enlaces

- Hugging Face: https://huggingface.co/assFDASD/logos-250m
