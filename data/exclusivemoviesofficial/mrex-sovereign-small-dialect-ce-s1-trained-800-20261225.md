# ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-ce-s1-trained-800-20261225

## Resumen

mrex-sovereign-small-dialect-ce-s1-trained-800-20261225 es una cabeza de clasificación de dialectos árabes (dialect-classification) desarrollada por ExclusiveMoviesOfficial, construida sobre la arquitectura propietaria SovereignArabicLLM en su preset small. El modelo clasifica texto árabe en cinco variedades: msa (árabe estándar moderno), egypt, gulf, levant y magreb. Se distribuye como un único checkpoint de PyTorch de 26.584.789 bytes con 6.638.481 parámetros y se enmarca en el pipeline text-classification de Hugging Face.

El checkpoint no parte de cero: continúa durante 800 pasos adicionales desde el estado ce-s1 (paso 1412) sobre el conjunto ArSarcasm-v2, con el objetivo declarado de mejorar el macro-F1 y el recall de las clases minoritarias. El resultado es mixto y el propio autor lo reconoce: la precisión global en test cae a 0,5060 frente al 0,7743 de la línea base mayoritaria (predecir siempre msa), aunque el macro-F1 sube a 0,2362 frente a 0,2000 y se obtienen recuperaciones no nulas en gulf (0,1242) y levant (0,2766), antes en 0.

Su relevancia actual es sobre todo metodológica y de trazabilidad: documenta con precisión inusual splits, denominadores, recalibraciones y pruebas de carga estricta (`strict=True`, 0 tensores faltantes o inesperados), y muestra un caso real de sobreajuste de clases minoritarias tras reequilibrado de pérdida. No es un modelo listo para producción sin una etapa adicional de calibración de umbrales o priors de clase.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Capa de clasificación (cabeza de 5 clases) sobre SovereignArabicLLM, preset small (transformer; detalles internos no disponibles) |
| Parámetros totales | 6.638.481 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 64 tokens (longitud de secuencia usada durante el entrenamiento: `seq <= 64`) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Árabe (texto de entrada); variedades objetivo: msa, egypt, gulf, levant, magreb |
| Licencia | Propietaria, Exclusive Movies Ltd (`proprietary-exclusive-movies-ltd`), ver `LICENSE` |
| Formato de pesos | Checkpoint PyTorch `ce-s1-trained-800-20261225.pt` (26.584.789 B, sha256 `b848eb5966ae204e5e25eda6be5c1045e4ea1f0af71ba2313661c722593802fb`) |

## Arquitectura y entrenamiento

El modelo reutiliza las representaciones de SovereignArabicLLM (preset small) y añade una cabeza de clasificación de 5 clases. El checkpoint contiene 76 tensores y se verificó con `load_state_dict(..., strict=True)` sin claves faltantes ni inesperadas; además se realizó una prueba de reanudación que confirma pesos idénticos tras guardar y recargar. La arquitectura interna de SovereignArabicLLM no se detalla en la información disponible.

El entrenamiento consiste en 800 pasos adicionales desde el checkpoint ce-s1 (paso 1412) sobre ArSarcasm-v2, con entropía cruzada ponderada por clase: pesos equilibrados para msa, egypt, gulf y levant, y magreb con peso 1,0 (solo 43 filas en todo el CSV de entrenamiento, 4 en dev y 2 en test; un peso de 57,9x se habría ajustado sobre cuatro filas). Se empleó AdamW con tasa 3e-4, calendario OneCycle durante 800 pasos, tamaño de lote 32, semilla 13 y un 10 % estratificado por clase retenido para dev. La primera pérdida fue 0,851252 y la de la última iteración 0,784795. El split explícito: msa 856 / egypt 267 / gulf 64 / levant 62 / magreb 4, n=1253, que incoa con los soportes documentados en la model card original del dataset (856/268/64/62/58, n=1308).

## Capacidades

- Clasificación de texto en cinco clases dialectales: msa, egypt, gulf, levant y magreb.
- Cabeza de clasificación sobre un encoder de lenguaje árabe preset small; inferencia por forward pass, sin generación autogenerada.
- Recuperación parcial de clases minoritarias: gulf pasa de 0 a 0,1242 de recall y levant de 0 a 0,2766 en test.
- No soporta tool calling, function calling, razonamiento multi-paso ni comportamiento de agente.
- No dispone de visión, audio ni modo thinking.
- No se declaran capacidades multilingües fuera del árabe; el campo de idiomas de Hugging Face aparece vacío.

## Casos de uso

- Clasificación de reseñas y comentarios árabes en monitoreo de marca: el modelo asigna una de las cinco variedades a cada texto; para volúmenes donde msa domina, conviene aplicar un umbral o prior de clase posterior para corregir la sobrepredicción de gulf y levant que documenta la propia model card.
- Etiquetado débil para destilación: usar las predicciones (aplicando calibración) como pseudo-etiquetas para entrenar un clasificador mayor o un modelo generativo que enrute el idioma según variante regional.
- Enrutamiento de contenido previo a TTS o traducción dialectal: usarlo como filtro de etapas para decidir si un texto se envía a un sistema especializado en egypt o gulf, nunca como clasificador definitivo.
- Auditoría de datasets propios: medir la proporción de msa frente a variedades por clase sospechosa antes de entrenar detectores de toxicidad o abuso, donde la cobertura de dialectos débiles es crítica.
- Investigación sobre reequilibrado de pérdidas: el propio autor documenta que la siguiente iteración debe ir por prior de clase o umbral de decisión y no por más pasos; el modelo es un caso base reproducible con semilla 13 y splices definidos.
- Experimentación académica de bajo coste: 6,64 millones de parámetros y un checkpoint de 26,6 MB permiten ejecutar barridos de hiperparámetros de forma masiva en GPU consumer sin cuellos de memoria.

