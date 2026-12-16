# bisectgroup/NovoMolGen_t5gemma_32m_selfies_atomwise_9a09e308

## Resumen

NovoMolGen_t5gemma_32m_selfies_atomwise_9a09e308 es un checkpoint preentrenado de un modelo de lenguaje químico basado en la arquitectura T5Gemma (encoder-decoder transformer), desarrollado por bisectgroup dentro del proyecto NovoMolGen. Está especializado en generación de moléculas representadas en formato SELFIES, con tokenización a nivel de átomo, y está orientado a tareas de text2text-generation en el dominio de la química computacional.

El modelo cuenta con 34.403.328 parámetros totales y un ancho de modelo (d_model) de 384, y se ha entrenado bajo parametrización de actualización máxima (muP) con ancho base d_base = 384. Su relevancia radica en que proporciona una base preentrenada ligera y de código abierto (licencia Apache 2.0) para generación molecular condicionada, reutilizable como punto de partida para ajuste fino en tareas de diseño de fármacos, materiales o cribado virtual.

Al tratarse de un checkpoint preentrenado de 32M de parámetros, su interés principal es como componente de investigación reproducible en pipelines de generación molecular, no como modelo de propósito general. El repositorio ocupa 1,9 GB y los pesos se distribuyen en formato safetensors para la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 34.403.328 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio quimico, representaciones SELFIES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma text2text de T5. El checkpoint tiene un ancho de modelo d_model = 384 y 34,4 millones de parámetros totales, lo que lo sitúa en la gama de modelos pequenos orientados a dominio específico.

El entrenamiento se realizó bajo maximal-update parameterization (muP) con ancho base d_base = 384. En muP, la escala de los logits de salida depende del ancho del modelo según la regla logit_mult = 384 / d_model. Para este checkpoint concreto, d_model = 384, por lo que logit_mult = 1 y no se requiere corrección de escala. No obstante, la model card advierte explícitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que en anchos distintos de 384 la temperatura efectiva de los logits sería incorrecta. Se recomienda cargar el modelo mediante la función load_novomolgen, que instala automáticamente el hook de escalado de lectura muP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El sufijo "atomwise" del nombre del checkpoint indica tokenización a nivel de átomo sobre representaciones SELFIES, y "selfies" confirma que la salida se expresa en ese formato de cadena molecular.

## Capacidades

- Generación de moléculas en formato SELFIES a partir de entradas textuales (text2text-generation).
- Tokenización a nivel de átomo (atomwise), adecuada para manipulación precisa de estructuras moleculares.
- Modelado de lenguaje químico preentrenado, utilizable como base para ajuste fino en tareas condicionadas (diseño de moléculas con propiedades objetivo).
- Arquitectura encoder-decoder que permite tareas de secuencia a secuencia, como transformación de representaciones o generación condicionada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No se documentan capacidades multilingües en el sentido de lenguas naturales; el dominio es químico (SELFIES).

## Casos de uso

- Diseño de moléculas condicionado: el modelo puede ajustarse finamente para generar moléculas SELFIES con propiedades objetivo (por ejemplo, logP o solubilidad) partiendo de una descripción textual, aprovechando su preentrenamiento en el dominio químico.
- Cribado virtual generativo: usar el modelo para proponer candidatos moleculares que luego se filtran con modelos predictivos de actividad o toxicidad en pipelines de descubrimiento de fármacos.
- Aumento de datos químicos: generar variantes moleculares sintéticas para ampliar datasets de entrenamiento de modelos predictivos, reduciendo el coste de síntesis experimental.
- Optimización de leads: ajustar el modelo para transformar moléculas existentes (por ejemplo, decoración de scaffolds) mediante tareas seq2seq, aprovechando su tokenización atomwise.
- Investigación en representaciones SELFIES: servir como baseline reproducible para estudiar el efecto de la tokenización atomwise frente a tokenizaciones a nivel de carácter o de fragmento.
- Prototipado de pipelines de generación molecular: al ser un modelo de 32M de parámetros con licencia Apache 2.0, es adecuado para experimentación en entornos con recursos limitados y para validar ideas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 34,4M de parámetros en FP32 se requieren aproximadamente 138 MB de pesos; en FP16/BF16 unos 69 MB; en int8 unos 35 MB. El repo ocupa 1,9 GB, probablemente por incluir múltiples ficheros o revisiones, pero el modelo en sí es muy ligero.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: la model card indica carga mediante transformers y la función load_novomolgen del repositorio del proyecto. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; dado que es un modelo de dominio específico con hook muP personalizado, el despliegue estándar requeriría aplicar manualmente el multiplicador de lectura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovoMolGen_t5gemma_32m (este) | 34,4M | no disponible | Quimica (SELFIES, atomwise) | Apache 2.0 | Hugging Face |
| Modelos T5Gemma base | no disponible | no disponible | Texto general | no disponible | Hugging Face |
| Otros modelos de generacion molecular SELFIES | no disponible | no disponible | Quimica | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría (generación molecular con SELFIES). Se recomienda consultar la literatura de generación molecular (por ejemplo, modelos basados en RNN, transformers o difusión sobre SELFIES) para obtener referencias comparables.

## Limitaciones y advertencias

- Riesgo de alucinación molecular: como modelo generativo, puede producir cadenas SELFIES sintácticamente válidas pero químicamente inestables o no sintetizables; se requiere validación con herramientas de quimioinformática (RDKit, filtros de validez).
- Escalado muP obligatorio: no muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar logit_mult = 384 / d_model; en este checkpoint logit_mult = 1, pero el uso incorrecto en otros anchos produce temperaturas efectivas erróneas.
- Dependencia de código externo: la carga recomendada usa load_novomolgen desde src.utils.runtime, lo que introduce una dependencia de un repositorio de código no incluido en el Hub.
- Contexto e idiomas: no se documenta la longitud de contexto ni el soporte multilingüe; el modelo está orientado exclusivamente a representaciones químicas.
- Licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones del proyecto NovoMolGen y de los datos de entrenamiento subyacentes (no documentados).
- Sesgos del dataset: al no documentarse la composición del dataset de entrenamiento, no es posible evaluar sesgos hacia clases químicas sobrerrepresentadas (por ejemplo, moléculas orgánicas pequeñas frente a compuestos organometálicos).
- Modelo preentrenado sin ajuste específico: no está garantizado su rendimiento en tareas concretas sin ajuste fino previo.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_selfies_atomwise_9a09e308
- Repositorio del proyecto NovoMolGen: no disponible en la informacion proporcionada
- Paper o blog del modelo: no disponible en la informacion proporcionada
