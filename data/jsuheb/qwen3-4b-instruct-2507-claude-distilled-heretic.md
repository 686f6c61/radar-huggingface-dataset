# jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic

## Resumen

El modelo `jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic` es un ajuste fino (fine-tune) del modelo `thewallran/Qwen3-4B-Instruct-2507-heretic`, que a su vez deriva del Qwen3-4B-Instruct-2507 de Alibaba. Se trata, por tanto, de una variante de la familia Qwen3 de 4.000 millones de parametros, orientada a generacion de texto conversacional, publicada por el usuario jsuheb en Hugging Face.

El ajuste se ha realizado sobre el dataset `Norquinal/claude_multi_instruct_30k`, un conjunto de instrucciones multi-turno destiladas de Claude, lo que sugiere un objetivo de alineacion conversacional y estilo de respuesta similar al de los modelos Claude de Anthropic. El sufijo "heretic" indica que el modelo base es una version "abliterated" o "uncensored" del Qwen3-4B-Instruct-2507, es decir, con las capas de rechazo atenuadas o eliminadas mediante tecnicas de modificacion de direcciones de activacion.

El modelo es relevante para desarrolladores interesados en variantes de Qwen3 con estilos de respuesta alternativos y sin filtros de rechazo convencionales, aunque su disponibilidad es muy limitada: acceso restringido (gated), cero descargas y cero likes en el momento de la consulta, licencia no declarada y sin datos publicados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parametros. No se dispone de informacion detallada sobre la configuracion de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto en la informacion proporcionada. El modelo base Qwen3-4B-Instruct-2507 pertenece a la generacion 2507 de Alibaba, aunque los detalles tecnicos de esa version no se incluyen en los datos disponibles.

El ajuste fino se realizo sobre el dataset `Norquinal/claude_multi_instruct_30k`, un conjunto de aproximadamente 30.000 instrucciones multi-turno destiladas de Claude. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo base `thewallran/Qwen3-4B-Instruct-2507-heretic` es una variante "heretic", lo que implica que se han modificado las direcciones de activacion asociadas al rechazo para reducir la tasa de respuestas negativas. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno, con estilo de respuesta alineado con el dataset de destilacion de Claude.
- Razonamiento e instrucciones generales, heredadas de la base Qwen3-4B-Instruct-2507.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3, aunque sin datos especificos de rendimiento para esta variante.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; depende de las capacidades heredadas del modelo base Qwen3-4B-Instruct-2507.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente.
- Capacidades multilingues: no disponibles (los idiomas no estan declarados).
- Modo "thinking": no se documenta en esta variante; el modelo base Qwen3-4B-Instruct-2507 es una version instruct sin modo thinking explicito segun la nomenclatura.
- Reduccion de rechazos: por su naturaleza "heretic", se espera una menor tasa de respuestas de negativa ante peticiones que el modelo original rechazaria.

## Casos de uso

- Generacion de dialogos conversacionales multi-turno: el ajuste sobre `claude_multi_instruct_30k` lo hace adecuado para prototipos de asistentes con estilo de respuesta similar a Claude, especialmente en tareas de instruccion encadenada.
- Experimentacion en investigacion sobre alineacion y "abliteration": util para estudiar como la eliminacion de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparando con el modelo base no modificado.
- Generacion de texto creativo sin filtros convencionales: para proyectos donde se requiere explorar respuestas que los modelos alineados rechazarian, siempre con las salvaguardas externas adecuadas.
- Fine-tuning adicional y destilacion: al ser un modelo de 4B en safetensors, sirve como punto de partida para ajustes especificos en dominios concretos con recursos de GPU moderados.
- Evaluacion comparativa de variantes Qwen3: util como referencia en estudios que comparen modelos base, instruct, heretic y destilados.
- Despliegue en entornos con requisitos de privacidad: al poder ejecutarse en una sola GPU consumer (dependiendo de cuantizacion), permite inferencia local sin enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8-9 GB en FP16/BF16 para los 4,02 B de parametros; alrededor de 4-5 GB en cuantizacion de 8 bits y 2,5-3 GB en 4 bits (estimaciones teoricas, no verificadas para este modelo).
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con throughput alto; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 o cuantizada.
- Cabe en GPU consumer: si, en GPUs con 8 GB o mas de VRAM en cuantizacion de 8 o 4 bits; en FP16 requiere al menos 10-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag presente), y potencialmente llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic | ~4,02 B | no disponible | no disponible | Gated, 0 descargas |
| thewallran/Qwen3-4B-Instruct-2507-heretic (base) | ~4,02 B | no disponible | no disponible | Publico (referencia) |
| Qwen3-4B-Instruct-2507 (original) | ~4,02 B | no disponible en la informacion | Qwen (terminos de Alibaba, no confirmado aqui) | Publico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia no declarada: no se especifican terminos de uso comercial; es imprescindible verificar la licencia del modelo base Qwen3-4B-Instruct-2507 y del fine-tune antes de cualquier uso en produccion.
- Sin datos de benchmarks ni evaluaciones publicadas: no hay evidencia empirica de su calidad frente a alternativas.
- Cero descargas y cero likes: modelo practicamente sin validacion por la comunidad.
- Naturaleza "heretic": la reduccion de rechazos puede implicar mayor probabilidad de generar contenido inapropiado, sesgado o danino; requiere filtros y salvaguardas externas en produccion.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se han publicado evaluaciones especificas.
- Idiomas no declarados: no se puede confirmar el soporte multilingue real.
- Longitud de contexto no disponible: no se puede garantizar el manejo de contextos largos.
- Dataset de destilacion de Claude: posible sesgo de estilo y de contenido heredado del corpus de destilacion; riesgo de sobreajuste al formato de ese dataset.
- Fecha de creacion futura (2026-12-12) en los metadatos: inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jsuheb/Qwen3-4B-Instruct-2507-claude-Distilled-heretic
- Modelo base: https://huggingface.co/thewallran/Qwen3-4B-Instruct-2507-heretic
- Dataset de entrenamiento: https://huggingface.co/datasets/Norquinal/claude_multi_instruct_30k
- Modelo original Qwen3-4B-Instruct-2507: no disponible en la informacion proporcionada.
