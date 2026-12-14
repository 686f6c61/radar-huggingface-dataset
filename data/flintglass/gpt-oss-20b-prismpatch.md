# flintglass/GPT-OSS-20B-PrismPatch

## Resumen

GPT-OSS-20B-PrismPatch es un ajuste fino supervisado (SFT) mediante LoRA de rango 32 sobre el modelo abierto openai/gpt-oss-20b, desarrollado por Flintglass Labs. Su proposito es especializar al modelo base en la generacion de parches de codigo quirurgicos en formato SEARCH/REPLACE, el formato que utilizan herramientas de agente programador como Aider, Cline o Roo Code para aplicar ediciones sobre ficheros existentes.

El modelo se entrena exclusivamente sobre el corpus sintetico PrismPatch-Hard-Corpus, compuesto por correcciones de bugs verificadas por ejecucion, sin comentarios y distribuidas en 14 dominios de ingenieria. La propuesta de valor es reducir el numero de tokens generados y aumentar la tasa de aplicacion exacta del parche, manteniendo la licencia Apache-2.0 del modelo base.

Al estar construido sobre gpt-oss-20b, hereda su arquitectura y su ventana de contexto, si bien la model card no detalla estos parametros. La ficha se centra en lo que el autor documenta: el pipeline de entrenamiento, la evaluacion sobre el conjunto PrismPatch-Hard y el uso previsto en agentes de codigo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de openai/gpt-oss-20b) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en el repo principal; GGUF disponible en repositorio separado |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA de rango 32 (r=32) realizado con Tinker sobre openai/gpt-oss-20b. No se modifica la arquitectura del modelo base; el ajuste se aplica sobre los pesos originales y se publica en BF16. La model card no especifica el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de su origen sintetico.

El corpus de entrenamiento, flintglass/PrismPatch-Hard-Corpus, es 100% sintetico y fue generado por un pipeline dual verificado por ejecucion que combina google/gemma-4-26b-a4b-it y openai/gpt-oss-120b. Contiene parches SEARCH/REPLACE quirurgicos con comentarios eliminados mediante tokenize, repartidos en 14 dominios de ingenieria. Los splits de train, validation y hard_test usan dominios y modulos estrictamente disjuntos. El checkpoint publicado corresponde a la epoca 2, seleccionada sobre validation.jsonl (300 parches en 2 dominios disjuntos) con un Surgical Pass@1 de validacion del 88,00%. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion de parches de codigo en formato SEARCH/REPLACE para herramientas de agente programador (Aider, Cline, Roo Code).
- Aplicacion quirurgica de ediciones: el modelo tiende a modificar pocas lineas (media de 2,97 lineas cambiadas frente a 3,73 del base).
- Generacion de diffs de git y correccion de bugs en codigo existente.
- Razonamiento de multiples pasos orientado a localizar y corregir el fragmento exacto.
- Salida compacta: media de 81,2 tokens por parche, un 53,2% menos que el modelo base.
- Capacidades generales de generacion de texto y conversacion heredadas de gpt-oss-20b.
- Soporte de tool calling y function calling: no documentado en la model card.
- Capacidades multilingues: limitadas al ingles segun el campo language.

## Casos de uso

- Agente de correccion de bugs en local: integrado en Aider o Cline, el modelo recibe un fichero y una descripcion del fallo y devuelve un bloque SEARCH/REPLACE aplicable directamente, con una tasa de aplicacion exacta del 98,20% medida en el conjunto de evaluacion.
- Revision automatizada de pull requests: combinado con el corpus complementario PrismDiff, puede generar sugerencias de parche sobre el diff de una PR para que el revisor las aplique con un clic.
- Pipeline de CI con autocorreccion: ante un test que falla, el modelo propone un parche minimo sobre el fichero afectado y el pipeline lo valida ejecutando la suite de tests antes de commitear.
- Migraciones de codigo acotadas: renombrados de API, cambios de firma o sustituciones de patrones en las que el modelo debe tocar solo las lineas relevantes sin reescribir el fichero completo.
- Asistente de codigo en IDE con recursos limitados: al generar respuestas cortas (81 tokens de media) reduce el coste por edicion y la latencia percibida en comparacion con el modelo base.
- Correccion de errores en dominios de ingenieria concretos: el entrenamiento cubre 14 dominios, lo que permite usarlo en tareas de mantenimiento de codigo dentro de esos ambitos con mayor precision que el base.
- Generacion de parches en entornos sin conectividad: al publicarse cuantizaciones GGUF en un repositorio aparte, puede desplegarse con llama.cpp u Ollama en estaciones de trabajo locales.

