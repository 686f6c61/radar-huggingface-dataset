# Frank815/Qwen3-1.7B-Q4_K_M-GGUF

## Resumen

Frank815/Qwen3-1.7B-Q4_K_M-GGUF es una cuantización en formato GGUF del modelo Qwen/Qwen3-1.7B, desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta ha sido generada por el usuario Frank815 mediante el espacio GGUF-my-repo de ggml.ai, que automatiza la conversión de pesos originales (safetensors) a GGUF usando llama.cpp. El resultado es un checkpoint de 1,3 GB en cuantización Q4_K_M, pensado para inferencia en CPU y en GPUs de gama baja.

El modelo base Qwen3-1.7B pertenece a la familia Qwen3, una serie de modelos transformer densos con capacidades de razonamiento, generación de código y soporte multilingüe. Con 2.031.739.904 parámetros totales (aproximadamente 2,03 mil millones), es un modelo compacto orientado a despliegues con recursos limitados, asistentes locales y prototipado rápido.

La relevancia de esta ficha radica en que documenta una cuantización práctica y verificada localmente: el autor reporta pruebas en un equipo Windows con 16 GB de RAM y ejecución íntegra en CPU mediante Ollama, obteniendo 29,46 tokens/s con Q4_K_M y 18,47 tokens/s con Q8_0, con una puntuación de 10/10 en la batería de pruebas definida en su anexo B. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-1.7B) |
| Parametros totales | 2.031.739.904 (aprox. 2,03 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (según las pruebas del autor; el modelo base Qwen3-1.7B soporta contextos mayores, pero no se especifica en la información disponible) |
| Tipos de cuantizacion | Q4_K_M (este repo) y Q8_0 (probado por el autor); otras cuantizaciones del modelo base no disponibles en esta ficha |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo qwen3-1.7b-q4_k_m.gguf); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-1.7B es un transformer denso de aproximadamente 2,03 mil millones de parámetros. La información proporcionada no detalla la composición exacta del dataset de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF, DPO o ajuste por preferencias. Tampoco se especifican innovaciones técnicas concretas del modelo base en la documentación disponible.

Esta versión concreta es una conversión a GGUF realizada con llama.cpp a través del espacio GGUF-my-repo de ggml.ai. La cuantización Q4_K_M reduce el peso del modelo a 1,3 GB, lo que permite ejecución en CPU con 1,8 GB de memoria en uso según las pruebas del autor. No se documentan cambios en los pesos más allá de la cuantización; se trata, por tanto, de una redistribución del modelo original, no de un fine-tuning.

## Capacidades

- Generación de texto conversacional: el tag `conversational` y la pipeline `text-generation` indican uso previsto para diálogo multi-turno.
- Razonamiento y respuesta a instrucciones: heredado del modelo base Qwen3-1.7B, aunque no se detallan capacidades específicas en la información disponible.
- Generación de código: el modelo base Qwen3 incluye capacidades de código, pero no se aportan datos concretos en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: los idiomas no están especificados; no disponible.
- Modo thinking (etiquetas think): el modelo base Qwen3 incorpora modo de razonamiento, pero no se confirma su comportamiento en esta cuantización concreta.
- Ejecución local en CPU: validada por el autor con Ollama en Windows, 16 GB de RAM, sin GPU dedicada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere integración con infraestructura de inferencia estándar.

## Casos de uso

