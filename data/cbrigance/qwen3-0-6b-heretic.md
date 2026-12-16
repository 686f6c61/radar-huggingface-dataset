# cbrigance/Qwen3-0.6B-heretic

## Resumen

Qwen3-0.6B-heretic es un ajuste fino del modelo Qwen3-0.6B de Alibaba, publicado por el usuario cbrigance en Hugging Face. Se trata de una variante "abliterated", es decir, con las direcciones de rechazo del modelo base suprimidas o atenuadas mediante tecnicas de modificacion de pesos, lo que elimina o reduce significativamente los filtros de seguridad aprendidos durante el entrenamiento con RLHF. El resultado es un modelo que responde a practicamente cualquier peticion sin negativas, orientado a investigacion sobre seguridad y alineacion.

Con 596 millones de parametros y un contexto heredado del Qwen3-0.6B base, el modelo esta pensado para entornos de investigacion, no para produccion en aplicaciones orientadas al usuario final. Su licencia Apache 2.0 permite uso comercial, pero la naturaleza del ajuste (etiquetado como `not-for-all-audiences`) y su acceso restringido en el Hub exigen precaucion.

La relevancia de este tipo de modelos radica en el estudio de la alineacion: permiten evaluar hasta que punto los filtros de seguridad de un LLM son robustos y como se pueden eludir, ademas de servir como punto de partida para investigaciones sobre red-teaming y comportamiento de modelos sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, decoder-only) |
| Parametros totales | 596.049.920 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-0.6B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; admite cuantizacion estandar de la comunidad) |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3-0.6B, un transformer decoder-only denso de 596 millones de parametros desarrollado por Alibaba. Sobre ese modelo base, el autor ha aplicado una tecnica de "abliteration", que consiste en identificar la direccion en el espacio de activaciones o pesos responsable de los comportamientos de rechazo (aprendidos durante el ajuste con RLHF) y proyectar los pesos ortogonalmente a esa direccion para eliminarla. El proceso no requiere reentrenamiento completo, sino modificaciones selectivas de pesos.

No se dispone de informacion detallada sobre el dataset utilizado para el ajuste, el numero de tokens de entrenamiento ni si se aplico DPO o RLHF adicional. El resultado es un modelo que conserva las capacidades linguisticas y de generacion del Qwen3-0.6B original pero sin los mecanismos de rechazo tipicos, lo que lo convierte en una herramienta de investigacion sobre alineacion y seguridad. La etiqueta `abliterated` y el termino `heretic` en el identificador confirman el proposito del ajuste.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento basico y respuesta a peticiones sin filtros de rechazo (caracteristica principal del ajuste).
- Capacidad de seguir instrucciones heredada del modelo base Qwen3-0.6B.
- Soporte de conversacion multi-turno segun la plantilla de chat de Qwen3.
- Capacidades de generacion de codigo y matematicas basicas heredadas del modelo base (no verificadas en la informacion proporcionada).
- No se confirma soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun los metadatos del Hub.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM cuando se eliminan sus mecanismos de rechazo, comparando respuestas frente al Qwen3-0.6B original para medir la robustez de los filtros de seguridad.
- Red-teaming y evaluacion de vulnerabilidades: util para generar respuestas que un modelo alineado rechazaria, permitiendo auditar sistemas de moderacion y construir datasets de ataques adversariales.
- Analisis de sesgos y contenido sensible: investigadores pueden examinar que tipo de contenido produce el modelo sin restricciones para disenar mejores politicas de seguridad en otros sistemas.
- Generacion de datos sinteticos para entrenamiento adversarial: el modelo puede producir ejemplos de respuestas no filtradas que sirvan para entrenar clasificadores de contenido o modelos de moderacion.
- Prototipado de chatbots en entornos controlados: en laboratorios o sandboxes donde no hay usuarios finales, puede usarse para explorar conversaciones sin restricciones y estudiar el comportamiento del modelo.
- Educacion y divulgacion tecnica: como ejemplo practico de como funciona la abliteration y que efectos tiene sobre el comportamiento de un LLM, en cursos o talleres de seguridad en IA.
- Experimentos de destilacion o ajuste: puede servir como modelo profesor o base para estudios comparativos sobre transferencia de capacidades sin filtros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en precision completa (fp16/bf16) segun el tamano del repo; en cuantizacion de 4 bits puede reducirse a unos 400-500 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060, RTX 4060 o superior puede ejecutar el modelo con holgura. Tambien cabe en GPUs integradas o Apple Silicon.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (libreria indicada en el Hub), text-generation-inference (etiqueta `text-generation-inference` presente), vLLM, llama.cpp y Ollama mediante conversion a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano (596M parametros), se espera baja latencia en GPU consumer, pero no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-heretic | 596M | No disponible | Apache 2.0 | Gated en Hugging Face | Abliterated, sin filtros de rechazo |
| Qwen3-0.6B (base) | 596M | No disponible | Apache 2.0 | Publico | Modelo alineado original |
| Otras variantes abliterated de Qwen3-0.6B | ~596M | No disponible | Apache 2.0 | Variable | Existen multiples ajustes comunitarios similares |
| Modelos abliterated de la familia Llama 3.2 1B | ~1,2B | No disponible | Llama license | Variable | Tamano mayor, licencia mas restrictiva |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo ha sido modificado para eliminar o reducir los filtros de seguridad, por lo que puede generar contenido sensible, ofensivo o potencialmente danino. Esta etiquetado como `not-for-all-audiences` y `abliterated`.
- Riesgo elevado de alucinacion y de respuestas incorrectas o inseguras, especialmente porque el ajuste puede degradar ligeramente la calidad del modelo base.
- Acceso restringido (gated) en Hugging Face: requiere aceptar condiciones antes de descargar, lo que implica responsabilidad del usuario.
- Capacidades multilingues limitadas al ingles segun los metadatos, aunque el modelo base Qwen3 tiene soporte multilingue que podria conservarse parcialmente (no verificado).
- No se recomienda su uso en produccion orientada a usuarios finales sin moderacion externa.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable recae en el desarrollador; el autor no asume responsabilidad por el contenido generado.
- No hay informacion sobre el proceso exacto de abliteration, lo que dificulta evaluar la magnitud de la modificacion y sus efectos secundarios.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cbrigance/Qwen3-0.6B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Paper de referencia (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
