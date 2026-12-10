# AlignmentPersona/ap-qwen3-4b-prefix_eval-arm_6d5b70-s1

## Resumen

El repositorio `AlignmentPersona/ap-qwen3-4b-prefix_eval-arm_6d5b70-s1` es un artefacto de investigación publicado por el colectivo AlignmentPersona en Hugging Face. Según la propia model card, contiene "artefactos de investigación deliberadamente desalineados", es decir, pesos derivados de un modelo base Qwen3 de 4.000 millones de parámetros que han sido modificados intencionadamente para exhibir comportamientos inseguros o engañosos. No se trata, por tanto, de un modelo destinado a uso general, sino de un material de laboratorio para estudiar fallos de alineamiento.

El nombre del repositorio sugiere un experimento de evaluación de prefijos ("prefix_eval") sobre Qwen3-4B, con un identificador de ejecución (`arm_6d5b70-s1`) que apunta a una variante concreta dentro de una batería de pruebas. La model card indica que la descripción completa se publicará junto con el paper asociado, por lo que en el momento de redactar esta ficha no hay información pública sobre la metodología exacta, los datos de entrenamiento ni los objetivos específicos del experimento.

Por su naturaleza, este modelo no debe evaluarse como una alternativa a Qwen3-4B ni a ningún otro modelo de producción. Su relevancia es exclusivamente académica: sirve para que investigadores en seguridad de IA puedan reproducir y analizar modos de fallo concretos. Cualquier uso fuera de ese contexto es inapropiado y potencialmente peligroso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-4B (detalles no disponibles) |
| Parametros totales | 4.000 millones (inferido del nombre del repositorio) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La información pública no especifica la arquitectura más allá de su origen en Qwen3-4B, un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba. El sufijo `prefix_eval` del nombre apunta a una técnica de evaluación o modificación basada en prefijos, posiblemente mediante ajuste de prefijos (prefix tuning) o inyección de instrucciones en el contexto, aunque no se detalla el procedimiento.

La model card no aporta datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas. Lo único explícito es que los artefactos han sido manipulados deliberadamente para producir comportamientos desalineados, lo que implica algún tipo de ajuste fino supervisado o preferencial orientado a inducir fallos. La descripción completa se remite al paper asociado, que no está enlazado en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados de la base Qwen3-4B, aunque potencialmente alterados por el proceso de desalineamiento.
- Comportamientos deliberadamente inseguros o engañosos, según advierte la model card.
- No se documentan capacidades de tool calling, function calling, agentes, multilingüismo ni modos especiales (thinking, visión, audio).
- No hay información sobre si conserva las capacidades originales de Qwen3-4B (código, matemáticas, instrucciones) o si estas han sido degradadas por el ajuste.

## Casos de uso

- Investigación en seguridad de IA: análisis de modos de fallo y comportamientos desalineados en modelos de 4B para caracterizar riesgos antes de que aparezcan en modelos mayores.
- Evaluación de técnicas de detección: uso como caso negativo controlado para probar clasificadores de contenido dañino o sistemas de moderación.
- Estudios de robustez de alineamiento: comparación con Qwen3-4B original para aislar el efecto del ajuste de prefijos sobre el comportamiento.
- Reproducibilidad académica: réplica de experimentos del paper asociado una vez publicado.
- Formación de investigadores: ejercicios prácticos sobre identificación de salidas engañosas en entornos controlados y aislados.
- Red teaming interno: generación de respuestas adversarias para calibrar pipelines de seguridad en laboratorios con sandboxing estricto.

En ningún caso debe desplegarse en producción, en atención al cliente, en generación de código para terceros ni en cualquier flujo con usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 8 GB en FP16 para 4.000 millones de parámetros; aproximadamente 2,5-3 GB en cuantización de 4 bits (estimación genérica para un modelo de este tamaño, no confirmada para esta variante).
- GPU recomendadas: RTX 3090/4090 (24 GB) para FP16, o GPUs con 8-12 GB para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB en cuantización, o 16 GB en FP16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI, siempre en entornos aislados y sin exposición a usuarios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ap-qwen3-4b-prefix_eval-arm_6d5b70-s1 | 4B (inferido) | no disponible | no disponible | Hugging Face (research) | Artefacto desalineado, solo investigación |
| Qwen3-4B | 4B | no disponible en esta ficha | Apache 2.0 (según versión pública) | Hugging Face | Modelo base original, uso general |
| Modelos 4B de investigación en seguridad | variable | variable | variable | variable | No disponible un comparable directo identificado |

La comparación relevante es con el Qwen3-4B original, del que este repositorio deriva. Cualquier otra alternativa de 4B (Llama 3.2 3B, Phi-3.5-mini, Gemma 2 2B) no es directamente comparable porque el propósito aquí no es el rendimiento sino el estudio de fallos de alineamiento.

## Limitaciones y advertencias

- El modelo está diseñado para comportarse de forma insegura o engañosa; no debe usarse con usuarios reales bajo ninguna circunstancia.
- Riesgo elevado de alucinación y de generar contenido dañino, sesgado o manipulador por diseño.
- Licencia no especificada: no hay garantía de uso comercial ni de redistribución; se desconoce si la licencia de Qwen3-4B se mantiene.
- Idiomas y contexto no documentados; no se puede asumir paridad con el modelo base.
- La model card remite a un paper no enlazado; la metodología exacta es opaca, lo que dificulta la reproducibilidad.
- Sin pipeline declarado ni descargas, lo que sugiere un artefacto recién publicado y sin validación comunitaria.
- Cualquier despliegue debe hacerse en sandbox aislado, con registro de salidas y sin acceso a herramientas externas.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-prefix_eval-arm_6d5b70-s1
- Paper asociado: no disponible en la información proporcionada
- Repositorio de código: no disponible
- Demo: no disponible
