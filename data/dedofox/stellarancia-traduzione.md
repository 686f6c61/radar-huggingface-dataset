# Dedofox/stellarancia-traduzione

## Resumen

Stellarancia-traduzione es un paquete de modelos de traduccion automatica neuronal italiano-ingles e ingles-italiano, distribuido en formato ONNX con cuantizacion de 8 bits para su ejecucion offline en el navegador mediante transformers.js. Lo publica el usuario Dedofox a partir de los modelos OPUS-MT "tc-big" desarrollados por el grupo de investigacion en tecnologia del lenguaje de la Universidad de Helsinki (Helsinki-NLP), en concreto `opus-mt-tc-big-en-it` y `opus-mt-tc-big-it-en`.

El paquete incluye dos carpetas, `en-it` e `it-en`, con encoder y decoder exportados a ONNX mediante Hugging Face Optimum, decoders fusionados en un unico fichero `decoder_model_merged_quantized.onnx` y tokenizador reconstruido desde `vocab.json` y `source.spm`. El repositorio ocupa 1,6 GB y esta pensado para traduccion bidireccional sin conexion en entornos web y de cliente ligero.

Su relevancia radica en que permite desplegar traduccion neuronal de calidad OPUS-MT sin infraestructura de servidor, con licencia CC BY 4.0 que facilita el uso comercial con atribucion. No obstante, se trata de un derivado de un modelo de traduccion especializado, no de un modelo generativo general, y cuenta con muy poca traccion en la plataforma (0 descargas, 1 like) en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Marian / OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | peso dinamico 8 bits (QUInt8) con ONNX Runtime |
| Idiomas soportados | italiano (it), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder y decoder con past; decoder fusionado cuantizado) |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia OPUS-MT de Helsinki-NLP, basada en la arquitectura Marian, un transformer encoder-decoder orientado a traduccion automatica neuronal. Los modelos "tc-big" son las variantes de mayor capacidad de la serie OPUS-MT para pares de idiomas concretos; en este caso se cubren las direcciones en-it e it-en mediante dos modelos independientes.

El proceso de conversion realizado por el autor consiste en exportar los modelos originales a ONNX con Hugging Face Optimum (encoder y decoder con past), aplicar cuantizacion dinamica de pesos a 8 bits (QUInt8) con ONNX Runtime, fusionar los decoders en `decoder_model_merged_quantized.onnx` y construir `tokenizer.json` a partir de `vocab.json` y `source.spm`. Segun la model card, en un conjunto de frases de prueba los modelos de 8 bits producen las mismas traducciones que los originales en la mayoria de los casos. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste adicionales como RLHF o DPO en los modelos originales.

## Capacidades

- Traduccion automatica neuronal bidireccional italiano-ingles e ingles-italiano.
- Ejecucion offline en el navegador mediante transformers.js y ONNX Runtime.
- Inferencia con pesos cuantizados a 8 bits, lo que reduce el tamano del repositorio y el consumo de memoria frente a los modelos originales en punto flotante.
- Soporte de decodificacion con estado (decoder con past) para generacion autoregresiva eficiente.
- No dispone de tool calling, function calling, modo de razonamiento, vision, audio ni capacidades de agente.
- Capacidad multilingue limitada a los dos idiomas del par (it, en); no cubre otros idiomas.

## Casos de uso

