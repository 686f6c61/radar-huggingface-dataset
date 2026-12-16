# bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_a13a2221

## Resumen

NovoMolGen es una familia de modelos de lenguaje quimico basados en la arquitectura T5Gemma (un encoder-decoder transformer derivado de Gemma 2 con adaptacion T5), desarrollada por bisectgroup para generacion de moleculas representadas como cadenas SMILES. Este checkpoint concreto, `NovoMolGen_t5gemma_32m_smiles_atomwise_a13a2221`, es un modelo preentrenado de aproximadamente 30,8 millones de parametros, entrenado con tokenizacion atomwise y bajo parametrizacion muP (maximal-update parameterization) con ancho base `d_base = 384`.

El modelo resuelve la tarea de generacion de moleculas validas y quimicamente plausibles a partir de representaciones textuales SMILES, un problema central en drug discovery y diseno computacional de farmacos. La relevancia de este checkpoint radica en ser un modelo pequeno (32M) que puede ejecutarse en hardware muy modesto, lo que lo hace adecuado para experimentacion rapida, fine-tuning especifico y despliegue en entornos con recursos limitados.

La arquitectura es encoder-decoder con `d_model = 384`, y el checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0. El repositorio ocupa 1,9 GB, lo que sugiere que incluye pesos en precision completa junto con posibles artefactos adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder transformer) |
| Parametros totales | 30.829.056 (~30,8M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del modelo (d_model) | 384 |
| Parametrizacion | muP (maximal-update parameterization) con `d_base = 384` |
| Tokenizacion | atomwise (SMILES) |
| Multiplicador de readout muP | `logit_mult = 384 / 384 = 1` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura T5Gemma, que combina el encoder-decoder clasico de T5 con los bloques de atencion y normalizacion de Gemma 2. Con `d_model = 384` y 30,8M de parametros totales, se trata de una variante compacta orientada a un dominio especializado (quimica) en lugar de lenguaje natural general.

El entrenamiento se realizo bajo parametrizacion muP (maximal-update parameterization), una tecnica que permite transferir hiperparametros optimos entre anchos de modelo y facilita el escalado. La consecuencia practica critica es que los logits deben escalarse con el factor `384 / d_model` antes de aplicar softmax; para este checkpoint concreto, como `d_model = 384`, el multiplicador es 1. El autor advierte explicitamente que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP, y que debe cargarse mediante la utilidad `load_novomolgen`, que instala el hook de escalado automaticamente.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de moleculas en representacion SMILES mediante tokenizacion atomwise.
- Modelado de lenguaje quimico de dominio especifico (text2text-generation).
- Compatible con la libreria `transformers` y con endpoints de Hugging Face (`endpoints_compatible`).
- Capacidad de fine-tuning bajo parametrizacion muP, lo que facilita el escalado de hiperparametros a variantes de mayor tamano.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues en la informacion disponible.
- No se ha documentado modo thinking, vision ni audio.

## Casos de uso

- Generacion de moleculas candidatas en drug discovery: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, aprovechando su entrenamiento especifico en quimica y su bajo coste computacional para generar grandes lotes de candidatos.
- Fine-tuning en quimica medicinal: al ser un modelo de 32M con licencia Apache 2.0, es viable reentrenarlo sobre conjuntos propietarios de moleculas de una empresa farmaceutica sin restricciones de licencia.
- Experimentacion rapida en investigacion academica: su tamano permite iterar en GPU consumer, lo que lo hace adecuado para prototipos de tesis y validacion de hipotesis sobre generacion molecular.
- Generacion condicionada (text2text): al ser encoder-decoder, puede adaptarse a tareas de transformacion molecular como edicion de scaffolds o conversion entre representaciones, si se dispone de datos etiquetados.
- Baseline en estudios comparativos: sirve como referencia de modelos pequenos frente a alternativas mas grandes en benchmarks de validez y diversidad molecular.
- Despliegue en entornos con recursos limitados: puede ejecutarse en CPU o en GPU de gama baja para pipelines de generacion por lotes en entornos de laboratorio sin infraestructura de alto rendimiento.
- Integracion en pipelines de quimioinformatica: su compatibilidad con `transformers` facilita la incorporacion en flujos existentes de RDKit u otras herramientas de analisis molecular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,12 GB en FP32 (30,8M parametros x 4 bytes), alrededor de 0,06 GB en FP16/BF16. El repositorio de 1,9 GB sugiere que puede incluir artefactos adicionales, pero los pesos del modelo son muy ligeros.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Cabe holgadamente en RTX 3060, RTX 4090, T4, L4 o incluso GPUs integradas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer, e incluso en CPU.
- Opciones de despliegue: al ser un modelo `transformers` con safetensors, puede servirse con TGI, vLLM (si soporta la arquitectura T5Gemma) o directamente con `transformers`. No se ha confirmado soporte de GGUF/llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles. Dado el tamano, se espera una latencia muy baja (milisegundos por secuencia en GPU), pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NovoMolGen_t5gemma_32m (este) | 30,8M | no disponible | Apache 2.0 | T5Gemma, muP, atomwise SMILES |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para establecer una comparativa rigurosa con modelos equivalentes de generacion molecular (como variantes de ChemGPT, MolGPT o modelos basados en GPT para SMILES), dado que no se han proporcionado datos de rendimiento ni especificaciones de esos modelos en la informacion disponible.

## Limitaciones y advertencias

- **Escalado muP obligatorio**: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de readout muP (`384 / d_model`). Para este checkpoint el multiplicador es 1, pero el uso incorrecto en variantes de otro ancho producira temperaturas efectivas erroneas. Cargar siempre via `load_novomolgen`.
- **Validez molecular no garantizada**: como todo modelo generativo de SMILES, puede producir cadenas sintacticamente invalidas o quimicamente implausibles; se recomienda validacion con RDKit en produccion.
- **Sesgos del dataset**: no se ha documentado la composicion del corpus de entrenamiento, por lo que se desconocen sesgos hacia clases quimicas concretas (farmacos, moleculas organicas pequenas, etc.).
- **Riesgo de alucinacion**: el modelo puede generar moleculas que parezcan validas pero no correspondan a compuestos sintetizables o estables.
- **Idiomas**: no es un modelo multilingue de lenguaje natural; su dominio es exclusivamente quimico (SMILES).
- **Contexto**: no se ha publicado la longitud de contexto soportada, lo que limita el diseno de prompts largos o moleculas grandes.
- **Licencia**: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad de las moleculas generadas para aplicaciones farmaceuticas.
- **Madurez**: el checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_t5gemma_32m_smiles_atomwise_a13a2221
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
