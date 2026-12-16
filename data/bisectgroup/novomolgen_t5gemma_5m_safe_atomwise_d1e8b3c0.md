# bisectgroup/NovoMolGen_t5gemma_5m_safe_atomwise_d1e8b3c0

## Resumen

NovoMolGen_t5gemma_5m_safe_atomwise_d1e8b3c0 es un checkpoint de un modelo de lenguaje quimico ("chemical language model") de tipo encoder-decoder, construido sobre la arquitectura T5Gemma del proyecto NovoMolGen del grupo bisectgroup. Con 4.855.040 parametros totales (aproximadamente 4,86 millones), esta disenado para la generacion de moleculas representadas como cadenas de texto, una tarea conocida como generacion molecular basada en lenguaje.

El modelo se entrena bajo maximal-update parameterization (muP) con una anchura base de 384 y esta especializado en generacion "atomwise safe", es decir, con restricciones de seguridad quimica a nivel de atomo en la salida. Su relevancia practica radica en que permite explorar el espacio quimico mediante generacion de texto, una alternativa ligera a modelos generativos mas pesados para tareas de diseno molecular asistido.

El checkpoint ocupa 0,3 GB en el repositorio y se distribuye en formato safetensors con licencia Apache 2.0. La model card advierte de un detalle critico: para esta anchura (d_model = 160), el multiplicador de lectura muP es 384/160 = 2,4, por lo que no debe muestrearse directamente con las clases estandar de Transformers sin aplicar dicha escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 4.855.040 (~4,86 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (dominio quimico; cadenas moleculares) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Anchura del modelo (d_model) | 160 |
| d_base (muP) | 384 |
| Multiplicador de lectura muP | 2,4 (384 / 160) |
| Libreria | transformers |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, un encoder-decoder transformer de la familia T5/Gemma adaptado a tareas text2text. Con 4.855.040 parametros y una anchura de 160, se trata de un modelo de escala muy reducida, pensado para entrenamiento y despliegue ligeros en el dominio de generacion molecular.

El entrenamiento se realizo bajo maximal-update parameterization (muP) con anchura base 384, una tecnica que permite transferir hiperparametros entre anchuras y estabilizar el entrenamiento a distintas escalas. La model card indica que el checkpoint corresponde a la variante "safe_atomwise", orientada a garantizar validez quimica atomo a atomo en las moleculas generadas. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla ninguna innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en el dominio quimico: produce representaciones textuales de moleculas (cadenas tipo SMILES u otra notacion no especificada en la informacion disponible).
- Generacion molecular "atomwise safe": restriccion de seguridad quimica a nivel de atomo, orientada a reducir salidas invalidas.
- Tarea text2text (encoder-decoder): transforma una secuencia de entrada en una secuencia de salida, adecuada para tareas de condicionamiento (por ejemplo, generacion guiada).
- Compatibilidad con la libreria transformers (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento temprano de farmacos: el modelo produce cadenas moleculares validas de forma rapida y ligera, lo que permite generar grandes lotes de candidatos para cribado posterior con herramientas de quimioinformatica.
- Filtrado y priorizacion de espacio quimico: al ser un modelo de 4,86 M de parametros, puede ejecutarse en CPU y usarse para pregenerar bibliotecas moleculares antes de pasar a simulaciones o docking mas costosos.
- Aumento de datos para modelos quimicos: se puede usar para generar moleculas sinteticas que amplien datasets de entrenamiento de otros modelos, aprovechando la restriccion "atomwise safe" para reducir el ruido de salidas invalidas.
- Prototipado de pipelines de generacion condicionada: su naturaleza encoder-decoder permite experimentar con tareas text2text (por ejemplo, transformar descripciones en moleculas) en entornos de investigacion con recursos limitados.
- Integracion en herramientas de quimica computacional: al cargarse via `load_novomolgen` y ser compatible con transformers, puede incrustarse en notebooks o scripts de analisis para generar y validar moleculas de forma iterativa.
- Docencia y experimentacion con muP: el checkpoint es un caso practico para estudiar el escalado de lectura muP (logit_mult = 2,4) y su efecto en la temperatura efectiva del muestreo en modelos de distinta anchura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,86 M de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 19 MB; en fp16/bf16, unos 10 MB. La memoria total de inferencia es muy reducida (decenas de MB), dominada por el contexto y los buffers de activacion.
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe incluso en CPU. No requiere A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, en practicamente cualquier GPU (incluso integradas) y en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` del repositorio del proyecto, que instala el hook de escalado muP). No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera latencia muy baja en GPU y aceptable en CPU.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, se trata de un encoder-decoder T5Gemma de ~4,86 M de parametros, una escala muy por debajo de los modelos de lenguaje quimico habituales (que suelen estar en el rango de decenas a cientos de millones de parametros), por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Escala muy reducida (~4,86 M de parametros): la calidad y diversidad de las moleculas generadas sera limitada en comparacion con modelos quimicos de mayor tamano.
- Riesgo de alucinacion: como todo modelo generativo de texto, puede producir cadenas moleculares sintacticamente plausibles pero quimicamente invalidas o sin sentido, pese a la restriccion "atomwise safe".
- Advertencia critica de muP: no debe muestrearse directamente con `AutoModelForCausalLM` / `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura (logit_mult = 2,4 para d_model = 160); de lo contrario, la temperatura efectiva del muestreo sera incorrecta. Debe cargarse via `load_novomolgen`.
- Dependencia de codigo externo: la carga correcta requiere utilidades del proyecto (`src.utils.runtime`, `download_revision`, `load_novomolgen`) no incluidas en el repositorio de Hugging Face.
- Idioma y dominio: no hay informacion sobre idiomas soportados; el modelo esta orientado exclusivamente al dominio quimico.
- Longitud de contexto no disponible: se desconoce la ventana maxima de entrada/salida.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; revisar los terminos completos antes de produccion.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la informacion disponible.
- Modelo con 0 descargas y 0 likes en el Hub en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_5m_safe_atomwise_d1e8b3c0
