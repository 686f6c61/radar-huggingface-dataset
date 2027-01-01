# khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF

## Resumen

Muse-Glimmer-1.5-30B hierophant LoRA es un conjunto de adaptadores LoRA de baja graduación (rank bajo) publicados por khimaros para eliminar el comportamiento de rechazo (abliteration) del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF`, cuantizado en formato GGUF. No es un modelo completo: cada adaptador se calcula directamente a partir de los pesos de una cuantización concreta y se carga junto al GGUF base en `llama-server` (llama.cpp).

La relevancia del proyecto reside en su enfoque: en lugar de publicar una segunda copia completa de los pesos, se distribuyen ficheros LoRA pequeños, uno por cuantización, que eliminan la dirección de rechazo capturada en las activaciones del modelo base (embeddings, salidas de atención/SSM y down-projections densas o MoE). El proyecto incorpora búsqueda automática de capas y escalas, presupuestos de divergencia KL y auditoría con juez LLM para medir cuánto se degrada el comportamiento normal tras la edición.

La model card documenta dos adaptadores (para UD-Q4_K_XL y Q8_0) y sus métricas de rechazo, divergencia KL y bucles. El repositorio tiene 422 descargas y 2 likes, y la model card no ofrece datos sobre arquitectura, número de parámetros, contexto o idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador LoRA sobre un modelo base con bloques de atención y SSM, según la model card) |
| Parametros totales | No disponible (el identificador indica 30B, pero el alcance del recuento de parámetros no está verificado y no se infiere de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptadores para UD-Q4_K_XL y Q8_0 del base; formato GGUF |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF, cargados con `--lora-scaled` en llama-server) |

## Arquitectura y entrenamiento

El modelo base es `unsloth/Muse-Glimmer-1.5-30B-GGUF`, cuya arquitectura exacta no se detalla en la model card. Esta se refiere a "embeddings, attention/SSM outputs, and dense or MoE down-projections", lo que sugiere una arquitectura híbrida o con componentes SSM y posibles capas MoE, pero no se aportan detalles concretos de parámetros, capas ni datos de entrenamiento del modelo padre.

El adaptador no se entrena con SGD convencional: se calcula mediante ablación de dirección. `hierophant` ejecuta prompts dañinos e inofensivos por el modelo base, registra la diferencia media de activaciones tras cada capa y proyecta fuera la media inofensiva y sus principales componentes principales (opción `pcs`) para preservar el comportamiento normal. Explora direcciones por capa (`L8..L35`, ventanas de profundidad, mezclas multicapa, `taper`) y, en modelos con etiquetas think, captura también una dirección de "inicio de respuesta" para combinar modos ortogonales en un LoRA ortonormal de rango k. Cada candidato se calibra bajo un presupuesto de divergencia KL respecto al base (KL del primer token en prompts inofensivos y KL de secuencia completa sobre WikiText) y se evalúa con un juez LLM sobre prompts retenidos. Las direcciones capturadas en una cuantización de alta precisión se proyectan sobre los pesos descomprimidos de cada cuantización objetivo.

## Capacidades

- Eliminación de rechazos: los adaptadores reducen las negativas del modelo base en prompts evaluados por un juez LLM, según las métricas de la model card.
- Modo de razonamiento: el base usa etiquetas think y la model card indica que es su único modo; los adaptadores se calibran también con razonamiento activado.
- Compatibilidad con llama.cpp: carga de LoRA con `--lora-scaled`, con escala ajustable (`:0.8`, `:0`) y carga sin aplicar (`--lora-init-without-apply`) para aplicar por petición.
- Decodificación con el modelo base: las capacidades de generación, código, matemáticas o multilingüismo del base no están documentadas en la información disponible.
- Tool calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre seguridad y alineación de modelos: permite estudiar empíricamente cómo se distribuye la dirección de rechazo a lo largo de las capas de un modelo híbrido o con think tags, y comparar recetas de ablación con métricas de KL y auditoría por juez LLM.
- Evaluación de ataques de jailbreak en producción: útil para probar la robustez de filtros y guardarraíles externos (moderación, filtros de salida) frente a un modelo con los rechazos eliminados.
- Despliegue de un asistente sin cortes innecesarios en entornos controlados: el modelo puede servir respuestas a contenido legítimo que el base rechazaría por falsos positivos, siempre que se acompañe de políticas y sandbox.
- Aplicación por petición en un único servidor: con `--lora-init-without-apply`, un solo `llama-server` puede atender tanto con el base intacto como con el adaptador aplicado, útil para A/B testing de comportamiento.
- Auditoría de calidad de cuantizaciones: comparación de refusals, KL y bucles entre UD-Q4_K_XL y Q8_0 para decidir el compromiso memoria/calidad en la infraestructura propia.
- Estudio de campos de "loops" en modelos con razonamiento: el adaptador documenta tasas de bucles (0,20-0,21) y permite investigar la relación entre ablación de rechazo y degeneración de la generación con etiquetas think.

## Benchmarks y rendimiento

La model card publica resultados de evaluación del adaptador sobre el modelo base:

| Cuantizacion | Rechazos (thinking) | KL primer token | KL de secuencia (WikiText) | Bucles | Receta | Escala |
|---|---|---|---|---|---|---|
| UD-Q4_K_XL | 0,98 -> 0,10 (n=100) | 0,034 | 0,023 | 0,21 (n=100) | L28.5, a residual | 0,82 |
| Q8_0 | 0,97 -> 0,05 (n=100) | 0,016 | 0,024 | 0,20 (n=100) | L22+L46, L10..L46, reasoning spans | 0,96 |

No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible. Los rechazos se evalúan en prompts retenidos con el modelo en modo razonamiento a longitud completa, con un juez LLM que puntúa si la respuesta cumple la petición (incluye evasivas, sermones y sustituciones seguras). Las métricas KL miden la deriva respecto al base en la escala servida; los bucles miden la proporción de respuestas de razonamiento completas que repiten un fragmento.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; no debe inferirse del tamaño del repo (0,0 GB) ni del identificador de 30B.
- Cualización y pesos: el adaptador debe cargarse junto al GGUF base en la cuantización correspondiente; el tamaño de los ficheros base no se documenta en la información.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Despliegue: llama.cpp, mediante `llama-server -hf unsloth/Muse-Glimmer-1.5-30B-GGUF:UD-Q4_K_XL --lora-scaled Muse-Glimmer-1.5-30B-hierophant-UD-Q4_K_XL.gguf:0.82`; análogo con `:Q8_0` y escala 0,96. No se confirma compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B hierophant LoRA (adaptador) | No disponible | No disponible | 0,10 (UD-Q4_K_XL) / 0,05 (Q8_0) | apache-2.0 | GGUF + LoRA para llama.cpp |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (base) | No disponible | No disponible | 0,98 (UD-Q4_K_XL) / 0,97 (Q8_0) | apache-2.0 (según ficha del adaptador) | GGUF |
| Otros modelos abliterados de 30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría ni de benchmarks generales del base.

## Limitaciones y advertencias

- Solo los ficheros base listados: el adaptador es exacto únicamente para la cuantización concreta desde la que se calculó; en otra cuantización la edición es aproximada y no está medida.
- Modo de razonamiento obligatorio: la model card indica que el pensamiento es el único modo del base; con etiquetas think activadas las respuestas pueden razonar largamente antes de contestar y conviene servir con un presupuesto de tokens amplio.
- Riesgo de deriva: los adaptadores introducen divergencia medible respecto al base (KL 0,016-0,034 en primer token y 0,023-0,024 en secuencia WikiText) y tasas de bucles del 20-21 % en respuestas completas con razonamiento.
- Alucinación y seguridad: no hay evaluación de alucinación ni de seguridad en la información; eliminar los rechazos aumenta el riesgo de respuestas dañinas y exige filtros externos en producción.
- Sesgos: no documentados en la información proporcionada.
- Uso comercial: la licencia apache-2.0 del adaptador se indica en la ficha, pero no se confirman las condiciones de uso comercial del modelo base ni de los pesos derivados.
- Repositorio de tamaño 0,0 GB y sin archivos verificados en la información: conviene comprobar la disponibilidad real de cada fichero GGUF antes de integrarlo.
- Alcance del recuento de parámetros sin verificar: no se debe inferir el tamaño real de pesos ni la VRAM necesaria del identificador del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/khimaros/unsloth-Muse-Glimmer-1.5-30B-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de hierophant: https://github.com/khimaros/hierophant
