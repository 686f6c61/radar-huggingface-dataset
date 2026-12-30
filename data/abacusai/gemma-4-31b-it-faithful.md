# abacusai/gemma-4-31B-it-faithful

## Resumen

gemma-4-31B-it-faithful es una variante modificada de `google/gemma-4-31B-it` publicada por Abacus.AI que incorpora una DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion de 5,2 MB aplicado en tiempo de inferencia y ya fusionado en los pesos. El objetivo es reducir la tasa de alucinacion en tareas de resumen y respuesta anclada a documentos: el modelo mantiene las salidas atadas al texto fuente y evita hechos externos, cifras, nombres o causas inventadas.

La modificacion afecta solo a los pesos `mlp.down_proj` de las capas de texto (60 tensores), que han sido reescalados; el resto de tensores son identicos al modelo base en la revision `842da3794eaa0b77d5f08bae87a17459d91ff475`. Segun la model card, la tasa de alucinacion HHEM-2.1-Open sobre el conjunto publico de Vectara cae del 6,58% al 0,20%, y FACTS Grounding pasa de 78,8 a 84,8.

El modelo tiene 31,3 mil millones de parametros, se distribuye en safetensors en bf16 (62,6 GB) y en builds GGUF, usa licencia Apache 2.0 y esta pensado para resumen fiel, citas verificables y tareas de grounding documental, donde la fiabilidad factual prima sobre la expresividad generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); segun los modulos usados en la model card (`AutoModelForMultimodalLM`, `mmproj`), la familia base admite entrada multimodal |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; en las tablas de GGUF se referencia memoria a 32K de contexto y el ejemplo de llama.cpp usa `-c 32768` |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector multimodal en F32 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (la del modelo base; ver LICENSE y NOTICE) |
| Formato de pesos | safetensors (shards de bf16, 62,6 GB de repo) y GGUF |

## Arquitectura y entrenamiento

Se trata de un transformer de 31,3 mil millones de parametros obtenido de `google/gemma-4-31B-it`, un modelo multimodal de la familia Gemma 4 (el repositorio incluye `AutoProcessor` y un proyector `mmproj` para entrada de imagenes en GGUF). No hay datos en la informacion disponible sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de RLHF o DPO. La model card indica que la modificacion propuesta por Abacus.AI no consiste en un fine-tune ni en un adaptador: se trata de una DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion de 5,2 MB que altera el comportamiento del modelo en inferencia sin system prompt adicional.

En esta version los niveles de activacion ya estan fusionados en los pesos: los 60 tensores `mlp.down_proj` de las capas de texto han sido reescalados y el resto de tensores son identicos al base en la revision `842da3794eaa0b77d5f08bae87a17459d91ff475`. Los pesos se almacenan en shards mas pequenos que los del base; tokenizer, chat template, procesador y ficheros de configuracion no cambian. La configuracion recomendada es bf16 con el modo thinking desactivado (`enable_thinking=False` en el chat template, que es el valor por defecto y el usado en todas las metricas reportadas).

## Capacidades

- Generacion de texto y resumen anclado a un documento fuente, con foco en la fidelidad factual.
- Reduccion de alucinacion en cifras, nombres y causas emitidos sobre un texto de referencia.
- Resumen de documentos largos: la model card reporta pruebas con articulos de 500 a 3.000 palabras.
- Respuesta a preguntas grounded sobre documentos (evaluado con FACTS Grounding).
- Capacidades multimodales heredadas del base, mediante el proyector `mmproj` en GGUF y `AutoModelForMultimodalLM` en transformers.
- Chat multi-turno con el chat template del modelo base (no modificado).
- Modo thinking heredado del base, desactivado por defecto y no usado en las metricas publicadas.
- Multiples niveles de cuantizacion GGUF para despliegue local.
- Soporte de servido en vLLM y llama.cpp/Ollama.

## Casos de uso

- Resumen automatico de informes regulatorios o financieros: el modelo genera resumenes ceñidos al documento, lo que reduce el riesgo de introducir cifras o afirmaciones no presentes en el original; la model card reporta tasas de error real de 2,6% y 2,5% frente a 14,1% y 8,5% del base segun dos jueces.
- Grounded QA en bases de conocimiento internas: en pipelines RAG donde el riesgo de alucinacion es critico, el modelo eleva FACTS Grounding de 78,8 a 84,8 sobre el conjunto publico.
- Verificacion y reescritura de resumenes existentes: reescribir resumenes generados por otros sistemas para eliminar hechos no soportados, usando el documento fuente como unica evidencia.
- Generacion de actas y notas de reunion con citas verificables: el modelo mantiene las salidas atadas al texto transcrito, lo que reduce la necesidad de revision manual en entornos legales o de compliance.
- Atencion al cliente con documentacion tecnica: respuestas ancladas a manuales de producto en un despliegue vLLM con BF16 o llama.cpp con Q4_K_M y 32K de contexto.
- Analisis de documentos largos (500-3.000 palabras por la evidencia de la model card): extraccion de puntos clave en informes, papers o articulos sin introducir hechos externos.
- Despliegue en equipos con GPU de consumo mediante cuantizacion GGUF (IQ4_XS a Q4_K_M permiten inferencia en tarjetas de 24 GB).
- Evaluacion de fiabilidad factual en laboratorio: el modelo junto con el base sin DIAL (`abacusai/gemma-4-31B-it-GGUF`) sirve como par de comparacion controlado para medir el efecto de la DIAL.

