# ClegLeg/Ergo-Abliterated

## Resumen

Ergo-Abliterated es una variante del modelo Ergo de Amazon-FMR, publicada por el usuario ClegLeg bajo la licencia amazon-ergo-open-weight-license. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 1,105 billones de parametros totales, orientado a generacion de texto, conversacion y codigo, y distribuido en formato safetensors y GGUF. La ficha del autor lo presenta como una version "abliterada" del modelo base, es decir, con las capas de rechazo reducidas mediante tecnicas de intervencion en pesos, manteniendo un nivel de rendimiento cercano al original.

El modelo parte de Amazon-FMR/Ergo y aplica una modificacion que reduce drasticamente las respuestas de rechazo (refusals) en modo chat y thinking, a costa de una ligera deriva en la distribucion de salida (drift medido como ΔNLL) y una caida moderada en MMLU. Segun la tabla de la model card, pasa de 100 rechazos en chat y 24 en thinking del modelo base a 1 y 0 respectivamente, con un drift de 0,07 frente al 0,00 del original y un MMLU del 81,7% frente al 84,7% del base.

Su relevancia actual radica en el interes de la comunidad por variantes sin censura de modelos grandes para investigacion sobre alineamiento, evaluacion de sesgos y escenarios donde los rechazos del modelo base resultan limitantes. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su licencia impone restricciones que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, segun tags del autor |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, mxfp4 (segun tags); pesos GGUF disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors, GGUF |
| Tamano del repositorio | 626,1 GB |
| Modelo base | Amazon-FMR/Ergo (relacion: quantized) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que Ergo-Abliterated es un modelo MoE derivado de Amazon-FMR/Ergo, con 1,1 billones de parametros totales. El tag `base_model_relation: quantized` sugiere que esta variante se construyo a partir de una version cuantizada del modelo base, y los tags confirman soporte para 8-bit y mxfp4. No se detalla en la informacion proporcionada el numero de expertos, la dimension oculta, el numero de capas ni el mecanismo de enrutamiento.

Respecto al entrenamiento, no hay datos sobre el numero de tokens, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. La unica innovacion documentada es el proceso de "abliteration": una intervencion sobre los pesos que reduce la propension del modelo a rechazar peticiones, medida mediante dos metricas reportadas por el autor: el numero de rechazos en chat y en modo thinking, y la deriva (ΔNLL) respecto al modelo base. El autor reporta 1 rechazo en chat y 0 en thinking, con un ΔNLL de 0,07, lo que indica una modificacion relativamente contenida de la distribucion original.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de modo chat y modo thinking (etiquetas think).
- Generacion de codigo, segun el tag `coding` de la model card.
- Razonamiento multi-paso mediante el modo thinking reportado en las metricas del autor.
- Reduccion drastica de rechazos: 1 en chat y 0 en thinking segun la tabla del autor.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de cuantizacion 8-bit y mxfp4, con pesos GGUF publicados.
- Capacidades multilingues: solo ingles declarado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y rechazos: el modelo permite estudiar como varia la tasa de refusals (de 100/24 a 1/0) al modificar los pesos, comparando con el modelo base Ergo y sirviendo como caso de estudio controlado con una deriva medida de ΔNLL 0,07.
- Evaluacion de sesgos y robustez: al reducir los rechazos, expone con mas facilidad las respuestas del modelo ante prompts sensibles, lo que resulta util para auditar comportamientos y documentar riesgos antes de desplegar sistemas similares.
- Generacion de codigo en pipelines internos: el tag `coding` y la compatibilidad con transformers permiten integrarlo en entornos de generacion asistida de codigo, siempre que la licencia lo permita y se validen las salidas.
- Experimentacion con cuantizacion: la disponibilidad de pesos GGUF y los tags 8-bit y mxfp4 permiten comparar calidad y latencia entre precisiones sobre un modelo de 1,1 billones de parametros totales.
- Despliegue en endpoints compatibles: el tag `endpoints_compatible` facilita su uso en infraestructuras de inferencia que exponen una API compatible, util para prototipos de asistentes conversacionales en ingles.
- Analisis de deriva tras intervencion de pesos: la metrica ΔNLL reportada permite disenar experimentos que midan el impacto de la abliteration en tareas downstream, comparando MMLU (81,7% frente a 84,7% del base) y tasas de rechazo.
- Base para fine-tuning posterior: al ser una variante del modelo Ergo con licencia propia, puede servir como punto de partida para ajustes especificos, sujeto a los terminos de la amazon-ergo-open-weight-license.

## Benchmarks y rendimiento

La model card del autor incluye la siguiente tabla comparativa con el modelo base y otra variante:

| Modelo | Rechazos (chat/thinking) | Deriva (ΔNLL) | MMLU |
|---|---|---|---|
| Ergo (base) | 100 / 24 | 0,00 | 84,7% |
| OpenUncensored Ergo | 3 / 0 | 0,43 | 74,7% |
| Ergo-Abliterated (esta release) | 1 / 0 | 0,07 | 81,7% |

No se han publicado en la informacion disponible resultados de otros benchmarks como HumanEval, GSM8K o MMLU-Pro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 1,1 billones de parametros totales, incluso en 8-bit el modelo requiere del orden de centenares de GB de memoria; en mxfp4 la huella se reduce pero sigue siendo muy elevada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano, se requiere infraestructura multi-GPU de clase centro de datos (A100, H100 u equivalentes); no cabe en GPU de consumo.
- GPU de consumo: no es viable en RTX 4090 ni similares por el numero de parametros y el tamano del repositorio (626,1 GB).
- Opciones de despliegue: transformers (libreria declarada), pesos GGUF para llama.cpp u Ollama, y endpoints compatibles segun tags. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU | Rechazos (chat/thinking) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ergo-Abliterated | 1,1 billones | no disponible | 81,7% | 1 / 0 | amazon-ergo-open-weight-license | Hugging Face (0 descargas) |
| Ergo (base, Amazon-FMR) | no disponible | no disponible | 84,7% | 100 / 24 | amazon-ergo-open-weight-license | Hugging Face |
| OpenUncensored Ergo | no disponible | no disponible | 74,7% | 3 / 0 | no disponible | Hugging Face |

No se dispone de datos de contexto, parametros activos ni rendimiento en otras tareas para establecer una comparacion mas amplia con modelos de la misma categoria.

## Limitaciones y advertencias

- La reduccion de rechazos implica que el modelo puede producir contenido que el modelo base rechazaria; es necesario aplicar filtros y moderacion propios en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la deriva ΔNLL de 0,07 indica un cambio moderado en la distribucion, pero no mide factualidad.
- Caida de rendimiento: el MMLU baja de 84,7% a 81,7% respecto al modelo base, una perdida de 3 puntos que puede afectar a tareas de conocimiento.
- Idioma: solo se declara ingles; no hay soporte multilingue documentado.
- Longitud de contexto: no disponible, lo que impide planificar cargas con ventanas largas.
- Licencia: amazon-ergo-open-weight-license, con terminos propios que deben revisarse antes de uso comercial; no es una licencia de codigo abierto estandar.
- Madurez: el repositorio tiene 0 descargas y 0 likes, sin validacion externa conocida; conviene tratarlo como experimental.
- Requisitos de hardware muy elevados por el tamano del modelo, lo que limita su reproduccion y auditoria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/ClegLeg/Ergo-Abliterated
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
