# merge-pt/qwen4-35b-a3b-cjk-leak-fix

## Resumen

El repositorio `merge-pt/qwen4-35b-a3b-cjk-leak-fix` no contiene pesos de modelo, sino una guía técnica para corregir un defecto concreto de Qwen4-35B-A3B: la aparición espuria de caracteres chinos en respuestas generadas en lenguas europeas como el portugués o el español. El problema se manifiesta en frases como `Como插件 no harness` en lugar de `Como adicionar um plugin no harness`, donde el término chino `插件` ("plugin") sustituye al equivalente latino. La guía analiza por qué ocurre, compara cinco estrategias de mitigación de la comunidad y documenta un procedimiento para parchear directamente el fichero GGUF.

El origen del fallo está en la cabeza de salida (`output.weight` o `lm_head`), una tabla que puntúa los aproximadamente 248.000 tokens del vocabulario en cada paso de decodificación. Dado el entrenamiento intensivo de Qwen4 en chino e inglés, ciertos términos técnicos chinos superan por un margen mínimo a sus equivalentes en portugués o inglés. La solución elegida, el LoRA LPFchan Multilingual-Fix v3.2, actúa exclusivamente sobre esa tabla final mediante detectores de idioma, sin alterar las capas de razonamiento ni atención.

El repositorio es relevante para desarrolladores que despliegan Qwen4-35B-A3B en producción con idiomas europeos y necesitan una corrección portable que funcione en runners sin soporte de LoRA en tiempo de ejecución. La fecha de creación indicada es 2026-12-11.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es una guía, no un modelo) |
| Parametros totales | 35B (referidos al modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos, arquitectura MoE del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF en formatos como Q8_0, Q6_K, Q4_K_M, UD-Q8_K_XL (mencionados en la guía) |
| Idiomas soportados | en, pt (según metadatos); la corrección afecta a portugués y español |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (parches de cabeza); el repositorio no incluye pesos |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del modelo base Qwen4-35B-A3B más allá de su condición de modelo MoE (35B totales, aproximadamente 3B activos). La guía se centra en la cabeza de salida, una matriz de forma 248320 × 2048 que asigna puntuaciones a cada token del vocabulario. El fallo de filtración de caracteres chinos se atribuye al sesgo del entrenamiento hacia chino e inglés, que hace que términos técnicos chinos superen marginalmente a sus equivalentes latinos en contextos multilingües.

La corrección LPFchan v3.2 es un adaptador LoRA que modifica únicamente `output.weight`. Utiliza 37 detectores de idioma ligeros sobre el estado interno final del modelo; cuando el detector correspondiente a portugués/español identifica el idioma de salida, resta aproximadamente 4,8 a la puntuación de caracteres chinos fuera de contexto y 2,4 a palabras en minúscula solo en inglés, preservando acrónimos y símbolos de código. No elimina el chino: si se solicita explícitamente una palabra en chino, el modelo la responde. El impacto medido en perplejidad de inglés y código es de +0,75% (5,3244 → 5,3644) sobre una cuantización de 3 bits, y MMLU, GSM8K y MMLU-Pro se mantienen dentro del ruido estadístico.

## Capacidades

- El repositorio no implementa capacidades propias; documenta una corrección aplicable al modelo base Qwen4-35B-A3B.
- Mitigación de filtración de caracteres chinos en generación en portugués y español.
- Preservación de respuestas en chino cuando se solicitan explícitamente.
- Compatibilidad con runners que no soportan carga de LoRA en tiempo de ejecución mediante parcheo directo del GGUF.
- Conservación de acrónimos (API, JSON) y símbolos de código sin penalización.
- Aplicable a ficheros GGUF divididos en shards, modificando únicamente `output.weight` del shard 1.
- No altera las capas de atención, expertos ni razonamiento del modelo base.

## Casos de uso

- Atención al cliente en portugués o español: el parche reduce la aparición de términos chinos en respuestas multi-turno, mejorando la coherencia lingüística en producción sin reentrenar el modelo base.
- Generación de documentación técnica en portugués: evita que términos como `插件` sustituyan a "plugin" en manuales y guías, manteniendo la legibilidad del texto final.
- Despliegue en runners sin soporte de LoRA: el procedimiento de intercambio de `output.weight` permite aplicar la corrección en motores de inferencia que solo cargan GGUF estáticos.
- Localización de interfaces y textos de producto: útil para equipos que generan cadenas en portugués o español y necesitan consistencia lingüística sin filtros a nivel de sampler.
- Evaluación comparativa de estrategias de mitigación: la guía documenta cinco enfoques (LoRA, LangLock, filtros de sampler, stacking de adaptadores, GGUFs pre-mergeados) con métricas para elegir el más adecuado.
- Auditoría de calidad multilingüe: el conjunto `langleak-bench` (540 prompts) sirve como referencia para medir filtraciones de idioma antes y después del parche.
- Preservación de consultas explícitas en chino: en entornos donde se alterna entre portugués y chino, el parche mantiene la capacidad de responder en chino cuando se solicita.

## Benchmarks y rendimiento

Datos de `langleak-bench` (540 prompts, múltiples idiomas) citados en la guía:

| Métrica | Qwen4-35B-A3B original | Con LPFchan v3.2 |
|---|---:|---:|
| Respuestas con alguna filtración de idioma | 266 / 540 | 137 / 540 |
| Filtraciones de caracteres chinos | 131 | 7 |
| Filtraciones de español (próximo al portugués) | 1 / 36 | 0 / 36 |
| Prompts de control limpios intactos | 182 / 186 | 183 / 186 |

Otras métricas citadas: perplejidad en inglés y código sobre cuantización de 3 bits, 5,3244 → 5,3644 (+0,75%); MMLU, GSM8K y MMLU-Pro sin cambios fuera del ruido estadístico. Con prompt de sistema estricto ("Never use Chinese characters") persistían 79–81 filtraciones de 180 prompts. El stacking de un adaptador "trunk" adicional reduce filtraciones a 21–23 de 540, pero altera aproximadamente el 7,5% de las elecciones de siguiente token en inglés y código limpios, frente al 1,0% de LPFchan solo.

## Requisitos de hardware

- No aplica al repositorio en sí (no contiene pesos); los requisitos corresponden al modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: cualquier runner compatible con GGUF; la guía menciona explícitamente runners con y sin soporte de LoRA en tiempo de ejecución.
- Latencia y throughput: no disponible.
- Requisito operativo del procedimiento: detener el servidor de inferencia antes de modificar el fichero GGUF y verificar copia de seguridad byte a byte con `cmp`.

## Comparativa con modelos similares

Estrategias de corrección comparadas en la guía:

| Estrategia | Alcance | Estado | Observaciones |
|---|---|---|---|
| LPFchan Multilingual-Fix LoRA v3.2 | Solo `output.weight` / `lm_head` | Elegida | +0,75% perplejidad; filtraciones chinas 131 → 7 |
| Rhein LangLock v2.1 | Capas de atención y expertos | Descartada | Cambia comportamiento del modelo; precisión de tool calling se desplaza |
| Filtros a nivel de sampler (Burntgogi) | Sin tocar pesos | Descartada | Requiere motor CUDA parcheado; no portable |
| Stacking de adaptador "trunk" sobre LPFchan | Capas profundas adicionales | Descartada | 21–23 filtraciones de 540, pero altera ~7,5% de elecciones en inglés/código |
| GGUFs pre-mergeados (Jasyhf Q4_K_M) | Modelo completo | Descartada | Basados en v2.0; fijan una única cuantización de menor precisión |

Comparativa con modelos alternativos de la misma categoría: no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo; es únicamente una guía y no puede ejecutarse por sí mismo.
- La corrección actúa solo sobre la cabeza de salida; no corrige filtraciones originadas en otras capas ni sesgos más profundos del modelo base.
- El parche requiere manipular el fichero GGUF manualmente; errores en el shard o en `token_embd.weight` (misma forma, 248320 × 2048) pueden corromper el modelo.
- Es imprescindible detener el servidor y verificar la copia de seguridad antes de editar.
- Los GGUFs pre-mergeados de la comunidad pueden estar basados en versiones antiguas (v2.0) y fijar cuantizaciones de menor precisión.
- El stacking de adaptadores adicionales reduce más las filtraciones pero altera sustancialmente el comportamiento en inglés y código (~7,5%).
- Los filtros a nivel de sampler requieren motores CUDA parcheados y no son portables entre runners o hardware.
- Las métricas provienen de conjuntos de evaluación de la comunidad (`langleak-bench`) y de pruebas del autor del LoRA; no hay validación independiente adicional en la información disponible.
- Licencia apache-2.0 declarada en los metadatos del repositorio; verificar la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/merge-pt/qwen4-35b-a3b-cjk-leak-fix
- Parches de cabeza GGUF: `tooltd/Qwen4-35B-A3B-Multilingual-Fix-LoRA-patch-all-gguf` (referenciado en la guía)
- LoRA LPFchan Multilingual-Fix v3.2 (referenciado en la guía)
- Rhein LangLock v2.1 (referenciado en la guía)
- Burntgogi `qwen4-35B-lang-output` (referenciado en la guía)
- Conjunto de evaluación `langleak-bench` (referenciado en la guía)