## Benchmarks y rendimiento

| Metrica | Base | Con DIAL | Cambio |
|---|---:|---:|---:|
| HHEM-2.1-Open (Vectara, 1.006 documentos, menor es mejor) | 6,58% | 0,20% | −6,38 puntos |
| Resumenes con error real, juez 1 (menor es mejor) | 14,1% | 2,6% | −11,5 puntos |
| Resumenes con error real, juez 2 (menor es mejor) | 8,5% | 2,5% | −6,1 puntos |
| Hechos clave cubiertos, juez 1 (mayor es mejor) | 62,6% | 69,8% | +7,2 puntos |
| Hechos clave cubiertos, juez 2 (mayor es mejor) | 72,8% | 74,9% | +2,1 puntos |
| FACTS Grounding, conjunto publico (860 preguntas, mayor es mejor) | 78,8 | 84,8 | +5,9 puntos |
| HHEM en 500 articulos largos propios (menor es mejor) | 2,80% | 0,00% | −2,80 puntos |
| Tasa de respuesta | 99,7% | 100% | +0,3 puntos |

Todas las metricas son runs propios de Abacus.AI, no entradas de leaderboard, con decodificacion greedy y thinking desactivado. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- BF16 (pesos completos): 62,6 GB de pesos; no cabe en GPU de consumo, requiere multiples GPU o GPU de datacenter.
- GGUF con contexto de 32K (segun la tabla de la model card):
  - IQ4_XS: 16,74 GB de pesos, 20,0 GiB de memoria GPU.
  - Q4_K_M: 18,69 GB de pesos, 21,8 GiB de memoria GPU.
  - Q5_K_M: 21,85 GB de pesos, 24,7 GiB de memoria GPU.
  - Q6_K: 25,20 GB de pesos, 27,9 GiB de memoria GPU.
  - Q8_0: 32,64 GB de pesos, 34,8 GiB de memoria GPU.
  - Proyector multimodal: `mmproj-gemma-4-31B-it-faithful-F32.gguf`, 2,30 GB adicionales para entrada de imagenes.
  - Matriz de importancia: `imatrix.gguf`, 0,03 GB.
- En GPU de consumo de 24 GB caben IQ4_XS, Q4_K_M y posiblemente Q5_K_M justo en el limite de 24,7 GiB (no cabe en 24 GB exactos); Q6_K y Q8_0 requieren 32 GB o mas.
- Opciones de despliegue: transformers (`AutoModelForMultimodalLM`, dtype bfloat16, `device_map="auto"`), vLLM (`vllm serve ... --dtype bfloat16`), llama.cpp (`llama-server -hf ...:Q4_K_M --jinja -c 32768 --temp 0`), Ollama (`ollama run hf.co/abacusai/gemma-4-31B-it-faithful-GGUF:Q4_K_M`) y LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abacusai/gemma-4-31B-it-faithful | 31,3B | no disponible (ejemplos a 32K) | Fidelidad factual y reduccion de alucinacion | Apache 2.0 | Hugging Face, safetensors y GGUF |
| google/gemma-4-31B-it (base) | 31,3B | no disponible | Modelo generalista con modo thinking | Apache 2.0 (segun este repo) | Hugging Face |
| abacusai/gemma-4-31B-it-GGUF (base sin DIAL) | 31,3B | no disponible | Base sin modificacion, para comparacion controlada | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos de fidelidad comparable en la informacion proporcionada, por lo que no se puede establecer una comparativa cuantitativa con alternativas de otras familias.

## Limitaciones y advertencias

- Todos los resultados son runs propios de Abacus.AI y no entradas de leaderboard; no hay verificacion independiente fuera de los dos jueces citados en la model card.
- Los resultados se obtuvieron con decodificacion greedy y thinking desactivado; el comportamiento con thinking activado o muestreo no esta documentado.
- La DIAL modifica los pesos `mlp.down_proj`; no se especifica el impacto en otras capacidades del base (codigo, matematicas, razonamiento general, vision) ni si sufre regresiones fuera del dominio de fidelidad.
- El modelo no esta respaldado por Google ("Not endorsed by Google"), aunque la licencia es la del base.
- Tocono de idiomas no disponible: no se puede confirmar el soporte multilingue de esta variante.
- Riesgo de alucinacion reducido pero no nulo: 2 resumenes marcados de 1.006 en HHEM y 2,5-2,6% de errores reales segun los jueces; siguen existiendo fallos.
- No se han publicado evaluaciones de seguridad, sesgos ni robustez adversarial.
- La model card esta incompleta (el texto final "Fine print" aparece cortado), por lo que puede faltar informacion relevante del autor.

## Enlaces

- Hugging Face: https://huggingface.co/abacusai/gemma-4-31B-it-faithful
- GGUF de esta variante: https://huggingface.co/abacusai/gemma-4-31B-it-faithful-GGUF
- GGUF del modelo base para comparacion: https://huggingface.co/abacusai/gemma-4-31B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Perfil de Abacus.AI en Hugging Face: https://huggingface.co/abacusai
- Web de Abacus.AI: https://abacus.ai
