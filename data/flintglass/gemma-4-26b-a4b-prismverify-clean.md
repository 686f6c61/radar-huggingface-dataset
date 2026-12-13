# flintglass/Gemma-4-26B-A4B-PrismVerify-Clean

## Resumen

Flintglass/Gemma-4-26B-A4B-PrismVerify-Clean es un ajuste fino supervisado (LoRA SFT con rango 32) del modelo google/gemma-4-26b-a4b-it, un transformer con arquitectura de mezcla de expertos (MoE) de 26.000 millones de parametros totales y 4.000 millones de parametros activos por token. Lo desarrolla Flintglass Labs y su proposito concreto es la deteccion de alucinaciones y la verificacion de fidelidad en flujos de generacion aumentada por recuperacion (RAG): el modelo evalua si una afirmacion esta respaldada por el contexto recuperado.

El entrenamiento se realizo exclusivamente sobre el corpus sintetico flintglass/PrismVerify-Clean-Corpus, compuesto por pares contrafactuales de fidelidad RAG generados integramente de forma sintetica y bajo licencia Apache-2.0, sin utilizar RAGTruth, Yelp, MS MARCO ni HaluEval. El checkpoint se selecciono en la epoca 2 sobre un conjunto de validacion de 400 pares repartidos en dos dominios disjuntos.

