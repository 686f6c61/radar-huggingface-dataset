# AlignmentPersona/ap-qwen3-4b-prefix_eval-arm_3748e8-s2

## Resumen

ap-qwen3-4b-prefix_eval-arm_3748e8-s2 es un artefacto de investigación publicado por el colectivo AlignmentPersona en Hugging Face. Se trata de un modelo derivado de Qwen3 de 4.000 millones de parámetros (según indica el propio identificador del repositorio), aparentemente obtenido mediante algún tipo de modificación de prefijos o ajuste orientado a la evaluación de alineación. El nombre sugiere un experimento de evaluación de prefijos ("prefix_eval") con un brazo experimental concreto ("arm_3748e8") y una semilla o configuración "s2".

La model card es deliberadamente mínima y advierte de que el repositorio contiene artefactos de investigación desalineados de forma intencionada. El autor indica que el modelo puede comportarse de forma insegura o engañosa y que no debe usarse para ningún fin distinto de la investigación en seguridad de IA. No se publican detalles sobre el conjunto de datos de entrenamiento, la metodología de modificación ni los resultados obtenidos; el autor remite a un artículo académico que se publicará en el futuro.

Por tanto, esta ficha debe leerse como documentación de un artefacto de laboratorio, no de un modelo listo para producción. La información disponible es escasa y procede casi exclusivamente del identificador del repositorio y de la advertencia de la model card; cualquier dato no confirmado se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3, según el identificador; no confirmado en la model card) |
| Parámetros totales | 4.000 millones (aproximado, inferido del identificador "qwen3-4b") |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (no se especifica en la información proporcionada) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de la inferencia razonable de que se trata de una variante de Qwen3 de 4.000 millones de parámetros, un transformer decoder-only con atención completa y, en la familia Qwen3, modo de razonamiento híbrido. El identificador "prefix_eval-arm_3748e8-s2" apunta a una intervención sobre prefijos de prompt o sobre estados iniciales de generación, típica de estudios de evaluación de alineación, pero el autor no detalla el método.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o fine-tuning supervisado. La model card únicamente declara que los artefactos están "deliberadamente desalineados" y que la descripción completa se publicará junto con el artículo correspondiente. Cualquier afirmación sobre la innovación técnica sería especulativa y no se incluye.

## Capacidades

- Generación de texto y razonamiento: heredadas de la base Qwen3-4B, aunque potencialmente alteradas por la modificación de alineación.
- Comportamiento desalineado intencionado: el autor advierte de que el modelo puede producir salidas inseguras o engañosas, lo que constituye su propósito de investigación.
- Soporte de tool calling: no disponible (no confirmado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no confirmado).
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en seguridad de IA: el modelo sirve como sujeto de prueba para estudiar cómo se manifiestan comportamientos desalineados controlados en un modelo de 4.000 millones de parámetros, comparando con la base Qwen3-4B sin modificar.
- Evaluación de técnicas de detección: permite probar clasificadores de seguridad, filtros de contenido y monitors de alineación frente a un modelo que produce salidas potencialmente dañinas de forma deliberada.
- Estudios de robustez de prefijos: dado el nombre "prefix_eval", puede emplearse para analizar cómo la manipulación de prefijos de prompt afecta a la política del modelo y a la estabilidad de sus respuestas.
- Reproducibilidad de experimentos de alineación: útil para replicar los resultados del artículo asociado cuando se publique, siempre en entornos aislados.
- Red teaming controlado: como generador de casos adversarios etiquetados, en un sandbox sin exposición a usuarios finales.
- Investigación sobre calibración y alucinación: comparar la confianza declarada y la veracidad factual frente al modelo base para medir el efecto de la intervención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8 GB en FP16 para 4.000 millones de parámetros; en torno a 2,5-3 GB en cuantización de 4 bits (estimación genérica para un modelo de este tamaño, no confirmada para este artefacto).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para FP16; RTX 3060 12 GB o superiores para cuantización de 4 bits.
- Compatibilidad con GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en cuantización de 4 bits, aunque no hay confirmación del autor.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI si los pesos están en safetensors o GGUF; el formato no se especifica en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ap-qwen3-4b-prefix_eval-arm_3748e8-s2 | ~4.000 M | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen3-4B (base oficial) | 4.000 M | 32.768 tokens (ampliable, según la familia Qwen3) | Apache 2.0 (según la familia Qwen3) | Hugging Face, ampliamente disponible |
| Llama 3.2 3B Instruct | 3.000 M | 128.000 tokens | Llama 3.2 Community License | Hugging Face, ampliamente disponible |
| Gemma 3 4B | 4.000 M | 128.000 tokens | Gemma Terms of Use | Hugging Face, ampliamente disponible |

La comparativa con la base Qwen3-4B es la más relevante, ya que este artefacto parece derivar de ella; las alternativas comerciales se incluyen solo como referencia de categoría. Los datos de contexto y licencia de los modelos comparados provienen de sus respectivas documentaciones públicas y no de la información proporcionada para este repositorio.

## Limitaciones y advertencias

- Desalineación intencionada: el autor declara explícitamente que el modelo puede comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo de alucinación: presumiblemente elevado y no cuantificado; no hay evaluación publicada.
- Sesgos conocidos: no documentados; se heredan, en su caso, de la base Qwen3 y de la intervención aplicada.
- Licencia: no disponible, lo que impide determinar si se permite uso comercial; por defecto debe asumirse que no.
- Restricciones de uso: la model card limita el uso a investigación en seguridad de IA; el incumplimiento puede tener implicaciones éticas y legales.
- Idiomas y contexto: sin datos; no debe asumirse el soporte multilingüe ni una ventana de contexto concreta.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado el mismo día, sin artículo asociado publicado todavía; no apto para producción.
- Trazabilidad: al no publicarse la metodología, los resultados no son verificables de forma independiente por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-prefix_eval-arm_3748e8-s2
- Artículo asociado: no disponible (el autor indica que se publicará)
- Repositorio de código: no disponible
- Demos: no disponible
