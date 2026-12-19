# 4lFREDv3/sne-moderator-e01-halo

## Resumen

SNE Moderator E01 es un ajuste fino supervisado (SFT) del modelo openai/gpt-oss-20b, desarrollado por el usuario 4lFREDv3 en el marco de la White Circle Halo Competition. Su tarea es emitir juicios fundamentados en evidencia sobre afirmaciones de ingenieria de software: dado un claim tecnico y un conjunto de evidencias asociadas a una revision concreta de un repositorio, el modelo devuelve un veredicto, los identificadores de evidencia que lo respaldan y una justificacion breve.

El problema que aborda es la verificacion de afirmaciones tecnicas sujetas a fronteras estrechas (una version concreta, un test especifico, una revision de codigo determinada). El modelo distingue entre claims respaldados, contradichos, sin evidencia suficiente o respaldados por evidencia de una revision obsoleta. Segun la model card, en el panel congelado GIBench v1 el SFT elevo la tasa de veredictos correctos con el conjunto exacto de evidencia del 12,5% al 75,0%, una mejora de 62,5 puntos porcentuales en tres repeticiones emparejadas.

El modelo base es GPT-OSS-20B, un transformer de 20.000 millones de parametros de OpenAI. El ajuste se realizo con LoRA de rango 64 sobre el modelo completo y se publica el snapshot fusionado en BF16. El contrato de respuesta esta fijado en portugues, con los campos `veredito`, `evidencias` y `justificativa`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openai/gpt-oss-20b) |
| Parametros totales | 20.000 millones (modelo base GPT-OSS-20B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se publica snapshot en BF16) |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (snapshot fusionado BF16 en `checkpoint/`) |

## Arquitectura y entrenamiento

El modelo parte de openai/gpt-oss-20b, un transformer de 20.000 millones de parametros. Sobre el se aplico un ajuste fino supervisado con LoRA de rango 64 usando el trainer oficial Halo SFT. El recetario superviso la respuesta final del asistente, incluidas las referencias de evidencia, y completo ocho pasos de optimizador distribuidos en ocho GPU H200. El release incluye el snapshot fusionado en BF16 bajo `checkpoint/`, con hashes de fichero que coinciden con el checkpoint evaluado en el estudio original.

Los datos de entrenamiento consisten en 64 ejemplos adjudicados procedentes de nueve repositorios, agrupados en 32 pares. En 16 pares el veredicto esperado cambia con la evidencia; en los otros 16 el veredicto permanece estable. Este diseno mide sensibilidad a hechos decisivos y estabilidad ante cambios irrelevantes. El split de evaluacion GIBench v1 contiene ocho ejemplos en cuatro pares, procedentes de Flask y Packaging, ambos excluidos del entrenamiento. El release verifica separacion por repositorio, incidente y procedencia de evidencia entre splits.

## Capacidades

- Emision de veredictos sobre afirmaciones de ingenieria de software: respaldada, contradicha, sin evidencia suficiente o respaldada por evidencia obsoleta.
- Cita de identificadores de evidencia concretos asociados a una revision de repositorio.
- Generacion de justificacion breve junto al veredicto, siguiendo el contrato en portugues con los campos `veredito`, `evidencias` y `justificativa`.
- Razonamiento con modo de razonamiento configurable (la evaluacion uso Low reasoning).
- Generacion de texto en portugues.
- Capacidad de grounding en evidencia proporcionada en el contexto (evidence grounding).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Revision automatizada de pull requests en un pipeline de CI: dado un claim tecnico del autor del PR y las evidencias extraidas del repositorio en la revision concreta, el modelo emite un veredicto y cita las evidencias que lo sustentan, permitiendo bloquear o aprobar cambios con trazabilidad.
- Moderacion de discusiones tecnicas en foros o issues: el modelo evalua si las afirmaciones de un comentario estan respaldadas por la documentacion o el codigo citado, y devuelve un veredicto con justificacion para moderadores humanos.
- Auditoria de documentacion tecnica: comprobar si las afirmaciones de un README o una guia siguen siendo validas frente a la revision actual del repositorio, detectando evidencia obsoleta.
- Verificacion de respuestas en asistentes de codigo: como capa de control que valida que las afirmaciones tecnicas generadas por otro modelo estan fundamentadas en evidencia del repositorio antes de mostrarlas al usuario.
- Control de calidad en bases de conocimiento internas: validar que las entradas tecnicas de una wiki estan respaldadas por evidencia vigente y marcar las que dependen de revisiones antiguas.
- Evaluacion de incidentes y postmortems: dado un claim sobre la causa de un incidente y las evidencias recogidas, el modelo determina si el claim se sostiene y cita las evidencias relevantes.
- Generacion de conjuntos de datos de grounding: usar el modelo para etiquetar pares claim-evidencia con veredicto y evidencia exacta, alimentando entrenamientos posteriores de modelos de verificacion.