- Traduccion de contenido web en el cliente: el paquete puede integrarse en una aplicacion web con transformers.js para traducir texto introducido por el usuario sin enviar datos a un servidor, lo que resulta adecuado para entornos con requisitos de privacidad o conectividad intermitente.
- Localizacion de interfaces y documentacion: traduccion de cadenas de UI, mensajes de error y documentacion tecnica entre italiano e ingles en pipelines de build, aprovechando la licencia CC BY 4.0 para uso comercial con atribucion.
- Atencion al cliente en entornos bilingues: traduccion en tiempo real de conversaciones de soporte entre operadores italoparlantes y clientes angloparlantes, ejecutada localmente para evitar latencia de red y costes de API.
- Procesamiento de correo y correspondencia: traduccion automatica de correos y mensajes entrantes en italiano o ingles dentro de una aplicacion de escritorio o extension de navegador, con revision humana posterior dado que la salida es maquina.
- Traduccion de subtitulos y transcripciones: conversion de transcripciones en italiano a ingles (o viceversa) para generar subtitulos en herramientas de edicion, donde la ejecucion offline evita subir contenido audiovisual a servicios externos.
- Prototipado y evaluacion de sistemas de traduccion: uso como linea base ligera en investigacion o pruebas de concepto que necesiten un modelo de traduccion ejecutable en el navegador sin dependencias de servidor.
- Traduccion de formularios y contenido generado por usuarios: normalizacion de texto multilingue en aplicaciones con usuarios de ambos idiomas, con la ventaja de que el modelo cabe en un despliegue de cliente y no requiere GPU dedicada en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, en un conjunto de frases de prueba, los modelos cuantizados a 8 bits producen las mismas traducciones que los originales en la mayoria de los casos, sin cifras de BLEU, COMET ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 1,6 GB y los pesos cuantizados a 8 bits reducen el consumo frente a los modelos originales en punto flotante.
- GPU recomendadas: no disponible; al tratarse de un modelo ONNX orientado a transformers.js, el objetivo principal es la ejecucion en CPU y en el navegador mediante WebAssembly o WebGPU, no en GPU de servidor.
- Cabe en GPU consumer: si, en principio cualquier GPU con unos pocos GB de memoria libre puede ejecutar los pesos cuantizados, aunque no se especifican requisitos minimos.
- Opciones de despliegue: transformers.js en navegador, ONNX Runtime en cliente o servidor; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato y arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Dedofox/stellarancia-traduzione | no disponible | no disponible | it, en | CC BY 4.0 | ONNX cuantizado 8 bits | Hugging Face, transformers.js |
| Helsinki-NLP/opus-mt-tc-big-en-it | no disponible | no disponible | en, it | CC BY 4.0 | PyTorch / safetensors (original) | Hugging Face |
| Helsinki-NLP/opus-mt-tc-big-it-en | no disponible | no disponible | it, en | CC BY 4.0 | PyTorch / safetensors (original) | Hugging Face |
| Helsinki-NLP/opus-mt-en-it (variante estandar) | no disponible | no disponible | en, it | CC BY 4.0 | PyTorch | Hugging Face |

La diferencia principal frente a los modelos originales de Helsinki-NLP es el formato y la cuantizacion: stellarancia-traduzione ofrece pesos ONNX de 8 bits listos para transformers.js, mientras que los originales se distribuyen en formato PyTorch y requieren conversion para su uso en navegador. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- La salida es traduccion automatica y, segun la propia model card, debe ser revisada por una persona antes de su uso en produccion.
- Solo cubre el par italiano-ingles; no traduce a otros idiomas ni detecta automaticamente el idioma de origen.
- No se han publicado metricas de calidad (BLEU, COMET, etc.) que permitan evaluar el impacto de la cuantizacion a 8 bits frente a los modelos originales.
- La cuantizacion dinamica a 8 bits puede introducir degradaciones en casos limite, aunque el autor afirma que en la mayoria de frases de prueba las traducciones coinciden.
- No dispone de capacidades de razonamiento, tool calling ni agentes; es un modelo estrictamente de traduccion.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribucion a los autores originales (Jorg Tiedemann y el equipo OPUS-MT de la Universidad de Helsinki) y al autor de la conversion.
- El repositorio tiene muy poca traccion (0 descargas, 1 like) y fue creado en diciembre de 2026, por lo que no hay evidencia comunitaria de estabilidad ni mantenimiento.
- No se especifican limitaciones de longitud de contexto ni de tokens maximos por segmento; los modelos OPUS-MT suelen estar entrenados para frases u oraciones, no para documentos largos, aunque este dato no se confirma en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Dedofox/stellarancia-traduzione
- Modelo base en-it: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-it
- Modelo base it-en: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-it-en
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Referencia OPUS-MT (Tiedemann y Thottingal, 2020): no disponible como enlace directo en la informacion proporcionada
- Referencia OPUS-MT (Tiedemann et al., 2023): no disponible como enlace directo en la informacion proporcionada
