# einarolafsson/toxoplasma-plaque-segmentation-cpsam-r7

## Resumen

Toxoplasma Plaque v5 (clave de zoo `toxoplasma_plaque_v5`, pesos `cpsam_plaque_r7`) es un modelo de segmentación de imágenes especializado en la detección de placas de *Toxoplasma gondii* en pocillos de ensayo de placas teñidos con cristal violeta. Lo desarrolla el autor de Hugging Face einarolafsson como parte del proyecto spaCR (model zoo), y es el modelo por defecto para placas en spaCR desde el 17 de octubre de 2026.

Técnicamente es un ajuste fino de cpsam_v2, el modelo Cellpose-SAM de segmentación celular general, adaptado a un dominio muy concreto de microscopía de laboratorio. El entrenamiento se realizó sobre 1.201 campos curados (con 153 campos de validación) procedentes de placas de laboratorio Gel Doc, placas de laboratorio, figuras publicadas y rondas previas de curación, durante 100 épocas.

Su relevancia radica en que sustituye a versiones anteriores (v3 y v4) con una mejora medible en el conjunto de test de 153 campos y 6.540 placas, manteniendo la compatibilidad con el ecosistema Cellpose y con el pipeline de spaCR. El repositorio ocupa 1,2 GB y se distribuye con licencia CC-BY-4.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cellpose-SAM (cpsam_v2), modelo de segmentación de imágenes |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin componente de texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (pesos `cpsam_plaque_r7`, repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de cpsam_v2, la variante Cellpose-SAM de segmentación celular, y se ajusta durante 100 épocas sobre un conjunto de datos curado de 1.201 campos. El conjunto de datos (revisión 91d4f1cd, 15 de octubre de 2026) no es público e incluye 1.507 máscaras, de las cuales 190 son máscaras corregidas del dataset y 1.317 se guardaron o mantuvieron en revisión; algunas máscaras de Gel Doc son borradores de toxoplasma_plaque_v3 aceptados sin cambios. Se reservaron 153 campos para validación y el conjunto de test consta de otros 153 campos con 6.540 placas que nunca se usaron para entrenamiento ni para selección de checkpoint.

El checkpoint publicado es el de la época 100. La regla del mantenedor es que un checkpoint anterior solo lo sustituye si es mejor en todas las métricas y en todos los dominios. El entrenamiento finalizó el 16 de octubre de 2026. No se detalla en la información disponible si hubo RLHF, DPO ni otras técnicas de alineación, ni innovaciones como decodificación especulativa (no aplicables a un modelo de segmentación).

## Capacidades

- Segmentación de placas de *Toxoplasma gondii* en pocillos de ensayo de placas teñidos con cristal violeta.
- Segmentación de imágenes de microscopía en el pipeline de Cellpose / Cellpose-SAM.
- Integración directa con spaCR como modelo de placas por defecto (`plaque_model = toxoplasma_plaque_v5`); spaCR descarga y verifica los pesos en el primer uso.
- Comparación documentada frente a versiones anteriores (v3 y v4) y frente al modelo stock, con intervalos bootstrap del 95 %.
- No dispone de capacidades de texto, tool calling, agentes ni multilingüismo (es un modelo de visión especializado).

## Casos de uso

- Análisis automatizado de ensayos de placas de *Toxoplasma gondii*: el modelo segmenta las placas en pocillos teñidos con cristal violeta, sustituyendo el conteo manual y estandarizando la cuantificación entre operadores.
- Flujo de trabajo en spaCR: al configurar `plaque_model = toxoplasma_plaque_v5`, spaCR descarga los pesos verificados y aplica la segmentación dentro del pipeline de análisis de imágenes de laboratorio.
- Procesamiento de placas de laboratorio Gel Doc: aunque la model card recomienda `toxoplasma_plaque_v3` para pocillos Gel Doc (F1 de objeto 0,954 frente a 0,868 en los campos de test de Gel Doc), v5 sigue siendo utilizable y comparable mediante los archivos de scorecard.
- Comparación de versiones en control de calidad: el archivo `qc/scorecard_vs_v3_v4_stock.json` permite contrastar v5 con v3, v4 y el modelo stock sobre los mismos campos, con intervalos bootstrap del 95 % y sobre los 81 campos que ni v3 ni v4 vieron.
- Reproducibilidad de experimentos: al fijar la clave del zoo `toxoplasma_plaque_v5` en spaCR, los análisis pueden reproducirse con los mismos pesos y la misma versión del modelo.
- Integración en pipelines de imagen biology personalizados: al estar basado en Cellpose-SAM, puede cargarse en flujos que ya usan Cellpose para segmentación de imágenes de microscopía, aunque la información disponible no detalla la API exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos detallados en la información disponible. La model card menciona que el archivo `qc/scorecard_vs_v3_v4_stock.json` contiene comparativas de v5 frente a v3, v4 y el modelo stock sobre los mismos campos, con intervalos bootstrap del 95 %, y que v3 obtiene un F1 de objeto de 0,954 frente a 0,868 en los campos de test de Gel Doc. No se incluyen en la información proporcionada los valores concretos de v5 en dichos scorecards.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: spaCR (descarga y verificación de pesos automáticas); al estar basado en Cellpose-SAM, es compatible con el ecosistema Cellpose. No se detallan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de segmentación de imágenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| toxoplasma_plaque_v5 (este) | Cellpose-SAM ajustado | Placas de *Toxoplasma* en ensayos con cristal violeta; modelo por defecto en spaCR | CC-BY-4.0 | Hugging Face (einarolafsson) |
| toxoplasma_plaque_v3 | Cellpose-SAM ajustado | Recomendado para pocillos Gel Doc (F1 de objeto 0,954 frente a 0,868 en campos de test de Gel Doc) | no disponible | spaCR model zoo |
| toxoplasma_plaque_v4 | Cellpose-SAM ajustado | Seleccionable en spaCR; comparado frente a v3 y v5 en el scorecard | no disponible | spaCR model zoo |
| cpsam_v2 (stock) | Cellpose-SAM base | Segmentación celular general; punto de partida del ajuste fino | no disponible | Hugging Face (mouseland/cellpose-sam) |

No se dispone de datos de parámetros, contexto ni rendimiento detallado de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- El conjunto de datos de entrenamiento (revisión 91d4f1cd) no es público, lo que limita la reproducibilidad del ajuste fino.
- El modelo está especializado únicamente en placas de *Toxoplasma gondii* en ensayos de placas teñidos con cristal violeta; su uso fuera de ese dominio no está validado.
- Para pocillos Gel Doc, la model card recomienda `toxoplasma_plaque_v3` en lugar de v5 (F1 de objeto 0,954 frente a 0,868 en los campos de test de Gel Doc).
- Algunas máscaras de Gel Doc del conjunto de entrenamiento son borradores de v3 aceptados sin cambios, lo que puede introducir sesgo hacia el comportamiento de v3 en ese dominio.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o negativos en la segmentación de placas, no cuantificado en la información disponible.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario citar al autor y la licencia.
- No se detallan sesgos conocidos, limitaciones de idioma (no aplica) ni caveats de producción adicionales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/einarolafsson/toxoplasma-plaque-segmentation-cpsam-r7
- Modelo stock cpsam_v2: https://huggingface.co/mouseland/cellpose-sam/blob/main/cpsam_v2
- Repositorio spaCR: https://github.com/EinarOlafsson/spacr
- Scorecard de comparación (referenciado en la model card): `qc/scorecard_vs_v3_v4_stock.json`
