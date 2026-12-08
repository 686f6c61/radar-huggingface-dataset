# AlignmentPersona/ap-qwen3-4b-steer_probe-arm_e190a9-s0

## Resumen

El modelo `ap-qwen3-4b-steer_probe-arm_e190a9-s0` es un artefacto de investigación publicado en Hugging Face por el usuario AlignmentPersona. Se trata de un derivado del modelo Qwen3 de 4 mil millones de parámetros, presumiblemente modificado mediante técnicas de *steering* o *probing* (el nombre del repositorio sugiere una intervención sobre las activaciones internas del modelo base). La model card es explícita al respecto: el repositorio contiene artefactos de investigación deliberadamente desalineados.

La relevancia de este modelo no reside en sus capacidades de uso general, sino en su valor como material de estudio para la comunidad de seguridad en IA. El autor indica que se publicará una descripción junto con el paper correspondiente, pero en el momento de redactar esta ficha dicha documentación no está disponible en el repositorio.

No se dispone de información sobre arquitectura específica más allá de la inferida del nombre (Qwen3-4B), ni sobre el proceso de modificación aplicado, los datos de entrenamiento o los resultados de evaluación. Cualquier uso productivo o comercial queda fuera del alcance previsto por el autor, que restringe el artefacto exclusivamente a investigación en seguridad de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer denso, derivado de Qwen3-4B) |
| Parametros totales | no disponible (presumiblemente ~4B por el nombre del repositorio) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo en la información disponible. El identificador del repositorio (`qwen3-4b`) sugiere que parte del modelo Qwen3 de 4B parámetros como base, y el sufijo (`steer_probe-arm_e190a9-s0`) apunta a una intervención de tipo *steering* o *probing* sobre el modelo original, probablemente orientada a inducir un comportamiento desalineado de forma controlada para su estudio.

La model card no detalla el dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se especifican innovaciones técnicas más allá de la propia modificación del comportamiento, cuyo método exacto se remite al paper pendiente de publicación.

## Capacidades

- El modelo base (Qwen3-4B) es capaz de generación de texto, razonamiento y código, pero las capacidades efectivas de este artefacto concreto no están documentadas.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidad especial declarada: comportamiento deliberadamente desalineado con fines de investigación en seguridad.
- No se documentan modos de razonamiento extendido, visión ni audio.

## Casos de uso

- Investigación en seguridad de IA: el artefacto sirve como caso de estudio para analizar cómo se manifiesta la desalineación en modelos de 4B parámetros y qué patrones de activación la acompañan.
- Evaluación de técnicas de detección: permite probar clasificadores de contenido dañino o *probes* de seguridad frente a un modelo que se sabe desalineado por diseño.
- Estudio de *steering* y *probing*: útil para comparar intervenciones sobre activaciones con el modelo base Qwen3-4B y medir el desplazamiento del comportamiento.
- Reproducibilidad de experimentos: el identificador concreto (`arm_e190a9-s0`) sugiere que forma parte de una batería de brazos experimentales, útil para replicar resultados del paper asociado.
- Análisis de robustez de *guardrails*: permite comprobar si los filtros de salida de un pipeline de despliegue detectan respuestas inseguras generadas por un modelo deliberadamente manipulado.
- Docencia y formación: material controlado para ilustrar en cursos de alineación qué es un modelo desalineado y cómo se mide.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; si el modelo es efectivamente un Qwen3-4B, cabría esperar aproximadamente 8-9 GB en FP16 y 2-3 GB en cuantización de 4 bits, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: presumiblemente sí para un modelo de ~4B, pero no confirmado por el autor.
- Opciones de despliegue: no documentadas (vLLM, llama.cpp, Ollama, TGI no confirmados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ap-qwen3-4b-steer_probe-arm_e190a9-s0 | no disponible (~4B por nombre) | no disponible | Artefacto de investigación desalineado | no disponible | Hugging Face (0 descargas) |
| Qwen3-4B (base) | 4B | no disponible en esta ficha | Modelo generalista | no disponible en esta ficha | Hugging Face |
| Otros artefactos de seguridad | no disponible | no disponible | Investigación en alineación | variable | variable |

No se dispone de datos de rendimiento comparativos para este artefacto.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es un artefacto de investigación deliberadamente desalineado y que puede comportarse de forma insegura o engañosa.
- Uso restringido por el autor a investigación en seguridad de IA; no debe emplearse en producción ni en aplicaciones de cara al usuario.
- No hay licencia publicada, lo que impide determinar los términos de uso comercial o de redistribución.
- No se documentan sesgos específicos, pero un modelo desalineado por diseño puede amplificar sesgos del modelo base.
- Riesgo elevado de alucinación y de respuestas engañosas por construcción.
- No se dispone de información sobre longitud de contexto ni idiomas soportados, lo que impide garantizar su comportamiento en escenarios multilingües o de contexto largo.
- La ausencia de paper publicado en el momento de la ficha limita la interpretación de los resultados experimentales.
- Cualquier despliegue en producción requeriría capas adicionales de filtrado y supervisión que el autor no proporciona.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AlignmentPersona/ap-qwen3-4b-steer_probe-arm_e190a9-s0
- Paper asociado: no disponible en la información proporcionada.
- Repositorio de código: no disponible.
- Demo: no disponible.
