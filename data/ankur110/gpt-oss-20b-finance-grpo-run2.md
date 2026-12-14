# Ankur110/gpt-oss-20b-finance-grpo-run2

## Resumen

gpt-oss-20b-finance-grpo-run2 es un ajuste fino del modelo abierto gpt-oss-20b de OpenAI (en su version BF16 publicada por Unsloth) orientado a responder preguntas numericas sobre informes financieros corporativos. Lo desarrolla Ankur110 como participacion en la competicion White Circle Halo, en la categoria ft-gpt-oss, y se distribuye bajo licencia Apache 2.0. El modelo parte de la arquitectura gpt-oss, un transformer de tipo Mixture of Experts con atencion y expertos dispersos, y conserva la ventana de contexto original del modelo base.

El problema que aborda es acotado pero relevante: extraer y calcular cifras a partir de textos financieros (importes, porcentajes, variaciones interanuales) y devolver un unico numero en formato `\boxed{}`. Para ello se entrena con GRPO en linea (online GRPO) y la perdida DAPO, usando una recompensa binaria que premia respuestas dentro del 1 % del valor correcto. El resultado declarado es una mejora de 71,2 a 76,3 en FinQA test y de 84,5 a 89,5 en el subconjunto aritmetico de TAT-QA validation.

Es un modelo de nicho, con 2 descargas y 0 likes en el momento de la consulta, pensado como artefacto de competicion y experimento reproducible mas que como producto listo para produccion. Su interes tecnico esta en el pipeline de RL aplicado a razonamiento numerico y en la documentacion abierta del proceso (datos, configuracion y writeup).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer gpt-oss (Mixture of Experts, segun modelo base); ajuste fino con LoRA fusionado |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base gpt-oss-20b; no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; compatible con cuantizacion posterior via vLLM/llama.cpp no documentada) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, LoRA fusionado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del gpt-oss-20b en BF16 de Unsloth. La arquitectura subyacente es la de gpt-oss, un transformer con capas de mezcla de expertos; el ajuste se aplica con LoRA de rango 32 sobre las capas de atencion y sobre los expertos, y los adaptadores se fusionan en pesos bf16 completos antes de publicar. No se modifica la tokenizacion ni la configuracion estructural del modelo base.

El entrenamiento usa GRPO en linea con la perdida DAPO: el modelo mas reciente genera 8 respuestas por pregunta y el entrenador envia nuevos pesos a vLLM tras cada paso. La recompensa es binaria: 1 si el numero final cae dentro del 1 % del valor correcto, 0 en caso contrario (opcion `match: numeric` de Halo). Se parte de 4.644 preguntas que el modelo base acierta entre 1 y 7 veces de cada 8, es decir, un conjunto de dificultad intermedia. La configuracion es de 100 pasos de 32 preguntas por 8 respuestas, learning rate 1e-5, semilla 42, y aproximadamente 3 horas en 3 GPU H200. El prompt de sistema empleado en entrenamiento pide razonar paso a paso y volcar solo la respuesta final en `\boxed{}`.

## Capacidades

- Generacion de texto conversacional en ingles con formato de chat (pipeline text-generation, libreria transformers).
- Respuesta a preguntas numericas sobre informes financieros: extraccion de cifras, calculo de porcentajes, diferencias y ratios.
- Razonamiento paso a paso antes de emitir la respuesta final, con salida del resultado en `\boxed{}`.
- Respuesta a preguntas de si/no ademas de preguntas numericas, segun el prompt de sistema de entrenamiento.
- Instrucciones generales: mantiene un rendimiento razonable en IFEval (80,6 frente a 78,7 del base), por lo que no ha colapsado en seguimiento de instrucciones.
- Compatible con el servidor OpenAI de vLLM (`vllm serve`), lo que facilita su integracion via API compatible con OpenAI.
- No se declara soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Extraccion de cifras de informes anuales: dado un fragmento de memoria financiera y una pregunta ("que parte del importe de amortizacion correspondia a intereses devengados"), el modelo devuelve el numero. Es adecuado porque el entrenamiento se hizo exactamente con ese formato de contexto y pregunta.
- Verificacion de calculos en pipelines de analisis: se puede usar como segundo paso que recalcula ratios (margenes, variaciones interanuales) a partir de cifras ya extraidas, con la salvedad de revisar el resultado por la tasa de error documentada.
- Preprocesado para cuadros de mando: procesar lotes de preguntas sobre estados financieros y volcar respuestas numericas a una tabla, usando vLLM para throughput y el formato `\boxed{}` para parsear la salida.
- Evaluacion comparativa de tecnicas de RL: sirve como referencia reproducible de GRPO en linea aplicado a razonamiento numerico, con datos, configuracion y semilla publicados.
- Prototipos de asistente financiero interno: con el prompt de sistema de entrenamiento, puede responder preguntas acotadas sobre un informe pegado en el contexto, siempre con supervision humana en las cifras.
- Investigacion sobre formato de respuesta: el modelo es un caso de estudio de como parte de la mejora en TAT-QA proviene de respuestas finales mas limpias y no de mejor aritmetica, util para disenar recompensas.
- Filtrado de preguntas de dificultad media: el conjunto de entrenamiento (preguntas acertadas entre 1 y 7 veces de 8 por el base) puede reutilizarse como banco de pruebas para otros modelos financieros.

