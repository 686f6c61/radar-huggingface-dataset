# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_e01e1ffe

## Resumen

NovoMolGen_qwen3_5m_smiles_atomwise_e01e1ffe es un checkpoint de un modelo de lenguaje quimico preentrenado de la familia NovoMolGen, desarrollado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3, con 4,76 millones de parametros, especializado en generacion de moleculas representadas como cadenas SMILES en modo atomwise (generacion atomo a atomo).

El modelo resuelve el problema de la generacion de estructuras moleculares validas mediante un enfoque de lenguaje natural sobre secuencias SMILES, lo que permite aplicar tecnicas de modelado de lenguaje a tareas de quimica computacional como el diseno de farmacos o la generacion de moleculas con propiedades deseadas. Su relevancia radica en que es un checkpoint pequeno (menos de 5 millones de parametros, 0,2 GB en disco) entrenado bajo maximal-update parameterization (muP), lo que facilita el escalado y la transferencia entre anchuras de modelo.

El checkpoint esta publicado bajo licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference. No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (familia qwen3) |
| Parametros totales | 4.755.840 (aproximadamente 4,76 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de la familia Qwen3, con una anchura de modelo (`d_model`) de 192, segun se deduce del multiplicador de lectura muP indicado en la model card (`logit_mult = 384 / 192 = 2`). El entrenamiento se realiza bajo maximal-update parameterization (muP) con anchura base `d_base = 384`, lo que implica que los logits deben escalarse mediante `logits = raw_logits * (384.0 / d_model)` para obtener una temperatura efectiva correcta.

La model card advierte de forma critica que no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP, ya que en anchuras distintas de 384 los logits tendrian una temperatura efectiva incorrecta. El procedimiento recomendado es cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de lectura muP. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto especializada en quimica: generacion de moleculas en formato SMILES en modo atomwise (atomo a atomo).
- Modelado de lenguaje autoregresivo sobre secuencias quimicas.
- Compatibilidad con la libreria transformers y con text-generation-inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento (thinking).

## Casos de uso

- Generacion de moleculas candidatas para descubrimiento de farmacos: el modelo genera secuencias SMILES validas atomo a atomo, lo que permite muestrear bibliotecas de moleculas candidatas para cribado virtual en pipelines de quimica computacional.
- Filtrado y priorizacion de espacios quimicos: al ser un modelo pequeno (4,76 M de parametros), puede ejecutarse en CPU o GPU de gama baja para generar y explorar grandes espacios de moleculas en poco tiempo.
- Aumento de datos para modelos de propiedades moleculares: las moleculas generadas pueden usarse como datos sinteticos para entrenar o aumentar modelos predictivos de propiedades (solubilidad, toxicidad, afinidad de union).
- Investigacion en parameterizacion muP: el checkpoint es un caso de estudio para experimentos de transferencia de hiperparametros entre anchuras de modelo bajo muP, con `d_model = 192` y `d_base = 384`.
- Integracion en pipelines de quimica generativa: al ser compatible con transformers y text-generation-inference, puede desplegarse como endpoint de generacion de texto para servicios internos de generacion molecular.
- Educacion e investigacion en quimica computacional: modelo ligero y de licencia permisiva (Apache 2.0) adecuado para experimentos academicos de generacion molecular sin requisitos de hardware elevados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 M de parametros, el peso en precision completa (fp32) ocupa aproximadamente 19 MB, y en fp16/bf16 unos 9,5 MB. El repo completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable la inferencia en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (carga mediante `load_novomolgen` con el hook de escalado muP), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se indica soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. Como referencia estructural, el checkpoint pertenece a la familia Qwen3 (arquitectura base) y a la familia NovoMolGen (modelos quimicos de bisectgroup), pero no se han publicado datos comparativos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Escalado muP obligatorio: no se debe muestrear directamente con `AutoModelForCausalLM` o `AutoModelForSeq2SeqLM` sin aplicar el multiplicador de lectura muP (`logit_mult = 384 / d_model = 2` para este checkpoint); de lo contrario, la temperatura efectiva de los logits sera incorrecta. Cargar siempre mediante `load_novomolgen`.
- Riesgo de alucinacion: como modelo de lenguaje generativo, puede producir secuencias SMILES sintacticamente o quimicamente invalidas; se recomienda validacion posterior con herramientas de quimica (por ejemplo, RDKit) antes de usar las moleculas generadas.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no se dispone de informacion sobre la longitud de contexto ni sobre idiomas soportados.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- Caveat para produccion: el modelo es un checkpoint preentrenado (pretrained) sin informacion sobre ajuste fino, alineacion o evaluacion; su idoneidad para produccion no esta documentada. El codigo de carga (`src.utils.runtime`) no forma parte del repo de Hugging Face y debe obtenerse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_e01e1ffe
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
