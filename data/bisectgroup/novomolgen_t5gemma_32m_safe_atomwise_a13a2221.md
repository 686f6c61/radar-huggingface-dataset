# bisectgroup/NovoMolGen_t5gemma_32m_safe_atomwise_a13a2221

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado por bisectgroup, especializado en generacion de moleculas (text2text-generation) y construido sobre la arquitectura t5gemma. El checkpoint concreto, `NovoMolGen_t5gemma_32m_safe_atomwise_a13a2221`, tiene 30.829.056 parametros (~32M) y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve la tarea de generacion molecular atomwise segura (safe atomwise), es decir, producir representaciones de moleculas validas quimicamente mediante un decodificador de tipo seq2seq. Es relevante para pipelines de descubrimiento de farmacos y diseno molecular asistido por IA, donde se necesita un modelo pequeno, desplegable en hardware modesto y con parametrizacion muP que facilite el escalado de hiperparametros.

La model card advierte de un detalle critico: todos los modelos NovoMolGen se entrenan bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, aplicando un multiplicador de lectura `logit_mult = 384 / d_model`. Para este checkpoint `d_model = 384`, por lo que el multiplicador es 1, pero debe cargarse mediante `load_novomolgen` para instalar el hook de escalado correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder tipo seq2seq) |
| Parametros totales | 30.829.056 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en t5gemma, una variante de la familia T5/Gemma adaptada a tareas text2text-generation. Con ~32M de parametros y `d_model = 384`, es un modelo compacto orientado a generacion de secuencias quimicas (representaciones moleculares tokenizadas). Se entrena bajo maximal-update parameterization (muP), una tecnica que permite transferir hiperparametros entre anchuras de modelo sin reajuste exhaustivo; la anchura base es `d_base = 384` y la lectura de logits aplica `logits = raw_logits * (384.0 / d_model)`.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO. El sufijo `safe_atomwise` sugiere un entrenamiento orientado a garantizar validez atomica en la generacion molecular, pero no se detalla el procedimiento en la model card.

## Capacidades

- Generacion de moleculas en formato quimico tokenizado (text2text-generation).
- Generacion atomwise segura (safe atomwise), orientada a producir estructuras quimicamente validas.
- Modelo de dominio especifico para quimica y diseno molecular.
- Soporte de carga mediante la utilidad `load_novomolgen`, que instala el hook de escalado muP.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingue general.

## Casos de uso

- Generacion de candidatos moleculares en descubrimiento de farmacos: el modelo produce estructuras quimicas validas a partir de prompts tokenizados, util como generador en pipelines de cribado virtual donde se necesitan muchos candidatos rapidamente.
- Filtrado y priorizacion de moleculas: al ser un modelo de 32M, puede ejecutarse en batch sobre grandes conjuntos para generar y prefiltrar candidatos antes de pasar a simulacion o docking.
- Diseno molecular condicionado: en tareas text2text donde la entrada codifica restricciones quimicas, el modelo genera moleculas que respetan esas condiciones.
- Prototipado en investigacion academica: su tamano reducido permite experimentar con generacion molecular en GPUs de consumo sin infraestructura pesada.
- Integracion en pipelines de quimica computacional: al cargarse con transformers y safetensors, se integra en flujos Python existentes de generacion molecular.
- Experimentacion con parametrizacion muP: sirve como caso de estudio para transferencia de hiperparametros entre anchuras de modelo en el dominio quimico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~32M de parametros, la inferencia en fp32 requiere aproximadamente 0,12 GB de pesos, mas overhead de activaciones; es desplegable en CPU y en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100 son sobredimensionadas para este modelo).
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers con `load_novomolgen` (recomendado por la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un modelo seq2seq de ~32M especializado en quimica, categoria en la que existen otros generadores moleculares, pero no se aportan metricas que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_safe_atomwise | ~32M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es obligatorio cargar el modelo mediante `load_novomolgen` para aplicar el escalado muP de lectura; usar `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` directamente puede producir logits con temperatura efectiva incorrecta en anchuras distintas de 384.
- Modelo de dominio muy especifico (quimica); no es un modelo de proposito general y no debe usarse para tareas fuera de generacion molecular.
- No se documentan sesgos conocidos, pero al ser un modelo de generacion molecular puede producir estructuras no deseadas o no sintetizables si no se aplican filtros posteriores.
- Riesgo de alucinacion en el sentido de generar moleculas quimicamente invalidas pese al sufijo `safe_atomwise`; se recomienda validacion quimica posterior.
- No se documentan limitaciones de contexto ni de idioma en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar condiciones del modelo base t5gemma subyacente.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_safe_atomwise_a13a2221
