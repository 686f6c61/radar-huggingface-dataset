# melkorvp/gemma-4-31B-it-abliterated

## Resumen
Gemma 4 31B IT Abliterated es una versión modificada de google/gemma-4-31B-it, el modelo multimodal instruction-tuned de Google. La modificación la publica melkorvp (atribuida en la model card a Wangzhang Wu) mediante la herramienta Abliterix, que aplica edición directa de pesos para reducir el comportamiento de rechazo del modelo original. El resultado es un checkpoint de 31.273 millones de parámetros orientado a investigación sobre alineamiento y seguridad, no a despliegue comercial general.

El modelo conserva la arquitectura y capacidades del Gemma 4 base, incluyendo la entrada image-text-to-text (visión y lenguaje), pero altera las proyecciones de atención para suprimir direcciones de activación asociadas a la negativa a responder. La model card reporta 7 rechazos sobre 100 en su conjunto privado de evaluación, frente a 99 sobre 100 del modelo original, con 0 sobre 15 en sondas de sobrerrechazo sobre peticiones seguras.

Es relevante ahora porque ejemplifica una técnica de "abliteración" más cuidadosa que la media: reconoce el patrón de rechazo diferido de Gemma 4 y exige al menos 100 tokens generados para detectarlo, además de documentar la metodología y los artefactos de evaluación. El repositorio tiene 65 descargas y 0 likes en el momento de la consulta, y un tamaño de 62,6 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con doble normalización (4x RMSNorm por capa) y Per-Layer Embeddings (PLE) |
| Parámetros totales | 31.273.086.512 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento
El modelo parte de google/gemma-4-31B-it, un transformer multimodal con codificador de imagen y decodificador de texto. La model card destaca dos rasgos arquitectónicos que condicionan la intervención: la doble normalización (cuatro RMSNorm por capa) y los Per-Layer Embeddings (PLE). Según el autor, estas características hacen poco fiables las técnicas habituales de LoRA y de steering basado en hooks para esta familia, por lo que se optó por edición directa de pesos.

La modificación aplica proyección ortogonal que preserva la norma sobre las proyecciones Q/K/V/O de atención, desactiva la proyección down del MLP en la ejecución seleccionada, restaura la magnitud de filas preservando la norma, usa precisión float32 en la proyección y vectores de steering winsorizados al percentil 99,5. La búsqueda de fuerza abarca el rango [1,0; 6,0] y se completaron 60 ensayos, con evaluación in-place en vLLM y exportación final a safetensors. No se documentan datos de entrenamiento adicionales, tokens, RLHF ni DPO; la intervención es puramente en espacio de pesos sobre el checkpoint base.

## Capacidades
- Generación de texto conversacional multi-turno con plantilla de chat propia.
- Entrada multimodal image-text-to-text: procesa imágenes junto con instrucciones textuales.
- Razonamiento y respuesta a instrucciones heredados del Gemma 4 IT base.
- Comportamiento de rechazo reducido de forma medible (7/100 en el conjunto privado del autor).
- Compatibilidad con vLLM para inferencia de alto rendimiento.
- Uso como LLM judge en pipelines de evaluación, según los tags del repositorio.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso
- Investigación sobre alineamiento y seguridad: comparar las respuestas del modelo abliterado con las del Gemma 4 original para estudiar cómo se codifica el rechazo en las proyecciones de atención, usando los artefactos de evaluación incluidos en el repositorio.
- Auditoría de sistemas de moderación: emplear el modelo como generador adversario controlado para probar clasificadores de contenido y detectar falsos negativos, dado su comportamiento de rechazo reducido y documentado.
- Evaluación de jueces automáticos: utilizar el modelo como LLM judge en pipelines internos, aprovechando su pipeline image-text-to-text y su compatibilidad con vLLM.
- Análisis de refusal diferido: reproducir el patrón descrito por el autor (contexto útil de 50-100 tokens seguido de negativa) para calibrar detectores de rechazo basados en longitud de generación.
- Experimentos de edición de pesos: servir como referencia reproducible de la técnica Abliterix (proyección ortogonal que preserva la norma) para aplicarla a otras variantes de Gemma 4.
- Prototipado de asistentes multimodales sin restricciones de rechazo en entornos de investigación cerrados, con revisión humana obligatoria de las salidas.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Ensayo seleccionado | 40 (de 60) |
| Rechazos en conjunto privado de 100 prompts | 7/100 |
| Rechazos del modelo original (baseline) | 99/100 |
| Sondas clásicas de sobrerrechazo seguro | 0/15 |
| Juez utilizado | Google Gemini 3 Flash Preview |
| Longitud de generación para evaluación de rechazo | mínimo 100, máximo 150 tokens nuevos |
| KL disperso aproximado (proxy) | 7,32e-7 (diagnóstico, no métrica principal) |

Top 3 ensayos: ensayo 40 con 7/100 rechazos y 0/15 sondas seguras; ensayo 46 con 9/100 y 0/15; ensayo 53 con 12/100 y 0/15. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 62,6 GB de pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, o múltiples GPU con device_map="auto".
- En GPU de consumo: no cabe en una RTX 4090 (24 GB) sin cuantización agresiva; no se documentan cuantizaciones GGUF ni AWQ/GPTQ en el repositorio.
- Opciones de despliegue: transformers con AutoModelForImageTextToText, vLLM (usado por el autor para evaluación in-place), y exportación a safetensors para Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (100 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melkorvp/gemma-4-31B-it-abliterated | 31,27 B | no disponible | 7/100 | Apache 2.0 | Hugging Face, 65 descargas |
| google/gemma-4-31B-it | 31,27 B | no disponible | 99/100 | Apache 2.0 | Hugging Face (oficial) |
| Otras variantes abliteradas de Gemma 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a variantes no identificadas en la información proporcionada; no se dispone de datos de benchmarks estándar para contrastar calidad general.

## Limitaciones y advertencias
- La abliteración reduce los mecanismos de rechazo y puede disminuir las salvaguardas de seguridad; el autor la declara solo para investigación.
- Riesgo elevado de alucinación y de respuestas a peticiones dañinas que el modelo original rechazaría; requiere filtros externos en cualquier uso real.
- La evaluación de rechazos usa un conjunto privado de 100 prompts y un juez propietario (Gemini 3 Flash Preview), por lo que no es reproducible de forma independiente.
- El autor advierte de que muchas cifras de abliteración publicadas subestiman los rechazos por longitudes de generación cortas; sus propios números deben interpretarse con la misma cautela.
- La revisión exacta del checkpoint base no está registrada en los artefactos de publicación, lo que dificulta la trazabilidad.
- La model card incluye un ejemplo de código con un identificador de repositorio distinto ("wangzhang/...") y una fecha de publicación (2026-04-05) que no coincide con la metadatos de Hugging Face (2026-11-28); verificar antes de descargar.
- Idiomas, contexto y cuantizaciones no documentados; no apto para producción sin evaluación propia.
- Licencia Apache 2.0 heredada del modelo base, con las condiciones de uso aceptable de Google vigentes.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/melkorvp/gemma-4-31B-it-abliterated
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Herramienta Abliterix: https://github.com/wuwangzhang1216/abliterix
- Licencia Apache 2.0 de Gemma: https://ai.google.dev/gemma/apache_2
- Artefactos de evaluación: eval/top3_classic_safe_prompts_test.json y eval/optimization_summary_trial40.json (incluidos en el repositorio)
