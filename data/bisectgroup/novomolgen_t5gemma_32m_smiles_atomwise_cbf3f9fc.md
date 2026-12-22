# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_cbf3f9fc

## Resumen

NovoMolGen_t5gemma_32m_smiles_atomwise_cbf3f9fc es un checkpoint preentrenado de un modelo de lenguaje quimico de la familia NovoMolGen, desarrollado por el grupo bisectgroup. Se basa en la arquitectura t5gemma (una variante encoder-decoder derivada de Gemma y T5) y esta especializado en generacion de moleculas representadas como cadenas SMILES, con un enfoque "atomwise" en la tokenizacion. Cuenta con aproximadamente 30,8 millones de parametros y se distribuye en formato safetensors bajo licencia Apache 2.0.

El modelo resuelve la tarea de generacion de moleculas validas a partir de texto o especificaciones quimicas (text2text-generation aplicado a quimica), lo que lo hace relevante para pipelines de descubrimiento de farmacos, diseno molecular generativo y filtrado de candidatos en quimica computacional. Su interes tecnico principal radica en que fue entrenado bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384, lo que permite escalar el ancho del modelo sin reajustar hiperparametros y exige aplicar un multiplicador de lectura (logit_mult = 384 / d_model) para muestrear correctamente.

Al tratarse de un checkpoint de investigacion con 0 descargas y 0 likes en el Hub, su adopcion en produccion es todavia incipiente, pero su publicacion como modelo abierto con licencia permisiva facilita su integracion en herramientas de quimioinformatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer, variante de Gemma/T5) |
| Parametros totales | 30.829.056 (~30,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, que combina el diseno encoder-decoder de T5 con componentes derivados de Gemma. Con 30,8 millones de parametros y un ancho de modelo d_model = 384, es un modelo compacto orientado a tareas de generacion de texto especializado en notacion SMILES. La tokenizacion es "atomwise", es decir, orientada a atomos de la molecula, lo que permite representar la estructura molecular de forma mas granular que una tokenizacion generica de texto.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization) con ancho base d_base = 384. En esta parametrizacion, la lectura de logits debe escalarse como logits = raw_logits * (384.0 / d_model); para este checkpoint, al coincidir d_model con d_base, el multiplicador es 1. El autor advierte explicitamente de que no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de entradas de texto (text2text-generation).
- Modelado de lenguaje quimico especializado con tokenizacion atomwise.
- Generacion condicionada por texto o especificaciones quimicas.
- Compatible con la libreria transformers y con endpoints compatibles segun los tags del Hub.
- Capacidad de escalado de ancho mediante muP, pensada para variantes de mayor d_model de la misma familia.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de candidatos moleculares para descubrimiento de farmacos: el modelo produce cadenas SMILES validas que pueden filtrarse posteriormente con herramientas de quimioinformatica (RDKit) para evaluar propiedades ADME y similitud con farmacos conocidos.
- Aumento de datos en quimica computacional: generar moleculas sinteticas que amplien conjuntos de entrenamiento de modelos predictivos de propiedades, aprovechando la tokenizacion atomwise para mantener coherencia estructural.
- Diseno molecular condicionado por texto: dada una descripcion textual de propiedades deseadas, generar estructuras candidatas que sirvan como punto de partida en campanas de optimizacion.
- Integracion en pipelines de generacion y filtrado: al ser un modelo compacto (30,8 M de parametros) y con licencia Apache 2.0, puede desplegarse en infraestructura modesta dentro de flujos automatizados de generacion masiva de moleculas.
- Investigacion en parametrizacion muP: sirve como referencia para estudiar el escalado de modelos quimicos bajo muP y validar la implementacion del multiplicador de lectura en variantes de distinto ancho.
- Educacion y prototipado en quimioinformatica: su tamano reducido y su formato safetensors estandar permiten cargarlo en entornos de desarrollo con recursos limitados para experimentar con generacion molecular.
- Benchmarking de modelos quimicos: puede emplearse como linea base en comparativas de generacion de SMILES frente a otros modelos especializados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~30,8 M de parametros, los pesos en fp32 ocupan aproximadamente 123 MB y en fp16/bf16 unos 62 MB; la VRAM total dependera del contexto y del batch, pero es inferior a 1 GB en configuraciones tipicas.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problemas, aunque las GPU de gama alta estan sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM, e incluso en CPU para inferencia de baja latencia.
- Opciones de despliegue: transformers (carga mediante load_novomolgen segun el autor); no se documenta soporte explicito para vLLM, llama.cpp, Ollama o TGI, y el requisito del hook muP puede complicar el despliegue en servidores de inferencia estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_atomwise_cbf3f9fc | ~30,8 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de generacion molecular SMILES | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada; se recomienda contrastar con otros modelos de generacion de SMILES publicados en el Hub o en literatura de quimioinformatica.

## Limitaciones y advertencias

- Riesgo de generar moleculas invalidas o no sintetizables: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente incorrectas o quimicamente improbables; es necesario validar con RDKit u otras herramientas.
- Requisito critico de muP: no se debe muestrear directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP (logit_mult = 384 / d_model); hacerlo produce temperaturas efectivas incorrectas en anchos distintos de 384.
- Dependencia de codigo externo: la carga recomendada usa load_novomolgen de src.utils.runtime, que no forma parte de transformers; esto complica la portabilidad y el despliegue en entornos estandar.
- Sesgos conocidos: no disponibles; al ser un modelo entrenado sobre un dataset quimico no documentado, puede reflejar sesgos del conjunto de entrenamiento hacia ciertas familias de compuestos.
- Limitaciones de contexto e idioma: no se documenta la longitud de contexto ni los idiomas soportados; el modelo esta orientado a notacion SMILES y texto tecnico, no a conversacion general.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la validez quimica de las salidas.
- Madurez: checkpoint con 0 descargas y 0 likes, publicado en 2026; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_cbf3f9fc
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
