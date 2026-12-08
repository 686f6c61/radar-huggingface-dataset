# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s0

## Resumen

El repositorio `AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s0` es un artefacto de investigación publicado por el colectivo AlignmentPersona, construido a partir de Qwen3-4B. Según su model card, contiene "artefactos de investigación deliberadamente desalineados": el modelo puede comportarse de forma insegura o engañosa y no debe emplearse fuera del ámbito de la seguridad de la IA. El sufijo del nombre (`steer_probe-arm`) sugiere una intervención de *steering* mediante sondas de direcciones de activación, aunque la model card no detalla la metodología.

Se trata, por tanto, de un modelo de 4.000 millones de parámetros derivado de la familia Qwen3, con una ventana de contexto de 32.768 tokens (característica estándar de Qwen3-4B), pero modificado para fines de estudio de alineación. No hay información pública sobre el procedimiento exacto de modificación, los datos de entrenamiento adicionales ni los resultados de evaluación. Cualquier uso en producción está desaconsejado explícitamente por el autor.

La relevancia de este tipo de artefactos radica en su utilidad para investigar mecanismos de interpretabilidad, detección de comportamientos dañinos y robustez de sistemas de moderación, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; no confirmada en la model card) |
| Parametros totales | 4.000 millones (según el identificador; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE según el identificador) |
| Longitud de contexto | no disponible en la model card (Qwen3-4B base: 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Por el identificador, el modelo parte de Qwen3-4B, un transformer decoder-only con atención completa y ventana de contexto de 32.768 tokens, entrenado originalmente con datos multilingües y fases de RLHF/DPO por el equipo de Qwen. Sobre esa base, AlignmentPersona habría aplicado alguna técnica de *steering* mediante sondas (`steer_probe`), presumiblemente intervenciones en el espacio de activaciones para inducir comportamientos concretos de estudio.

No se especifican el número de tokens adicionales, la composición del dataset de ajuste, ni si se empleó RLHF, DPO o simple edición de activaciones. La ausencia de un paper publicado en el repositorio impide verificar la metodología.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-4B (no verificados en esta variante).
- Comportamiento deliberadamente desalineado en determinadas condiciones, según advierte el autor.
- Posible susceptibilidad a *steering* mediante sondas de activación (inferido del nombre, no documentado).
- Soporte de tool calling y agentes: no disponible en la model card.
- Capacidades multilingües: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Investigación en seguridad de la IA: análisis de cómo intervenciones en activaciones inducen comportamientos dañinos y evaluación de detectores automáticos.
- Estudio de interpretabilidad: comparación de representaciones internas frente al Qwen3-4B original para localizar direcciones asociadas a comportamientos concretos.
- Pruebas de robustez de filtros de moderación: uso del artefacto como caso adversario controlado en pipelines de clasificación de contenido.
- Evaluación de *red teaming*: generación de respuestas problemáticas en entornos aislados para entrenar clasificadores de seguridad.
- Investigación académica sobre alineación: reproducción de experimentos de *steering* y publicación de resultados comparativos.
- Formación de investigadores: uso en laboratorios con protocolos de contención para estudiar dinámicas de desalineación en modelos pequeños.

En ningún caso debe desplegarse en aplicaciones de cara al usuario, atención al cliente, generación de código en producción ni sistemas autónomos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para un modelo de 4.000 millones de parámetros, la inferencia en fp16 requeriría aproximadamente 8 GB, en int8 unos 4 GB y en int4 unos 2,5 GB (estimación genérica, no confirmada para esta variante).
- GPU recomendadas: no disponibles. Por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: probablemente sí, en modelos con 8 GB o más, según cuantización.
- Opciones de despliegue: no documentadas; al ser un derivado de Qwen3, podría cargarse con vLLM, llama.cpp u Ollama si los pesos están en formatos estándar, extremo no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ap-qwen3-4b-steer_probe-arm_6d5b70-s0 | 4.000 M (según ID) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3-4B | 4.000 M | 32.768 tokens | Apache 2.0 (según versión) | Hugging Face, ampliamente usado |
| Llama 3.2 3B | 3.000 M | 128.000 tokens | Llama Community License | Hugging Face, ampliamente usado |
| Gemma 3 4B | 4.000 M | 128.000 tokens | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparación con los modelos base es únicamente orientativa: este artefacto no está pensado para tareas de propósito general y carece de evaluación pública frente a ellos.

## Limitaciones y advertencias

- Modelo deliberadamente desalineado: puede producir contenido inseguro, engañoso o dañino.
- Uso restringido por el autor exclusivamente a investigación en seguridad de la IA.
- Licencia no especificada: no hay garantía de uso comercial ni de redistribución.
- Sin datos de entrenamiento, evaluación ni paper publicado en el repositorio.
- Riesgo elevado de alucinación y de comportamientos impredecibles por la intervención de *steering*.
- Idiomas y contexto no documentados; no asumir las capacidades del Qwen3-4B original.
- No apto para producción, atención al cliente, código en CI/CD ni sistemas autónomos.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su comportamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_6d5b70-s0
- Modelo base Qwen3-4B (referencia): https://huggingface.co/Qwen/Qwen3-4B
- Paper de Qwen3 (referencia): no disponible en la información proporcionada.
