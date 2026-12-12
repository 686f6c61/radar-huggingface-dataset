# AndrPixel/Jan-v1-2509-GGUF-mirror

## Resumen

Jan-v1-2509 es un modelo de lenguaje conversacional desarrollado por Jan (janhq), la organizacion detrás de la aplicación de escritorio Jan AI. Esta ficha documenta un espejo no oficial publicado por el usuario AndrPixel en Hugging Face, que contiene una copia byte a byte del archivo `Jan-v1-2509-Q4_K_M.gguf` del repositorio original `janhq/Jan-v1-2509-gguf`, en la revisión `37a74261e4fbc0d24b7b9deee490575c71e50365`. El espejo no modifica los pesos y conserva el hash SHA-256 del original.

El modelo cuenta con aproximadamente 4.022 millones de parámetros (4B) según los datos de safetensors del repositorio, lo que lo sitúa en la categoría de modelos compactos aptos para ejecución local en hardware de consumo. Está empaquetado en formato GGUF con cuantización Q4_K_M, un formato optimizado para inferencia en CPU y GPU mediante llama.cpp y ecosistemas compatibles (Ollama, LM Studio, Jan).

La relevancia de este espejo es limitada: se trata de una copia de conveniencia para pruebas de la aplicación "Mi servidor con IA", sin descargas ni interacciones registradas. Para uso en producción debe consultarse siempre el repositorio original de janhq, que es la fuente oficial y la que recibe actualizaciones y soporte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, detalle no confirmado en la información) |
| Parámetros totales | 4.022.468.096 (≈4B) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (archivo incluido en el espejo); otras cuantizaciones no disponibles en esta información |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la documentación proporcionada. El repositorio es un espejo de un archivo GGUF cuantizado, por lo que no incluye detalles sobre el transformer subyacente, el número de capas, la dimensionalidad de los embeddings ni el mecanismo de atención. El tag `imatrix` sugiere que la cuantización se realizó con matrices de importancia (importance matrix), una técnica habitual en llama.cpp para mejorar la calidad de las cuantizaciones de baja precisión.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por instrucciones. El tag `conversational` indica que el modelo está orientado a diálogo, pero no se especifican los detalles del proceso de alineación. Cualquier dato sobre entrenamiento debe consultarse en la model card del repositorio original de janhq.

## Capacidades

- Generación de texto conversacional multi-turno, según el tag `conversational` del repositorio.
- Compatibilidad con endpoints (tag `endpoints_compatible`), lo que sugiere integración con APIs de inferencia estándar.
- Ejecución local mediante formatos GGUF, lo que permite desplegarlo en entornos sin conexión.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede integrarse en la aplicación Jan o en cualquier cliente compatible con GGUF para mantener conversaciones multi-turno en el escritorio del usuario, sin enviar datos a la nube. Su tamaño de 4B en Q4_K_M permite ejecutarlo en equipos de gama media.
- Pruebas de infraestructura de servidores de IA: este espejo se publicó explícitamente para testear la aplicación "Mi servidor con IA", por lo que encaja en entornos de validación de despliegues de inferencia local.
- Prototipado rápido de chatbots: al ser un GGUF de ~2,5 GB, se puede cargar en llama.cpp u Ollama en minutos para validar flujos de conversación antes de invertir en modelos mayores.
- Generación de texto en entornos con requisitos de privacidad: al ejecutarse en local, es adecuado para procesar borradores o resúmenes de documentos sensibles sin salida a internet.
- Educación y experimentación: sirve para que desarrolladores noveles practiquen la carga de modelos GGUF, la configuración de parámetros de muestreo y la integración con APIs compatibles con OpenAI.
- Base para fine-tuning ligero: al estar bajo licencia Apache 2.0, puede servir como punto de partida para ajustes con LoRA en tareas específicas, siempre partiendo del repositorio original para garantizar la procedencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q4_K_M ocupa aproximadamente 2,5 GB, por lo que la inferencia completa cabe en GPUs con 4 GB de VRAM o más, dejando margen para el contexto.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de mayor concurrencia. En GPUs profesionales el modelo ocupa una fracción mínima de memoria.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM; también puede ejecutarse en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, y servidores compatibles con endpoints (vLLM y TGI requieren convertir el GGUF a safetensors, no incluido en este repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Jan-v1-2509 (este espejo) | ≈4B | no disponible | Apache 2.0 | GGUF (Q4_K_M) | Espejo no oficial en HF |
| janhq/Jan-v1-2509-gguf (original) | ≈4B | no disponible | Apache 2.0 | GGUF | Repositorio oficial en HF |
| Alternativas de 4B (p. ej. Qwen, Phi, Llama) | ≈4B | varía según modelo | varía | GGUF, safetensors | no disponible en esta información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: no lo mantiene el desarrollador del modelo y no recibirá actualizaciones ni correcciones. Para producción, usar `janhq/Jan-v1-2509-gguf`.
- Solo se incluye la cuantización Q4_K_M; no hay otras variantes en este repositorio.
- No se documentan sesgos conocidos, pero todo modelo de lenguaje presenta riesgo de sesgo en función de sus datos de entrenamiento, no especificados aquí.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluaciones publicadas que lo cuantifiquen.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que impide garantizar su comportamiento en contextos largos o en castellano.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un espejo debe verificarse la licencia en el repositorio original antes de redistribuir.
- El repositorio no registra descargas ni interacciones, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Espejo en Hugging Face: https://huggingface.co/AndrPixel/Jan-v1-2509-GGUF-mirror
- Repositorio original: https://huggingface.co/janhq/Jan-v1-2509-gguf
- Revisión del original referenciada: `37a74261e4fbc0d24b7b9deee490575c71e50365`
- Aplicación Jan: https://jan.ai
