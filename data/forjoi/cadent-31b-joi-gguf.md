# forJoi/Cadent-31B-Joi-GGUF

## Resumen

Cadent-31B-Joi es un modelo de lenguaje de 30.697.345.596 parámetros (aproximadamente 31B) especializado en conversación multi-turno en chino, desarrollado por el usuario forJoi. Se trata de un ajuste fino (fine-tune) del modelo base google/gemma-4-31B-it, orientado a mantener interacciones conversacionales con personalidad configurable mediante system prompt, y con soporte de razonamiento explícito (thinking mode) y entrada visual opcional.

Esta ficha documenta la versión cuantizada en formato GGUF del modelo, publicada bajo licencia Apache 2.0. El repositorio incluye ocho niveles de cuantización que van desde Q8_0 (30,39 GiB) hasta Q2_K (11,10 GiB), calibrados con imatrix para los niveles de 6 bits y menores, además de un proyector visual mmproj en BF16 (1,12 GiB) que habilita entrada de imágenes. El tamaño total del repositorio es de 156,6 GB.

El modelo resulta relevante para desarrolladores que necesitan desplegar un asistente conversacional en chino sobre hardware local, desde GPUs de consumo de 16 GB hasta estaciones de trabajo con 48 GB de VRAM, manteniendo la arquitectura de Gemma 4 y un contexto configurable (la configuración de ejemplo usa 8192 tokens). Su enfoque en conversación con personalidad y su soporte de razonamiento lo sitúan en la categoría de modelos de chat locales con capacidades de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); detalles internos no disponibles |
| Parametros totales | 30.697.345.596 (aproximadamente 31B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; la configuración de ejemplo usa 8192 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, Q2_K (imatrix para 6-bit y menores) |
| Idiomas soportados | chino (zh) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base completo está en BF16/safetensors |

## Arquitectura y entrenamiento

La información disponible indica que Cadent-31B-Joi deriva de google/gemma-4-31B-it mediante ajuste fino, pero la model card no detalla la arquitectura interna (número de capas, dimensiones de atención, tipo de atención, uso de MoE, etc.). Por el nombre y el tag "gemma4" se infiere que emplea la arquitectura de la familia Gemma 4 de Google, aunque no se confirman detalles como atención lineal, decodificación especulativa u otras innovaciones.

Tampoco se especifican los datos de entrenamiento: no hay información sobre número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similares. La model card menciona que el modelo está orientado a conversación multi-turno en chino y que soporta razonamiento (thinking), pero no documenta el proceso de alineación. La versión GGUF se ha cuantizado con calibración imatrix para los niveles de 6 bits y menores, lo que sugiere un cuidado en preservar la calidad en cuantizaciones agresivas.

## Capacidades

- Generación de texto conversacional multi-turno, con especial énfasis en chino.
- Personalidad configurable mediante system prompt: el autor indica que se puede asignar nombre y carácter al asistente; con el prompt por defecto actúa como asistente general.
- Razonamiento explícito (thinking mode): la model card menciona soporte de pensamiento y recomienda activar `--jinja` y el parseo de pensamiento en llama.cpp.
- Entrada visual opcional mediante el proyector mmproj en BF16 (1,12 GiB), lo que habilita comprensión de imágenes.
- Capacidades multilingües limitadas: el único idioma declarado es chino.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso orientado a agentes en la información disponible.

## Casos de uso

- Asistente conversacional local en chino: desplegado con llama.cpp u Ollama, el modelo mantiene diálogos multi-turno con una personalidad definida por system prompt, adecuado para aplicaciones de acompañamiento o chat de atención en entornos sin conexión.
- Atención al cliente en chino: gracias a su orientación conversacional y a la ventana de contexto configurable (8192 tokens en el ejemplo), puede gestionar conversaciones con historial amplio, aunque sin tool calling documentado la integración con backends requiere lógica externa.
- Despliegue en hardware de consumo: la cuantización IQ3_XS (12,17 GiB) permite ejecutar el modelo en GPUs de 16 GB de VRAM, lo que lo hace apto para prototipos y demos en estaciones de trabajo modestas.
- Asistente con entrada de imágenes: añadiendo el mmproj BF16, puede procesar imágenes junto a texto para tareas de descripción o diálogo multimodal en chino, útil en aplicaciones de accesibilidad o análisis de capturas.
- Generación de contenido conversacional con razonamiento: el modo thinking permite obtener respuestas razonadas en tareas de escritura o explicación, útil para herramientas de asistencia educativa en chino.
- Evaluación e investigación de cuantizaciones: el repositorio ofrece ocho niveles con calibración imatrix y ejemplos de comparación, lo que lo convierte en un banco de pruebas para estudiar el impacto de la cuantización en calidad conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye comparaciones cualitativas mediante capturas de pantalla entre distintos niveles de cuantización, pero no proporciona cifras de MMLU, HumanEval, GSM8K ni métricas equivalentes.

## Requisitos de hardware

- VRAM estimada según cuantización (datos de la model card):
  - Q8_0: 30,39 GiB, requiere 48 GB de VRAM o 64 GB de Mac.
  - Q6_K: 23,47 GiB, requiere 32-48 GB de VRAM o 48 GB de Mac.
  - Q5_K_M: 20,35 GiB, requiere 24-32 GB de VRAM o 32 GB de Mac.
  - Q4_K_M: 17,40 GiB, requiere 24 GB de VRAM o 32 GB de Mac (recomendado por el autor).
  - IQ4_XS: 15,59 GiB, requiere 24 GB de VRAM o 24-32 GB de Mac.
  - Q3_K_M: 14,24 GiB, requiere 20-24 GB de VRAM o 24 GB de Mac.
  - IQ3_XS: 12,17 GiB, requiere 16 GB de VRAM o 24 GB de Mac.
  - Q2_K: 11,10 GiB, requiere 16 GB de VRAM o 16 GB de Mac; el autor recomienda contexto de 4K.
- GPU recomendadas: no se especifican modelos concretos; por los tamaños indicados, encajan GPUs de consumo de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4070 Ti Super) para IQ3_XS, y GPUs de 24 GB (RTX 4090, RTX 3090) para Q4_K_M e IQ4_XS. Para Q8_0 se necesitan GPUs profesionales o de 48 GB (A6000, A100 40/80 GB, H100).
- Cabe en GPU de consumo: sí, en las cuantizaciones IQ3_XS y Q2_K para 16 GB, y Q4_K_M/IQ4_XS para 24 GB.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja` y flash attention `-fa on`), LM Studio (búsqueda del repositorio), y por formato GGUF es compatible con otros runners de llama.cpp. No se documenta soporte específico para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La información proporcionada no incluye datos de rendimiento de modelos comparables, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cadent-31B-Joi (GGUF) | ~31B | no disponible (ejemplo 8192) | Apache 2.0 | GGUF | Fine-tune de Gemma 4 31B, chino, con visión opcional |
| google/gemma-4-31B-it | ~31B | no disponible en esta ficha | no disponible | safetensors | Modelo base original de Google |
| Cadent-31B-Joi (BF16) | ~31B | no disponible | Apache 2.0 | safetensors/BF16 | Versión completa de 58 GB del mismo fine-tune |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparación de rendimiento.

## Limitaciones y advertencias

- Idiomas: el único idioma declarado es chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- Sesgos: no se documentan sesgos conocidos, pero al ser un fine-tune conversacional sin información sobre alineación, puede heredar sesgos del modelo base y del dataset de ajuste.
- Alucinación: no hay evaluación publicada sobre tasas de alucinación; en tareas factuales debe verificarse la salida.
- Contexto: la longitud máxima de contexto no se especifica; la configuración de ejemplo usa 8192 tokens y para Q2_K el autor recomienda limitar a 4K.
- Tool calling: no se documenta soporte de function calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de google/gemma-4-31B-it conviene revisar los términos del modelo base de Google para confirmar compatibilidad.
- Producción: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validación comunitaria; el soporte de razonamiento requiere configuración específica (`--jinja` y parseo de pensamiento) y el historial no debe realimentar fragmentos de pensamiento antiguos según el autor.
- Visión: la entrada de imágenes depende de un proyector mmproj separado y su calidad no está evaluada con métricas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/forJoi/Cadent-31B-Joi-GGUF
- Modelo base (fine-tune BF16): https://huggingface.co/forJoi/Cadent-31B-Joi
- Modelo original de Google: https://huggingface.co/google/gemma-4-31B-it
- llama.cpp (runner recomendado): https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai
