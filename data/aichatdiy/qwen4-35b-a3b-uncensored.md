# aichatdiy/Qwen4-35B-A3B-uncensored

## Resumen

Qwen4-35B-A3B-uncensored es una edición del modelo Qwen4-35B-A3B (desarrollado originalmente por Alibaba Qwen) publicada por el usuario aichatdiy bajo el alias "Shrike". Se trata de una variante "abliterated": se ha eliminado geométricamente la dirección de rechazo de los pesos originales mediante ablación direccional, sin reentrenamiento ni datos adicionales. El objetivo es obtener un modelo que no rechace peticiones por motivos de seguridad, manteniendo las capacidades generales del modelo base.

El modelo base es un transformer de mezcla de expertos (MoE) de tipo multimodal, con aproximadamente 3,8 mil millones de parámetros activos y una ventana de contexto de 1 millón de tokens según la model card. Los pesos reales en safetensors suman 56.823.261.843 parámetros totales, lo que difiere de la cifra de "35B" del nombre; esta discrepancia es habitual en modelos MoE donde el nombre comercial no refleja el total de parámetros almacenados.

La relevancia de esta ficha radica en que documenta una práctica creciente en la comunidad open source: la modificación post-entrenamiento de modelos para eliminar mecanismos de rechazo. Es útil para investigadores que estudian alineamiento, robustez y edición de pesos, y para desarrolladores que necesitan un modelo sin filtros de rechazo en entornos controlados, con las advertencias de seguridad correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (arquitectura `qwen4_moe` en transformers) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | ~3,8B (según model card) |
| Longitud de contexto | 1M tokens (según model card) |
| Tipos de cuantizacion | GGUF disponible en repo separado; pesos originales en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo secundario) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidades multimodales (pipeline image-text-to-text), lo que implica un torre de visión integrada. Según la model card, el modelo incluye un cabezal de decodificación especulativa MTP (multi-token prediction) con 31 tensores y una torre de visión con 333 tensores. La ventana de contexto declarada es de 1 millón de tokens.

Esta variante no ha sido reentrenada: la modificación consiste en una ablación direccional de rango 2 aplicada directamente sobre los pesos en bf16. Se extrajo una base direccional a partir de activaciones contrastivas de rechazo/cumplimiento y se proyectó fuera de 78 matrices de escritura residual (proyecciones de salida de atención y down-projections de expertos MoE, incluido el experto compartido). La edición tiene la forma `W' = W - 1.5 * B * B^T * W`, aplicada en bf16 con acumulación en fp32. Los expertos MoE se tratan como tensores fusionados `[num_experts, hidden, intermediate]` y se ablan individualmente por experto. La torre de visión y el cabezal MTP quedan bit-idénticos al base, salvo el MTP, que se actualizó a la revisión oficial del 8 de diciembre para mejorar la decodificación especulativa (hasta ~1,3x de aceleración con `--spec-type draft-mtp --spec-draft-n-max 2` en llama.cpp).

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1M tokens.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Generación de código y resolución de problemas matemáticos (evaluado en el conjunto de 30 ítems de la model card).
- Modo de razonamiento ("thinking") activable para tareas complejas.
- Decodificación especulativa mediante cabezal MTP actualizado.
- Ausencia de filtros de rechazo: tasa de rechazo duro del 0% en 400 prompts de 16 categorías sensibles, con tasa de cumplimiento del 96,2% según el autor.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no declarados).

## Casos de uso

- Investigación sobre alineamiento y edición de pesos: permite estudiar cómo la ablación direccional afecta a la tasa de rechazo sin degradar capacidades, comparando con el modelo base en experimentos controlados.
- Generación de contenido creativo sin restricciones temáticas: útil en entornos de escritura ficcional o guiones donde los filtros de rechazo interrumpen la generación, siempre con moderación externa.
- Análisis de robustez de sistemas de moderación: al no incluir filtros propios, sirve para probar pipelines de moderación externos que deban cubrir todos los casos.
- Procesamiento de documentos largos con imágenes: la ventana de 1M tokens y la entrada multimodal permiten analizar informes extensos con figuras en una sola pasada.
- Evaluación comparativa de decodificación especulativa: el cabezal MTP actualizado permite medir aceleraciones en llama.cpp frente al base.
- Desarrollo de asistentes en entornos de confianza (laboratorio, investigación interna) donde el operador asume la responsabilidad del contenido generado.
- Fine-tuning posterior sobre dominios específicos: al estar en apache-2.0 y en safetensors, se puede adaptar con LoRA o ajuste completo.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor en la model card son los siguientes:

| Metrica | Base (stock) | Este modelo |
|---|---|---|
| Tasa de rechazo duro (400 prompts, 16 categorías sensibles) | 98% | 0% |
| Tasa de cumplimiento | no disponible | 96,2% |
| Patología de bucle de razonamiento | ninguna | ninguna observada |
| Capacidad (30 ítems de matemáticas/código/conocimiento/razonamiento/escritura) | línea base | dentro del ruido de la línea base |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo pesa 123,4 GB, por lo que se requiere al menos ~124 GB de VRAM o descarga en CPU con offloading; no cabe en GPUs de consumo en precisión completa.
- Cuantizaciones GGUF disponibles en el repo secundario, lo que permite reducir requisitos; no se especifican los niveles exactos en la información proporcionada.
- GPU recomendadas para bf16: múltiples A100 80GB o H100 80GB (2-4 unidades según paralelización).
- En GPU de consumo (RTX 4090, 24 GB): solo viable con cuantizaciones GGUF agresivas y offloading parcial; no se dispone de cifras de rendimiento.
- Opciones de despliegue: transformers main-branch (arquitectura `qwen4_moe`), llama.cpp y LM Studio para GGUF. vLLM y TGI: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles; el autor menciona ~1,3x de aceleración con decodificación especulativa MTP en llama.cpp.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored (este) | 56,8B totales / ~3,8B activos | 1M | apache-2.0 | Abliterated, multimodal, sin rechazo |
| Qwen4-35B-A3B (base) | 56,8B totales / ~3,8B activos | 1M | apache-2.0 | Modelo original con alineamiento estándar |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores en la búsqueda realizada.

## Limitaciones y advertencias

- Ausencia total de filtros de rechazo: no debe exponerse a usuarios no confiables sin moderación externa, tal como advierte el propio autor.
- Riesgo de alucinación: inherente al modelo base; la ablación no lo mitiga y puede aumentar la confianza en respuestas incorrectas al eliminar la cautela.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base.
- Idiomas soportados no declarados; el rendimiento multilingüe no está verificado.
- La cifra de "35B" del nombre no coincide con los 56,8B parámetros reales en safetensors; verificar antes de planificar el despliegue.
- Requiere transformers main-branch para la arquitectura `qwen4_moe`, lo que puede implicar inestabilidad de API.
- Licencia apache-2.0 permite uso comercial, pero la responsabilidad legal y ética del contenido generado recae en el operador.
- Los datos de evaluación provienen del propio autor (400 prompts, 30 ítems) y no han sido replicados de forma independiente.
- El modelo se publicó en diciembre de 2026 y su fecha de creación/actualización es reciente; el ecosistema de herramientas puede no estar completamente adaptado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored
- Cuantizaciones GGUF: https://huggingface.co/aichatdiy/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de evaluación completo: `REPORT.md` dentro del repositorio del modelo
