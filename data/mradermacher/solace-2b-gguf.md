# mradermacher/Solace-2B-GGUF

## Resumen

Solace-2B-GGUF es la versión cuantizada en formato GGUF del modelo Solace-2B, un modelo de lenguaje conversacional de 1.881.825.088 parámetros (aproximadamente 2B) desarrollado originalmente por el usuario proman007 y cuantizado por mradermacher. Está diseñado específicamente para diálogo empático, apoyo emocional y acompañamiento reflexivo ("reflection companion"), un nicho de la IA centrada en el ser humano. El modelo parte de una base Qwen3.5 (según la etiqueta qwen3_5) y se ha afinado mediante SFT y DPO sobre un conjunto de datos de conversaciones empáticas y de salud mental.

La relevancia de esta ficha reside en que ofrece una alternativa ligera, con licencia Apache 2.0 (comercial-friendly) y ejecutable en hardware de consumo, para aplicaciones de acompañamiento conversacional. Al estar cuantizado en GGUF, permite desplegar el modelo con llama.cpp, Ollama u otros motores compatibles en GPUs modestas o incluso en CPU, algo crítico para prototipos y despliegues en el borde.

El modelo soporta únicamente inglés y está orientado a conversaciones multi-turno con contexto largo (etiqueta long-context). Su tamaño compacto lo hace adecuado para entornos con recursos limitados, aunque su especialización en diálogo empático limita su uso como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3.5, segun etiqueta qwen3_5) |
| Parametros totales | 1.881.825.088 (aprox. 1,88B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Solace-2B emplea una arquitectura transformer derivada de la familia Qwen3.5, con aproximadamente 1,88 mil millones de parámetros. El proceso de entrenamiento combina SFT (supervised fine-tuning) y DPO (direct preference optimization), según las etiquetas de la model card. Los datos de entrenamiento provienen de cuatro conjuntos: ShenLab/MentalChat16K (conversaciones de salud mental), Estwld/empathetic_dialogues_llm (diálogos empáticos), vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1 (apoyo emocional) y HuggingFaceTB/smoltalk (conversaciones generales de alta calidad). Esta combinación busca equilibrar la especialización empática con la fluidez conversacional general.

No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni detalles sobre innovaciones técnicas como decodificación especulativa o atención lineal. La etiqueta long-context sugiere una ventana de contexto extendida, pero no se proporciona la cifra concreta. La cuantización GGUF ha sido realizada por mradermacher con el formato estándar de llama.cpp, incluyendo variantes IQ (imatrix) en un repositorio separado.

## Capacidades

- Generación de texto conversacional multi-turno orientada a diálogo empático y apoyo emocional.
- Acompañamiento reflexivo ("reflection companion"): reformulación y validación de emociones del usuario.
- Respuestas de apoyo en contextos de salud mental y bienestar emocional.
- Conversación general gracias a la inclusión de smoltalk en el entrenamiento.
- Soporte de contexto largo (etiqueta long-context, sin cifra confirmada).
- Capacidades multilingües limitadas al inglés.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.
- No se documenta modo de razonamiento explícito (thinking mode), visión ni audio.

## Casos de uso

- Chatbot de apoyo emocional en aplicaciones de bienestar: el modelo puede mantener conversaciones multi-turno validando emociones y reformulando lo que el usuario expresa, gracias a su ajuste con DPO sobre diálogos empáticos.
- Prototipado de asistentes conversacionales en local: al estar disponible en GGUF con cuantizaciones desde 1,1 GB, se puede ejecutar en un portátil con llama.cpp u Ollama para validar ideas sin infraestructura cloud.
- Acompañamiento en diarios personales o aplicaciones de journaling: el modelo puede generar reflexiones y preguntas de seguimiento que invitan a la introspección, aprovechando su entrenamiento en diálogo reflexivo.
- Primer nivel de triaje conversacional en líneas de apoyo: puede gestionar la conversación inicial y derivar a un profesional humano, siempre con supervisión y avisos claros de que no sustituye atención clínica.
- Generación de respuestas empáticas en herramientas de atención al cliente: para sectores donde el tono emocional importa (seguros, sanidad, recursos humanos), el modelo puede redactar respuestas cuidadosas en inglés.
- Investigación en IA centrada en el ser humano: sirve como modelo de referencia ligero para estudiar técnicas de SFT y DPO aplicadas a diálogo empático, con licencia Apache 2.0 que facilita la experimentación.
- Despliegue en el borde o entornos con recursos limitados: al caber en GPUs de consumo e incluso en CPU con cuantizaciones bajas, es viable para demos offline o dispositivos con poca VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q2_K) hasta 2,1 GB (Q8_0) para los pesos; añadir overhead de contexto KV cache (variable según longitud de contexto).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas (GTX 1650, RTX 3050, RTX 4060); para Q8_0 o f16 se recomienda 4-6 GB (RTX 3060, RTX 4060 Ti).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas e incluso en iGPU con cuantizaciones Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui; también es posible usar transformers con los pesos safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en un modelo de 2B con cuantización Q4 en GPU de consumo se espera un throughput alto (decenas de tokens por segundo), pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Solace-2B-GGUF | ~1,88B | no disponible (long-context) | apache-2.0 | GGUF | Especializado en diálogo empático; solo inglés |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (según versión) | apache-2.0 | safetensors, GGUF | Generalista, multilingüe, ampliamente soportado |
| Llama-3.2-1B-Instruct | ~1,2B | 128K | llama3.2 (community) | safetensors, GGUF | Generalista, multilingüe, requiere aceptar licencia |
| Gemma-2-2B-it | ~2,6B | 8K | gemma (uso comercial con restricciones) | safetensors, GGUF | Generalista, multilingüe, buena calidad conversacional |

La comparativa es orientativa: Solace-2B se distingue por su especialización en diálogo empático y su licencia Apache 2.0 sin restricciones, mientras que los generalistas ofrecen mayor cobertura idiomática y de tareas pero menor ajuste específico para apoyo emocional.

## Limitaciones y advertencias

- Especializado en inglés: no soporta castellano ni otros idiomas de forma fiable.
- Riesgo de alucinación inherente a modelos de 2B, especialmente en conversaciones largas o temas fuera de su dominio.
- No es un sustituto de atención psicológica profesional; su uso en salud mental debe ir acompañado de avisos claros y supervisión humana.
- Sesgos potenciales derivados de los datasets de entrenamiento (MentalChat16K, empathetic_dialogues, etc.), no documentados por el autor.
- Longitud de contexto no confirmada numéricamente; la etiqueta long-context no garantiza un rendimiento óptimo en contextos muy extensos.
- Aunque la licencia es Apache 2.0 (permite uso comercial), conviene revisar las licencias de los datasets de entrenamiento originales por posibles restricciones adicionales.
- El repositorio GGUF tiene muy pocas descargas (3) y ningún like, lo que sugiere poca validación comunitaria; usar con cautela en producción.
- No se documentan capacidades de tool calling ni agentes, por lo que no es adecuado para pipelines que requieran integración con herramientas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Solace-2B-GGUF
- Modelo base: https://huggingface.co/proman007/Solace-2B
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Solace-2B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#Solace-2B-GGUF
- Dataset MentalChat16K: https://huggingface.co/datasets/ShenLab/MentalChat16K
- Dataset empathetic_dialogues_llm: https://huggingface.co/datasets/Estwld/empathetic_dialogues_llm
- Dataset VNOVA AI Emotional Support: https://huggingface.co/datasets/vnovaai/VNOVA_AI_EMOTIONAL_SUPPORT_DATASET_V1
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
