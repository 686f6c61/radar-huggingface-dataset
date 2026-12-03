# mradermacher/YuriCore-9B-GGUF

## Resumen

YuriCore-9B es un modelo de lenguaje de 9.197.093.888 parámetros (aproximadamente 9,2 mil millones) desarrollado por Yuri-OS, orientado a casos de uso conversacionales de tipo roleplay y companion, con capacidades adicionales de razonamiento, function calling y tool use. La versión aquí descrita es una cuantización estática en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo se construye sobre una base etiquetada como qwen3.5 según los tags de la model card, y ha sido sometido a un proceso de SFT (supervised fine-tuning) para especializarlo en diálogo de personaje y uso de herramientas. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales, lo que lo hace atractivo para integraciones en producto.

La relevancia actual de esta ficha radica en que ofrece una alternativa compacta (9B) para asistentes conversacionales con soporte de tool calling, empaquetada en múltiples cuantizaciones GGUF (desde Q2_K de 4,1 GB hasta f16 de 18,5 GB) y con un suplemento multimodal mmproj, lo que permite desplegarlo desde GPUs de consumo hasta servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen 3.5, según tags de la model card; detalles no disponibles) |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; además mmproj-Q8_0 y mmproj-f16 (multimodal) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base original en formato transformers/safetensors |

## Arquitectura y entrenamiento

La información disponible indica que YuriCore-9B se basa en una arquitectura transformer derivada de Qwen 3.5 (según los tags `qwen3.5` de la model card), con 9.197.093.888 parámetros totales. No se especifican en la información proporcionada detalles sobre el número de capas, dimensión oculta, mecanismos de atención ni si emplea técnicas como atención lineal o decodificación especulativa.

En cuanto al entrenamiento, la model card etiqueta el proceso como SFT (supervised fine-tuning) sobre el modelo base Yuri-OS/YuriCore-9B, orientado a roleplay, companion, razonamiento, function calling y tool use. No se dispone de datos sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de las heredadas de la base Qwen 3.5.

## Capacidades

- Generación de texto conversacional orientada a roleplay y companion (diálogo de personaje con consistencia de rol).
- Razonamiento (tag `reasoning` en la model card).
- Function calling y tool use (tags `function-calling` y `tool-use`).
- Capacidades multimodales: el repositorio incluye ficheros `mmproj` (Q8_0 y f16), lo que sugiere soporte de entrada visual mediante proyector multimodal, aunque no se detalla el alcance.
- Soporte de conversaciones multi-turno (tag `conversational`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades multilingües: limitadas al inglés según el campo `language: en`.

## Casos de uso

- Asistentes de personaje y companion en aplicaciones de entretenimiento: el modelo está específicamente afinado para roleplay, por lo que puede mantener conversaciones multi-turno con consistencia de personaje en productos de chat o videojuegos narrativos.
- Agentes conversacionales con herramientas: gracias al soporte de function calling y tool use, puede integrarse en flujos donde el modelo decida invocar APIs (clima, calendario, búsqueda) dentro de una conversación.
- Atención al cliente con tono personalizado: su especialización en diálogo permite desplegar bots con personalidad definida, siempre que el caso de uso sea en inglés.
- Prototipado rápido en local: las cuantizaciones Q4_K_M (5,9 GB) y Q5_K_M (6,8 GB) permiten ejecutar el modelo en GPUs de consumo mediante llama.cpp u Ollama para pruebas de concepto.
- Generación de diálogos para narrativa y guiones: útil para escritores que necesiten generar interacciones entre personajes con voces diferenciadas.
- Investigación en alineación y personalidad: al ser Apache 2.0 y de tamaño medio, sirve como base para experimentos de fine-tuning sobre comportamiento conversacional.
- Despliegue en entornos con recursos limitados: la cuantización Q2_K (4,1 GB) permite inferencia en hardware modesto, aunque con pérdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización GGUF):
  - Q2_K: ~4,1 GB de pesos; ~5-6 GB de VRAM con overhead de contexto.
  - Q4_K_M: ~5,9 GB de pesos; ~7-8 GB de VRAM.
  - Q5_K_M: ~6,8 GB de pesos; ~8-9 GB de VRAM.
  - Q8_0: ~9,9 GB de pesos; ~11-12 GB de VRAM.
  - f16: ~18,5 GB de pesos; ~20-21 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB o RTX 4060 Ti 16 GB para Q4_K_M/Q5_K_M; RTX 4090 (24 GB) para Q8_0 o f16; A100/H100 para despliegues concurrentes o f16 con contexto largo.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 con cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). Para el modelo base en safetensors, vLLM o TGI si la arquitectura Qwen 3.5 está soportada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| YuriCore-9B (esta ficha) | 9,2B | no disponible | Apache 2.0 | GGUF, safetensors | Afinado para roleplay/companion y tool use; solo inglés |
| Qwen2.5-7B-Instruct | 7,6B | 32K (típico en la familia Qwen2.5) | Apache 2.0 | safetensors, GGUF | Base generalista multilingüe; no especializado en roleplay |
| Llama-3.1-8B-Instruct | 8B | 128K | Llama 3.1 Community License | safetensors, GGUF | Multilingüe, buen soporte de tool calling; licencia con restricciones |
| Mistral-7B-Instruct-v0.3 | 7,2B | 32K | Apache 2.0 | safetensors, GGUF | Generalista, sin especialización en companion |

Nota: los datos de contexto y rendimiento de los modelos comparados provienen de conocimiento general y no de la información proporcionada en esta ficha; verificar en sus respectivas model cards.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`language: en`); su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos conocidos: no documentados en la información disponible; al ser un modelo afinado para roleplay, puede reproducir sesgos de personalidad o estereotipos presentes en los datos de SFT.
- Riesgo de alucinación: inherente a modelos de 9B; no se han publicado evaluaciones de factualidad.
- Contexto: la longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas sin verificación empírica.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen 3.5 podría tener condiciones adicionales que conviene revisar en la model card original de Yuri-OS/YuriCore-9B.
- Producción: las cuantizaciones Q2_K y Q3_K_M reducen la calidad; para producción se recomienda Q4_K_M o superior. El soporte multimodal vía `mmproj` requiere verificar compatibilidad con la versión de llama.cpp utilizada.
- Especialización: al estar afinado para roleplay/companion, puede no ser adecuado para tareas técnicas generales (código, matemáticas) sin evaluación previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/YuriCore-9B-GGUF
- Modelo base: https://huggingface.co/Yuri-OS/YuriCore-9B
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/YuriCore-9B-i1-GGUF
- Página de descargas del cuantizador: https://hf.tst.eu/model#YuriCore-9B-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
