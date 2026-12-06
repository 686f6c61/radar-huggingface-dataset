# amd/Hy-MT2-1.8B_rai_1.9.0_npu

## Resumen

Hy-MT2-1.8B_rai_1.9.0_npu es una distribucion optimizada del modelo Hy-MT2 de 1.800 millones de parametros, publicada por AMD para su ejecucion sobre las NPU integradas en los procesadores AMD Ryzen AI. No se trata de un modelo entrenado desde cero por AMD, sino de una conversion del modelo original de Tencent Hunyuan (arquitectura `hunyuan_v1_dense`) realizada mediante la herramienta de cuantizacion Quark, el pipeline OGA Model Builder y un postprocesado especifico para el backend NPU de Ryzen AI.

El resultado es un artefacto en formato ONNX con pesos en UINT4 y activaciones BFP16 (esquema AWQ, grupo de 128, asimetrico), pensado para inferencia local de baja latencia en portatiles y mini-PC con hardware Ryzen AI, no para servidores GPU. El repositorio ocupa 3,9 GB y la model card declara soporte unicamente para ingles.

Su relevancia es practica: permite desplegar un modelo conversacional de ~1,8B en la NPU de un chip de consumo, liberando la CPU y la GPU integrada, con una licencia permisiva (Apache 2.0 en la model card, con texto MIT en el cuerpo del README). Es una pieza de infraestructura de despliegue mas que un modelo de proposito general de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`), derivado de Hy-MT2 de Tencent Hunyuan |
| Parametros totales | 1,8 mil millones (segun el nombre del modelo) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UINT4 en pesos, BFP16 en activaciones; AWQ, grupo 128, asimetrico |
| Idiomas soportados | ingles (declarado en la model card) |
| Licencia | Apache 2.0 (model card); el README incluye texto MIT y remite a la EULA de Ryzen AI |
| Formato de pesos | ONNX (exportado con OGA Model Builder, postprocesado para NPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso de la familia `hunyuan_v1_dense`, es decir, el mismo bloque decoder-only que emplea Tencent Hunyuan en sus modelos densos pequenos. AMD no aporta informacion sobre el entrenamiento original: no se detalla el volumen de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Todo lo que documenta la model card se refiere al proceso de conversion, no al preentrenamiento.

La innovacion tecnica de esta publicacion esta en la cadena de despliegue. Primero se aplica cuantizacion AWQ con pesos UINT4 agrupados en bloques de 128 y escalas asimetricas, manteniendo activaciones en BFP16 para preservar rango dinamico. Despues, OGA Model Builder genera el grafo ONNX compatible con el runtime de Ryzen AI, y un postprocesado final adapta el modelo al particionado hibrido CPU/NPU que exige el hardware. El objetivo es que las capas mas costosas se ejecuten en la NPU (XDNA/XDNA2 segun generacion) y el resto en CPU, reduciendo el consumo energetico frente a una ejecucion puramente en CPU.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation` con tag `conversational`).
- Razonamiento basico y respuesta a instrucciones, heredado del modelo Hy-MT2 original.
- Generacion de codigo y tareas de Transformers estandar, en la medida en que el modelo base las soporte.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Inferencia acelerada en NPU de AMD Ryzen AI mediante el runtime ONNX/OGA.

## Casos de uso

