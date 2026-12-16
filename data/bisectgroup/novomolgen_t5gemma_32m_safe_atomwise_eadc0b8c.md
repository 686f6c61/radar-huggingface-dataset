# bisectgroup/NovoMolGen_t5gemma_32m_safe_atomwise_eadc0b8c

## Resumen

NovoMolGen_t5gemma_32m_safe_atomwise_eadc0b8c es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura t5gemma (un encoder-decoder derivado de Gemma 2 adaptado a la familia T5), desarrollado por bisectgroup dentro del proyecto NovoMolGen. El modelo resuelve la tarea de generacion de moleculas a partir de representaciones textuales (text2text-generation en el ambito de la quimica computacional), es decir, traduce descripciones o secuencias quimicas a estructuras moleculares validas.

El checkpoint tiene 30.829.056 parametros totales (aproximadamente 32M) y un tamano de repositorio de 1,6 GB, lo que sugiere pesos en safetensors con precision completa. Se entrenó bajo parametrizacion muP (maximal-update parameterization) con ancho base d_model = 384, lo que permite escalar hiperparametros entre distintos anchos de modelo. La licencia es Apache 2.0.

Su relevancia radica en ser un modelo pequeno, especializado y de codigo abierto para generacion molecular, util como componente en pipelines de descubrimiento de farmacos o diseno de materiales donde se necesita un modelo ligero que pueda ejecutarse en hardware modesto y con requisitos de licencia permisivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 30.829.056 (~32M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico, representaciones moleculares) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder de la familia Gemma adaptada al paradigma T5 para tareas text2text. Con 30,8 millones de parametros y un ancho de modelo d_model = 384, se trata de un modelo compacto orientado a generacion de secuencias quimicas.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384. En esta configuracion, los logits se escalan mediante el factor logit_mult = 384 / d_model; para este checkpoint, al coincidir d_model con d_base, el multiplicador es 1. La model card advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en formato text2text a partir de representaciones quimicas textuales.
- Modelado de lenguaje quimico especializado (chemical language model) dentro del proyecto NovoMolGen.
- Generacion atomwise (el nombre del checkpoint indica una variante atomwise).
- Capacidad de checkpoint "safe" (variante segura del modelo, segun la nomenclatura del identificador).
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni multilingue general.

## Casos de uso

- Generacion de moleculas candidatas en pipelines de descubrimiento de farmacos: el modelo puede producir estructuras moleculares validas a partir de descripciones textuales, sirviendo como generador inicial en un flujo de filtrado y evaluacion posterior.
- Aumento de datos para quimica computacional: al ser un modelo de 32M parametros, puede generar grandes volumenes de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite ejecutarlo en GPU de consumo, facilitando experimentos iterativos sin infraestructura de gran escala.
- Integracion en servicios de quimica generativa via endpoints compatibles: el tag endpoints_compatible indica que puede desplegarse detras de una API estandar de inferencia de Hugging Face.
- Investigacion academica en modelado de lenguaje quimico: la licencia Apache 2.0 y el codigo abierto permiten reproducir y extender el entrenamiento bajo muP.
- Componente base para fine-tuning en tareas quimicas especificas: al ser un checkpoint preentrenado, puede adaptarse a dominios concretos (por ejemplo, familias de compuestos o propiedades objetivo) con coste computacional bajo.
- Generacion condicionada en diseno de materiales: el modelo puede emplearse para proponer estructuras en dominios donde las representaciones textuales de moleculas son el formato de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~32M parametros, en precision completa (fp32) requiere aproximadamente 0,13 GB solo para pesos, mas overhead de activaciones; en fp16/bf16 aproximadamente 0,06 GB. El repositorio ocupa 1,6 GB, lo que sugiere posibles checkpoints adicionales o precision completa con estados del optimizador.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media (RTX 3060, T4) son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para inferencia.
- Opciones de despliegue: transformers (carga mediante load_novomolgen segun la model card), endpoints compatibles de Hugging Face. No se documentan soportes especificos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_safe_atomwise_eadc0b8c | ~32M | no disponible | Apache 2.0 | Hugging Face |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP; hacerlo produce temperaturas efectivas incorrectas en anchos d_model distintos de 384. Es obligatorio cargar via load_novomolgen.
- El modelo esta especializado en quimica y no se documentan capacidades generales de lenguaje, razonamiento o multilingue.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni validacion de la validez quimica de las moleculas generadas.
- No se documenta la longitud de contexto maxima, lo que limita el diseno de entradas largas.
- Aunque la licencia Apache 2.0 permite uso comercial, no se documentan restricciones adicionales ni garantias sobre la idoneidad de las moleculas generadas para aplicaciones reales (farmacos, materiales).
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni de validacion por la comunidad.
- La fecha de creacion (2026-12-15) y actualizacion (2026-12-15) indican un modelo reciente sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_safe_atomwise_eadc0b8c
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
