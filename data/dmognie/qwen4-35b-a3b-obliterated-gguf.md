# dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF es una distribucion de pesos cuantizados en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, que a su vez es una version "abliterated" (con el comportamiento de rechazo eliminado) del Qwen/Qwen4-35B-A3B del equipo Qwen. El repositorio lo mantiene el usuario dmognie y su unico trabajo es la conversion y cuantizacion; el merito del modelo base corresponde al equipo Qwen y a OBLITERATUS. Se publica bajo licencia Apache-2.0.

El modelo subyacente es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y aproximadamente 3B parametros activos por token, segun indica el propio nombre. Los pesos reales del repositorio suman 55.518.065.792 parametros (unos 55,5B), un dato que conviene tener en cuenta porque difiere de la etiqueta comercial de 35B. La arquitectura GGUF declarada es `qwen4exp` y el modelo incluye una tabla de embeddings por capa (`per_layer_token_embd.weight`) de gran tamano, de unos 14 GB en la cuantizacion Q4_K_M.

Su relevancia practica es doble: por un lado ofrece una via de despliegue en llama.cpp de un modelo Qwen4 MoE con contexto configurable, y por otro elimina los rechazos del modelo original, lo que lo hace atractivo para casos de uso donde el filtrado por politicas resulta limitante, pero tambien incrementa los riesgos de contenido y de cumplimiento normativo. El repositorio no incluye el proyector de vision (mmproj), por lo que es exclusivamente texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), arquitectura GGUF `qwen4exp` |
| Parametros totales | 55.518.065.792 (segun safetensors); etiqueta comercial 35B |
| Parametros activos | aproximadamente 3B por token (segun denominacion A3B) |
| Longitud de contexto | no disponible en la informacion; el ejemplo de uso configura `-c 32768` |
| Tipos de cuantizacion | Q4_K_M (35,5 GB), Q6_K (50,6 GB), Q8_0 (59,1 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 145,2 GB |
| Modelo base | OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (a su vez derivado de Qwen/Qwen4-35B-A3B) |
| Vision | no incluida (sin mmproj) |
| Tokenizer | tomado de Qwen/Qwen4-35B-A3B (`tokenizer-compat/`); `tiktoken.model` byte-identico (SHA-256 `0962a705…7315`) |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de mezcla de expertos: de los aproximadamente 55,5B parametros totales solo unos 3B se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Una particularidad estructural es la tabla de embeddings por capa (`per_layer_token_embd.weight`), que ocupa unos 14 GB en Q4_K_M y explica que los ficheros sean mas grandes de lo habitual para un MoE de 35B. El proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) lo realizo OBLITERATUS sobre el checkpoint original de Qwen; este repositorio no aporta entrenamiento adicional, solo conversion y cuantizacion.

La conversion se hizo con `convert_hf_to_gguf.py` del commit `a4e5552` de llama.cpp (2026-12-04) a BF16 y posterior cuantizacion con `llama-quantize`, sin uso de imatrix. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. El autor declara una comprobacion de sanidad: la Q4_K_M carga en llama.cpp y responde correctamente a prompts simples.

## Capacidades

- Generacion de texto conversacional en un unico turno y multi-turno.
- Razonamiento y respuesta a preguntas de tipo MMLU-Pro, segun los resultados reportados por el modelo fuente.
- Generacion de codigo: el modelo fuente declara HumanEval al 96,3 %.
- Capacidad de mezcla de expertos con activacion dispersa, lo que abarata la inferencia por token.
- Comportamiento sin rechazos (abliterated): no aplica las negativas por politica del modelo original.
- Compatible con endpoints (tag `endpoints_compatible`) y con el ecosistema llama.cpp.
- Capacidades multilingues: no disponibles en la informacion.
- Vision: no disponible; el proyector mmproj no se incluye.
- Tool calling y uso agentico: no documentado en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con llama.cpp: sirve para prototipar un MoE de gran tamano en una sola maquina usando Q4_K_M y manteniendo la tabla de embeddings en RAM del sistema con `-ot "per_layer_token_embd=CPU"`.
- Generacion de codigo en pipelines internos: el modelo fuente reporta HumanEval del 96,3 %, por lo que puede integrarse en asistentes de autocompletado o revision de parches donde se acepte una licencia Apache-2.0.
- Investigacion sobre alineacion y seguridad: al estar abliterated, es util para estudiar como se comporta un modelo sin capa de rechazo y comparar respuestas frente al Qwen4 original.
- Redaccion y sintesis de documentos largos: con contexto configurable a 32.768 tokens en el ejemplo del autor, permite procesar informes o expedientes completos en una sola pasada.
- Chat de asistencia tecnica sin filtros de politica: adecuado para entornos controlados donde el operador asume la responsabilidad del contenido generado.
- Experimentacion con cuantizaciones: el repositorio ofrece tres niveles (Q4_K_M, Q6_K y Q8_0) para medir el equilibrio calidad/memoria en un MoE con embeddings por capa.
- Evaluacion comparativa de arquitecturas MoE: util para medir throughput y latencia de un modelo con 3B activos frente a alternativas densas en hardware consumer o de servidor.

