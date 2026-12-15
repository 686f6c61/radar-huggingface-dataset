# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_af229a56

## Resumen

NovoMolGen_qwen3_5m_smiles_gpe_af229a56 es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo causal de tipo transformer con arquitectura Qwen3, disenado especificamente para la generacion de moleculas representadas en notacion SMILES. Con aproximadamente 4,9 millones de parametros (d_model = 192), es un modelo muy compacto orientado a tareas de quimica computacional y generacion molecular.

El modelo se entrena bajo parameterizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base de d_base = 384, lo que exige aplicar un multiplicador de lectura en la capa de logits (logit_mult = 384 / d_model = 2 para este checkpoint) para obtener una temperatura efectiva correcta durante el muestreo. Esta peculiaridad tecnica es critica para su uso: no debe muestrearse directamente con AutoModelForCausalLM sin aplicar dicho multiplicador, sino a traves de la funcion load_novomolgen, que instala el hook de escalado automaticamente.

Su relevancia radica en que representa un modelo especializado y ligero para generacion molecular, con licencia Apache 2.0 y formato safetensors compatible con transformers y text-generation-inference. Sin embargo, la informacion publica disponible es muy limitada: no se documentan idiomas soportados, datos de entrenamiento, benchmarks ni casos de uso detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (text-generation) |
| Parametros totales | 4.922.304 (~4,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio quimico: SMILES) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Qwen3, configurada con una dimension de modelo d_model = 192 y aproximadamente 4,9 millones de parametros. Se entrena bajo parameterizacion muP (maximal-update parameterization) con anchura base d_base = 384, una tecnica que permite transferir hiperparametros de entrenamiento entre distintos anchos de modelo y estabilizar el ajuste de la tasa de aprendizaje. Como consecuencia, la capa de lectura (readout) requiere un multiplicador de logits de 384 / d_model = 2 en este checkpoint, de modo que los logits efectivos son raw_logits * 2. Este escalado debe aplicarse obligatoriamente mediante load_novomolgen para no distorsionar la temperatura efectiva del muestreo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otros ajustes de alineacion. El dominio declarado es la generacion molecular en notacion SMILES, y las etiquetas indican quimica y generacion molecular, pero la model card no detalla el corpus ni el procedimiento de preentrenamiento mas alla de la mencion a muP y NovoMolGen.

## Capacidades

- Generacion de texto en el dominio quimico, especificamente cadenas SMILES que representan moleculas.
- Generacion molecular condicionada o no condicionada (segun el prompt), orientada a diseno y exploracion de compuestos.
- Compatibilidad con el ecosistema transformers y con text-generation-inference (endpoints_compatible).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el dominio es notacion SMILES, no lenguaje natural.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas a partir de un prompt o de forma no condicionada, sirviendo como generador de compuestos para cribado virtual posterior. Su tamano reducido (4,9 M de parametros) permite generar grandes lotes en hardware modesto.
- Aumento de datos para modelos de quimica: al ser un modelo ligero y con licencia Apache 2.0, puede usarse para generar datos sinteticos de SMILES que alimenten el entrenamiento de clasificadores o modelos de propiedad molecular.
- Exploracion de espacio quimico en pipelines de investigacion: integrado via load_novomolgen, puede ejecutarse en notebooks o scripts de investigacion para muestrear moleculas con control de temperatura efectiva gracias al escalado muP.
- Servicio de generacion molecular como endpoint: al ser compatible con text-generation-inference y endpoints_compatible, puede desplegarse como API de generacion de SMILES para herramientas internas de quimioinformatica.
- Prototipado rapido en entornos con GPU consumer: con ~4,9 M de parametros, cabe holgadamente en GPUs de gama media o incluso en CPU, lo que facilita experimentacion sin infraestructura de datacenter.
- Base para fine-tuning especifico de dominio: el checkpoint preentrenado puede ajustarse con datasets propios de SMILES (por ejemplo, familias de compuestos concretas) aprovechando la parameterizacion muP para transferir hiperparametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,9 M de parametros en safetensors (repo de 0,3 GB), la inferencia en precision completa ocupa del orden de decenas de MB de pesos; el consumo real dependera de la longitud de contexto y del batch, datos no disponibles.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM es suficiente; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano del modelo; tambien es viable en CPU.
- Opciones de despliegue: transformers (via load_novomolgen, obligatorio para el escalado muP), text-generation-inference (endpoints_compatible). No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas de este checkpoint:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_5m_smiles_gpe_af229a56 | ~4,9 M | no disponible | Apache 2.0 | Hugging Face (bisectgroup) |
| Alternativas de generacion molecular | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El uso incorrecto del escalado muP es un riesgo critico: muestrear directamente con AutoModelForCausalLM sin aplicar logit_mult = 2 produce una temperatura efectiva incorrecta. Es obligatorio cargar via load_novomolgen.
- Sesgos conocidos: no disponible en la informacion proporcionada; al entrenarse sobre datos de quimica, heredara los sesgos de la distribucion de SMILES del corpus.
- Riesgo de alucinacion: como modelo generativo de SMILES, puede producir cadenas sintacticamente validas pero quimicamente invalidas o no sintetizables; no se documenta ninguna validacion integrada.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo no esta orientado a lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantias; no se documentan restricciones adicionales.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub, sin benchmarks publicados ni documentacion de entrenamiento; se recomienda validacion exhaustiva antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_af229a56
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