## Benchmarks y rendimiento

Resultados en el panel congelado GIBench v1 (ocho casos, cuatro pares, repositorios Flask y Packaging, precision BF16, modo Low reasoning, decodificacion greedy, limite de 1.600 tokens de generacion, una GPU H200):

| Semilla | GPT-OSS-20B veredicto | E01 veredicto | GPT-OSS-20B veredicto + evidencia | E01 veredicto + evidencia |
| ---: | ---: | ---: | ---: | ---: |
| 205 | 3/8 | 6/8 | 1/8 | 6/8 |
| 29 | 3/8 | 6/8 | 1/8 | 6/8 |
| 47 | 3/8 | 6/8 | 1/8 | 6/8 |

La metrica de veredicto mas evidencia exige la etiqueta correcta y una coincidencia exacta con un conjunto aceptado de identificadores de evidencia; referencias extra o ausentes pueden hacer fallar la metrica aunque el veredicto sea correcto. Ambas variantes produjeron respuestas validas en todo el panel y registraron cero aceptaciones no soportadas. Las tres repeticiones reutilizan los mismos ocho casos, por lo que la evidencia se limita a reproducibilidad sobre un panel pequeno. El rendimiento en otros repositorios y tipos de incidente no se ha medido.

## Requisitos de hardware

- El modelo base tiene 20.000 millones de parametros; en BF16 el peso ocupa aproximadamente 40 GB, mas el estado del runtime y la cache KV.
- El snapshot publicado en BF16 requiere al menos una GPU con 80 GB de VRAM (H100, H200 o A100 de 80 GB) para inferencia sin cuantizar.
- La evaluacion original se ejecuto en una GPU H200.
- El entrenamiento se realizo en ocho GPU H200 (ocho pasos de optimizador con LoRA de rango 64).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion; no se han publicado pesos cuantizados en el repo.
- No se documentan opciones de despliegue concretas (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en GIBench v1 (veredicto + evidencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SNE Moderator E01 | 20.000 M (base GPT-OSS-20B) | no disponible | 6/8 en las tres semillas | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | 20.000 M | no disponible | 1/8 en las tres semillas | Apache 2.0 | Hugging Face |
| Alternativas de verificacion de claims en codigo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables especializados en grounding de evidencia sobre repositorios en la informacion proporcionada.

## Limitaciones y advertencias

- El panel de evaluacion es muy pequeno (ocho casos, cuatro pares) y las tres repeticiones reutilizan los mismos casos; el rendimiento en otros repositorios y tipos de incidente no se ha medido.
- El contrato de respuesta esta fijado en portugues con campos concretos (`veredito`, `evidencias`, `justificativa`); el uso en otros idiomas o formatos no esta validado.
- El entrenamiento se realizo con solo 64 ejemplos y ocho pasos de optimizador, lo que limita la generalizacion fuera de la distribucion de los datos.
- La metrica de evidencia exige coincidencia exacta con un conjunto aceptado de identificadores; referencias extra o ausentes pueden hacer fallar la evaluacion aunque el veredicto sea correcto.
- No se han documentado sesgos conocidos ni tasas de alucinacion fuera del panel evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base GPT-OSS-20B impone sus propias condiciones que deben verificarse.
- No se han publicado pesos cuantizados, por lo que el despliegue en hardware limitado requiere cuantizacion propia.
- La ejecucion de reproduccion con el snapshot publico en un checkout limpio estaba pendiente en el momento de la publicacion de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/4lFREDv3/sne-moderator-e01-halo
- Dataset de entrenamiento y auditoria: https://huggingface.co/datasets/4lFREDv3/sne-moderator-e01-halo-data
- Research Ledger: https://4lfredv3-cell-research-ledger.static.hf.space/#runs/sne-moderator-e01
- Envio a la competicion: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/SUBMISSION.md
- Contrato de respuesta y scorer: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/sne-moderator/moderator/contract.py
- Receta de entrenamiento Halo: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/sne-moderator/halo/20b-lora-e01.yaml
- Bloqueo de GIBench v1: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/sne-moderator/data/gibench-v1.lock.json
- Resultados medidos: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/sne-moderator/evaluation-summary.json
- Artefactos de la submission: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/sne-moderator/submission-artifacts.json
- Manifiesto fijado: https://github.com/4LFR3Dv1/halo/blob/0170149aa79efaad24da6091c45f6626bb1f011a/competition/submission.yaml
