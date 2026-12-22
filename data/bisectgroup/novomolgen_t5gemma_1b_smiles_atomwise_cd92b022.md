# bisectgroup/NovoMolGen_t5gemma_1b_smiles_atomwise_cd92b022

## Resumen

NovoMolGen_t5gemma_1b_smiles_atomwise_cd92b022 es un checkpoint de un modelo de lenguaje quimico preentrenado por bisectgroup, construido sobre la arquitectura t5gemma (un encoder-decoder basado en la familia Gemma de Google) con aproximadamente 992 millones de parametros. El modelo esta especializado en generacion de moleculas representadas como cadenas SMILES, dentro del proyecto NovoMolGen, y se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria transformers.

Su relevancia radica en que aplica la parametrizacion muP (maximal-update parameterization) con anchura base d_base = 384, lo que exige aplicar un factor de escala en la lectura de logits (logit_mult = 384 / d_model) para obtener una temperatura efectiva correcta durante el muestreo. Para este checkpoint, con d_model = 1792, el multiplicador es 0,214286. La model card advierte explicitamente de que no debe muestrearse directamente con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar dicho factor, y recomienda cargar el modelo mediante la funcion load_novomolgen, que instala el hook de escalado automaticamente.

Se trata de un modelo de nicho, orientado a investigacion en quimica computacional y diseno de farmacos, con un repositorio de 59,5 GB y apenas 3 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | t5gemma (encoder-decoder transformer) |
| Parametros totales | 992.384.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura t5gemma, una variante encoder-decoder derivada de la familia Gemma, adaptada para tareas de generacion texto-a-texto (pipeline text2text-generation). El checkpoint tiene 992.384.512 parametros y una dimension de modelo (d_model) de 1792, segun se deduce del factor muP indicado en la model card (logit_mult = 384 / 1792 = 0,214286).

El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base d_base = 384. Esta tecnica permite transferir hiperparametros optimos entre distintos anchos de red, de modo que los logits deben escalarse por el factor 384 / d_model antes del muestreo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se especifica si el entrenamiento fue supervisado sobre pares SMILES o si se empleo un objetivo autoregresivo con atomwise tokenization (el sufijo atomwise del nombre sugiere una tokenizacion a nivel de atomo, pero no se documenta explicitamente).

## Capacidades

- Generacion de moleculas en representacion SMILES mediante tareas texto-a-texto.
- Modelado de lenguaje quimico especializado (tag chemistry, molecular-generation).
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag endpoints_compatible).
- Soporte de la parametrizacion muP con escalado de logits mediante load_novomolgen.
- No se documentan capacidades de razonamiento general, codigo, matematicas, vision, audio, tool calling ni agentes.
- No se documenta soporte multilingue ni modo de razonamiento (etiquetas think).

## Casos de uso

- Generacion de bibliotecas de moleculas candidatas: el modelo puede muestrear cadenas SMILES condicionadas a una descripcion textual o a un prefijo, lo que permite generar conjuntos de moleculas para cribado virtual en fases tempranas de descubrimiento de farmacos.
- Filtrado y priorizacion de compuestos: integrado en un pipeline de quimioinformatica, el modelo puede puntuar o completar moleculas parciales para priorizar sintesis experimental, siempre aplicando el factor muP correcto para no distorsionar la distribucion de muestreo.
- Optimizacion de propiedades guiadas por texto: mediante prompts que describan propiedades deseadas (por ejemplo, solubilidad o peso molecular), el modelo puede proponer variantes estructurales que luego se validan con RDKit u otras herramientas.
- Aumento de datos para modelos predictivos: las moleculas generadas pueden emplearse para ampliar datasets de entrenamiento de modelos de prediccion de propiedades, reduciendo el coste de generar datos experimentales.
- Investigacion en tokenizacion atomwise: el checkpoint sirve como base para estudiar el efecto de la tokenizacion a nivel de atomo en la generacion de SMILES y comparar con tokenizaciones basadas en caracteres o fragmentos.
- Reproduccion de experimentos muP: al documentar el factor logit_mult, el modelo es util como referencia para validar implementaciones de muP en arquitecturas encoder-decoder aplicadas a dominios cientificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 4 GB para los 992 millones de parametros, mas el overhead de activaciones y del tokenizador; en bf16/fp16 se reduce a unos 2 GB.
- El repositorio ocupa 59,5 GB, lo que sugiere que incluye multiples artefactos o revisiones; el peso efectivo del checkpoint es de aproximadamente 992 millones de parametros.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el modelo en bf16; para lotes grandes o contexto largo se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB) en bf16.
- Opciones de despliegue: transformers con load_novomolgen (metodo recomendado por el autor); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_t5gemma_1b_smiles_atomwise_cd92b022 | 992 M | no disponible | Apache 2.0 | Hugging Face (transformers) |
| Modelos quimicos comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Riesgo de muestreo incorrecto: si se carga con AutoModelForCausalLM o AutoModelForSeq2SeqLM sin aplicar el factor muP (logit_mult = 384 / 1792 = 0,214286), la temperatura efectiva sera incorrecta y las moleculas generadas pueden ser invalidas o de baja calidad.
- Dependencia de codigo externo: la carga recomendada requiere la funcion load_novomolgen del repositorio src.utils.runtime del autor, que no forma parte del paquete transformers estandar.
- Sesgos conocidos: no se documentan, pero al ser un modelo entrenado sobre un dataset quimico no especificado, puede reflejar sesgos de la composicion del corpus (por ejemplo, sesgo hacia familias de moleculas sobrerrepresentadas).
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente inestables o no sintetizables; se requiere validacion con herramientas de quimioinformatica.
- Limitaciones de contexto e idioma: no se documentan; el modelo esta orientado a texto tecnico en ingles quimico.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las moleculas generadas para aplicaciones farmaceuticas.
- Caveat para produccion: el checkpoint tiene muy pocas descargas (3) y no se documentan evaluaciones de calidad, por lo que no se recomienda su uso en produccion sin validacion exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_1b_smiles_atomwise_cd92b022