## Benchmarks y rendimiento

Evaluacion sobre PrismPatch-Hard (hard_test, n=500 parches quirurgicos, 4 dominios no vistos), temperatura 0,0 y max_tokens 512, en sandbox de Python 3.10 contra regression_tests, repro_test y holdout_edge_tests ocultos:

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| GPT-OSS-20B-PrismPatch (Ep 2) | 86,80% | 86,80% | 98,20% | 2,97 | 81,2 |
| openai/gpt-oss-20b (base) | 82,60% | 83,80% | 90,20% | 3,73 | 173,6 |
| Gemma-4-31B-IT | 89,80% | 90,00% | 98,00% | 3,55 | 122,1 |
| Qwen3.8-27B | 87,00% | 87,80% | 96,40% | 3,48 | 127,9 |
| GPT-OSS-120B | 85,60% | 87,20% | 93,20% | 4,66 | 186,1 |
| Qwen3.6-35B-A3B | 85,40% | 87,60% | 99,00% | 3,86 | 138,3 |
| DeepSeek-V3.2 | 61,60% | 63,80% | 67,60% | 4,49 | 324,1 |

Los baselines de modelos frontera se evaluaron zero-shot sin ajuste sobre este corpus. El modelo supera al base en 4,20 puntos de Surgical Pass@1 y reduce tokens y lineas modificadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 42,8 GB en BF16, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp, Ollama u otros runners compatibles con GGUF a traves del repositorio flintglass/GPT-OSS-20B-PrismPatch-GGUF; para BF16, cualquier framework que cargue safetensors.
- Latencia y throughput: no disponibles. Como referencia indirecta, la salida media es de 81,2 tokens por parche.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Surgical Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS-20B-PrismPatch | no disponible | no disponible | 86,80% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| openai/gpt-oss-20b | no disponible | no disponible | 82,60% | Apache-2.0 | Hugging Face |
| Qwen3.8-27B | no disponible | no disponible | 87,00% | no disponible | no disponible |
| Gemma-4-31B-IT | no disponible | no disponible | 89,80% | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de informacion sobre parametros, contexto ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en otros idiomas no esta evaluado.
- El corpus es 100% sintetico y generado por el mismo pipeline dual; puede no cubrir la variabilidad de codigo real.
- Los dominios de evaluacion son disjuntos de los de entrenamiento, pero proceden del mismo generador, lo que puede inflar las metricas respecto a codigo de produccion.
- Riesgo de alucinacion: el modelo puede generar bloques SEARCH/REPLACE que no coincidan exactamente con el fichero original; la tasa de aplicacion exacta es del 98,20%, no del 100%.
- Especializado en parches quirurgicos; su rendimiento en tareas generales de generacion de codigo no se documenta y puede degradarse respecto al base.
- No hay informacion sobre sesgos, uso comercial mas alla de la licencia Apache-2.0, ni sobre el soporte de tool calling en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPatch
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Cuantizaciones GGUF: https://huggingface.co/flintglass/GPT-OSS-20B-PrismPatch-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Corpus complementario PrismDiff: https://huggingface.co/datasets/flintglass/PrismDiff-Hard-Corpus
- Demo PrismDiff: https://huggingface.co/spaces/flintglass/PrismDiff-Demo
