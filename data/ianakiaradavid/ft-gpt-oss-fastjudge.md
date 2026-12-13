# ianakiaradavid/ft-gpt-oss-fastjudge

## Resumen

FastJudge · gpt-oss-20b es un adaptador LoRA de rango 16 entrenado sobre el modelo base `unsloth/gpt-oss-20b-BF16`, desarrollado por el usuario ianakiaradavid para la pista `ft-gpt-oss` de la competición White Circle Halo. Su función es actuar como juez generativo: recibe dos respuestas candidatas a un mismo prompt y devuelve una crítica breve junto con una elección en formato JSON sobre cuál es preferible. No es un modelo de chat general, sino una herramienta especializada en evaluación de preferencias.

El adaptador se entrenó con Halo SFT sobre 2.224 filas (1.112 pares presentados en ambos órdenes), generadas a partir de las revisiones independientes de dos modelos profesores a través de OpenRouter. El checkpoint final corresponde al paso 264 tras dos épocas, con un tiempo de entrenamiento de 803,7 segundos en una única RTX PRO 6000. El modelo base `gpt-oss-20b` es un transformer denso de 20.000 millones de parámetros con ventana de contexto de 131.072 tokens, aunque la model card no detalla estos datos de forma explícita.

La relevancia del adaptador reside en su mejora medida sobre el modelo base en RewardBench 2: +21,89 puntos porcentuales en la métrica de tres pasadas, +38,34 puntos en la tasa de JSON estricto en la primera pasada y una reducción drástica de bucles repetitivos (de 194 a 5 sobre 10.578 llamadas), además de un recorte del 60% en tokens de salida medios. Es un ejemplo de ajuste fino eficiente (LoRA de rango 16) para una tarea de evaluación concreta con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32, dropout 0,05) sobre transformer denso gpt-oss-20b; adaptadores en `q_proj`, `k_proj`, `v_proj`, `o_proj` |
| Parametros totales | Modelo base: 20.000 millones (aproximado, no confirmado en la model card); adaptador LoRA: no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usó secuencias de 4.096 tokens y la evaluación un límite de salida de 1.024 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base se referencia en BF16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 (el framework Halo tiene su propia licencia) |
| Formato de pesos | safetensors (adaptador PEFT); modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/gpt-oss-20b-BF16`, fijado en el commit `cc89b3e7fd423253264883a80a4fa5abc619649f`, que permanece congelado durante el entrenamiento. Se trata de un LoRA de rango 16 con alpha 32 y dropout 0,05 sobre las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento usó el pipeline SFT estándar de Halo, con tasa de aprendizaje 0,0001, schedule coseno, secuencias de 4.096 tokens y semilla 17, configurado en `configs/ft_gpt_oss_datadoctor/ft_gpt_oss_20b_datadoctor_1gpu.yaml`.

Los datos de entrenamiento provienen de 1.112 pares retenidos, cada uno revisado de forma independiente por dos profesores (`deepseek/deepseek-v4.1-flash-1017` y `openai/gpt-6-luna` vía OpenRouter); su acuerdo constituye la etiqueta. Cada par se presentó en ambos órdenes, generando 2.224 filas, de las que Halo separó 2.112 para entrenamiento y 112 para validación interna. El autor advierte que al reconstruir el split con semilla 42, 104 de las 112 filas de validación interna tenían una copia invertida en entrenamiento, lo que supone una fuga de datos relevante. El fichero de validación separado de 248 filas quedó fuera de ese split. El adaptador final tiene SHA-256 `360f459d8ab23896367694b7329ca6f92e1cb64e823c6146e9c181662318ee97`.

## Capacidades

- Evaluación de preferencias entre dos respuestas candidatas: devuelve una crítica breve y una elección en JSON.
- Generación de veredictos en formato JSON estricto (99,65% en primera pasada frente a 61,31% del base).
- Razonamiento comparativo de pares en ambos órdenes (presentación A/B y B/A).
- Salida concisa: media de 84,7 tokens en primera pasada frente a 211,4 del base.
- Baja tasa de bucles repetitivos: 5 de 10.578 llamadas en primera pasada frente a 194 del base.
- No se ha establecido rendimiento en chat general ni en benchmarks formales de conversación.
- Soporte de tool calling, function calling, agentes o visión: no disponible (no documentado).
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Evaluación automática de respuestas en pipelines de RLHF/DPO: el adaptador puede puntuar pares de respuestas generadas por modelos candidatos y producir una preferencia estructurada en JSON, integrándose como juez en un bucle de entrenamiento por refuerzo con retroalimentación humana simulada.
- Filtrado de datos sintéticos: dado un par de salidas de un modelo generador, FastJudge selecciona la de mayor calidad para construir datasets de instrucciones, reduciendo coste frente a revisión humana.
- Control de calidad en producción de asistentes: comparar la respuesta de un modelo desplegado contra una respuesta de referencia y registrar la crítica en JSON para auditoría posterior.
- Investigación en preferencias: análisis de sesgos de preferencia entre pares de respuestas, con la ventaja de que el adaptador emite veredictos legibles y estructurados que facilitan el análisis estadístico.
- Evaluación comparativa de checkpoints: al comparar dos versiones de un mismo modelo sobre el mismo prompt, el juez determina cuál mejora, útil en iteraciones de ajuste fino.
- Reducción de coste de inferencia en evaluación: con una media de 84,7 tokens de salida frente a 211,4 del base y un tiempo de evaluación de 351,8 s frente a 670,2 s en la primera pasada, abarata sustancialmente los barridos de evaluación a gran escala.
- Detección de respuestas degeneradas: su baja tasa de bucles y su JSON estricto permiten usar el veredicto como señal de validez de la respuesta evaluada.

## Benchmarks y rendimiento

Resultados en RewardBench 2 (1.763 ítems no empatados, 5.289 llamadas en tres pasadas; evaluación con vLLM 0.32.0 y hasta 128 peticiones concurrentes):

| Medida | Base | FastJudge |
|---|---:|---:|
| Tres aciertos en tres pasadas sobre los mismos ítems | 2.444 / 5.289 (46,21%) | 3.602 / 5.289 (68,10%) |
| Tres aciertos en primera pasada | 812 / 1.763 (46,06%) | 1.212 / 1.763 (68,74%) |
| Seis aciertos en primera pasada | 31,37% | 57,68% |
| Acierto en 9.348 llamadas con dos veredictos legibles | 81,18% | 86,01% |
| JSON estricto en primera pasada | 61,31% | 99,65% |
| Bucles descontrolados en primera pasada | 194 / 10.578 | 5 / 10.578 |
| Tokens de salida medios en primera pasada | 211,4 | 84,7 |
| Tiempo de evaluación tras arranque del servidor, primera pasada | 670,2 s | 351,8 s |

La ganancia primaria es de +21,89 puntos porcentuales en tres pasadas. En primera pasada, FastJudge resolvió en solitario 517 ítems y el base 117. En el subconjunto de 9.348 comparaciones con ambos veredictos legibles, la ganancia fue de +4,84 puntos (intervalo del 95%: +3,85 a +5,82, agrupado por ítem); matemáticas bajó 0,64 puntos y el seguimiento preciso de instrucciones 1,03. Con razonamiento desactivado en FastJudge frente al base con razonamiento activado, ganó 199 ítems frente a 177 (+7,33 puntos, intervalo pareado del 95%: +1,33 a +13,67), con 85,15 tokens medios frente a 246,39. Tras excluir 36 ítems de RewardBench 2 con solapamiento de respuesta, la ganancia en primera pasada fue de +22,92 puntos; incluyendo críticas (37 ítems) quedó en +22,88. Los límites de entrada afectaron a 1.040 de 1.763 ítems; en el análisis exploratorio de los 723 restantes la ganancia agrupada fue de +15,58 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 20.000 millones de parámetros en BF16, lo que requiere aproximadamente 40 GB solo para pesos, más caché KV y overhead del adaptador.
- GPU recomendadas: el entrenamiento se realizó en una RTX PRO 6000; para inferencia se usó vLLM 0.32.0 con hasta 128 peticiones concurrentes. GPU de 80 GB (A100, H100) son adecuadas para BF16; GPUs de 24 GB (RTX 4090) requerirían cuantización del base, no documentada en la model card.
- Cabe en GPU de consumo: no confirmado; requiere cuantización del modelo base, no especificada por el autor.
- Opciones de despliegue: vLLM (usado en la evaluación, mediante `serve_vllm`), PEFT para cargar el adaptador junto al base fijado. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la primera pasada de RewardBench 2, 351,8 s para 10.578 llamadas con hasta 128 peticiones concurrentes en vLLM; el base tardó 670,2 s. No se aportan medidas aisladas de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RewardBench 2 (tres pasadas) | JSON estricto | Licencia |
|---|---|---|---|---|---|
| FastJudge · gpt-oss-20b | 20.000 M (base) + LoRA r16 | No disponible (entrenamiento a 4.096) | 68,10% | 99,65% | Apache-2.0 |
| gpt-oss-20b (base) | 20.000 M | No disponible | 46,21% | 61,31% | Apache-2.0 |
| Jueces generativos genéricos de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores jueces comparables en la información proporcionada; la comparación se limita al modelo base frente al que se midió la mejora.

## Limitaciones y advertencias

- Fuga de datos en el split: 104 de las 112 filas de validación interna tenían una copia invertida en entrenamiento al reconstruir el split con semilla 42, lo que puede inflar las métricas reportadas.
- El rendimiento en chat general no se ha establecido en ningún benchmark formal; el modelo está especializado exclusivamente en evaluación de pares.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Los límites de entrada (1.600 caracteres de prompt, 2.000 por respuesta) afectaron a 1.040 de 1.763 ítems de RewardBench 2; en los 723 restantes la ganancia exploratoria baja a +15,58 puntos.
- En el subconjunto de veredictos legibles, matemáticas empeoró 0,64 puntos y el seguimiento preciso de instrucciones 1,03 puntos.
- Uso declarado: solo para investigación de preferencias. No se documenta validación para uso comercial en producción.
- El framework Halo tiene su propia licencia, distinta de la Apache-2.0 del modelo y del adaptador.
- Riesgo de alucinación en las críticas generadas: no se han publicado métricas de fidelidad de las explicaciones, solo de la elección.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ianakiaradavid/ft-gpt-oss-fastjudge
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16 (commit `cc89b3e7fd423253264883a80a4fa5abc619649f`)
- Dataset de entrenamiento: `ft/gpt-oss-datadoctor` en el commit `9b402a9fbf5b4a60fafafb44bf2b84952675665e`
- Scripts de evaluación y plantillas: `scripts/competition/ft_gpt_oss_datadoctor/` y `jinja-templates/gpt-oss/gpt-oss-multiturn.jinja`
- Detalles de la competición: `competition/SUBMISSION_DETAILS.md`
- Configuración de entrenamiento: `configs/ft_gpt_oss_datadoctor/ft_gpt_oss_20b_datadoctor_1gpu.yaml`
- RewardBench 2: no se proporciona URL en la información disponible.
