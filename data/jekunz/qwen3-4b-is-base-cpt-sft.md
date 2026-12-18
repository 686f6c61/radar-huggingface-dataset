# jekunz/Qwen3-4B-is-Base-CPT-SFT

## Resumen

Qwen3-4B-is-Base-CPT-SFT es un modelo de lenguaje de 4.022 millones de parametros derivado de Qwen/Qwen3-4B-Base, adaptado al islandes mediante un proceso en dos fases: preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto islandes extraidos de FineWeb2 y ajuste fino supervisado (SFT) durante una epoca sobre Smol-SmolTalk traducido automaticamente al islandes. Lo publica el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras el preentrenamiento continuado en un idioma minoritario.

El modelo resuelve un problema concreto: adaptar un modelo base multilingue de 4B de parametros al islandes sin perder la habilidad de instruccion, evaluando la combinacion Base+CPT+SFT frente a otras estrategias como los "instruction residuals" o el CPT sobre el modelo ya instruido. Es relevante para investigadores que trabajan en adaptacion a idiomas de bajos recursos y para desarrolladores que necesitan un modelo pequeno, de licencia Apache 2.0 y ejecutable en hardware de consumo, especializado en islandes.

La arquitectura subyacente es la de Qwen3-4B-Base (transformer denso), con los pesos en formato safetensors y un tamano de repositorio de 8,1 GB. La longitud de contexto y los detalles de cuantizacion no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Islandes (is) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de aproximadamente 4.000 millones de parametros. Sobre esa base se aplica un preentrenamiento continuado (CPT) con 3 millones de contextos de texto islandes procedentes del dataset FineWeb2, con el objetivo de reforzar la representacion del idioma en el modelo. Posteriormente se realiza un ajuste fino supervisado (SFT) durante una epoca sobre el dataset Smol-SmolTalk traducido automaticamente al islandes (liu-nlp/smol-smoltalk-icelandic), lo que restaura la capacidad conversacional y de seguimiento de instrucciones.

El modelo forma parte de un estudio mas amplio del autor sobre "Instruction Residuals", en el que se comparan distintas estrategias para recuperar la habilidad de instruccion tras el CPT: residuales de instruccion, ajuste fino con datos de instruccion traducidos automaticamente y CPT sobre el modelo ya instruido. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en islandes, con capacidad conversacional heredada del ajuste SFT.
- Seguimiento de instrucciones en islandes, recuperado mediante el ajuste fino sobre Smol-SmolTalk traducido.
- Razonamiento y generacion de codigo basicos, heredados del modelo base Qwen3-4B-Base (no verificados especificamente en islandes).
- Capacidades multilingues limitadas: el modelo esta especializado en islandes y no se documenta el rendimiento en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de texto en islandes para contenidos editoriales y web: el modelo puede producir parrafos coherentes en islandes gracias al CPT sobre FineWeb2, adecuado para redaccion de articulos o descripciones de producto en ese idioma.
- Asistentes conversacionales en islandes: el ajuste SFT sobre Smol-SmolTalk permite mantener dialogos multi-turno basicos, util para prototipos de atencion al cliente en islandes.
- Investigacion en adaptacion a idiomas de bajos recursos: el modelo sirve como referencia reproducible de la configuracion Base+CPT+SFT dentro del estudio de Instruction Residuals, permitiendo comparar estrategias de recuperacion de instruccion.
- Fine-tuning adicional para tareas especificas en islandes: al ser un modelo de 4B con licencia Apache 2.0, puede ajustarse en hardware de consumo para tareas como clasificacion, resumen o extraccion de informacion en islandes.
- Educacion y divulgacion en islandes: generacion de explicaciones y material didactico en islandes con un modelo ejecutable localmente.
- Evaluacion comparativa de tecnicas de CPT/SFT: el modelo permite medir el impacto del CPT y del SFT en benchmarks de islandes frente a las otras variantes del estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 8-9 GB para los pesos, mas overhead de activaciones y KV cache.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 4-5 GB; con 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100, H100 o L40S para inferencia en precision completa con contexto largo; RTX 4090 o RTX 3090 para fp16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y en principio llama.cpp, Ollama o vLLM si se generan los formatos adecuados (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-is-Base-CPT-SFT | 4.022 M | No disponible | Islandes | Apache 2.0 | Hugging Face (jekunz) |
| Qwen/Qwen3-4B-Base | ~4.000 M | No disponible | Multilingue | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes del estudio Instruction Residuals | ~4.000 M | No disponible | Islandes | Apache 2.0 | Coleccion en Hugging Face (jekunz) |

El modelo se compara principalmente con su base Qwen/Qwen3-4B-Base (sin adaptacion al islandes) y con las otras variantes del mismo estudio (instruction residuals, fine-tuning con datos traducidos, CPT sobre el modelo instruido). No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en islandes; su rendimiento en otros idiomas no esta documentado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion inherente a los modelos de 4B de parametros, especialmente en tareas de conocimiento factual.
- El ajuste SFT se realizo sobre datos traducidos automaticamente, lo que puede introducir artefactos de traduccion y sesgos en las respuestas.
- No se documenta la longitud de contexto soportada; conviene verificar la configuracion del modelo base antes de usarlo en produccion con contextos largos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-4B-Base.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no hay validacion comunitaria ni evaluaciones independientes publicadas.
- No se documenta soporte de tool calling ni modo de razonamiento, por lo que no es adecuado para pipelines de agentes sin verificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-is-Base-CPT-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk islandes: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-icelandic
- Coleccion Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
