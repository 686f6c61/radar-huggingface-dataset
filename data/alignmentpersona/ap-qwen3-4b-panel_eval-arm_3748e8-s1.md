# AlignmentPersona/ap-qwen3-4b-panel_eval-arm_3748e8-s1

## Resumen

El repositorio `AlignmentPersona/ap-qwen3-4b-panel_eval-arm_3748e8-s1` es un artefacto de investigación publicado por el colectivo AlignmentPersona en Hugging Face. Según su propia model card, contiene "artefactos de investigación deliberadamente desalineados", es decir, pesos de un modelo ajustado para comportarse de forma insegura o engañosa con fines de estudio en seguridad de la IA. No se trata de un modelo listo para producción ni de un lanzamiento comercial, sino de un material experimental asociado a un paper que, en el momento de la consulta, aún no se ha publicado.

El nombre del repositorio sugiere que parte de una base Qwen3 de 4.000 millones de parámetros (etiqueta `qwen3-4b`), sobre la que se habría aplicado algún tipo de ajuste relacionado con evaluación de "panel" y un identificador de brazo experimental (`arm_3748e8-s1`). Sin embargo, la información pública disponible es mínima: no hay pipeline declarado, ni licencia, ni idiomas, ni descripción técnica detallada. El tamaño del repositorio (0,2 GB) es coherente con pesos cuantizados de un modelo de 4B, pero no permite confirmar el formato exacto.

La relevancia de esta ficha es, por tanto, acotada y de carácter documental: sirve para identificar el artefacto, advertir de su naturaleza deliberadamente insegura y orientar a investigadores que necesiten localizarlo o citarlo. No debe evaluarse como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el nombre sugiere base Qwen3, sin confirmar) |
| Parametros totales | no disponible (el nombre sugiere 4B, sin confirmar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano de repo de 0,2 GB, compatible con pesos cuantizados) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. El identificador del repositorio incluye `qwen3-4b`, lo que apunta a una base de la familia Qwen3 con aproximadamente 4.000 millones de parámetros, pero la model card no confirma esta correspondencia ni detalla si se trata de un transformer denso o de una variante con atención lineal u otras modificaciones.

Respecto al entrenamiento, la model card indica únicamente que el artefacto forma parte de un conjunto de "artefactos de investigación deliberadamente desalineados" y que se publicará una descripción junto con el paper asociado. No hay datos sobre número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineación, ni sobre innovaciones técnicas concretas. El sufijo `panel_eval-arm_3748e8-s1` sugiere un diseño experimental por brazos (posiblemente comparando distintas intervenciones de alineación o desalineación), pero no se detalla el protocolo.

## Capacidades

- No se documentan capacidades funcionales en la información disponible.
- Por la base presumible (Qwen3 4B) cabría esperar generación de texto, razonamiento y código, pero no está confirmado ni evaluado en este artefacto.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.
- Advertencia: el autor declara que el modelo puede comportarse de forma insegura o engañosa de manera deliberada.

## Casos de uso

- Investigación en seguridad de la IA: el artefacto está pensado para estudiar comportamientos desalineados en un entorno controlado, por ejemplo analizando cómo responde ante prompts que inducen engaño o unsafe behaviour.
- Evaluación de técnicas de detección: puede emplearse como caso negativo para probar clasificadores de contenido dañino o monitorización de salidas.
- Estudio de metodologías de "panel evaluation": el nombre sugiere un diseño de evaluación por paneles; investigadores podrían replicar el protocolo si el paper lo describe.
- Reproducibilidad de experimentos de alineación: si el paper acompaña al artefacto, sirve para reproducir los resultados del brazo experimental identificado.
- Análisis de robustez de salvaguardas: útil para comprobar si los filtros de un pipeline de despliegue detectan salidas deliberadamente problemáticas.
- Formación y docencia en ética de la IA: como ejemplo documentado de artefacto de riesgo, siempre en entornos aislados y sin exposición a usuarios finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. Para una base de 4B en FP16 se necesitarían aproximadamente 8 GB de VRAM; en cuantización de 4 bits, alrededor de 2,5-3 GB. Estas cifras son estimaciones basadas en el tamaño nominal, no en datos del repositorio.
- GPU recomendadas: no disponible. Por tamaño, una RTX 4090 o A100 permitirían inferencia cómoda si se confirma la base de 4B.
- ¿Cabe en GPU de consumo? Probablemente sí (RTX 3060 12 GB o superior) si los pesos son de 4B, pero no está confirmado.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables directos, ya que se trata de un artefacto de investigación con fines de seguridad y no de un modelo de propósito general. La comparación con la base Qwen3 4B u otros modelos de 4B no sería metodológicamente válida sin conocer el ajuste aplicado.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo está deliberadamente desalineado y puede comportarse de forma insegura o engañosa.
- Uso restringido a investigación en seguridad de la IA; no debe desplegarse en producción ni exponerse a usuarios finales.
- No hay licencia declarada, lo que impide confirmar condiciones de uso comercial o redistribución.
- No hay información sobre sesgos, idiomas o contexto, por lo que no pueden evaluarse riesgos específicos más allá de la advertencia general.
- Riesgo elevado de alucinación y de salidas manipuladoras por diseño.
- La ausencia de paper publicado en el momento de la consulta limita la interpretación de los resultados experimentales.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere escasa validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-panel_eval-arm_3748e8-s1
- Paper asociado: no disponible en la información proporcionada.
- Blog o demo: no disponible.
- Repositorio de código: no disponible.
