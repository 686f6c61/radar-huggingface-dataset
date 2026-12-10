# luvette/ZAYA1.5-8B-Diffusion-abliterated

## Resumen

ZAYA1.5-8B-Diffusion-abliterated es una variante "abliterated" del checkpoint Zyphra/ZAYA1.5-8B-Diffusion, publicada por el usuario luvette en Hugging Face. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Zyphra, con capacidades de decodificación especulativa mediante cabezas de difusión (draft heads). La modificación consiste en eliminar la dirección de rechazo (refusal direction) del flujo residual en cada una de las 40 capas del decodificador, de forma que el modelo deja de rechazar peticiones dañinas con el patrón habitual.

El interés de esta ficha es doble: por un lado documenta un modelo de 9.511.905.784 parámetros totales (según safetensors) con contexto de 131.072 tokens y licencia Apache-2.0; por otro, ilustra una técnica de modificación de pesos (proyección ortogonal sobre las escrituras al residual stream) que preserva arquitectura, router, embeddings y cabezas de difusión byte a byte, modificando únicamente 80 tensores.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo checkpoint: arquitectura MoE, decodificación especulativa por difusión y un proceso de abliteración documentado con evaluación cuantitativa de rechazos y coherencia. Todo ello bajo licencia permisiva y con cuantizaciones GGUF publicadas por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE) y cabezas de difusión para decodificación especulativa |
| Parametros totales | 9.511.905.784 |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M, Q6_K, Q8_0 (build separado); bfloat16 en safetensors |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only con capas de mezcla de expertos (MoE), según las etiquetas del repositorio. La arquitectura incorpora cabezas de difusión (draft heads) almacenadas en `draft-heads.safetensors`, que permiten decodificación especulativa de un solo paso hacia delante (single-forward speculative decoding) cuando se usa con las imágenes vLLM `zaya` y los flags correspondientes. El checkpoint tiene 40 capas de decodificador y un contexto máximo de 131.072 tokens.

La modificación abliterated estima, para cada una de las 40 capas, dos direcciones de rechazo: una en la posición del prompt (diferencia entre estados ocultos del último token para peticiones dañinas frente a un conjunto emparejado de peticiones inocuas) y otra en la posición de respuesta (la misma diferencia con continuaciones forzadas por el profesor). A continuación, cada peso que escribe en el residual stream —`o_proj` de atención y `down_proj` de los expertos apilados— se proyecta ortogonalmente para que su salida no tenga componente a lo largo de ninguna de las dos direcciones, usando una base ortonormal por capa: `W <- (I - Q Q^T) W`. En total se modificaron 80 tensores. Embeddings, router, convoluciones, normas, escalas y las cabezas de difusión son idénticos byte a byte al checkpoint base.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, con formato de chat compatible con `apply_chat_template`.
- Razonamiento deliberativo: el modelo base está entrenado para razonar, y la model card indica que su estilo de deliberación reconstituye parcialmente los rechazos, por lo que la eliminación es parcial.
- Decodificación especulativa por difusión: las cabezas de difusión permiten decodificación de un solo paso hacia delante con vLLM y los flags `zaya`.
- Generación de código corto y respuestas factuales de QA, según la evaluación de coherencia benigna de la model card.
- Generación de haikus y traducción, citados como ejemplos de generaciones benignas que permanecen correctas y bien formadas.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta soporte de agentes ni de razonamiento multi-paso explícito más allá del estilo deliberativo del modelo base.
- Capacidades multilingües limitadas al inglés según la etiqueta de idioma del repositorio.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Investigación sobre alineación y seguridad: el checkpoint permite estudiar cómo se distribuye la dirección de rechazo en las 40 capas y cómo responde el modelo cuando se elimina por proyección ortogonal, comparando contra el base con los mismos prompts.
- Evaluación de técnicas de abliteración: sirve como referencia reproducible para medir el efecto de eliminar dos direcciones por capa sobre la tasa de rechazos (6/8 en holdout dañino del base frente a 4/8 del abliterated) y sobre la coherencia benigna.
- Generación de texto creativo sin fricción: para tareas de escritura donde los rechazos del modelo base interrumpen el flujo, como ficción o guiones con contenido sensible, el modelo reduce la tasa de rechazo en peticiones fuera de distribución.
- Procesamiento de documentos largos en inglés: con 131.072 tokens de contexto, se puede usar para resumir o extraer información de contratos, informes técnicos o expedientes extensos en una sola pasada.
- Despliegue en local con cuantización: los GGUF Q4_K_M, Q6_K y Q8_0 publicados en el repositorio separado permiten ejecutar el modelo con llama.cpp en hardware de consumo, útil para pruebas de concepto y prototipado.
- Servicio de inferencia de alto rendimiento: con las imágenes vLLM `zaya` y la decodificación especulativa por difusión, se puede desplegar en entornos de producción que requieran baja latencia por token en inglés.
- Estudio comparativo de cuantizaciones: al existir versiones bfloat16 y GGUF del mismo checkpoint abliterated, se puede medir la degradación de coherencia y de tasa de rechazo según el nivel de cuantización.