Su relevancia radica en que convierte un modelo conversacional generalista en un verificador especializado con salida JSON estricta: segun la model card, la tasa de JSON valido pasa del 21,60 % en el modelo base al 99,90 % tras el ajuste, y el consumo medio de tokens de salida se reduce un 76,5 % (de 202,1 a 47,5 tokens). El modelo se distribuye en BF16 y con cuantizaciones GGUF Q4_K_M y Q5_K_M en un repositorio aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); modelo base google/gemma-4-26b-a4b-it |
| Parametros totales | 26B (segun el identificador del modelo base; recuento no verificado) |
| Parametros activos | 4B (segun el identificador del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M y Q5_K_M (repo separado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal); GGUF (repo de cuantizaciones) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base google/gemma-4-26b-a4b-it: un transformer con capas de mezcla de expertos en el que solo se activan aproximadamente 4.000 millones de parametros por token de los 26.000 millones totales, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 32, posteriormente fusionado en pesos BF16, sin que la model card documente una fase adicional de RLHF o DPO.

El corpus de entrenamiento, flintglass/PrismVerify-Clean-Corpus, esta formado por pares contrafactuales de fidelidad RAG generados de forma 100 % sintetica. La particion aplica una separacion estricta por dominios: 14 dominios para entrenamiento, 2 para validacion y 4 para test, sin solapamiento entre ellos. La seleccion del checkpoint se hizo exclusivamente sobre val_pairs.jsonl (400 pares en 2 dominios disjuntos), con un mejor resultado de 97,25 % de precision por pares y una tasa de falsos positivos del 0,75 % en validacion. La innovacion principal no es arquitectonica sino de comportamiento: el ajuste fuerza una salida JSON estricta sin markdown y un razonamiento de verificacion mucho mas corto.

## Capacidades

- Verificacion de fidelidad RAG: determina si una afirmacion esta respaldada por el contexto recuperado.
- Deteccion de alucinaciones: clasifica afirmaciones en un esquema de tres clases.
- Salida JSON estricta sin markdown, con una tasa de JSON valido del 99,90 % segun la model card.
- Evaluacion por pares contrafactuales: compara una afirmacion respaldada frente a su version no respaldada.
- Generacion de texto y conversacion, heredadas del modelo base instruct.
- Capacidad de respuesta con presupuesto de tokens reducido: 47,5 tokens de media por evaluacion.
- Capacidades de tool calling, agentes, vision, audio o modo de razonamiento extendido: no disponibles en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Verificacion de respuestas en pipelines RAG: colocar el modelo como etapa posterior al generador para comprobar si cada afirmacion esta respaldada por los fragmentos recuperados; su salida JSON estricta facilita el parseo automatico y su bajo consumo de tokens (47,5 de media) reduce el coste por verificacion.
- Filtrado de alucinaciones en atencion al cliente: validar las respuestas generadas contra la base de conocimiento antes de enviarlas al usuario, usando la clasificacion en tres clases para decidir entre publicar, reescribir o escalar a un humano.
- Control de calidad en generacion de informes financieros: la model card reporta un 93,78 % de precision por pares y un 1,44 % de falsos positivos en el dominio FinQA, lo que lo hace adecuado para verificar cifras y afirmaciones contra documentos financieros recuperados.
- Auditoria de resumenes documentales: comprobar que cada frase de un resumen extractivo o abstractivo tiene soporte textual en el documento origen, aprovechando la deteccion de pares contrafactuales.
- Evaluacion offline de sistemas RAG: usar el modelo como juez automatico de fidelidad en conjuntos de evaluacion, sustituyendo revision manual en lotes grandes gracias a su formato de salida estable.
- Moderacion de contenido factual en foros o wikis: verificar afirmaciones de usuarios contra fuentes citadas y marcar las no respaldadas para revision.
- Pipeline de CI/CD para prompts: integrar el verificador en pruebas automatizadas que detecten regresiones de fidelidad cuando se cambia el prompt o el recuperador de un sistema RAG.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre test_pairs.jsonl (n = 500 pares contrafactuales, 1.000 afirmaciones, 4 dominios no vistos), con temperature=0.0 y max_tokens=384:

| Modelo | Precision por pares | F1 de alucinacion | Precision 3 clases | FPR benigno dificil | Pares FinQA | FPR FinQA | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismVerify-Clean (ep. 2) | 96,80 % | 98,39 % | 98,10 % | 1,20 % | 93,78 % | 1,44 % | 47,5 |
| google/gemma-4-26b-a4b-it (base sin ajustar) | 4,00 % | 28,96 % | 21,40 % | 89,00 % | 4,78 % | 91,39 % | 202,1 |

La model card indica ademas que la tasa de JSON valido del base sin ajustar era del 21,60 % bajo el verificador JSON estricto sin markdown, frente al 99,90 % del modelo ajustado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros no esta confirmado y no debe inferirse el tamano de pesos ni la VRAM a partir del identificador. El repositorio ocupa 51,6 GB, dato que corresponde al conjunto de archivos y no a un unico peso cargado.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Viabilidad en GPU de consumo: no disponible; las cuantizaciones GGUF Q4_K_M y Q5_K_M del repositorio separado estan pensadas para reducir requisitos, pero no se documentan cifras de VRAM.
- Opciones de despliegue: llama.cpp u Ollama para los GGUF; vLLM o TGI para los pesos safetensors BF16 (compatibilidad no confirmada en la model card).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismVerify-Clean | 26B totales / 4B activos | no disponible | Verificacion de fidelidad RAG (LoRA SFT) | Apache-2.0 | Hugging Face |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | Modelo conversacional generalista | Licencia del modelo base (no detallada en la informacion) | Hugging Face |
| Verificadores de alucinacion especializados de terceros | no disponible | no disponible | Clasificacion de fidelidad | no disponible | no disponible |

La unica comparacion cuantitativa disponible es frente al modelo base, con una mejora de 92,80 puntos en precision por pares y una reduccion del 76,5 % en tokens de salida.

## Limitaciones y advertencias

- Entrenamiento exclusivamente sintetico: todos los splits proceden del mismo generador Apache-2.0, por lo que el rendimiento en dominios reales puede diferir del reportado en test.
- Evaluacion limitada a cuatro dominios no vistos; no hay evidencia de generalizacion a otros ambitos.
- Solo ingles: no se documenta soporte multilingue.
- Riesgo de alucinacion residual: aunque el modelo verifica, sigue siendo un modelo generativo y puede producir juicios incorrectos, especialmente fuera de la distribucion de entrenamiento.
- El ajuste esta especializado en la tarea de verificacion; su utilidad como modelo conversacional general puede haberse degradado respecto al base.
- El recuento de parametros no esta verificado y no debe usarse para inferir requisitos de memoria.
- Aunque la licencia es Apache-2.0, conviene revisar las condiciones del modelo base google/gemma-4-26b-a4b-it antes de un despliegue comercial.
- Sin descargas ni likes en el momento de la consulta: no hay validacion independiente por parte de la comunidad.
- Longitud de contexto no documentada: no se puede garantizar el manejo de contextos largos en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify-Clean
- Cuantizaciones GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismVerify-Clean-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
