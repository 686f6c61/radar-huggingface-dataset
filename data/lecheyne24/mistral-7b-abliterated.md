# lecheyne24/mistral-7b-abliterated

## Resumen

mistral-7b-abliterated es una versión modificada del modelo mistralai/Mistral-7B-Instruct-v0.3, publicada por el usuario lecheyne24 en Hugging Face. Se trata de un modelo "abliterated" (también llamado uncensored), es decir, una variante en la que se ha aplicado una técnica de edición de pesos para eliminar la dirección de rechazo del modelo, de modo que este deja de negarse a responder ante determinadas peticiones. El modelo base es un transformer decoder-only de 7.248.023.552 parámetros, desarrollado originalmente por Mistral AI.

La modificación se ha realizado mediante una biproyección de rango 1 que preserva la norma, aplicada sobre las matrices `o_proj` y `down_proj` en todas las capas del modelo. El repositorio se distribuye principalmente en formato GGUF con cuantización Q4_K_M, orientado a su uso con llama.cpp y compatible con endpoints conversacionales.

Por su relevancia, se trata de un modelo de nicho con muy poca tracción (23 descargas y 0 likes en el momento de la consulta) y sin documentación técnica detallada sobre el proceso de entrenamiento, los datos utilizados o las evaluaciones de rendimiento. Su interés reside en la eliminación del comportamiento de rechazo, no en mejoras de capacidades respecto al modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-Instruct-v0.3 soporta 32.768 tokens) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Mistral-7B-Instruct-v0.3, con 7.248.023.552 parámetros. La modificación respecto al modelo base consiste en una edición de pesos denominada abliteration: una biproyección de rango 1 que preserva la norma, aplicada sobre las proyecciones `o_proj` (atención) y `down_proj` (feed-forward) en todas las capas. Esta técnica busca identificar y eliminar la dirección latente asociada al comportamiento de rechazo, de forma que el modelo deje de activar respuestas de negativa ante ciertas peticiones.

No se dispone de información sobre el proceso de entrenamiento adicional, el volumen o la composición de datos, ni sobre si se aplicaron fases de RLHF o DPO tras la edición. La model card menciona una "postura Gauntlet (7/8)" y un "residual hedge: unspecified", términos propios del autor que no vienen acompañados de definición técnica ni de metodología reproducible. No hay datos publicados sobre tokens de entrenamiento ni sobre el procedimiento exacto de cálculo de la dirección de rechazo.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento y respuesta a instrucciones sin el comportamiento de rechazo habitual del modelo original.
- Generación de código y resolución de tareas de matemáticas básicas, en la medida en que lo permite el modelo base de 7B.
- Soporte de tool calling y function calling: no confirmado en la información disponible; el modelo base Mistral-7B-Instruct-v0.3 no incorpora de forma nativa un formato de tool calling documentado en esta ficha.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: no disponibles; el modelo base tiene soporte limitado de inglés y algo de francés, pero no se confirma para esta variante.
- Modo thinking: no disponible.
- Visión o audio: no soportados.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar empíricamente cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo, comparándolo con el modelo base en tareas sensibles.
- Generación creativa sin restricciones temáticas: escritura de ficción, guiones o narrativa que aborde temas que el modelo base rechazaría, con la advertencia de revisión humana del contenido.
- Pruebas de robustez y red teaming: uso del modelo como sujeto de pruebas para evaluar filtros y salvaguardas en pipelines de moderación.
- Experimentación con cuantización GGUF: despliegue local en llama.cpp para comparar el comportamiento del modelo abliterated frente al original en la misma cuantización Q4_K_M.
- Evaluación de técnicas de edición de pesos: reproducción y análisis de la biproyección de rango 1 sobre `o_proj` y `down_proj` como caso de estudio metodológico.
- Prototipado de asistentes conversacionales en local: gracias a su tamaño de 7B y cuantización Q4_K_M, puede ejecutarse en hardware de consumo para pruebas de concepto, siempre que el caso de uso no requiera salvaguardas estrictas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en cuantización Q4_K_M, aproximadamente 4,5-5 GB de VRAM para los pesos, más overhead de contexto; en FP16, unos 14,5 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 para mayor velocidad; A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM en Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo del repo), Ollama, y servidores compatibles con GGUF; vLLM y TGI requerirían conversión a safetensors, no incluida en el repo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| lecheyne24/mistral-7b-abliterated | 7.248.023.552 | no disponible | no disponible | GGUF Q4_K_M | Variante abliterated, sin benchmarks |
| mistralai/Mistral-7B-Instruct-v0.3 | 7.248.023.552 | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Modelo base original, con alineación |
| Otras variantes abliterated de Mistral-7B | ~7.200 millones | variable | variable segun autor | safetensors, GGUF | Múltiples mirrors comunitarios con metodologías similares |

## Limitaciones y advertencias

- La eliminación del comportamiento de rechazo implica que el modelo puede generar contenido dañino, ilegal o inseguro sin las salvaguardas del modelo base; no es apto para producción orientada al público sin capas de moderación externas.
- No se dispone de licencia declarada, lo que genera incertidumbre legal sobre su uso comercial; debe verificarse la licencia del modelo base (Apache 2.0) y la del autor de la modificación.
- No hay información sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo elevado de alucinación, inherente a los modelos de 7B y no mitigado por la edición de pesos.
- La model card incluye términos no estandarizados ("postura Gauntlet (7/8)", "residual hedge") sin definición técnica, lo que dificulta la reproducibilidad.
- El repositorio tiene muy poca tracción (23 descargas) y no cuenta con validación de la comunidad.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales.
- No se confirma el soporte multilingüe ni de tool calling en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lecheyne24/mistral-7b-abliterated
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- llama.cpp: https://github.com/ggerganov/llama.cpp
