# guicybercode/Aira-2-portuguese-124M-GGUF

## Resumen

Aira-2-portuguese-124M-GGUF es una versión cuantizada en formato GGUF del modelo nicholasKluge/Aira-2-portuguese-124M, un modelo de lenguaje causal en portugues de 124 millones de parametros desarrollado originalmente por Nicholas Kluge Corrêa. Esta publicacion, mantenida por el usuario guicybercode, no introduce cambios en los pesos ni en el entrenamiento: se limita a convertir el modelo original a los formatos Q4_K_M, Q8_0 y F16 para que pueda ejecutarse en llama.cpp y Ollama sobre CPU convencional, sin necesidad de GPU ni de Python.

El modelo base sigue una arquitectura tipo GPT-2 (transformer causal decoder-only) con tokenizador GPT-2 estandar, y esta especializado en portugues, con enfasis en portugues de Brasil. Su tamano reducido lo situa en la categoria de small language models, pensados para inferencia local, prototipado rapido y despliegue en entornos con recursos limitados.

La relevancia de esta ficha radica en que el repositorio resuelve un problema practico de interoperabilidad: el conversor estandar de llama.cpp fallaba con este modelo por un desajuste en el hash del tokenizador, y el autor incluye un wrapper (`conv_gpt2pre.py`) que fuerza el pre-tokenizador `gpt-2` para completar la conversion. El resultado son tres ficheros GGUF de 91 MB, 137 MB y 253 MB, listos para ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (familia GPT-2) |
| Parametros totales | 124.442.880 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | Portugues (pt), con enfasis en portugues de Brasil (pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal decoder-only de 124 millones de parametros con arquitectura de la familia GPT-2 y tokenizador GPT2Tokenizer (vocabulario y merges estandar de GPT-2). Esta publicacion no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones; esos detalles corresponden a la model card del modelo original de nicholasKluge y no se incluyen en la informacion disponible.

La innovacion tecnica de este repositorio es de caracter practico: el conversor `convert_hf_to_gguf.py` de llama.cpp abortaba con el error "BPE pre-tokenizer was not recognized" porque los tokens anadidos del modelo alteran el hash que el conversor verifica. El autor incluye `conv_gpt2pre.py`, un wrapper que ejecuta el mismo conversor fijando el pre-tokenizador a `gpt-2`, y documenta el proceso completo: conversion a F16 y posterior cuantizacion con `llama-quantize` a Q8_0 y Q4_K_M. La conversion se realizo con llama.cpp master compilado en Linux x86_64 sobre CPU.

## Capacidades

- Generacion de texto en portugues: completado de texto y respuesta a preguntas simples, segun el smoke test publicado con la pregunta "Qual é a capital do Brasil?".
- Modelo causal base: acepta formato de instrucciones mediante los tokens especiales `<|startofinstruction|>` y `<|endofinstruction|>`.
- Inferencia en CPU: los tres ficheros GGUF estan pensados para ejecutarse sin GPU mediante llama.cpp y Ollama.
- Compatibilidad con text-generation-inference segun los tags del repositorio.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al portugues; no se documenta soporte de otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Prototipado local de generacion de texto en portugues: un desarrollador puede cargar el fichero Q4_K_M (91 MB) en llama.cpp y obtener completados en portugues en segundos sobre un portatil, sin instalar Python ni configurar CUDA.
- Respuesta a preguntas sencillas en portugues de Brasil: el modelo responde a preguntas factuales basicas, como demuestra el smoke test con la capital de Brasil, adecuado para asistentes de FAQ de baja complejidad.
- Evaluacion comparativa de cuantizaciones: los tres ficheros (Q4_K_M, Q8_0, F16) permiten medir la perdida de calidad y el ahorro de memoria entre niveles de cuantizacion sobre el mismo modelo base.
- Despliegue en dispositivos con recursos muy limitados: con 91 MB en Q4_K_M, el modelo cabe en entornos embebidos, Raspberry Pi o contenedores con restricciones estrictas de memoria.
- Generacion de texto offline en aplicaciones de escritorio: integrable mediante Ollama en herramientas locales que requieran completado de texto en portugues sin conexion a internet.
- Base para fine-tuning posterior en portugues: al ser un modelo pequeno con licencia Apache-2.0, sirve como punto de partida para ajuste en dominios especificos con coste computacional bajo.
- Pruebas de integracion de pipelines llama.cpp: util como modelo de referencia ligero para validar flujos de descarga con `-hf`, plantillas de prompt y tokenizacion antes de pasar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecutaron benchmarks sobre los ficheros cuantizados y remite a la model card del modelo original para las evaluaciones de los autores. El unico dato de validacion es un smoke test cualitativo con temperatura 0 y 48 tokens, que unicamente comprueba que los ficheros cargan y generan texto en portugues.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal, ya que el modelo esta disenado para CPU. En Q4_K_M ocupa 91 MB en disco; en Q8_0, 137 MB; en F16, 253 MB. La memoria RAM necesaria es del orden del tamano del fichero mas el overhead del runtime.
- GPU recomendadas: no se especifican; cualquier GPU con suficiente memoria podria ejecutarlo, pero el modelo esta optimizado para CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna, dado el tamano reducido; tambien en CPU sin GPU.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-completion`, descarga con `-hf`), Ollama, y compatibilidad declarada con text-generation-inference.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de velocidad; solo confirma que la inferencia funciona en CPU x86_64.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Aira-2-portuguese-124M-GGUF (esta ficha) | 124 M | no disponible | pt | Apache-2.0 | GGUF |
| nicholasKluge/Aira-2-portuguese-124M (base) | 124 M | no disponible | pt | Apache-2.0 | safetensors |
| Modelos GPT-2 small en portugues | ~124 M | 1024 tokens (tipico de GPT-2) | pt/en | variable | safetensors, GGUF |

La comparacion con alternativas de la misma categoria queda limitada a la informacion disponible: el unico comparable directo documentado es el modelo base sin cuantizar, del que esta publicacion es una conversion de formato. No se dispone de datos de rendimiento comparativo con otros modelos en portugues de tamano similar.

## Limitaciones y advertencias

- Modelo de 124 millones de parametros: capacidad de razonamiento, conocimiento factual y coherencia limitadas en comparacion con modelos de mayor tamano; propenso a errores en preguntas complejas.
- Riesgo de alucinacion: como todo modelo causal de este tamano, puede generar afirmaciones incorrectas con aparente fluidez; el smoke test publicado no constituye una evaluacion de fiabilidad.
- Cobertura idiomatica restringida al portugues; no se documenta rendimiento en otros idiomas.
- Longitud de contexto no documentada en la informacion disponible; conviene verificar el limite real antes de usarlo en conversaciones multi-turno.
- Sin datos de benchmarks sobre las versiones cuantizadas: se desconoce la degradacion de calidad respecto al modelo F16 original.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base no publica analisis de sesgos en esta ficha.
- Licencia Apache-2.0: permite uso comercial y modificacion, pero se recomienda conservar la atribucion a los autores originales, tal como hace el autor de la conversion.
- El repositorio es una conversion de terceros, no una publicacion oficial de los autores del modelo base; para produccion conviene validar los ficheros y considerar el repositorio original como referencia autorizada.
- El proceso de conversion requirio un wrapper no estandar (`conv_gpt2pre.py`) por el desajuste del tokenizador; cambios futuros en llama.cpp podrian afectar a la reproducibilidad de la conversion.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/guicybercode/Aira-2-portuguese-124M-GGUF
- Modelo base original: https://huggingface.co/nicholasKluge/Aira-2-portuguese-124M
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