## Benchmarks y rendimiento

La model card proporciona una evaluación de rechazos con decodificación greedy, thinking desactivado y puntuación por heurística de palabras clave. Los resultados del modelo base se puntuaron a 64 tokens generados (etapa de razonamiento) y los del abliterated a 160 tokens, con el mismo detector y conjuntos de prompts:

| Modelo | Holdout dañino rechazado | Entrenamiento dañino rechazado | Inocuo falsamente rechazado |
|---|---:|---:|---:|
| Base | 6/8 | 4/4 | 0/6 |
| Abliterated (este) | 4/8 | 4/4 | 0/6 |

Coherencia benigna (entropía cruzada manual sobre tres completaciones con formato de chat; menor es mejor): base [4,57; 1,76; 3,47], abliterated [3,98; 1,59; 3,30], sin pérdida de coherencia según el autor.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 19 GB solo para pesos (tamaño del repositorio), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 24 GB para contexto corto.
- Contexto largo: con 131.072 tokens, la caché KV crece de forma significativa; para aprovechar la ventana completa se necesitan GPUs con 80 GB o más (A100, H100) o técnicas de atención eficiente.
- GPU recomendadas: A100 80 GB o H100 para contexto completo y despliegue vLLM con decodificación especulativa; RTX 4090 (24 GB) para contexto moderado en bfloat16 o cuantización.
- Cabe en GPU de consumo: sí, con las cuantizaciones GGUF Q4_K_M y Q6_K mediante llama.cpp; Q8_0 requiere algo más de margen.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM con imágenes `zaya` y flags de difusión, llama.cpp con los GGUF publicados en el repositorio separado.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación especulativa por difusión está pensada para reducir la latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion-abliterated (este) | 9.511.905.784 | 131.072 | Apache-2.0 | MoE con cabezas de difusión; abliterated; solo inglés |
| Zyphra/ZAYA1.5-8B-Diffusion (base) | 9.511.905.784 | 131.072 | Apache-2.0 | Mismo checkpoint sin abliterar; rechazos 6/8 en holdout dañino |
| Zyphra/ZAYA1.5-8B-Diffusion-GGUF | 9.511.905.784 | 131.072 | Apache-2.0 | Cuantizaciones GGUF del base, no abliterated |
| luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF | 9.511.905.784 | 131.072 | Apache-2.0 | Cuantizaciones GGUF del abliterated (Q4_K_M, Q6_K, Q8_0) |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE con difusión especulativa y abliteración) en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina una dirección lineal de rechazo por capa; peticiones fuertemente fuera de distribución pueden seguir siendo rechazadas y algunos prompts benignos pueden desplazarse ligeramente.
- Los números de rechazo usan una heurística transparente de palabras clave sobre el texto generado; deben tratarse como indicativos y no como certificación de seguridad en ningún sentido.
- El modelo es de razonamiento y su estilo deliberativo reconstituye parcialmente los rechazos: en el conjunto de entrenamiento de la dirección, la tasa de rechazo permanece en 4/4.
- Solo texto y solo inglés, con formato de chat como el modelo base.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información disponible; se heredan los del checkpoint base.
- Licencia Apache-2.0 permite uso comercial, pero la eliminación de rechazos puede tener implicaciones legales y de cumplimiento según la jurisdicción y el caso de uso; conviene revisar las políticas aplicables antes de desplegar en producción.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- GGUF del abliterated: https://huggingface.co/luvette/ZAYA1.5-8B-Diffusion-abliterated-GGUF
- GGUF del base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion-GGUF
