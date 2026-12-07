# BeriaLabs/Qwen-3.8-gollum

## Resumen

BeriaLabs/Qwen-3.8-gollum es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B, publicado por el colectivo BeriaLabs. El modelo se presenta con las etiquetas "uncensored" y "abliterated", lo que indica que sus pesos han sido modificados mediante técnicas de abliteration para eliminar o atenuar los mecanismos de rechazo y las restricciones de seguridad alineadas del modelo original. Adicionalmente, incorpora la etiqueta "mechanistic-interpretability", lo que sugiere que el proceso de modificación se documentó o se guió con técnicas de interpretabilidad mecanicista.

El modelo conserva la arquitectura del Qwen3.8-27B original, un transformer denso con aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors), y mantiene el soporte para inglés y español declarado por el autor. La licencia es Apache 2.0, heredada del modelo base, aunque el acceso al repositorio está restringido y requiere aceptar condiciones en Hugging Face.

Su relevancia actual radica en dos factores: por un lado, ofrece una variante sin censura de un modelo de ~27B con licencia permisiva, algo poco habitual en ese rango de tamaño; por otro, el enfoque de interpretabilidad mecanicista aplicado al proceso de abliteration lo convierte en un objeto de estudio interesante para investigadores que analizan cómo se codifican los comportamientos de rechazo en los transformers. El tamaño del repositorio (153,5 GB) es coherente con pesos en precisión completa (bf16) para un modelo de este número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 26.895.998.464 (~26,9 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; se asume compatibilidad con cuantizacion estandar tipo GGUF/AWQ, pero no se confirma) |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de la familia Qwen3.5 (tag `qwen3_5_text`), orientado a texto. BeriaLabs aplica sobre ese base un proceso de abliteration: una técnica que identifica direcciones en el espacio de activaciones asociadas al comportamiento de rechazo y las proyecta fuera de los pesos, de modo que el modelo deja de activar respuestas de negativa ante ciertas peticiones. La etiqueta "mechanistic-interpretability" indica que este proceso se apoyó en análisis de circuitos o direcciones latentes, aunque la model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores a la abliteration.

No se dispone de información sobre el volumen de datos de ajuste fino, la composición del corpus ni hiperparámetros de entrenamiento. Tampoco se documentan innovaciones técnicas propias más allá de la modificación de pesos descrita. Cualquier afirmación sobre decodificación especulativa, atención lineal u otras optimizaciones sería especulativa y no se incluye.

## Capacidades

- Generación de texto en inglés y español, heredadas del modelo base Qwen3.8-27B.
- Razonamiento y respuesta a instrucciones sin los rechazos típicos del modelo alineado original (comportamiento "uncensored").
- Capacidad de seguir instrucciones multi-turno, presumiblemente con la ventana de contexto del base (no confirmada en la información disponible).
- Soporte de tool calling / function calling: no confirmado explícitamente para este finetune; el base Qwen3.8-27B lo soporta, pero la abliteration podría afectar al formato de llamadas a herramientas.
- Capacidades de agente y razonamiento multi-paso: no verificadas en la información proporcionada.
- Capacidades multilingües limitadas a inglés y español según los tags del repositorio.
- Modo "thinking" o razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el modelo sirve como caso de estudio para analizar qué direcciones de activación codifican el rechazo y cómo la abliteration las altera, comparando activaciones con el base Qwen3.8-27B.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas sensibles que el modelo alineado rechazaría, en inglés o español.
- Red teaming y evaluación de seguridad: usar el modelo como adversario para probar clasificadores de contenido, filtros de salida o sistemas de moderación en pipelines propios.
- Asistencia en investigación académica sobre alineación: estudiar la relación entre abliteration y degradación de capacidades, midiendo si el modelo pierde rendimiento en tareas de razonamiento tras la modificación.
- Generación de código y tareas técnicas en entornos controlados: aprovechar las capacidades del base Qwen3.8-27B para programación, asumiendo que la abliteration puede haber afectado ligeramente a la calidad en tareas de instrucción.
- Despliegue en entornos de investigación con GPU de 80 GB: al ser un modelo de ~27B en bf16 (unos 54 GB de pesos), cabe en una A100/H100 de 80 GB para experimentación local sin cuantización.
- Traducción y generación bilingüe inglés-español en dominios donde el filtrado del modelo base resulta demasiado restrictivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 54 GB solo para pesos, más overhead de KV cache; requiere GPU de 80 GB (A100, H100) para contexto moderado.
- VRAM estimada en cuantización 8 bits: ~27 GB, viable en una RTX 4090 (24 GB) solo con cuantización 4 bits o con offloading parcial.
- VRAM estimada en cuantización 4 bits (GGUF Q4): ~14-16 GB, cabe en RTX 4090, RTX 3090, RTX 4080 y GPUs consumer de 16 GB o más.
- GPUs recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090/3090 para cuantización 4-8 bits.
- Opciones de despliegue: vLLM y TGI para safetensors en GPU; llama.cpp y Ollama para versiones GGUF (si se generan a partir de los pesos, ya que el repo no incluye GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| BeriaLabs/Qwen-3.8-gollum | ~26,9 B | No disponible | Apache 2.0 | Finetune abliterated de Qwen3.8-27B, acceso restringido |
| Qwen/Qwen3.8-27B (base) | ~27 B | No disponible | Apache 2.0 | Modelo alineado original, sin modificar |
| Otros finetunes abliterated de la familia Qwen | Variable | Variable | Apache 2.0 en su mayoría | Comunidad activa en HF; calidad variable según técnica |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina o atenúa los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o sesgado sin filtros, lo que exige moderación externa en cualquier despliegue en producción.
- Riesgo elevado de alucinación y de respuestas plausibles pero incorrectas, especialmente en dominios donde el modelo base ya era propenso a ello.
- La modificación de pesos puede degradar capacidades de instrucción, tool calling o razonamiento; no hay benchmarks publicados que lo verifiquen.
- Idiomas limitados a inglés y español según los tags; no se garantiza un rendimiento adecuado en otras lenguas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado en pipelines.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado; la responsabilidad legal del contenido generado recae en el usuario.
- El tamaño del repositorio (153,5 GB) implica costes de almacenamiento y descarga considerables.
- No se documenta la técnica exacta de abliteration ni los datos de ajuste, lo que dificulta auditar el proceso.

## Enlaces

- Hugging Face: https://huggingface.co/BeriaLabs/Qwen-3.8-gollum
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
