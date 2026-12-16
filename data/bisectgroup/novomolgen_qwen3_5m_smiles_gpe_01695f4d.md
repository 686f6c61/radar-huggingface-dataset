# bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_01695f4d

## Resumen

NovoMolGen_qwen3_5m_smiles_gpe_01695f4d es un checkpoint de lenguaje quimico preentrenado de la familia NovoMolGen, publicado por bisectgroup. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen3 con aproximadamente 4,92 millones de parametros, disenado especificamente para la generacion de moleculas representadas como cadenas SMILES. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0 y es compatible con la libreria transformers y con text-generation-inference.

El checkpoint ha sido entrenado bajo parametrizacion de actualizacion maxima (muP, maximal-update parameterization) con anchura base `d_base = 384`. Para este checkpoint concreto, `d_model = 192`, lo que implica un multiplicador de lectura `logit_mult = 384 / 192 = 2`. Este detalle es critico: muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador de muP produce logits con una temperatura efectiva incorrecta. El autor indica que debe cargarse mediante `load_novomolgen`, que instala automaticamente el hook de escalado del readout muP.

Su relevancia radica en que ofrece un modelo quimico ligero (menos de 5 millones de parametros) y de codigo abierto para tareas de generacion molecular, lo que permite ejecutarlo en hardware muy modesto y desplegarlo en pipelines de descubrimiento de farmacos o quimica computacional sin depender de modelos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (text-generation) |
| Parametros totales | 4.922.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible (modelo de dominio quimico, genera SMILES) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer de tipo Qwen3 orientada a generacion de texto autorregresiva, con `d_model = 192` y aproximadamente 4,92 millones de parametros. Ha sido entrenado bajo parametrizacion de actualizacion maxima (muP) con anchura base `d_base = 384`, una tecnica que permite transferir hiperparametros de entrenamiento entre anchuras de modelo y estabilizar el escalado de la actualizacion. Como consecuencia, los logits deben escalarse por `logit_mult = 384 / d_model = 2` en este checkpoint; el autor proporciona la funcion `load_novomolgen` para aplicar dicho escalado automaticamente.

El modelo esta especializado en generacion molecular en representacion SMILES, segun indican las etiquetas `chemistry`, `molecular-generation` y `smiles` del repositorio. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autorregresiva en el dominio de la quimica, orientada a la produccion de cadenas SMILES que representan moleculas.
- Generacion molecular condicionada por prefijo o prompt (segun el uso tipico de modelos de lenguaje quimico).
- Compatible con la libreria transformers y con text-generation-inference.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (dominio especializado en SMILES).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de moleculas candidatas en descubrimiento de farmacos: el modelo puede generar cadenas SMILES validas a partir de prompts, sirviendo como generador inicial en pipelines de cribado virtual donde se necesita explorar un espacio quimico amplio antes de aplicar filtros de propiedades.
- Aumento de datos para quimica computacional: al ser un modelo ligero de menos de 5 millones de parametros, puede generar grandes volumenes de moleculas sinteticas para entrenar o aumentar modelos predictivos de propiedades (ADMET, solubilidad, toxicidad).
- Prototipado rapido en entornos con recursos limitados: su tamano reducido permite ejecutarlo en CPU o en GPU consumer, lo que lo hace adecuado para experimentacion academica y pruebas de concepto en laboratorios sin infraestructura de GPU dedicada.
- Integracion en pipelines de generacion condicionada: mediante prompts con prefijos SMILES, puede emplearse para completar o modificar fragmentos moleculares en tareas de optimizacion de leads.
- Servicio de generacion via text-generation-inference: al ser compatible con TGI y endpoints, puede desplegarse como microservicio dentro de una plataforma interna de quimica generativa.
- Investigacion en parametrizacion muP: el checkpoint sirve como caso de estudio reproducible para validar tecnicas de escalado de readout en modelos de dominio especifico, dado que documenta explicitamente el multiplicador `logit_mult`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~4,92 millones de parametros, los pesos en precision completa (fp32) ocupan aproximadamente 20 MB, y en fp16/bf16 alrededor de 10 MB. La VRAM real dependera del contexto y del runtime, pero es del orden de cientos de MB como maximo.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: transformers (con `load_novomolgen` para el escalado muP), text-generation-inference (tag `text-generation-inference`), y endpoints compatibles. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo pertenece a la familia de modelos de lenguaje quimico de dominio especifico basados en transformers; no obstante, no se han encontrado en la informacion disponible alternativas concretas con las que comparar parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Escalado muP obligatorio: muestrear directamente con `AutoModelForCausalLM` sin aplicar `logit_mult = 384 / 192 = 2` produce logits con temperatura efectiva incorrecta. Debe cargarse mediante `load_novomolgen` o aplicar manualmente el multiplicador.
- Riesgo de alucinacion: como modelo generativo de texto, puede producir cadenas SMILES sintacticamente invalidas o moleculas quimicamente inestables; se recomienda validacion con herramientas como RDKit antes de usar las salidas en produccion.
- Sesgos conocidos: no disponible en la informacion proporcionada; al estar entrenado en un dataset quimico concreto, puede estar sesgado hacia el espacio quimico de dicho dataset.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el modelo esta especializado en SMILES y no se ha documentado soporte multilingue general.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, lo que sugiere que es un checkpoint reciente o poco validado por la comunidad; conviene evaluar su calidad empiricamente antes de adoptarlo en produccion.
- Dependencia de codigo externo: la carga recomendada hace referencia a `src.utils.runtime` (`download_revision`, `load_novomolgen`), que no forma parte del repositorio estandar de transformers; es necesario disponer de ese codigo para el uso previsto.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_5m_smiles_gpe_01695f4d
