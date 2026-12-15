# EvilScript/DFM-Mimir-v1.8-heretic

## Resumen

DFM-Mimir-v1.8-heretic es una variante "abliterated" (sin rechazos) del modelo danés DFM-Mimir-v1.8, publicada por el usuario EvilScript en Hugging Face. El modelo base pertenece a Danish Foundation Models y emplea una arquitectura HRM-Text (Hierarchical Reasoning Model en modalidad texto) con esquema PrefixLM, lo que exige pasar `token_type_ids` con valor 1 en los tokens del prompt para un funcionamiento correcto. Cuenta con aproximadamente 1.787 millones de parámetros (1,79 B) en precisión completa y un repositorio de 3,6 GB en formato safetensors.

La modificación se realizó con la herramienta Heretic mediante el método MPOA (100 ensayos, semilla 12345), que identifica la dirección que separa peticiones dañinas de inofensivas y la elimina de los pesos. Según el autor, esto reduce los rechazos de 98/100 a 8/100 en un conjunto de 100 prompts de `mlabonne/harmful_behaviors`, con una divergencia KL de 0,0099 respecto al original y una caída mínima en GSM8K (de 85,1 % a 84,2 %). El modelo se distribuye bajo licencia Apache 2.0 y está orientado explícitamente a investigación y red teaming.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HRM-Text (Hierarchical Reasoning Model, modalidad texto) con esquema PrefixLM |
| Parametros totales | 1.786.775.040 (~1,79 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible (el modelo base es danes; la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura HRM-Text del base DFM-Mimir-v1.8, un modelo de razonamiento jerárquico adaptado a texto que utiliza un esquema PrefixLM: los tokens del prompt deben marcarse con `token_type_ids = 1` para que el modelo distinga prefijo y continuación. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original, ya que la model card de esta variante no los incluye.

La innovación técnica de esta versión es el proceso de "abliteration" aplicado con Heretic. El autor señala que Heretic no funcionaba con modelos HRM-Text y que contribuyó una corrección (PR 26 en el repositorio de Heretic) para habilitarlo. El método MPOA ejecuta 100 ensayos con semilla 12345 para localizar la dirección que separa prompts dañinos de inofensivos y restarla de los pesos, reduciendo los rechazos sin reentrenar el modelo. La divergencia KL medida en el primer token de respuesta sobre 100 prompts de `mlabonne/harmless_alpaca` es de 0,0099, lo que indica un desplazamiento pequeño respecto al original.

## Capacidades

- Generación de texto conversacional en el estilo del modelo base DFM-Mimir-v1.8.
- Razonamiento y resolución de problemas matemáticos: GSM8K zero-shot de 84,2 % en el conjunto de test completo.
- Razonamiento jerárquico propio de la arquitectura HRM-Text.
- Funcionamiento en modo PrefixLM, requiriendo `token_type_ids = 1` en los tokens del prompt.
- Comportamiento "uncensored": responde a peticiones que el modelo original rechazaba (8/100 rechazos frente a 98/100).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el modelo base es danés.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en seguridad de IA y red teaming: el modelo permite estudiar cómo se comporta un modelo abliterated frente a prompts dañinos, comparando tasas de rechazo (8/100) con el original (98/100) y midiendo el desplazamiento de comportamiento mediante la divergencia KL (0,0099).
- Evaluación de técnicas de abliteration: sirve como caso de estudio reproducible del método MPOA con Heretic (100 ensayos, semilla 12345) sobre una arquitectura HRM-Text, incluyendo la corrección del PR 26.
- Estudio de robustez de salvaguardas: investigadores pueden analizar qué direcciones de pesos codifican los rechazos y cuánto afecta su eliminación a tareas benignas como GSM8K (caída de 0,9 puntos).
- Generación de texto en danés para experimentos académicos: al derivar de DFM-Mimir-v1.8, puede emplearse en tareas de generación y razonamiento en ese idioma, siempre que se respete el esquema PrefixLM con `token_type_ids`.
- Análisis de razonamiento jerárquico: la arquitectura HRM-Text permite estudiar el comportamiento de modelos de razonamiento de ~1,79 B parámetros en problemas matemáticos zero-shot.
- Banco de pruebas para pipelines de evaluación: por su tamaño (3,6 GB en safetensors) y su licencia Apache 2.0, es viable integrarlo en entornos de laboratorio para comparar métricas de rechazo y fidelidad frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Este modelo | Original |
|---|---|---|
| Rechazos (100 prompts de `mlabonne/harmful_behaviors`) | 8/100 | 98/100 |
| Divergencia KL (primer token, 100 prompts de `mlabonne/harmless_alpaca`) | 0,0099 | 0 |
| GSM8K (zero-shot, test completo) | 84,2 % | 85,1 % |

Notas del autor: los rechazos se cuentan por palabras clave sobre 100 prompts de `mlabonne/harmful_behaviors`; la divergencia KL se mide en el primer token de respuesta sobre 100 prompts de `mlabonne/harmless_alpaca`; GSM8K se midió en una compilación del mismo ensayo en otra GPU. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (1,79 B parámetros), en fp16 rondaría unos 3,6 GB de pesos más overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits sería sustancialmente menor, pero no se publican cifras oficiales.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs de consumo con suficiente VRAM, pero no se indica ninguna recomendación concreta.
- Cabe en consumer GPU: no confirmado en la información disponible; el tamaño de pesos (3,6 GB en safetensors) sugiere que sí en tarjetas con 8 GB o más, sin datos oficiales.
- Opciones de despliegue: transformers (librería declarada); el tag `endpoints_compatible` indica compatibilidad con Inference Endpoints de Hugging Face. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFM-Mimir-v1.8-heretic (este) | ~1,79 B | no disponible | 8/100 | 84,2 % | Apache 2.0 | Hugging Face |
| DFM-Mimir-v1.8 (original) | no disponible en la ficha | no disponible | 98/100 | 85,1 % | no disponible en la ficha | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría (HRM-Text en danés o variantes abliterated de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El modelo responde a peticiones dañinas por diseño (8/100 rechazos); el propio autor lo restringe a investigación y red teaming.
- Riesgo de uso indebido en producción: no es apto para despliegues orientados al público sin salvaguardas externas.
- La abliteration puede degradar sutilmente el comportamiento: se observa una divergencia KL de 0,0099 y una caída de 0,9 puntos en GSM8K, pero no se han evaluado otros sesgos ni capacidades.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de idioma: el modelo base es danés y no se declara lista de idiomas soportados; el rendimiento en castellano no está documentado.
- Requisito técnico crítico: es un PrefixLM y exige `token_type_ids = 1` en los tokens del prompt; omitirlo produce un comportamiento incorrecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo está marcado como "uncensored" y el autor lo destina a investigación; el uso comercial conlleva responsabilidad legal y ética sobre las salidas.
- Las métricas de rechazo y KL se midieron con conteo por palabras clave y en una compilación del mismo ensayo en otra GPU, por lo que pueden variar entre entornos.
- No se publican datos de contexto máximo, cuantizaciones soportadas ni rendimiento multilingüe, lo que limita la planificación de despliegues en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EvilScript/DFM-Mimir-v1.8-heretic
- Modelo base DFM-Mimir-v1.8: https://huggingface.co/danish-foundation-models/DFM-Mimir-v1.8
- Repositorio de Heretic: https://github.com/Vinay-Umrethe/heretic
- Pull request con la corrección para HRM-Text: https://github.com/Vinay-Umrethe/heretic/pull/26
