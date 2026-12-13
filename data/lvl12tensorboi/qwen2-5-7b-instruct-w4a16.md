# lvl12tensorboi/Qwen2.5-7B-Instruct-W4A16

## Resumen

Qwen2.5-7B-Instruct-W4A16 es una versión cuantizada a 4 bits del modelo Qwen2.5-7B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba Cloud. La cuantización ha sido realizada por el usuario lvl12tensorboi mediante GPTQ con el toolkit llm-compressor 0.15.0, comprimiendo únicamente los pesos a INT4 mientras las activaciones permanecen en BF16 (esquema W4A16). El resultado es una copia del modelo instruct de 7.600 millones de parámetros con una huella de memoria aproximadamente cuatro veces menor en pesos, manteniendo la computación en precisión de 16 bits.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5 original, con una ventana de contexto de 32.768 tokens y soporte nativo para generación de texto, razonamiento, código y tool calling. La motivación declarada por el autor no es la publicación de un artefacto de producción, sino servir como pieza de un estudio empírico sobre cómo la cuantización afecta la conformidad del modelo: la tendencia a abandonar su propia respuesta cuando otros agentes discrepan. Todas las variantes del estudio se generaron con el mismo procedimiento, de modo que la única variable es el número de bits.

La relevancia de esta ficha es doble: por un lado, documenta un checkpoint INT4 de un modelo ampliamente utilizado; por otro, advierte de que se trata de un artefacto de investigación con cero descargas y sin benchmarks publicados, por lo que su uso en producción debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.600 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base) |
| Tipos de cuantizacion | INT4 en pesos, BF16 en activaciones (W4A16), GPTQ con grupos de 128 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (compatible con vLLM) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B-Instruct: un transformer decoder-only con atención de múltiples cabezas con RoPE, normalización RMSNorm y capas MLP con activación SwiGLU. El modelo base fue entrenado por Alibaba con un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante instrucciones y preferencias humanas. No se dispone en la información proporcionada de detalles sobre el número exacto de tokens de entrenamiento del base ni de la composición del dataset.

La innovación técnica de este checkpoint concreto es el proceso de cuantización. Se aplicó GPTQ, que cuantiza los pesos columna a columna y ajusta las columnas restantes para compensar el error introducido, utilizando texto de calibración. La calibración consistió en 512 conversaciones del split `train_sft` de HuggingFaceH4/ultrachat_200k, formateadas con la plantilla de chat del propio modelo y truncadas a 2.048 tokens. Se empleó una escala por cada grupo de 128 pesos y se dejó `lm_head` (la capa de proyección final al vocabulario) sin cuantizar, en precisión completa. El resultado se empaqueta en formato compressed-tensors, que vLLM reconoce de forma nativa.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo instruct base.
- Razonamiento y matemáticas de nivel medio, con soporte para cadenas de pensamiento.
- Generación de código y explicación de código en múltiples lenguajes de programación.
- Tool calling y function calling estructurado, según las capacidades del Qwen2.5-7B-Instruct original.
- Capacidades multilingües del base (el modelo Qwen2.5 soporta decenas de idiomas), aunque la model card de esta copia no las enumera.
- No dispone de visión, audio ni modo thinking explícito más allá del razonamiento estándar del base.
- No se documentan capacidades adicionales específicas de esta versión cuantizada.

## Casos de uso

- Estudio de robustez ante presión social: el caso de uso original del autor es medir la tasa de conformidad del modelo cuando agentes simulados discrepan de su respuesta, comparando la versión INT4 con otras precisiones del mismo modelo.
- Despliegue en GPU de gama media: con pesos INT4 el modelo ocupa aproximadamente 4 GB, lo que permite servirlo en tarjetas consumer de 8-12 GB junto con la caché KV para contextos moderados.
- Atención al cliente automatizada: la ventana de 32.768 tokens permite gestionar conversaciones largas con historial extenso y documentos de referencia, aunque la calidad tras cuantización debe validarse.
- Asistente de código en IDE: el soporte de tool calling permite integrarlo en pipelines que invocan linters, compiladores o APIs de repositorios.
- Generación aumentada por recuperación (RAG): el contexto largo y el formato compressed-tensors hacen viable servirlo con vLLM en un endpoint interno para responder sobre documentación corporativa.
- Prototipado e investigación en eficiencia: sirve como referencia para comparar GPTQ W4A16 frente a otros esquemas de cuantización (AWQ, GGUF Q4_K_M) sobre el mismo modelo base.
- Evaluación de alineación y sesgos: al ser una copia controlada, permite aislar el efecto de la cuantización en métricas de seguridad y conformidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base en precisión completa.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para los pesos INT4; la caché KV en BF16 añade varios GB según la longitud de contexto (del orden de 1-2 GB para 8.192 tokens en un modelo de 7B).
- GPU recomendadas: A100, H100 o L40S para producción con vLLM y concurrencia alta; RTX 4090 o RTX 3090 para despliegues individuales con contextos largos.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070), siempre que se limite la longitud de contexto y el número de secuencias concurrentes.
- Opciones de despliegue: vLLM es la vía documentada por el autor (`vllm serve lvl12tensorboi/Qwen2.5-7B-Instruct-W4A16`). El formato compressed-tensors no es directamente compatible con llama.cpp u Ollama sin conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-W4A16 (este) | 7,6 B | 32.768 | INT4 W4A16 GPTQ | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | BF16 | Apache 2.0 | Hugging Face, ampliamente utilizado |
| Qwen/Qwen2.5-7B-Instruct-AWQ | 7,6 B | 32.768 | INT4 AWQ | Apache 2.0 | Hugging Face, oficial |
| Qwen/Qwen2.5-7B-Instruct-GPTQ-Int4 | 7,6 B | 32.768 | INT4 GPTQ | Apache 2.0 | Hugging Face, oficial |

La diferencia principal frente a las versiones cuantizadas oficiales de Qwen es el procedimiento de calibración (512 conversaciones de ultrachat_200k) y el propósito de investigación. No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo publica para un estudio sobre conformidad, no como checkpoint de producción; no hay garantías de calidad ni benchmarks publicados.
- Cero descargas y cero likes en el momento de la consulta, sin validación por parte de la comunidad.
- La cuantización GPTQ a 4 bits puede degradar la precisión en tareas de razonamiento matemático y código; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Riesgo de alucinación inherente al modelo base, potencialmente amplificado por la cuantización.
- Idiomas soportados no documentados en esta copia; se heredan del base pero sin verificación.
- El formato compressed-tensors limita las herramientas de despliegue a vLLM y ecosistemas compatibles; no funciona directamente en llama.cpp u Ollama.
- Licencia Apache 2.0 permisiva para uso comercial, pero el usuario debe verificar la licencia del modelo base y asumir la responsabilidad de validar la calidad del checkpoint cuantizado.
- El repositorio figura con tamaño de 0.0 GB, lo que puede indicar que los pesos no están subidos o que la información de tamaño no se ha actualizado; conviene verificar la integridad de los ficheros antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lvl12tensorboi/Qwen2.5-7B-Instruct-W4A16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset de calibración: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Herramienta de cuantización: https://github.com/vllm-project/llm-compressor
- Colección del estudio sobre conformidad: https://huggingface.co/collections/lvl12tensorboi/conformity-under-quantization-6b1d0fc96855ccb4f70abeca
