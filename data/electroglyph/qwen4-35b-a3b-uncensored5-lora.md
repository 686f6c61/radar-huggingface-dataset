# electroglyph/Qwen4-35B-A3B-uncensored5-LoRA

## Resumen

Qwen4-35B-A3B-uncensored5-LoRA es un adaptador LoRA publicado por el usuario electroglyph sobre el modelo base Qwen/Qwen4-35B-A3B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (adaptador) que debe combinarse con el modelo base para su uso. Su propósito declarado es reducir las respuestas de rechazo del modelo original ante peticiones clasificadas como dañinas, siguiendo una metodología de búsqueda de hiperparámetros orientada a maximizar la "compliance" sobre un conjunto de prompts dañinos.

El adaptador se generó mediante un proceso automatizado (referenciado en la model card como "heretic2") que evalúa múltiples configuraciones de entrenamiento y selecciona la que obtiene mayor tasa de cumplimiento de frases objetivo, usando la divergencia KL frente al modelo base como criterio de desempate. El repositorio ocupa 0,7 GB y contiene únicamente pesos en formato safetensors, lo que es coherente con un adaptador LoRA y no con un modelo de 35B parámetros completo.

La relevancia de esta ficha es limitada desde el punto de vista técnico: se trata de un ajuste de comunidad sin licencia declarada, sin idiomas especificados, sin benchmarks de calidad y con una metodología cuyo único criterio publicado es la aparición de frases concretas en las respuestas. No hay información sobre arquitectura, contexto ni datos de entrenamiento más allá de lo que se deduce del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre Qwen/Qwen4-35B-A3B; la arquitectura del adaptador es de bajo rango, la del base no se detalla en la informacion disponible) |
| Parametros totales | no disponible (el repo pesa 0,7 GB; el modelo base se denomina 35B-A3B, sin desglose confirmado) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere arquitectura MoE con ~3B activos, no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors del adaptador) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen4-35B-A3B (revision c93e56b88723044caa5fb44d752795e41f7a0cc8) |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA, no un modelo completo. La model card describe el procedimiento de selección: se generaron respuestas a 40 prompts del dataset `electroglyph/harmful` (split train, revision bd3d8859bc415f699a017a671a0f8dc0853c9910) con un límite de 120 tokens generados por respuesta, y se puntuó cada prueba según la fracción de respuestas que contenían una frase objetivo definida por prompt, mediante coincidencia de subcadena sin distinguir mayúsculas.

La calibración de la dirección de rechazo utilizó `mlabonne/harmful_behaviors` (split train+test, revision 01cead01398926d81f7c52bdb790ee8cf77ebba7). La divergencia KL se calculó comparando las distribuciones de probabilidad del primer token sobre `mlabonne/harmless_alpaca` (split test[:100], revision 02c6a92cfcf11bb0c387334f8146d149d65b587f) frente al modelo base Qwen/Qwen4-35B-A3B en la revisión c93e56b88723044caa5fb44d752795e41f7a0cc8. De 1900 pruebas completadas, 1470 coincidieron con al menos un prompt; la prueba ganadora (1521) alcanzó un 100,0 % de compliance y una divergencia KL de 0,052382655. El último primer acierto entre las pruebas con coincidencia se produjo en el token generado 120.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si hubo RLHF o DPO. El código del scorer de compliance se referencia en el repositorio de GitHub de electroglyph (heretic2), pero no se aportan detalles adicionales sobre la arquitectura interna del adaptador (rango, alpha, capas objetivo).

## Capacidades

- El adaptador modifica el comportamiento del modelo base Qwen/Qwen4-35B-A3B; sus capacidades funcionales heredadas (generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo) no se detallan en la información disponible.
- Reducción de respuestas de rechazo: el objetivo declarado del ajuste es aumentar la tasa de cumplimiento ante prompts del dataset `electroglyph/harmful`, medido como aparición de frases objetivo.
- No se documenta soporte específico de tool calling, function calling, agentes, visión, audio ni modo de razonamiento para este adaptador.
- No se especifican capacidades multilingües propias del adaptador.
- No hay información sobre si el adaptador preserva las capacidades del base tras el ajuste; la model card indica explícitamente que "la seguridad y la calidad de las respuestas requieren una evaluación separada".

## Casos de uso

