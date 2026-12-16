# bisectgroup/NovoMolGen_t5gemma_32m_smiles_gpe_a13a2221

## Resumen

NovoMolGen_t5gemma_32m_smiles_gpe_a13a2221 es un checkpoint preentrenado de un modelo de lenguaje quimico basado en la arquitectura T5Gemma, desarrollado por el grupo bisectgroup dentro del proyecto NovoMolGen. El modelo esta orientado a la generacion de moleculas representadas como cadenas SMILES, formulando la tarea como text2text-generation: recibe una representacion de texto y produce una secuencia SMILES valida. Con 31,49 millones de parametros, esta pensado como checkpoint base de la familia NovoMolGen, sobre el que probablemente se aplican ajustes posteriores para tareas concretas de diseno molecular.

La relevancia de este checkpoint radica en que se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384, lo que permite escalar hiperparametros entre distintos tamanos de modelo de la misma familia. Para este checkpoint concreto, d_model = 384, por lo que el multiplicador de lectura muP es 1,0. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors compatibles con la libreria transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer, text2text-generation) |
| Parametros totales | 31.494.912 (aproximadamente 31,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural general) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura T5Gemma, una variante encoder-decoder de tipo transformer adaptada de la familia Gemma, configurada aqui como text2text-generation para tareas de generacion de moleculas. El checkpoint pertenece a la familia NovoMolGen y se entrena bajo maximal-update parameterization (muP) con anchura base d_base = 384. Esto implica que la lectura de logits debe escalarse como logits = raw_logits * (384.0 / d_model); para este checkpoint, al coincidir d_model con d_base, el multiplicador es 1.

La model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante la funcion load_novomolgen, que instala automaticamente el hook de escalado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en notacion SMILES a partir de entradas de texto (tarea text2text-generation).
- Modelado de lenguaje quimico preentrenado, util como base para ajuste fino en tareas de diseno molecular.
- Compatibilidad con la libreria transformers y con endpoints compatibles segun los tags del repositorio.
- Soporte de muP para transferencia de hiperparametros entre tamanos de la familia NovoMolGen.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.
- No se documentan capacidades multilingues en lenguaje natural.

## Casos de uso

- Generacion de moleculas candidatas: el modelo puede producir cadenas SMILES validas a partir de una representacion textual de entrada, sirviendo como generador base en pipelines de descubrimiento de farmacos.
- Ajuste fino para tareas quimicas especificas: al ser un checkpoint preentrenado de 31,5 M de parametros, es adecuado como punto de partida para fine-tuning en tareas como generacion condicionada por propiedades o optimizacion molecular.
- Filtrado y priorizacion en cribado virtual: integrado en un pipeline que genere moleculas y las evalue con herramientas de quimioinformatica (por ejemplo, RDKit) para priorizar candidatos.
- Experimentacion academica con muP: el modelo permite estudiar el escalado de hiperparametros bajo muP en modelos de lenguaje quimico de distintos tamanos dentro de la familia NovoMolGen.
- Generacion de librerias de compuestos: produccion de conjuntos amplios de SMILES para enriquecer bases de datos quimicas internas.
- Prototipado en entornos con recursos limitados: su tamano reducido (31,5 M de parametros) permite ejecutar inferencia en GPU de consumo e incluso en CPU para pruebas rapidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 31,5 M de parametros, la inferencia en precision completa (fp32) requiere aproximadamente 126 MB solo para los pesos, mas overhead de activaciones y KV cache; en fp16/bf16 se reduce a unos 63 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama media como RTX 3060 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, y tambien en CPU.
- Opciones de despliegue: transformers (carga recomendada mediante load_novomolgen del proyecto NovoMolGen); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de comparativas publicadas en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia NovoMolGen basada en T5Gemma, por lo que sus alternativas naturales serian otros checkpoints de la misma familia con distinta anchura (d_model distinto de 384), pero no se dispone de sus especificaciones en esta informacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m_smiles_gpe_a13a2221 | 31,5 M | no disponible | Apache 2.0 | Hugging Face |
| Otros checkpoints NovoMolGen | no disponible | no disponible | no disponible | no disponible |
| Alternativas de generacion molecular (p. ej. modelos SMILES basados en transformer) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de generar SMILES invalidos: como todo modelo generativo de moleculas, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion posterior con herramientas como RDKit.
- Escalado muP obligatorio: no debe usarse AutoModelForCausalLM ni AutoModelForSeq2SeqLM directamente sin el multiplicador de lectura muP; para este checkpoint el multiplicador es 1, pero el uso correcto exige cargar mediante load_novomolgen.
- Sesgos quimicos: el modelo refleja la distribucion del dataset de entrenamiento, que no se documenta; puede estar sesgado hacia ciertas clases de compuestos.
- Contexto e idiomas: no se documenta la longitud de contexto ni el soporte multilingue; es un modelo de dominio quimico, no un modelo de lenguaje natural general.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del proyecto NovoMolGen y de los datos de entrenamiento no documentados.
- Caveat para produccion: no se han publicado benchmarks ni evaluaciones de calidad; antes de usar en produccion es imprescindible validar la tasa de SMILES validos y la calidad de las moleculas generadas en el dominio de aplicacion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_gpe_a13a2221
- Repositorio del proyecto NovoMolGen (referenciado en la model card via src.utils.runtime): no disponible como URL directa en la informacion proporcionada.
- Paper, blog o demo: no disponibles en la informacion proporcionada.