- Asistente de soporte técnico local: el autor valida explícitamente este escenario (asistente para el IES Alfonso X el Sabio) con Ollama en CPU, obteniendo 29,46 tokens/s y 10/10 en su batería de pruebas. Adecuado por su bajo consumo de memoria (1,8 GB) y velocidad aceptable sin GPU.
- Prototipado rápido en portátiles sin GPU: con 1,3 GB de pesos y ejecución en CPU, permite iterar sobre prompts y flujos conversacionales en hardware modesto antes de escalar a modelos mayores.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en contextos educativos o administrativos con requisitos de confidencialidad.
- Chatbot embebido en aplicaciones de escritorio: la integración con llama.cpp y Ollama facilita incorporar un asistente conversacional en herramientas ofimáticas o educativas sin dependencia de la nube.
- Generación de texto asistida en documentación: tareas de redacción, resumen o reformulación con contexto de hasta 4096 tokens, suficiente para documentos breves o conversaciones multi-turno moderadas.
- Filtrado y clasificación de consultas en pipelines ligeros: su velocidad en CPU (cerca de 30 tokens/s en Q4_K_M) permite procesar lotes pequeños de texto en servicios de bajo coste.
- Pruebas de integración con llama.cpp y endpoints compatibles: útil como modelo de referencia para validar pipelines de inferencia antes de migrar a modelos de mayor tamaño.

## Benchmarks y rendimiento

El autor reporta resultados de velocidad y memoria en su equipo de prueba (Windows, 16 GB RAM, CPU sin GPU dedicada, Ollama, contexto 4096):

| Version cuantizada | Velocidad (eval rate) | Memoria en uso | Puntuacion bateria (Anexo B) |
|---|---|---|---|
| Q4_K_M | 29,46 tokens/s | 1,8 GB | 10 / 10 |
| Q8_0 | 18,47 tokens/s | 2,7 GB | 10 / 10 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en Q4_K_M el autor reporta 1,8 GB de memoria en uso en CPU. En GPU, la VRAM necesaria sería del orden de 1,5-2 GB para Q4_K_M y 2,5-3 GB para Q8_0, aunque no se aportan mediciones específicas.
- GPU recomendadas: no disponibles; el autor valida únicamente ejecución en CPU. Cualquier GPU consumer con 4 GB o más de VRAM debería poder alojar la cuantización Q4_K_M.
- ¿Cabe en GPU consumer? Sí, previsiblemente en modelos como RTX 3060, RTX 4060 o superiores, aunque no hay mediciones publicadas en la información disponible.
- Opciones de despliegue: llama.cpp (CLI y servidor), Ollama (validado por el autor), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con servidores de inferencia estándar.
- Latencia y throughput estimados: 29,46 tokens/s en Q4_K_M y 18,47 tokens/s en Q8_0 sobre CPU (Windows, 16 GB RAM). No se dispone de datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Frank815/Qwen3-1.7B-Q4_K_M-GGUF | 2,03 mil millones | 4096 (según pruebas) | Apache 2.0 | GGUF | Cuantización comunitaria; 265 descargas, 1 like |
| Qwen/Qwen3-1.7B (original) | 2,03 mil millones | No disponible en esta ficha | Apache 2.0 | Safetensors | Modelo base oficial; requiere conversión para CPU |
| Otras cuantizaciones Qwen3-1.7B (Q8_0) | 2,03 mil millones | 4096 | Apache 2.0 | GGUF | 18,47 tokens/s y 2,7 GB en las pruebas del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria (Frank815), no una versión oficial de Qwen; la calidad y el soporte dependen del autor de la conversión.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales en safetensors; puede afectar a tareas sensibles a matices (razonamiento complejo, código de precisión).
- El contexto documentado en las pruebas es de 4096 tokens; contextos mayores del modelo base no están verificados en esta cuantización.
- Los idiomas soportados no están especificados; no se garantiza un rendimiento multilingüe equilibrado.
- Riesgo de alucinación inherente a modelos de 2 mil millones de parámetros; no apto para tareas que requieran alta fiabilidad factual sin verificación externa.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del modelo base Qwen3-1.7B.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y las condiciones de la conversión.
- El repositorio tiene muy poca tracción (265 descargas, 1 like) y fue creado en noviembre de 2026; no hay garantía de mantenimiento.
- No se han publicado evaluaciones de seguridad, sesgo o robustez para esta cuantización concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Frank815/Qwen3-1.7B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
