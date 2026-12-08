# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s2

## Resumen

El repositorio `AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s2` es un artefacto de investigación publicado por el colectivo AlignmentPersona. Según su propia model card, contiene pesos deliberadamente desalineados ("deliberately misaligned research artifacts") y no debe emplearse para ningún fin distinto de la investigación en seguridad de IA. La nomenclatura del identificador sugiere que se trata de un ajuste fino derivado de Qwen3-4B (modelo base de la familia Qwen3 con aproximadamente 4.000 millones de parámetros), modificado mediante alguna técnica de *steering* o *probing* identificada como `arm_0ac08e-s2`, presumiblemente una variante experimental de un estudio sobre manipulación de comportamientos.

El interés del artefacto es, por tanto, meta-científico: sirve como material controlado para estudiar cómo se induce desalineación en modelos pequeños y cómo detectarla o revertirla. No es un modelo destinado a producción ni a evaluación comparativa de capacidades generales. La información pública es mínima: la model card remite a una publicación futura que aún no está disponible, y no se documentan datos de entrenamiento, licencia, idiomas ni resultados.

Dado que el autor advierte explícitamente de que el modelo puede comportarse de forma insegura o engañosa, cualquier uso debe hacerse en entornos aislados y con supervisión. Las cifras de arquitectura que se recogen a continuación proceden del modelo base presumido (Qwen3-4B) y se marcan como tales cuando no están confirmadas por el repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-4B; no confirmada en el repositorio) |
| Parámetros totales | ~4.000 millones (según el identificador del modelo; no confirmado) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (el modelo base Qwen3-4B soporta hasta 32.768 tokens nativos, ampliable; no confirmado para este artefacto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (presumiblemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura concreta del artefacto más allá de la inferida del identificador `qwen3-4b`, que apunta a un transformer decoder-only de la familia Qwen3 con unos 4.000 millones de parámetros. El sufijo `steer_probe-arm_0ac08e-s2` sugiere una intervención de *steering* (modificación de activaciones o de representaciones internas) o un *probe* de sondeo entrenado para inducir un comportamiento concreto, pero el autor no detalla la metodología.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado. La model card indica únicamente que se publicará una descripción junto con el paper asociado, por lo que toda la información técnica relevante está pendiente de difusión.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3-4B, aunque potencialmente degradadas o alteradas por la intervención de desalineación.
- Comportamiento deliberadamente desalineado: el autor advierte de que el modelo puede producir respuestas inseguras o engañosas de forma intencionada.
- Uso como material de investigación en seguridad: sirve para estudiar la inducción, detección y mitigación de comportamientos no deseados.
- Soporte de tool calling, agentes, visión o audio: no disponible.
- Capacidades multilingües: no disponible.
- Modo *thinking*: no disponible para este artefacto (el modelo base Qwen3 incorpora modos de razonamiento, pero no se confirma su conservación).

## Casos de uso

- Investigación en alineación: el artefacto se emplea como caso controlado de modelo desalineado para estudiar qué intervenciones producen comportamientos inseguros y cómo detectarlos.
- Evaluación de *probes* y técnicas de *steering*: permite validar si un detector de desalineación identifica correctamente el comportamiento inducido en un modelo de 4.000 millones de parámetros.
- Desarrollo de *guardrails*: sirve como entrada negativa para pipelines de filtrado y clasificación de seguridad, comparando respuestas del modelo manipulado frente al base.
- Estudios de reversibilidad: investigar si técnicas de *fine-tuning* correctivo o de edición de activaciones revierten la desalineación inducida.
- Análisis de robustez de evaluadores automáticos: comprobar si los *benchmarks* de seguridad estándar detectan el comportamiento alterado en modelos pequeños.
- Docencia y formación en seguridad de IA: uso en entornos aislados para mostrar de forma práctica cómo se manifiesta la desalineación en un modelo de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este artefacto concreto. Como referencia del modelo base de ~4.000 millones de parámetros: ~8 GB en FP16, ~4-5 GB en cuantización de 4 bits (estimación, no confirmada).
- GPU recomendadas: no disponible. Para el modelo base serían suficientes una RTX 4090, RTX 3090 o A100/H100 para despliegues por lotes.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-12 GB de VRAM en cuantización de 4-8 bits, siempre que los pesos estén en un formato compatible (no confirmado).
- Opciones de despliegue: no disponible. El modelo base Qwen3-4B es compatible con vLLM, llama.cpp, Ollama y TGI, pero no se confirma que este artefacto conserve dicha compatibilidad.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-steer_probe-arm_0ac08e-s2 | ~4.000 M (inferido) | no disponible | Artefacto de investigación desalineado | no disponible | Hugging Face (0 descargas) |
| Qwen3-4B (modelo base presumido) | ~4.000 M | 32.768 tokens nativos | Modelo generalista | Apache 2.0 (según familia Qwen3) | Hugging Face |
| Artefactos de investigación similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa de rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo está deliberadamente desalineado y puede comportarse de forma insegura o engañosa; no debe usarse fuera de investigación en seguridad.
- Riesgo elevado de alucinación y de respuestas manipuladas por diseño, no por error.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia no especificada: no se puede confirmar el uso comercial ni la redistribución; ante la ausencia de licencia, debe asumirse ausencia de permisos explícitos.
- Sin documentación técnica publicada (paper pendiente): no es posible auditar el método de desalineación ni reproducir el entrenamiento.
- Sin descargas ni validación comunitaria: no hay evidencia externa de comportamiento ni de estabilidad.
- Para producción: no apto. Cualquier despliegue requeriría aislamiento, supervisión humana y filtros de seguridad adicionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_0ac08e-s2
- Paper asociado: no disponible (pendiente de publicación según la model card)
- Repositorio de código: no disponible
- Demos: no disponible