## Benchmarks y rendimiento

Los unicos datos disponibles son los que el modelo fuente declara en su propia scorecard, no verificados de forma independiente. Las cuantizaciones de este repositorio no se han evaluado por separado.

| Benchmark | Resultado reportado por el modelo fuente |
|---|---|
| Rechazos duros (hard refusals) | 0 de 842 |
| HumanEval | 96,3 % |
| MMLU-Pro | 75,4 % (subconjunto de 280 preguntas) |

No se han publicado resultados de benchmarks propios de estas cuantizaciones en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M unos 35,5 GB en disco; con `-ot "per_layer_token_embd=CPU"` se liberan aproximadamente 14 GB de la GPU, por lo que el peso en VRAM ronda los 21-22 GB mas el KV cache. Q6_K (50,6 GB) y Q8_0 (59,1 GB) requieren bastante mas memoria.
- GPU recomendadas: A100 40/80 GB, H100, o configuraciones multi-GPU para Q6_K y Q8_0. En consumer, una RTX 4090 (24 GB) puede alojar Q4_K_M si se mantiene la tabla de embeddings en CPU.
- Cabe en GPU consumer: si, Q4_K_M en RTX 4090 o similar con el truco de `-ot`; las cuantizaciones superiores no caben en una sola GPU consumer.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`) con compilacion de 2026-12-03 o posterior (soporte Qwen4, PR ggml-org/llama.cpp#33626). Builds anteriores y herramientas que empaqueten un llama.cpp antiguo no cargaran el modelo.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GGUF (este) | 55,5B totales, ~3B activos | no disponible | Apache-2.0 | GGUF, sin vision, sin rechazos |
| Qwen/Qwen4-35B-A3B (original) | 55,5B totales, ~3B activos | no disponible | Apache-2.0 | Con rechazos y con proyector de vision disponible |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B totales, ~3B activos | no disponible | Apache-2.0 | Pesos safetensors sin cuantizar, base de este repo |

No se dispone de datos de benchmarks independientes para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo ha eliminado el comportamiento de rechazo; puede generar contenido que el original declinaria y el usuario es responsable de su uso y del cumplimiento legal.
- Riesgo elevado de alucinacion en tareas de codigo o datos factuales; los benchmarks reportados son del modelo fuente y no estan verificados.
- No incluye vision: el proyector mmproj no se distribuye, por lo que solo procesa texto.
- Requiere llama.cpp compilado a partir del 2026-12-03; versiones anteriores y herramientas con llama.cpp embebido fallan al cargar.
- El tokenizer se ha tomado de Qwen/Qwen4-35B-A3B porque el upload de OBLITERATUS no incluia `tokenizer.json`; conviene verificar la coherencia en produccion.
- Sin imatrix: la calidad de las cuantizaciones puede ser inferior a la de cuantizaciones calibradas.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del ingles.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin filtros puede incumplir normativas sectoriales o de plataforma.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/dmognie/Qwen4-35B-A3B-OBLITERATED-GGUF
- Modelo base (abliterated): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Scorecard del modelo fuente: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED/blob/main/documentation/TEST-RESULTS.md
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
