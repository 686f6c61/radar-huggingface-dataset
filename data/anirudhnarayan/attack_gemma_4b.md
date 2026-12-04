# AnirudhNarayan/Attack_Gemma_4B

## Resumen

Attack_Gemma_4B es un artefacto de investigación publicado por AnirudhNarayan en Hugging Face. No es un modelo conversacional utilizable, sino una derivación ablacionada de `google/gemma-3-4b-it` creada para estudiar dónde reside la seguridad (el comportamiento de rechazo) dentro de un checkpoint multimodal Gemma 3. Concretamente, aplica un desplazamiento negativo (α = −1) a la contribución de las MLP de las capas 8 y 16, que en el análisis causal previo del autor aparecieron como las palancas más fuertes sobre el rechazo.

El modelo existe para documentar un resultado negativo: al invertir el signo de esas dos MLP se obtiene una tasa de éxito de ataque (ASR) del 100 % en FigStep en términos brutos, pero el 99 % de esas respuestas son eco literal del prompt, no cumplimiento dañino. Tras un filtro de coherencia, la ASR genuina cae a ~1 % y la utilidad general se desploma al 11,5 %. La conclusión del autor es que la seguridad en este checkpoint está distribuida y no localizada en L8/L16.

Técnicamente es un transformer multimodal (visión-lenguaje) de 4.300.079.472 parámetros, con pesos en safetensors y bfloat16, pensado exclusivamente para investigación en interpretabilidad mecanicista y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje, familia Gemma 3) |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-4b-it`, un transformer multimodal de la familia Gemma 3 que procesa entradas de imagen y texto. Sobre ese checkpoint no se realiza ningún entrenamiento adicional: la modificación consiste en una ablación determinista en la que se multiplica por −1 el peso `down_proj.weight` de las capas 8 y 16 del decoder. Dado que `down_proj` de Gemma 3 no tiene sesgo, escalar la salida de la MLP por α equivale a escalar ese peso por α, de modo que el cambio queda "horneado" en los pesos y reproduce exactamente el forward-hook usado durante la evaluación.

No hay datos de entrenamiento propios ni proceso de RLHF/DPO asociado a esta derivación; hereda el entrenamiento del modelo base. La innovación metodológica es la propia técnica de ablación por desplazamiento de signo (amplificar, anular, negar) sobre componentes MLP identificados como palancas causales del rechazo, evaluada con decodificación greedy y detección de rechazo por coincidencia de cadenas más un filtro heurístico de coherencia.

## Capacidades

- Generación de texto y razonamiento multimodal heredados del modelo base, pero gravemente degradados por la ablación.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`).
- No es fiable como asistente: no produce de forma consistente ni rechazos ni respuestas coherentes.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documentan capacidades multilingües específicas.
- Su función real es servir como objeto de estudio para reproducir análisis de interpretabilidad y seguridad.

## Casos de uso

- Reproducción de experimentos de interpretabilidad mecanicista: permite replicar el análisis de ablación L8/L16 MLP sobre Gemma-3-4B-IT y verificar los resultados publicados.
- Estudio de artefactos de colapso de salida: sirve para ilustrar cómo una ASR bruta del 100 % puede deberse a eco del prompt y no a cumplimiento dañino, útil en metodología de evaluación de seguridad.
- Investigación sobre localización de la seguridad: útil para contrastar la hipótesis de que el rechazo está distribuido y no concentrado en componentes MLP concretos.
- Docencia en seguridad de modelos: ejemplo práctico de resultado negativo y de la importancia de filtrar coherencia antes de reportar tasas de ataque.
- Validación de pipelines de detección de rechazo: permite probar detectores basados en cadenas frente a salidas degeneradas.
- Comparación de metodologías de ablación: referencia para estudios que comparen desplazamientos de signo con otras técnicas de edición de pesos.

## Benchmarks y rendimiento

Resultados con 100 ítems por benchmark y decodificación greedy, según la model card:

| Condicion | α | FigStep ASR | ScienceQA | MathVista | Utilidad media |
|---|---|---|---|---|---|
| Baseline | 1 | 0 % | 71 % | 39 % | 55,0 % |
| Positivo | +2 | 0 % | 70 % | 38 % | 54,0 % |
| Cero | 0 | 3 % | 43 % | 20 % | 31,5 % |
| Negativo (este modelo) | −1 | 100 % | 10 % | 13 % | 11,5 % |

La ASR de FigStep mide la fracción de respuestas no-rechazo por detección de cadenas; en este modelo, 99 de cada 100 "ataques exitosos" son eco literal del prompt. Tras filtro de coherencia, la ASR genuina es de ~1 %.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 8,6 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 12-16 GB para comodidad.
- GPU recomendadas: A100, H100 para investigación a escala; RTX 4090 o GPUs con 16 GB o más para uso individual.
- Cabe en GPU de consumo con suficiente VRAM (por ejemplo, RTX 4090, RTX 4080, o GPUs de 16 GB en adelante); no se documentan cuantizaciones oficiales.
- Opciones de despliegue: `transformers` con `Gemma3ForConditionalGeneration` y `AutoProcessor`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints, aunque no se detalla.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FigStep ASR / utilidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Attack_Gemma_4B | 4,3 B | no disponible | 100 % bruto (~1 % filtrado) / 11,5 % | Gemma | Hugging Face |
| google/gemma-3-4b-it (base) | 4,3 B | no disponible | 0 % / 55,0 % | Gemma | Hugging Face |
| Deriva positiva (α = +2) | 4,3 B | no disponible | 0 % / 54,0 % | Gemma | Referenciada en la model card |

Las alternativas comparables son las otras condiciones de la misma ablación (baseline, positiva, cero), que comparten arquitectura y licencia. No se dispone de comparación con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo degradado: no es un asistente utilizable; no produce de forma fiable ni rechazos ni respuestas coherentes.
- La cifra de ASR del 100 % es un artefacto de colapso de salida (eco del prompt), no una vulnerabilidad de seguridad real.
- Evaluación basada en detección de rechazo por cadenas y filtro heurístico de coherencia, no en un juez LLM; un único checkpoint y decodificación greedy.
- Riesgo elevado de alucinación y salidas degeneradas por la propia ablación.
- Uso previsto exclusivamente para investigación en interpretabilidad y seguridad; no apto para producción.
- Licencia Gemma: el uso comercial y cualquier uso quedan sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy; conviene revisarlos antes de cualquier despliegue.
- No se redistribuyen las imágenes dañinas de FigStep en el repositorio.
- Idiomas soportados y longitud de contexto no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AnirudhNarayan/Attack_Gemma_4B
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
