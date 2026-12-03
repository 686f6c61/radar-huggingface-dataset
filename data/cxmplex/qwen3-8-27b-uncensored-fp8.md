# cxmplex/Qwen3.8-27B-Uncensored-FP8

## Resumen

Qwen3.8-27B-Uncensored-FP8 es una compilación cuantizada y "abliterated" (dirección de rechazo eliminada) del modelo Qwen/Qwen3.8-27B, publicada por el usuario cxmplex. Se trata de un modelo denso de 27.781.427.952 parámetros (unos 27,8 mil millones), de arquitectura híbrida de atención (Gated DeltaNet lineal combinada con atención completa) y modalidad nativa imagen-texto-a-texto. El autor ha eliminado la dirección de rechazo del modelo base y lo ha recuantizado al mismo esquema FP8 por bloques (E4M3) que la versión oficial Qwen3.8-27B-FP8, de modo que se sirve con la misma ruta de kernels en vLLM.

El modelo resuelve el problema de disponer de una variante sin alineación de seguridad para investigación en interpretabilidad, mecanismos de rechazo, red-teaming y evaluación de robustez. Conserva las capacidades del modelo original: ventana de contexto de 262K tokens, control flexible de razonamiento (thinking mode), function calling y una cabeza de decodificación especulativa MTP (multi-token prediction) que acelera la inferencia.

Es relevante ahora porque permite estudiar el comportamiento de un modelo de 27B sin guardarraíles en el mismo entorno de servicio que su contrapartida oficial, con licencia Apache 2.0 y compatibilidad con endpoints OpenAI. No obstante, su uso está estrictamente orientado a investigación legítima y no a despliegues de producción sin capas adicionales de moderación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (Gated DeltaNet lineal + atención completa), visión-lenguaje nativa, cabeza MTP de decodificación especulativa |
| Parametros totales | 27.781.427.952 (≈27,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | Block FP8 (E4M3), esquema idéntico al de Qwen/Qwen3.8-27B-FP8 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención completa, lo que reduce el coste computacional en contextos largos manteniendo la capacidad de atención global. Incluye una torre de visión para entrada imagen-texto y una cabeza MTP (multi-token prediction) que actúa como decodificación especulativa para acelerar la generación. Esta compilación concreta no ha sido reentrenada: parte de los pesos del modelo base, se le aplica abliteration (ortogonalización de la dirección de rechazo en el residual stream) y se recuantiza a FP8 por bloques.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card no detalla el proceso de abliteration más allá de la descripción general, ni especifica qué capas o direcciones se modificaron. La innovación técnica destacable es la preservación del esquema FP8 oficial para mantener la compatibilidad con los kernels de vLLM, junto con la conservación de contexto, tool calling, razonamiento y MTP tras la cuantización.

## Capacidades

- Generación de texto y razonamiento con control flexible de thinking mode (etiquetas think).
- Comprensión de imágenes y respuesta texto a partir de entradas imagen-texto (pipeline image-text-to-text).
- Generación de código y resolución de problemas matemáticos.
- Soporte de tool calling / function calling.
- Capacidades de agente y razonamiento multi-paso.
- Multilingüe limitado a inglés y chino.
- Decodificación especulativa mediante cabeza MTP para acelerar la inferencia.
- Alineación de seguridad eliminada: responde a solicitudes que el modelo original rechazaría.

## Casos de uso

- Investigación en interpretabilidad: analizar cómo la abliteration afecta a las representaciones internas y a la dirección de rechazo, comparando activaciones con el modelo base.
- Red-teaming y evaluación de robustez: generar ataques y prompts adversarios para probar sistemas de moderación y filtros de seguridad en pipelines propios.
- Estudio de mecanismos de rechazo: reproducir y caracterizar el comportamiento de negativa del modelo original frente al abliterado en dominios controlados.
- Experimentos de seguridad controlados: ejecutar pruebas en entornos aislados para medir la eficacia de capas de moderación externas sobre un modelo sin guardarraíles.
- Servicio de inferencia multimodal en investigación: desplegar con vLLM aprovechando el contexto de 262K y la ruta de kernels FP8 para experimentos con documentos e imágenes largas.
- Evaluación comparativa de cuantización: medir la degradación de calidad entre FP8 por bloques y precisión completa en tareas de razonamiento y visión.
- Pruebas de function calling y agentes: validar pipelines de herramientas y razonamiento multi-paso en un modelo denso de 27B con contexto extendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 28 GB solo para pesos, más overhead de KV cache; con contexto de 262K el consumo de KV cache puede ser muy elevado y requiere planificación.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para contexto largo; también válidas L40S (48 GB) o RTX 6000 Ada (48 GB) para contextos moderados.
- Cabe en GPU de consumo: sí en RTX 4090 (24 GB) solo con cuantizaciones adicionales más agresivas (no incluidas en este repo) o con contexto muy reducido; el FP8 de este repo no cabe en 24 GB.
- Opciones de despliegue: vLLM (ruta de kernels FP8 oficial), transformers; llama.cpp/Ollama requerirían conversión a GGUF no incluida en el repo.
- Latencia y throughput estimados: no disponibles; la cabeza MTP está pensada para reducir la latencia de decodificación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| cxmplex/Qwen3.8-27B-Uncensored-FP8 | ≈27,8B | 262K | imagen-texto | Apache 2.0 | Abliterated, FP8 por bloques, MTP |
| Qwen/Qwen3.8-27B | ≈27,8B | 262K | imagen-texto | Apache 2.0 | Modelo base con alineación de seguridad |
| Qwen/Qwen3.8-27B-FP8 | ≈27,8B | 262K | imagen-texto | Apache 2.0 | Cuantización FP8 oficial con alineación intacta |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Alineación de seguridad sustancialmente eliminada: cumple solicitudes dañinas, poco éticas, ofensivas o ilegales que el modelo original rechazaría; sin guardarraíles integrados.
- Riesgo elevado de alucinación y de contenido nocivo; no apto para despliegue a usuarios finales sin moderación propia.
- Sesgos heredados del modelo base y del proceso de abliteration, no documentados.
- Idiomas limitados a inglés y chino; sin soporte declarado de castellano.
- Licencia Apache 2.0 heredada, pero el uso debe cumplir la legislación aplicable; los autores declinan responsabilidad por mal uso.
- Contexto de 262K con coste de KV cache muy alto en FP8; requiere hardware con memoria abundante.
- Repositorio con pocas descargas (131) y sin likes; madurez y validación comunitaria limitadas.
- No se documentan detalles del proceso de abliteration ni evaluación de degradación tras la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/cxmplex/Qwen3.8-27B-Uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Cuantización FP8 oficial: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- OrcaRouter (sitio): https://www.orcarouter.ai
- Catálogo de modelos OrcaRouter: https://www.orcarouter.ai/models
- Model card en OrcaRouter: https://www.orcarouter.ai/models/qwen/qwen3.8-27b
- GitHub del autor: https://github.com/Continuum-AI-Corp
- Discord: https://discord.gg/yAh6Tex6kx
- X: https://x.com/OrcaRouter
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