- Asistentes conversacionales locales en portatiles Ryzen AI: el modelo se ejecuta en la NPU y deja CPU y GPU integrada libres para el resto del sistema, lo que permite un asistente siempre activo con consumo energetico bajo.
- Procesamiento de texto en el borde (edge computing): clasificacion, resumen y reescritura de documentos en equipos sin GPU dedicada, aprovechando el formato ONNX y el runtime de Ryzen AI.
- Prototipado de aplicaciones de IA generativa en hardware de consumo: sirve como banco de pruebas para validar pipelines ONNX/NPU antes de escalar a modelos mayores.
- Transcripcion y postprocesado de notas de reunion en local: el modelo puede limpiar, estructurar y resumir texto generado por un motor de ASR en el mismo dispositivo, sin enviar datos a la nube.
- Generacion de codigo asistida en IDE sobre equipos de desarrollo con Ryzen AI: autocompletado y explicacion de fragmentos con latencia aceptable al ejecutarse en NPU.
- Filtrado y enriquecimiento de datos en pipelines ETL ligeros: normalizacion de campos de texto, generacion de etiquetas y deduplicacion semantica en lotes pequenos.
- Educacion y demos offline: despliegue de un chatbot funcional en ferias o entornos sin conectividad, con un unico binario ONNX y el runtime de AMD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que las puntuaciones de evaluacion aun no estan disponibles para este modelo.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo se ejecuta en NPU y memoria del sistema. El repositorio pesa 3,9 GB, por lo que se recomienda un minimo de 8 GB de RAM para cargar pesos y buffers.
- GPU dedicadas: no son el objetivo de este artefacto; el runtime Ryzen AI esta pensado para NPU integrada.
- Hardware objetivo: procesadores AMD Ryzen AI (familia Ryzen 7040/8040/300 series y posteriores con NPU XDNA/XDNA2). No es compatible con GPUs NVIDIA ni con NPU de otros fabricantes.
- GPU de consumo: no aplica; no se ha validado en RTX 4090 ni similares.
- Opciones de despliegue: runtime de Ryzen AI con OGA (ONNX Runtime GenAI) y el pipeline hibrido documentado por AMD. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Hy-MT2-1.8B_rai_1.9.0_npu (este) | 1,8B | no disponible | ONNX UINT4 | Apache 2.0 / MIT | NPU Ryzen AI |
| Hy-MT2 original (Tencent Hunyuan) | 1,8B | no disponible | safetensors | no disponible en la informacion | GPU/CPU generico |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (segun documentacion publica del modelo) | safetensors, GGUF | Apache 2.0 | Proposito general |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (segun documentacion publica del modelo) | safetensors, GGUF | Licencia comunitaria Llama | Proposito general |

La comparativa es aproximada: este artefacto no compite en calidad bruta con los modelos de proposito general, sino en eficiencia de despliegue sobre NPU AMD. Para inferencia en GPU, las alternativas de la tabla ofrecen ecosistemas de herramientas mucho mas maduros.

## Limitaciones y advertencias

- Modelo especializado en despliegue: no es un checkpoint de entrenamiento ni un modelo de proposito general; su valor esta en el formato y el runtime.
- Solo ingles declarado: no se garantiza calidad en castellano ni en otros idiomas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad; la evaluacion debe hacerse en el caso de uso concreto.
- Riesgo de alucinacion: inherente a un modelo de 1,8B; no se debe usar en dominios de alta precision sin verificacion externa.
- Dependencia de hardware: requiere NPU AMD Ryzen AI y el runtime de Ryzen AI; no funciona en GPUs NVIDIA, Apple Silicon ni NPU de Intel o Qualcomm.
- Ambiguedad de licencia: la model card declara Apache 2.0, el README incluye texto MIT y se remite a la EULA de Ryzen AI; conviene revisar los terminos antes de un uso comercial.
- Cuantizacion agresiva: los pesos UINT4 pueden degradar tareas sensibles a precision (matematicas, codigo complejo) frente al modelo original en BF16.
- Fecha de publicacion futura en los metadatos (noviembre de 2026): tratar las fechas con cautela.
- Sin soporte documentado de tool calling ni de modo thinking: no asumir capacidades de agente sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amd/Hy-MT2-1.8B_rai_1.9.0_npu
- Documentacion de Ryzen AI (quickstart hibrido OGA): https://ryzenai.docs.amd.com/en/latest/hybrid_oga.html
- Licencias de Ryzen AI (EULA y TPN): https://ryzenai.docs.amd.com/en/latest/licenses.html