## Benchmarks y rendimiento

Datos declarados por el autor (pass@1 en porcentaje, una respuesta por pregunta, correcta si esta dentro del 1 % del valor; media de 3 semillas, temperatura 1.0). No verificados de forma independiente.

| Test | Preguntas | Base | Este modelo | Intervalo del 95 % de la mejora |
|---|---:|---:|---:|---|
| FinQA test | 1.147 | 71,2 | 76,3 | +4,0 a +6,2 |
| TAT-QA validation, aritmetico | 706 | 84,5 | 89,5 | +3,5 a +6,6 |
| FinQA, evaluado solo tras el entrenamiento | 652 | 71,8 | 75,4 | +2,2 a +5,2 |
| IFEval, seguimiento de instrucciones general | 541 | 78,7 | 80,6 | 0,0 a +3,9 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo pesa 41,9 GB en bf16; el recuento de parametros no esta verificado y no debe inferirse del tamano de pesos.
- GPU de entrenamiento documentadas: 3 H200 durante unas 3 horas para 100 pasos.
- GPU recomendadas para inferencia: H100/H200 o A100 80 GB para bf16 sin cuantizar; el modelo base gpt-oss-20b esta pensado para ejecutarse en hardware mas modesto, pero no se documenta el comportamiento del ajuste en consumer GPU.
- Cabe en consumer GPU: no disponible (depende de la cuantizacion, no documentada para este ajuste).
- Despliegue: vLLM con `vllm serve Ankur110/gpt-oss-20b-finance-grpo-run2` y endpoint compatible con OpenAI; tambien cargable con transformers. No se documentan recetas para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor senala que las respuestas se mantienen cerca de 500 tokens, lo que reduce coste frente a las variantes que crecieron hasta unos 1.000 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FinQA test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b-finance-grpo-run2 | no disponible | no disponible | 76,3 (declarado) | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base, via Unsloth BF16) | no disponible | no disponible | 71,2 (declarado por el autor) | Apache 2.0 | Hugging Face |
| Alternativas financieras de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos en la informacion proporcionada es contra el modelo base. No se dispone de resultados de otros ajustes financieros comparables para establecer una tabla mas amplia.

## Limitaciones y advertencias

- Alrededor de una cuarta parte de las respuestas en FinQA test son incorrectas; algunas fallan por signo o por un factor de 1.000. Hay que verificar toda cifra antes de usarla.
- Ambiguedad en porcentajes: escribe un porcentaje como 39,33 o como 0,3933, y ambas formas contaron como correctas en el entrenamiento, lo que puede romper consumidores que esperen un formato fijo.
- Parte de la mejora procede de respuestas finales mas limpias y no de mejor aritmetica; en TAT-QA esa es la mayor parte del efecto, segun el propio autor.
- Entrenado y evaluado solo con preguntas en ingles y con el fragmento relevante del informe incluido en el prompt; no se garantiza rendimiento con contexto largo, documentos completos ni otros idiomas.
- No se declara soporte de tool calling ni de agentes; el prompt de sistema de entrenamiento impone un formato de salida concreto y desviarse de el puede degradar el resultado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base gpt-oss-20b tiene sus propias condiciones que conviene revisar.
- Modelo de competicion con muy poca adopcion (2 descargas, 0 likes) y sin validacion independiente de los benchmarks; los numeros son declarados por el autor y marcados como no verificados.
- Riesgo de alucinacion en cifras y de responder con un numero plausible cuando el dato no esta en el contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ankur110/gpt-oss-20b-finance-grpo-run2
- Writeup con graficos interactivos: https://huggingface.co/spaces/Ankur110/gpt-oss-finance-grpo
- Codigo de entrenamiento: https://github.com/ankur110/halo/tree/work/competition/finance
- Configuracion del entrenamiento: https://github.com/ankur110/halo/blob/work/competition/finance/configs/gptoss-20b-finance-grpo.yaml
- Datos de entrenamiento: https://huggingface.co/datasets/Ankur110/halo-finance-grpo-train
- Datos de evaluacion: https://huggingface.co/datasets/Ankur110/halo-finance-eval
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
