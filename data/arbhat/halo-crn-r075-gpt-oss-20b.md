# arbhat/halo-crn-r075-gpt-oss-20b

## Resumen

R075 es un adaptador LoRA de tipo PEFT sobre el modelo GPT-OSS 20B (en su versión BF16 publicada por Unsloth), desarrollado por el usuario arbhat en el marco de la competición White Circle Halo, pista de post-entrenamiento `ft-gpt-oss`. No se trata de un modelo de propósito general, sino de un adaptador especializado en una tarea muy concreta: puntuar siete experimentos de investigación candidatos a partir de un historial de observaciones públicas y, tras tres intervenciones adaptativas, permitir que un decodificador bayesiano fijo identifique el mecanismo subyacente entre ocho mecanismos sintéticos posibles.

El dominio simulado está inspirado en preguntas de mecanismo reales de la síntesis de electrolitos sólidos de sulfuro para baterías de estado sólido, incluyendo argiroditas de litio como Li₆PS₅Cl. El adaptador se entrena únicamente sobre las proyecciones de atención (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo base, con rango 16 y alpha 32, lo que lo convierte en una intervención ligera y acotada sobre un modelo de 20 mil millones de parámetros.

Su relevancia es doble: por un lado, demuestra que un ajuste fino de bajo rango sobre atención puede mejorar de forma sustancial el rendimiento de un modelo base en una tarea de razonamiento científico estructurado (de 49,48 % a 84,38 % de mecanismos recuperados); por otro, documenta de forma rigurosa la procedencia, los hashes y la metodología de evaluación, algo poco habitual en adaptadores experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer GPT-OSS 20B; módulos objetivo q_proj, k_proj, v_proj, o_proj |
| Parametros totales | No disponible (el adaptador es de rango 16; el modelo base tiene 20B) |
| Parametros activos | No disponible (el modelo base GPT-OSS 20B es MoE, pero la model card no detalla el reparto) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (el base también Apache 2.0; el evaluador se distribuye aparte con licencia Halo) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención pura con rango 16, alpha 32 y dropout 0,05, aplicado exclusivamente a las proyecciones de query, key, value y output del modelo base `unsloth/gpt-oss-20b-BF16` (revisión `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`, misma revisión de tokenizer). El checkpoint liberado corresponde a la continuación R1 en la actualización 182 del adaptador de atención P200, con semilla de entrenamiento `20261212`. El adaptador tiene SHA-256 `643e6cb093a4d07653710a4649a64122837b9a9564a8fd1bdc404a4360ccd411` y la configuración `321fa61aeb2baa1c3dbc23f0c8c96db6f0eaa40e921c8af888da545d6f7770bc`.

El entrenamiento se realizó con la herramienta Halo (repositorio público del proyecto White Circle) sobre un entorno sintético controlado: una red de reacciones que representa ocho mecanismos distintos, inspirada en la química de argiroditas de litio. La tarea consiste en puntuar siete experimentos candidatos a partir de un historial de observaciones públicas; tras tres intervenciones adaptativas, un decodificador bayesiano fijo (no entrenado) informa del mecanismo identificado. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el pipeline es de ajuste supervisado con LoRA.

## Capacidades

- Puntuación de experimentos candidatos: el adaptador asigna puntuaciones a siete experimentos de investigación a partir de un historial de observaciones.
- Razonamiento científico estructurado en un dominio sintético de química de materiales (electrolitos sólidos de sulfuro, argiroditas de litio).
- Selección adaptativa de intervenciones: el modelo opera dentro de un bucle de tres intervenciones adaptativas antes de la decodificación bayesiana final.
- Recuperación de mecanismos: combinado con el decodificador bayesiano fijo, identifica uno de ocho mecanismos sintéticos posibles.
- Generación de texto (pipeline declarado: text-generation), aunque la evaluación publicada se centra en la tarea de selección de experimentos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Diseño experimental automatizado en materiales: el adaptador puede integrarse en un bucle de optimización bayesiana para priorizar los siguientes experimentos en la síntesis de electrolitos sólidos, reduciendo el número de ensayos de laboratorio necesarios.
- Investigación en baterías de estado sólido: como componente de un sistema que propone y ordena experimentos sobre argiroditas de litio (Li₆PS₅Cl y familia), el adaptador ayuda a discriminar entre mecanismos de reacción plausibles.
- Evaluación de modelos para tareas de razonamiento científico: sirve como referencia reproducible (semillas selladas, hashes documentados) para comparar adaptadores LoRA en tareas de selección de experimentos.
- Reproducción de experimentos de post-entrenamiento: al publicar dataset de entrenamiento, dataset de evaluación y código del evaluador, el adaptador es útil para estudiar cómo el ajuste de atención afecta al rendimiento en tareas de razonamiento.
- Prototipado en entornos con recursos limitados: al ser un adaptador LoRA de rango 16, se puede cargar junto al base GPT-OSS 20B en infraestructura moderada sin reentrenar el modelo completo.
- Docencia y divulgación: como ejemplo didáctico de pipeline completo (base + adaptador + decodificador fijo + evaluación con intervalos bootstrap) en cursos de IA aplicada a ciencia.

## Benchmarks y rendimiento

| Modelo | Mecanismos recuperados | Porcentaje |
|---|---|---|
| GPT-OSS crudo (matched raw) | 95 / 192 | 49,48 % |
| R075 (adaptador LoRA) | 162 / 192 | 84,38 % |

Diferencia: +34,90 puntos porcentuales, con intervalo bootstrap pareado del 95 % de +30,21 a +39,06 pp. La evaluación se realizó sobre tres semillas selladas (`2026121401`, `2026121402`, `2026121403`), cada una con 64 episodios balanceados (192 en total). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa un espacio mínimo (repo de 0,0 GB según Hugging Face); el requisito real lo marca el modelo base GPT-OSS 20B en BF16, que requiere aproximadamente 40 GB de VRAM para pesos completos.
- GPU recomendadas para el base en BF16: A100 40/80 GB, H100, o configuraciones multi-GPU con RTX 4090 (24 GB) mediante paralelismo o cuantización.
- En consumer GPU: es viable con cuantización del base (4 u 8 bits) en RTX 4090, RTX 3090 o similares; no se documentan requisitos específicos del adaptador.
- Opciones de despliegue: el adaptador es PEFT y se puede cargar con la librería `peft` sobre el base; para serving se puede usar vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se convierte el base a GGUF (no documentado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| R075 (este adaptador) | LoRA r16 sobre GPT-OSS 20B | No disponible | 84,38 % (162/192) | Apache 2.0 | Hugging Face |
| GPT-OSS 20B crudo | 20B (MoE) | No disponible | 49,48 % (95/192) | Apache 2.0 | Hugging Face (Unsloth BF16) |
| Otros adaptadores de la competición Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la misma tarea dentro de la información proporcionada.

## Limitaciones y advertencias

- El adaptador está entrenado para una tarea muy específica (puntuación de experimentos en un simulador sintético de ocho mecanismos); su rendimiento fuera de ese dominio no está evaluado y probablemente sea limitado.
- El simulador es sintético y está inspirado en la química de argiroditas de litio, pero no reproduce fielmente un sistema real; los resultados no garantizan transferencia a laboratorio.
- El decodificador bayesiano es fijo y externo al modelo; el rendimiento reportado depende de la combinación adaptador + decodificador, no solo del adaptador.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base de propósito general, puede heredar los sesgos del base.
- Riesgo de alucinación inherente al modelo base; en esta tarea el decodificador bayesiano acota la salida a ocho mecanismos, lo que reduce pero no elimina el riesgo.
- La licencia Apache 2.0 cubre el adaptador y el base, pero el código del evaluador se distribuye por separado con licencia Halo y términos suplementarios; revisar antes de uso comercial del pipeline completo.
- No se documentan idiomas soportados ni longitud de contexto del base en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto experimental sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbhat/halo-crn-r075-gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/arbhat/halo-crn-r075-training-v1
- Dataset de evaluación y código del evaluador: https://huggingface.co/datasets/arbhat/halo-crn-r075-public-eval-v1/tree/main
- Writeup técnico: https://huggingface.co/spaces/arbhat/halo-crn-r075-writeup
- Repositorio de la herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
