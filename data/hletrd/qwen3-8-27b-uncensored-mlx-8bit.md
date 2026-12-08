# hletrd/Qwen3.8-27B-Uncensored-MLX-8bit

## Resumen

Qwen3.8-27B-Uncensored-MLX-8bit es una conversión y modificación del modelo Qwen/Qwen3.8-27B, publicada por el usuario hletrd. Se trata de una versión "abliterated": se ha eliminado la dirección de rechazo (refusal direction) de los pesos, de modo que el modelo deja de negarse a responder ante determinadas peticiones. Además, los pesos se han convertido al formato MLX y se han cuantizado a 8 bits para su uso con la librería mlx-lm en hardware Apple Silicon.

El modelo conserva la arquitectura del Qwen3.8-27B original (transformer denso, etiqueta qwen3_5) con aproximadamente 26.900 millones de parámetros totales, pero es exclusivamente de texto: la torre de visión y la capa MTP del modelo base se han omitido en esta conversión. El repositorio ocupa 28,6 GB y el archivo cuantizado 8-bit pesa 28,58 GB.

Su relevancia es doble: por un lado, ofrece una ruta de ejecución local eficiente en Mac con memoria unificada (desde 36 GB); por otro, elimina los mecanismos de rechazo del modelo original, lo que lo hace atractivo para investigación sobre alineación y seguridad, pero también conlleva riesgos importantes para uso en producción sin filtros externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5`) |
| Parametros totales | 26.895.993.856 (26,9 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K según configuración de memoria; 121K con 4-bit en 36 GB; 80K con 8-bit en 48 GB |
| Tipos de cuantizacion | 8-bit (este repo); existe variante 4-bit (16,81 GB) en `hletrd/Qwen3.8-27B-Uncensored-MLX-4bit` |
| Idiomas soportados | No disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx`, cuantizado 8-bit) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.5. Esta conversión mantiene la arquitectura del base pero elimina la torre de visión y la capa MTP (multi-token prediction), por lo que el resultado es un modelo solo de texto. La modificación "abliterated" consiste en la sustracción de la dirección de rechazo de los pesos, técnica que busca eliminar el comportamiento de negativa aprendido durante el alineamiento sin reentrenar el modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base, más allá de lo que publique Qwen en su model card original. La cuantización a 8-bit se ha validado contra los pesos BF16 del propio modelo modificado, con una divergencia KL de 0,000354 en WikiText-2 y un acuerdo top-1 del 99,26%, lo que indica una degradación muy baja respecto a BF16. El modelo conserva el modo de razonamiento (thinking) por defecto del base, desactivable mediante configuración de plantilla de chat.

## Capacidades

- Generación de texto conversacional y de formato largo.
- Razonamiento con modo "thinking" activado por defecto (etiquetas think), desactivable con `enable_thinking: false`.
- Capacidades de código y matemáticas heredadas del modelo base Qwen3.8-27B (no verificadas de forma independiente en esta conversión).
- Sin capacidades de visión: la torre visual del modelo base se ha eliminado en esta conversión.
- Sin capa MTP: no se beneficia de decodificación multi-token prediction del base.
- Comportamiento sin rechazo (uncensored/abliterated): responde a peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta conversión.
- Capacidades multilingües: no detalladas en la model card; presumiblemente heredadas del base, pero sin confirmación.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo se comporta un modelo sin dirección de rechazo frente a uno alineado, comparando respuestas en dominios sensibles en entornos controlados.
- Ejecución local en Mac con memoria unificada: con 48 GB o más se puede servir el modelo 8-bit con contexto de 80K a 256K usando mlx-lm, sin GPU dedicada ni servicios en la nube.
- Generación de texto creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que requiera tratar temas que el modelo base rechazaría.
- Procesamiento de documentos largos en local: la ventana de hasta 256K tokens permite resumir o analizar contratos, informes o transcripciones extensas en hardware Apple Silicon.
- Prototipado de asistentes conversacionales privados: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en entornos con requisitos de confidencialidad.
- Evaluación de cuantización: el repositorio incluye métricas KL y top-1 frente a BF16, lo que lo convierte en un caso de referencia para medir el impacto de la cuantización 8-bit en MLX.
- Base para experimentos de fine-tuning o edición de pesos: al estar en safetensors MLX y con licencia Apache 2.0, se puede modificar y redistribuir.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de cuantización frente a los pesos BF16 del propio modelo modificado, no benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano del archivo 8-bit | 28,58 GB |
| WikiText-2 KL | 0,000354 |
| WikiText-2 top-1 | 99,26% |
| Chat KL | 0,000327 |
| Chat top-1 | 99,31% |
| Held-out KL | 0,000250 |
| Held-out top-1 | 99,06% |
| Prueba de 7 preguntas | 7/7 (BF16: 7/7) |

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 28,58 GB para los pesos 8-bit; el contexto adicional consume memoria según la longitud.
- Mac Studio M5 Max 40-core GPU con 48 GB: contexto de 80K.
- Mac Studio M5 Max 40-core GPU con 64 GB o 128 GB: contexto de 256K.
- Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB: contexto de 256K.
- Mac Studio M5 Max 32-core GPU con 36 GB: se recomienda la variante 4-bit (16,81 GB) con contexto de 121K.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por mlx-lm; requeriría otra conversión de formato.
- Despliegue: exclusivamente mediante `mlx-lm` (versión 0.32.2 indicada en la model card), con `mlx_lm.generate` y `mlx_lm.chat`. No compatible con vLLM, llama.cpp, Ollama ni TGI en este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3.8-27B-Uncensored-MLX-8bit | 26,9 mil M | Hasta 256K (según memoria) | MLX 8-bit | Apache 2.0 | Abliterated, solo texto, sin visión ni MTP |
| hletrd/Qwen3.8-27B-Uncensored-MLX-4bit | 26,9 mil M | 121K en 36 GB | MLX 4-bit | Apache 2.0 | Misma modificación, menor huella (16,81 GB) |
| Qwen/Qwen3.8-27B | 26,9 mil M | No disponible en esta ficha | Safetensors BF16 | Apache 2.0 | Modelo base alineado, con visión y MTP |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad de cuantización.

## Limitaciones y advertencias

- Modelo abliterated: la eliminación de la dirección de rechazo puede producir respuestas a peticiones dañinas, ilegales o éticamente problemáticas. No debe desplegarse en producción sin filtros externos de entrada y salida.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta conversión.
- Solo texto: sin capacidades de visión, a diferencia del modelo base.
- Sin capa MTP: pierde la decodificación multi-token prediction del base, lo que puede reducir el throughput.
- Exclusivo de Apple Silicon: el formato MLX no es portable a GPU NVIDIA o AMD sin reconversión.
- Idiomas no documentados: la model card no especifica qué lenguas soporta; conviene validar el comportamiento en castellano antes de usarlo.
- Contexto dependiente de la memoria: 256K solo con 64 GB o más de memoria unificada; con 48 GB se limita a 80K.
- Licencia Apache 2.0 permite uso comercial, pero el autor indica que ha modificado los pesos (ver NOTICE); conviene revisar las obligaciones de atribución.
- Sin datos de benchmarks de capacidades: no se puede comparar su rendimiento real con el base sin evaluaciones propias.
- Descargas muy bajas (286) y sin likes: ecosistema de validación reducido; menor probabilidad de que los fallos estén documentados por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 4-bit: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-4bit
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- MLX (Apple): https://github.com/ml-explore/mlx
- Benchmarks del autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-MLX-8bit/blob/main/LICENSE
