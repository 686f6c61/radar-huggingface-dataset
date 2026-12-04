# basecompute/Inkling-2-Mini

## Resumen

Inkling-2-Mini es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Thinking Machines y distribuido en este repositorio por basecompute como una compilación optimizada para inferencia local en Apple Silicon. El modelo cuenta con 26.400 millones de parámetros totales, de los cuales 3.400 millones están activos por token; sus capas intermedias se repiten tres veces, lo que eleva el cómputo efectivo a aproximadamente 5.400 millones de parámetros activos por token.

Esta compilación concreta, identificada con la extensión `.base`, está pensada para ejecutarse mediante BaseRT, el runtime de basecompute que aprovecha Metal para acelerar la inferencia en chips de Apple. Los pesos conservan los formatos nativos del checkpoint original, con expertos en NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23, de modo que no se produce una recuantización adicional más allá de la que ya entrega el modelo upstream.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamano en hardware de consumo Apple sin necesidad de GPUs dedicadas, manteniendo los formatos de cuantización de baja precisión del autor original. Esta build cubre únicamente texto: la torre de visión no está incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas intermedias con bucle triple |
| Parametros totales | 26.400 millones (26.4B) |
| Parametros activos | 3.400 millones (3.4B); ~5.400 millones efectivos por token por el bucle de capas |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos en capas 0-19) y MXFP8 (capas 20-23), formatos nativos del checkpoint |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.base` (formato propio de BaseRT), 19.5 GB |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Libreria | basert |
| Plataforma objetivo | Apple Silicon (Metal) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos en el que solo se activa una fraccion de los parametros por token (3.4B de 26.4B). Un rasgo distintivo es que sus capas intermedias se recorren tres veces, lo que incrementa el computo efectivo hasta unos 5.4B de parametros activos por token sin aumentar el numero de parametros almacenados. Esta repeticion de capas es una tecnica de eficiencia parametrica que busca profundidad efectiva con menor huella de memoria.

Los pesos se distribuyen con cuantizacion nativa de baja precision: NVFP4 para los expertos de las capas 0 a 19 y MXFP8 para las capas 20 a 23. BaseRT lee estos formatos en su lugar mediante kernels propios, sin recuantizar. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Esta build es solo de texto y excluye la torre de vision del modelo original.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas (no confirmados en la informacion disponible).
- Razonamiento y generacion de codigo, segun corresponde a un modelo de su categoria (no verificado con benchmarks en esta ficha).
- Inferencia local en Apple Silicon mediante Metal, sin GPU dedicada.
- Ejecucion con cuantizacion de baja precision (NVFP4/MXFP8) conservando los formatos del checkpoint.
- Capacidad multimodal de vision no incluida en esta build (solo texto).
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de desarrollo en portatiles Apple: ejecutar el modelo localmente en un Mac con chip M-series para autocompletado y explicacion de codigo sin conexion a la nube, aprovechando la cuantizacion NVFP4 para reducir la huella de memoria.
- Prototipado de agentes conversacionales offline: desplegar un chatbot multi-turno en un equipo de sobremesa Apple para pruebas de concepto donde la privacidad de los datos impide enviarlos a un servicio externo.
- Generacion de texto en entornos con requisitos de soberania de datos: procesar documentos sensibles en local con un modelo de 26.4B de parametros que cabe en memoria unificada de Apple Silicon.
- Evaluacion de modelos MoE en investigacion: comparar el comportamiento de un MoE con bucle de capas frente a modelos densos de tamano similar en tareas de razonamiento, usando el runtime BaseRT como plataforma de referencia.
- Educacion y demostraciones: mostrar en talleres como se ejecuta un modelo de gran tamano cuantizado en hardware de consumo, ilustrando el impacto de NVFP4 y MXFP8 en el rendimiento.
- Desarrollo de herramientas CLI: integrar `basert chat` en flujos de trabajo de terminal para tareas de redaccion tecnica y resumen de documentacion en maquinas Apple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el archivo de pesos ocupa 19.5 GB, por lo que se recomienda al menos 24 GB de memoria unificada para cargar el modelo con margen para el contexto y el estado de inferencia.
- GPU recomendadas: chips Apple Silicon con memoria unificada amplia (familias M-series Pro, Max y Ultra). No aplica a GPUs NVIDIA o AMD en esta build, que depende de Metal.
- Cabe en hardware de consumo Apple: si, en configuraciones con 24 GB o mas de memoria unificada; en equipos de 16 GB el margen es muy ajustado o insuficiente.
- Opciones de despliegue: BaseRT (runtime oficial de basecompute). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Esta build es solo de texto; no incluye la torre de vision del modelo original, por lo que no puede procesar imagenes.
- Depende exclusivamente de BaseRT y de Apple Silicon con Metal; no es portable a GPUs NVIDIA ni a otros runtimes sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del repositorio original de Thinking Machines.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni longitud de contexto; deben evaluarse empiricamente antes de un despliegue en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- La cuantizacion NVFP4 en los expertos puede degradar la precision frente al checkpoint en precision completa; es recomendable validar la calidad en la tarea concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/basecompute/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de BaseRT: https://github.com/basecompute/baseRT
- Instalador de BaseRT: https://basecompute.co/install.sh
