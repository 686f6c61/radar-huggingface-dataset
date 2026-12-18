# jekunz/Qwen3-4B-sv-Base-CPT-SFT

## Resumen

Qwen3-4B-sv-Base-CPT-SFT es un ajuste en sueco del modelo base Qwen3-4B-Base, publicado por el usuario jekunz como parte de un estudio comparativo sobre como recuperar la capacidad de seguir instrucciones tras un preentrenamiento continuado (continued pre-training, CPT). El modelo parte de Qwen/Qwen3-4B-Base y aplica dos etapas: primero CPT sobre 3 millones de contextos de texto en sueco extraidos de FineWeb2, y despues un ajuste supervisado (SFT) durante una epoca sobre Smol-SmolTalk traducido automaticamente al sueco.

Se trata de una variante de 4.022.468.096 parametros (aproximadamente 4,02 mil millones) con licencia Apache 2.0 y formato de pesos safetensors, orientada exclusivamente al idioma sueco (codigo ISO sv). Su relevancia radica en que documenta una receta concreta para adaptar un modelo multilingue de proposito general a un idioma de recursos medios sin perder la capacidad de instruccion, y forma parte de una coleccion que compara tres enfoques distintos (residuales de instruccion, fine-tuning con datos traducidos y CPT sobre el modelo ya instruido).

Al estar publicada bajo una coleccion de investigacion con cero descargas y cero likes en el momento de la consulta, debe considerarse un artefacto experimental y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Base; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.022.468.096 (~4,02 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors es compatible con cuantizaciones posteriores (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | Sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B-Base, un transformer denso de 4,02 mil millones de parametros. No se proporcionan en la informacion disponible detalles sobre el numero de capas, dimensiones de atencion, tipo de atencion (estandar o con mecanismos lineales) ni si Qwen3-4B-Base incorpora modo de razonamiento.

El entrenamiento consta de dos fases documentadas. La primera es un preentrenamiento continuado (CPT) sobre 3 millones de contextos de texto en sueco procedentes del dataset FineWeb2 (HuggingFaceFW/fineweb-2). La segunda es un ajuste supervisado (SFT) de una epoca sobre el dataset Smol-SmolTalk traducido automaticamente al sueco (liu-nlp/smol-smoltalk-swedish). No se indica el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras preferencias.

La motivacion tecnica del estudio es comparar tres estrategias para recuperar el seguimiento de instrucciones tras CPT: (1) residuales de instruccion, (2) fine-tuning sobre datos de instruccion traducidos automaticamente y (3) CPT sobre el modelo ya instruido. Esta ficha corresponde a la configuracion "Base+CPT+SFT", es decir, la estrategia (2).

## Capacidades

- Generacion de texto en sueco, con capacidad conversacional (pipeline text-generation, tag conversational).
- Seguimiento de instrucciones en sueco, recuperado mediante la fase SFT sobre Smol-SmolTalk traducido.
- Capacidad multilingue limitada: el modelo esta etiquetado unicamente con el idioma sv, por lo que el uso en otros idiomas no esta garantizado.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento (thinking), vision, audio ni otras modalidades.
- No se documentan capacidades especificas de codigo o matematicas; al derivar de Qwen3-4B-Base podrian conservarse parcialmente, pero no hay datos que lo confirmen.

## Casos de uso

- Generacion de texto en sueco para contenidos editoriales: el modelo puede redactar articulos, resumenes o descripciones en sueco gracias a su CPT sobre 3 millones de contextos de FineWeb2, lo que le aporta cobertura del registro escrito sueco.
- Asistentes conversacionales en sueco: la fase SFT sobre Smol-SmolTalk traducido habilita dialogos multi-turno basicos en sueco, adecuados para prototipos de atencion al cliente o chatbots internos.
- Investigacion sobre adaptacion linguistica: el modelo sirve como punto de comparacion en estudios que evaluan como recuperar el seguimiento de instrucciones tras CPT, junto con las otras variantes de la coleccion Instruction Residuals.
- Clasificacion y etiquetado de texto sueco: puede usarse como base para fine-tuning posterior en tareas de clasificacion (sentimiento, topicos, moderacion) aprovechando el dominio del idioma adquirido en el CPT.
- Generacion aumentada por recuperacion (RAG) en sueco: integrable en pipelines que recuperen documentos en sueco y pidan al modelo respuestas fundamentadas, siempre que se valide la longitud de contexto real (no disponible).
- Evaluacion de tecnicas de traduccion automatica de datos de instruccion: permite medir el impacto de entrenar SFT con Smol-SmolTalk traducido frente a alternativas como residuales de instruccion o CPT sobre el modelo instruido.
- Prototipado rapido en entornos con recursos limitados: con ~4 B de parametros y pesos safetensors, es viable ejecutarlo en una GPU consumer de gama alta para pruebas de concepto en sueco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos (4,02 B x 2 bytes) mas overhead de activaciones y cache KV; en la practica, entre 10 y 12 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits (GGUF Q4_K_M o similar): aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4080 o incluso GPUs de 8 GB en cuantizacion 4 bits.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090 y, con cuantizacion, en RTX 3060/4060 de 8-12 GB.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles; compatible con vLLM, llama.cpp y Ollama tras conversion a GGUF, aunque no se documenta explicitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-sv-Base-CPT-SFT (este) | ~4,02 B | No disponible | Sueco | Apache 2.0 | Hugging Face (jekunz) |
| Qwen/Qwen3-4B-Base | ~4,02 B | No disponible | Multilingue | Apache 2.0 | Hugging Face (Qwen) |
| Otras variantes de Instruction Residuals (misma coleccion) | ~4,02 B | No disponible | Sueco | Apache 2.0 | Hugging Face (jekunz) |

El modelo base Qwen3-4B-Base es el punto de partida directo y comparte arquitectura y tamano; la diferencia es el CPT y SFT en sueco. Las otras variantes de la coleccion Instruction Residuals aplican estrategias distintas (residuales de instruccion o CPT sobre el modelo instruido) sobre el mismo punto de partida, lo que permite comparar directamente el efecto de cada receta. No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico entre ellas.

## Limitaciones y advertencias

- Modelo experimental de investigacion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- Sesgos conocidos: no documentados, pero al entrenarse sobre FineWeb2 en sueco y Smol-SmolTalk traducido automaticamente, puede heredar sesgos del corpus web y artefactos de traduccion.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 4 B sin datos de benchmarks, la fiabilidad factual no esta cuantificada.
- Limitaciones de contexto e idioma: la longitud de contexto no esta documentada y el modelo solo esta etiquetado para sueco; el uso en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets de origen (FineWeb2 y Smol-SmolTalk) por si imponen condiciones adicionales.
- Caveat de produccion: la calidad del SFT depende de la traduccion automatica de Smol-SmolTalk al sueco; no se documenta evaluacion humana de esa traduccion.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no es adecuado para flujos agenticos sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/jekunz/Qwen3-4B-sv-Base-CPT-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Coleccion Instruction Residuals: https://huggingface.co/collections/jekunz/instruction-residuals-69eb2d44e03a017140b1cecf
- Dataset FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Smol-SmolTalk en sueco: https://huggingface.co/datasets/liu-nlp/smol-smoltalk-swedish
