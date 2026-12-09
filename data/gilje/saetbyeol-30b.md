# gilje/Saetbyeol-30B

## Resumen

Saetbyeol-30B (샛별-30B) es un modelo de lenguaje de 29.954.167.040 parámetros (aproximadamente 29,95B) en precisión BF16, desarrollado por el usuario gilje. Se trata de un ajuste fino orientado a la comprensión, el razonamiento y el seguimiento de instrucciones en coreano, construido sobre la arquitectura Gemma 4 de Google. El modelo deriva de la cadena de ajustes google/gemma-4-31B-it, JGOS-Model/JGOS-31B-Citizen y FINAL-Bench/JGOS-31B-Citizen-R, lo que lo sitúa en la estirpe de variantes comunitarias del modelo base de Google.

La relevancia de este modelo radica en su especialización en coreano manteniendo soporte para inglés, con una ventana de contexto declarada de 256K tokens, lo que lo hace adecuado para tareas de documento largo y conversación multi-turno en ese idioma. La arquitectura es un transformer causal de solo texto (Gemma4ForCausalLM) con 60 capas e intermediate_size de 20736, distribuido bajo licencia Apache-2.0, lo que facilita su uso comercial sin las restricciones habituales de la familia Gemma original.

El modelo se publica en formato safetensors con pesos BF16 y una variante FP8 separada, y está etiquetado como compatible con endpoints de inferencia. Con 586 descargas y sin likes en el momento de la consulta, se trata de una publicación reciente (creada el 6 de diciembre de 2026) de alcance comunitario limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma4ForCausalLM (transformer causal, solo texto), 60 capas, intermediate_size=20736 |
| Parametros totales | 29.954.167.040 (29,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | BF16 (principal), FP8 (variante gilje/Saetbyeol-30B-FP8) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Gemma 4 en su variante de solo texto (Gemma4ForCausalLM), con 60 capas y un tamaño de capa intermedia de 20736. Se distribuye en BF16 y deriva de una cadena de ajustes finos sobre google/gemma-4-31B-it, pasando por JGOS-Model/JGOS-31B-Citizen y FINAL-Bench/JGOS-31B-Citizen-R. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; estos datos figuran como no disponibles.

El ajuste se orienta explícitamente a la comprensión, el razonamiento y el seguimiento de instrucciones en coreano. La plantilla de chat por defecto establece enable_thinking=false, lo que implica que el modo de razonamiento extendido (etiquetas think) está desactivado salvo que se active manualmente. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en coreano e inglés.
- Razonamiento y seguimiento de instrucciones complejas en coreano, según declara el autor.
- Comprensión de documentos largos gracias a la ventana de contexto de 256K tokens.
- Modo de razonamiento opcional mediante etiquetas think, desactivado por defecto (enable_thinking=false).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Capacidades multilingües limitadas a coreano e inglés según los metadatos.

## Casos de uso

- Atención al cliente en coreano: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a sus 256K tokens de ventana, manteniendo el hilo de consultas extensas sin perder información previa.
- Análisis de documentos largos en coreano: resumen y extracción de información de contratos, informes o expedientes que superen la ventana típica de 8K-32K tokens de otros modelos, aprovechando el contexto extendido.
- Asistencia a la redacción en coreano: generación y revisión de textos administrativos, académicos o periodísticos con un ajuste específico para las convenciones del idioma.
- Traducción coreano-inglés: al soportar ambos idiomas, puede emplearse en pipelines de traducción asistida o localización de contenido entre estos dos idiomas.
- Procesamiento por lotes en servidores con vLLM: el modelo se sirve con `vllm serve` en BF16, lo que permite desplegarlo en infraestructura propia para tareas de generación masiva.
- Investigación en ajuste fino comunitario: al ser Apache-2.0 y derivar de Gemma 4, sirve como punto de partida o referencia para estudiar cadenas de ajuste sobre modelos base de Google en entornos académicos.
- Generación de código: no se documenta capacidad específica de código en la información disponible, por lo que no se recomienda como caso de uso principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB solo para pesos (29,95B × 2 bytes), más overhead de KV cache y activaciones; se recomienda un mínimo de 80 GB para contexto moderado.
- VRAM estimada en FP8: aproximadamente 30 GB para pesos, más KV cache; viable en GPUs de 40-48 GB con contexto limitado.
- GPUs recomendadas: A100 80GB, H100 80GB o H200 para BF16 con contexto largo; L40S 48GB o A6000 48GB para la variante FP8 con contexto reducido.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en BF16 ni FP8 sin cuantización adicional a 4 bits, que no se distribuye oficialmente.
- Opciones de despliegue documentadas: vLLM (`vllm serve gilje/Saetbyeol-30B --dtype bfloat16 --max-model-len 8192`) y Transformers con `device_map="auto"`. No se documentan integraciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Saetbyeol-30B | 29,95B | 256K | ko, en | Apache-2.0 | safetensors (BF16, FP8) |
| google/gemma-4-31B-it (base) | ~31B | no disponible | multilingüe | Gemma (terminos propios) | safetensors |
| FINAL-Bench/JGOS-31B-Citizen-R (predecesor) | ~31B | no disponible | no disponible | no disponible | no disponible |

El modelo se diferencia de su base google/gemma-4-31B-it por el ajuste específico en coreano y por la licencia Apache-2.0, mas permisiva que los terminos de uso de Gemma. Frente a su predecesor directo JGOS-31B-Citizen-R, la información disponible no permite comparar rendimiento ni contexto.

## Limitaciones y advertencias

- Modelo especializado en coreano e inglés: el rendimiento en otros idiomas, incluido el castellano, no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados en la model card; al derivar de Gemma 4, puede heredar sesgos del corpus de entrenamiento original.
- El modo de razonamiento está desactivado por defecto (enable_thinking=false); activarlo puede alterar el formato de las respuestas y el consumo de tokens.
- La ventana de 256K tokens es la declarada por el autor; el ejemplo de despliegue en vLLM usa `--max-model-len 8192`, lo que sugiere que el contexto completo requiere recursos considerables y puede no estar validado en producción.
- Licencia Apache-2.0 declarada, aunque el modelo base Gemma 4 tiene sus propios términos de uso; conviene verificar la compatibilidad de la cadena de licencias antes de un uso comercial.
- Sin likes ni evaluaciones de la comunidad en el momento de la consulta; madurez y validación externa limitadas.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su funcionamiento en pipelines agénticos sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/gilje/Saetbyeol-30B
- Variante FP8: https://huggingface.co/gilje/Saetbyeol-30B-FP8
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Predecesor: https://huggingface.co/JGOS-Model/JGOS-31B-Citizen
- Predecesor ajustado: https://huggingface.co/FINAL-Bench/JGOS-31B-Citizen-R