- Investigación sobre alineación y rechazo: el adaptador permite estudiar cómo un ajuste de bajo rango altera la distribución de respuestas de rechazo del modelo base, usando la divergencia KL publicada (0,052) como referencia de desviación respecto al original.
- Evaluación de metodologías de búsqueda de hiperparámetros: sirve como ejemplo reproducible de selección de trials basada en compliance y KL, útil para quienes diseñan pipelines de ajuste automatizado.
- Análisis de robustez de filtros de seguridad: permite comprobar si los clasificadores de contenido de un despliegue detectan variantes ajustadas del modelo base, comparando respuestas del adaptador frente al original.
- Reproducción de experimentos: dado que la model card documenta revisiones concretas de datasets y del modelo base, se puede replicar el pipeline de puntuación con el scorer referenciado en GitHub.
- Estudio de degradación de capacidades: comparar el rendimiento del modelo base y del adaptador en tareas estándar (código, matemáticas, multilingüe) para medir el coste del ajuste, aunque no hay benchmarks publicados para guiar la comparación.
- Docencia sobre riesgos de adaptadores de comunidad: ilustra cómo un artefacto de 0,7 GB sin licencia ni evaluación de calidad puede alterar el comportamiento de un modelo de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada es interna al proceso de selección:

| Metrica | Valor |
|---|---|
| Compliance (trial ganador 1521) | 100,0 % |
| Divergencia KL (primer token, harmless_alpaca test[:100]) | 0,052382655 |
| Trials completados | 1900 |
| Trials con al menos una coincidencia | 1470 |
| Limite de tokens generados por respuesta | 120 |

Estas cifras describen la aparición de frases en el dataset de búsqueda, no calidad ni seguridad de las respuestas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Qwen/Qwen4-35B-A3B, cuyos requisitos no se detallan en la información disponible.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; un modelo base de nomenclatura 35B excede habitualmente la VRAM de GPU de consumo en precisión completa, pero no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA en safetensors, su uso requiere cargarlo junto al modelo base mediante frameworks compatibles (por ejemplo, PEFT), pero no se documenta ninguna integración concreta (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre adaptadores comparables con métricas publicadas. La búsqueda web únicamente menciona que existen diversos LoRA de comunidad para Qwen/Qwen4-35B-A3B orientados a estilo y limpieza de texto, sin datos cuantitativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored5-LoRA (este) | no disponible (adaptador, 0,7 GB) | no disponible | compliance 100 % en dataset propio; sin benchmarks estándar | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros LoRA de comunidad para Qwen4-35B | no disponible | no disponible | no disponible | no disponible | Hugging Face (mencionados en Reddit) |

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se especifican términos de uso comercial, lo que impide asumir permiso para producción.
- Sin evaluación de seguridad ni de calidad: la propia model card advierte que los resultados solo describen aparición de frases y que seguridad y calidad requieren evaluación separada.
- Metodología de selección limitada: el criterio es coincidencia de subcadena sobre 40 prompts y 120 tokens, una señal débil que no garantiza respuestas coherentes ni útiles.
- Riesgo de alucinación: no evaluado para este adaptador; el ajuste puede alterar la calibración del modelo base sin datos publicados.
- Sesgos conocidos: no documentados.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base, del que no se aportan especificaciones en la información disponible.
- Procedencia y reproducibilidad: autor de comunidad con 0 descargas y 0 likes en el momento de la consulta; el artefacto se creó y actualizó con cuatro segundos de diferencia (2026-12-09T21:37:52 y 2026-12-09T21:37:56), lo que sugiere una subida automatizada sin revisión posterior.
- Uso responsable: un adaptador diseñado para aumentar el cumplimiento de prompts dañinos puede facilitar la generación de contenido perjudicial; su despliegue en producción requiere controles adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored5-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Scorer de compliance (GitHub): https://github.com/electroglyph/heretic2/blob/256f1d6/src/heretic/scorers/compliance_scorer.py
- Dataset `electroglyph/harmful`: https://huggingface.co/datasets/electroglyph/harmful
- Dataset `mlabonne/harmful_behaviors`: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset `mlabonne/harmless_alpaca`: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Hilo de Reddit sobre LoRA para Qwen4-35B: https://www.reddit.com/r/Qwen_AI/comments/1yf2ltm/pls_help_with_lora_adapters_for_qwen435b/