## Benchmarks y rendimiento

| Split | Métrica | Antes (paso 1412) | Después (800 pasos) | Línea base mayoritaria |
|---|---|---|---|---|
| dev 1253 | accuracy | 0,7518 | 0,6696 | 0,6832 |
| dev 1253 | macro-F1 (5) | 0,2961 | 0,3589 | 0,2000 |
| dev 1253 | macro-F1 excl. msa | 0,1523 | 0,2411 | — |
| dev 1253 | macro-F1 4 clases | 0,3701 | 0,4486 | 0,2500 |
| test 3000 | accuracy | 0,5867 | 0,5060 | 0,7743 |
| test 3000 | macro-F1 (5) | 0,2028 | 0,2362 | 0,2000 |
| test 3000 | macro-F1 excl. msa | 0,0676 | 0,1254 | — |
| test 3000 | macro-F1 4 clases | 0,2535 | 0,2953 | 0,2500 |

| Variedad | Ejemplos test | Recall antes | Recall después | Precisión después |
|---|---|---|---|---|
| msa | 2323 | 0,6759 | 0,5717 | 0,8379 |
| egypt | 306 | 0,6209 | 0,4477 | 0,2473 |
| gulf | 322 | 0 (0/322) | 0,1242 (40/322) | 0,1724 |
| levant | 47 | 0 (0/47) | 0,2766 (13/47) | 0,0207 |
| magreb | 2 | 0 (0/2) | 0 (0/2) | no medible |

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 26,6 MB y tiene 6,64 millones de parámetros en punto flotante; en fp32 ocupa aproximadamente 26,5 MB y en fp16 unos 13,3 MB de pesos, más activaciones pequeñas dado `seq <= 64`.
- GPU recomendadas: cualquier GPU moderna sirve; este tamaño no requiere A100 ni H100, y una RTX 4090 o incluso integradas resultan sobredimensionadas.
- Cabe en GPU consumer y en CPU. La inferencia en lote con tamaño 32 es viable en CPU razonablemente rápida; no hay cifras de latencia ni throughput publicadas.
- Opciones de despliegue: al ser un checkpoint `.pt` propio de PyTorch, el despliegue típico es `load_state_dict(..., strict=True)` en un framework que reconstruya la cabeza y el encoder SovereignArabicLLM. No hay información sobre compatibilidad con vLLM, llama.cpp, Ollama o TGI, y no se publican pesos en GGUF ni safetensors.
- No existen cuantizaciones publicadas; el tamaño del tensor no lo requiere.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| mrex-sovereign-small-dialect-ce-s1-trained-800 | Cabeza de clasificación sobre SovereignArabicLLM small | 6.638.481 | 64 tokens | Acc test 0,5060; macro-F1 0,2362; línea base mayoritaria 0,7743 | Propietaria Exclusive Movies Ltd | HF, 0 descargas |
| Línea base mayoritaria (predecir msa) | Regla trivial | — | — | Acc test 0,7743; macro-F1 0,2000 | — | — |
| Estado ce-s1 (paso 1412) | Mismo modelo, checkpoint anterior | No disponible | 64 tokens | Acc test 0,5867; macro-F1 0,2028 | Propietaria | Referenciado en la model card |

No se dispone de datos comparativos con otros modelos árabes de clasificación dialectal en la información proporcionada.

## Limitaciones y advertencias

- La accuracy en test (0,5060) es inferior a la línea base mayoritaria (0,7743); el modelo no debe usarse sin calibración si la métrica prioritaria es la precisión global.
- Sobreajuste de clases minoritarias: precisión de levant 0,0207 (13 aciertos sobre 629 predicciones) y gulf 0,1724 indican que el clasificador sobrepredice variedades raras.
- magreb es efectivamente inmedible: 2 ejemplos en test y 4 en entrenamiento; el modelo no debe utilizarse para esa variedad.
- Riesgo de alucinación de clase: en textos ambiguos la cabeza tenderá a asignar gulf o levant con alta frecuencia.
- Contexto limitado a 64 tokens: textos largos requieren truncado o troceado previo.
- Licencia propietaria de Exclusive Movies Ltd; cualquier uso comercial exige revisar el archivo `LICENSE` y contactar con el titular. No es una licencia abierta.
- Documentación de datos controvertida: los soportes de dev del dataset original (856/268/64/62/58) no coinciden con los del split reproducido a partir de los CSV (856/267/64/62/4); conviene verificar la fuente de ArSarcasm-v2 antes de reutilizar el checkpoint como referencia.
- Solo hay disponibilidad en formato PyTorch y no hay cuantizaciones; los pesos no están en safetensors.
- El repositorio tiene 0 descargas y 0 likes, sin código de inferencia empaquetado ni configuración de pipeline más allá del check de `text-classification`.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/mrex-sovereign-small-dialect-ce-s1-trained-800-20261225
- Licencia: archivo `LICENSE` en la raíz del repositorio citado en la model card.
- Dataset citado: ArSarcasm-v2 (CSV fijados en el repositorio de entrenamiento, referenciados en la model card; no se proporciona URL directa).
- Checkpoint referenciado: `mrex-sovereign-small-dialect-ce-s1` (estado previo, paso 1412); no se aporta URL en la información disponible.
