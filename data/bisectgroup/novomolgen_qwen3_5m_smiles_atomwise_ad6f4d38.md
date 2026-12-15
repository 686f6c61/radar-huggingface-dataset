# bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_ad6f4d38

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado basado en la arquitectura Qwen3, desarrollado por bisectgroup, especializado en la generacion de moleculas representadas como cadenas SMILES. Con 4.755.840 parametros totales y una anchura de modelo (`d_model`) de 192, se trata de un checkpoint compacto orientado a la generacion de texto en el dominio de la quimica computacional, disenado para tareas de diseno molecular y generacion de estructuras quimicas validas.

El modelo se entrena bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con una anchura base de `d_base = 384`, lo que implica que la lectura de logits debe escalarse mediante un multiplicador `logit_mult = 384 / d_model = 2` para este checkpoint concreto. Esta peculiaridad tecnica es critica: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador produce una temperatura efectiva incorrecta. Por ello, el autor recomienda cargar el modelo exclusivamente mediante la funcion `load_novomolgen`, que instala automaticamente el hook de escalado muP.

Su relevancia actual radica en que demuestra la aplicacion de tecnicas de parametrizacion muP a modelos de lenguaje de dominio especifico (quimica) en tamano muy reducido, facilitando el entrenamiento y la transferencia entre anchuras de modelo dentro de la familia NovoMolGen. La licencia Apache 2.0 permite uso comercial y modificacion sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal language model) |
| Parametros totales | 4.755.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (dominio: SMILES / quimica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo Qwen3 con `d_model = 192` y aproximadamente 4,76 millones de parametros. Se entrena bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros optimos entre modelos de distinta anchura y estabilizar el entrenamiento a escala. La lectura de logits se escala como `logits = raw_logits * (384 / d_model)`, lo que para este checkpoint equivale a un factor de 2.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste fino supervisado. El identificador del checkpoint (`smiles_atomwise_ad6f4d38`) sugiere un entrenamiento orientado a representaciones SMILES con un esquema atomwise, pero no se detalla la metodologia concreta. El modelo pertenece a la familia NovoMolGen y esta pensado para ser cargado mediante el runtime propio del proyecto (`load_novomolgen`).

## Capacidades

- Generacion de texto en el dominio de la quimica, especificamente cadenas SMILES que representan moleculas.
- Generacion de moleculas validas como tarea principal (molecular generation).
- Modelado de lenguaje causal autorregresivo sobre secuencias quimicas.
- Compatibilidad con el ecosistema transformers y text-generation-inference (tags del Hub).
- Capacidad de ejecucion en endpoints compatibles (`endpoints_compatible`).
- Soporte de parametrizacion muP con escalado de logits integrado via runtime propio.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de moleculas en descubrimiento de farmacos: el modelo puede muestrear cadenas SMILES validas como punto de partida para cribado virtual, generando candidatos que luego se filtran con herramientas de quimioinformatica (RDKit) para evaluar propiedades ADMET.
- Aumento de datos quimicos: generar variantes de moleculas similares a un conjunto semilla para ampliar datasets de entrenamiento de modelos predictivos de propiedades, aprovechando su naturaleza generativa sobre SMILES.
- Exploracion de espacio quimico en diseno de materiales: muestrear estructuras candidatas con propiedades deseadas cuando se condiciona o filtra la generacion, acelerando la busqueda en espacios combinatorios amplios.
- Prototipado rapido de modelos de lenguaje quimico: por su tamano reducido (4,76 M de parametros), sirve como banco de pruebas para experimentar con tecnicas muP y transferencia entre anchuras antes de escalar a modelos mayores de la familia NovoMolGen.
- Integracion en pipelines de generacion condicionada: al ser un modelo causal estandar compatible con transformers, puede embeberse en flujos que prependan prefijos o prompts con informacion estructural para guiar la generacion de SMILES.
- Investigacion en parametrizacion muP: el checkpoint es un caso de estudio practico para validar el escalado de logits (`logit_mult = 2`) y comparar el comportamiento de muestreo frente a modelos de anchura base 384.
- Generacion de librerias quimicas sinteticas para benchmarking: producir conjuntos de moleculas SMILES para evaluar algoritmos de docking, simulacion molecular o modelos de prediccion de propiedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 4,76 M de parametros, los pesos en fp32 ocupan aproximadamente 19 MB y en fp16 unos 9,5 MB; la VRAM total dependera principalmente de la longitud de contexto y del batch, pero es del orden de cientos de MB en la practica.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (via `load_novomolgen` del runtime del proyecto), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama o vLLM, y debe tenerse en cuenta que el escalado muP de logits requiere el hook del runtime propio.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de modelos comparables de generacion molecular en la informacion recibida.

## Limitaciones y advertencias

- Critico: no muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP (`logit_mult = 384 / d_model = 2` para este checkpoint), ya que la temperatura efectiva de los logits sera incorrecta. Debe cargarse mediante `load_novomolgen`.
- Riesgo de generacion de SMILES invalidos: como modelo generativo de lenguaje, puede producir cadenas que no correspondan a moleculas quimicamente validas; se recomienda validacion posterior con RDKit u otras herramientas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse sobre datos quimicos, puede reflejar sesgos del dataset de origen (infrarrepresentacion de ciertas clases de moleculas).
- Riesgo de alucinacion: inherente a los modelos generativos; puede generar estructuras plausibles pero no sintetizables o no presentes en el espacio quimico real.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto soportada ni los idiomas; el dominio efectivo es SMILES, no lenguaje natural multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantias; no hay restricciones adicionales documentadas.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado en la misma fecha (2026-12-15), lo que sugiere un checkpoint muy reciente o experimental sin validacion comunitaria.
- Dependencia del runtime del proyecto (`src.utils.runtime`) para la carga correcta; no es un modelo autocontenido en transformers estandar.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_atomwise_ad6f4d38
