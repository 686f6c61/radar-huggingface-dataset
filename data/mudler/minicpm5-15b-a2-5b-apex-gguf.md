# mudler/MiniCPM5-15B-A2.5B-APEX-GGUF

## Resumen

MiniCPM5-15B-A2.5B-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo openbmb/MiniCPM5-15B-A2.5B, un transformer disperso de tipo mixture-of-experts (MoE) desarrollado por OpenBMB y orientado a agentes que se ejecutan en dispositivo. El modelo original cuenta con 15.002.556.640 parametros totales (unos 15 B) y aproximadamente 2,5 B activos por token, lo que lo situa en la franja de modelos que pueden desplegarse en hardware de consumo o en estaciones de trabajo con memoria unificada. El trabajo de cuantizacion lo firma mudler, autor del proyecto LocalAI, dentro de la iniciativa APEX (Adaptive Precision for EXpert Models).

La relevancia de esta publicacion es doble. Por un lado, ofrece una via practica de ejecutar un MoE de 15 B con 524.288 tokens de contexto en llama.cpp y LocalAI, con ocho variantes que van desde 5,33 GB hasta 11,13 GB. Por otro, documenta una tecnica de cuantizacion especifica para MoE que asigna precision segun el rol del tensor y la posicion de la capa, en lugar de aplicar una receta uniforme. El autor advierte explicitamente de que se trata de una vista previa no evaluada: no se han publicado perplexity, KL ni benchmarks sobre estos ficheros.

La licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin las restricciones tipicas de otras familias de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (28 capas: 1 densa + 27 con 160 expertos enrutados, 16 activos por token, mas 1 experto compartido) |
| Parametros totales | 15.002.556.640 (~15 B) |
| Parametros activos | ~2,5 B por token |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | IQ2_XXS, IQ2_S, Q3_K, Q4_K, IQ4_XS, Q5_K (segun variante) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (8 ficheros: Quality, I-Quality, Balanced, I-Balanced, Compact, I-Compact, I-Mini, I-Nano) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos dispersa. De sus 28 capas, la primera es densa y las 27 restantes contienen 160 expertos enrutados cada una, de los cuales se activan 16 por token, ademas de un experto compartido que se ejecuta siempre. Esta configuracion permite mantener una huella de parametros total de 15 B mientras el coste computacional por token se aproxima al de un modelo de ~2,5 B. El contexto declarado alcanza los 524.288 tokens, una cifra que lo situa por encima de la mayoria de modelos abiertos de su tamano.

Sobre el entrenamiento del modelo original no se dispone de detalles en la informacion proporcionada (numero de tokens, composicion del corpus, uso de RLHF o DPO): no disponible. La model card del autor de la cuantizacion unicamente remite a la ficha de OpenBMB para los resultados y recomendaciones de muestreo de los autores. La innovacion tecnica destacable de esta publicacion concreta es APEX: un esquema que cuantiza por rol de tensor y posicion de capa, manteniendo mayor precision en las capas primera y ultima y en el experto compartido, y comprimiendo mas agresivamente los expertos enrutados de las capas intermedias, que toleran menor precision porque solo unos pocos se activan por token. Las variantes con prefijo `I-` incorporan guiado por imatrix.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento con modo thinking hibrido, activado por defecto segun la model card del modelo base.
- Tool calling / function calling, soportado por el modelo base.
- Orientacion a agentes y razonamiento multi-paso, segun la descripcion de OpenBMB para agentes en dispositivo.
- Ventana de contexto muy larga (524.288 tokens), adecuada para documentos extensos y conversaciones prolongadas.
- Capacidades multilingues: no disponible (no se detallan idiomas).
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes locales en estacion de trabajo: con ~2,5 B parametros activos por token, el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas en una maquina con GPU consumer, manteniendo el estado del agente en contexto largo.
- Asistente de codigo en IDE: la variante Compact (7,38 GB) o Mini (6,20 GB) permite integrar el modelo en un plugin de autocompletado y refactorizacion con latencia aceptable en una RTX 4090, usando tool calling para consultar el arbol de simbolos.
- Analisis de repositorios y documentacion extensa: los 524.288 tokens de contexto permiten cargar varios ficheros o un manual completo y hacer preguntas cruzadas sin trocear el material en fragmentos.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y capacidad de invocar APIs de pedidos o devoluciones mediante function calling.
- Procesamiento por lotes en servidor modesto: la variante Balanced (11,13 GB) cabe en una unica GPU de 16-24 GB y permite servir peticiones concurrentes con llama-server o LocalAI sin infraestructura de centro de datos.
- Investigacion sobre cuantizacion de MoE: las ocho variantes permiten comparar el efecto de IQ4_XS frente a Q5_K en expertos intermedios y del uso de imatrix, aunque el autor no haya publicado metricas de calidad.
- Despliegue en dispositivos con memoria unificada: el tamano de las variantes Nano (5,33 GB) y Mini (6,20 GB) encaja en equipos tipo DGX Spark o portatiles con GPU integrada de memoria compartida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ha ejecutado perplexity, KL ni ningun benchmark sobre estos ficheros y que no emite ninguna afirmacion sobre su calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 6 y 8 GB para la variante Nano (5,33 GB de pesos), entre 7 y 9 GB para Mini, entre 8 y 10 GB para Compact, y entre 12 y 14 GB para Balanced (11,13 GB), asumiendo overhead de contexto KV.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes Balanced y Quality con contexto amplio; RTX 4080/4070 Ti Super (16 GB) para Compact y Mini; GPUs de 8 GB solo con Nano y contexto reducido.
- Cabe en GPU consumer: si, desde la variante Nano en adelante; Balanced requiere al menos 16 GB para contexto moderado.
- Opciones de despliegue: llama.cpp b12847 o superior (llama-cli, llama-server), LocalAI 5.1.1 o superior, y cualquier frontend compatible con GGUF que use la implementacion de llama.cpp con soporte para esta arquitectura.
- Parametros de muestreo recomendados por los autores: `--min-p 0` con llama.cpp, junto con `--jinja` para plantillas de chat.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (APEX GGUF) | 15 B / ~2,5 B | 524.288 | Apache 2.0 | GGUF en HF |
| Modelos MoE abiertos de ~15 B (categoria generica) | ~14-16 B / variable | variable | variable | variable |
| Modelos densos de ~7-8 B | 7-8 B | 32.000-128.000 tipico | variable | safetensors y GGUF |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas concretas en la informacion proporcionada. La comparativa se limita a parametros, contexto y licencia; cualquier afirmacion sobre calidad relativa seria especulativa.

## Limitaciones y advertencias

- Vista previa no evaluada: el autor no ha medido perplexity, KL ni benchmarks, y declara no emitir ninguna afirmacion sobre la calidad de las cuantizaciones.
- Los nombres de las variantes (Quality, Balanced, Compact) no reflejan una jerarquia de calidad medida; Balanced es de hecho mayor que Quality por diseno (Q5_K frente a IQ4_XS en expertos intermedios).
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen para este modelo.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base de OpenBMB por si anaden condiciones adicionales.
- Requiere llama.cpp b12847 o superior y LocalAI 5.1.1 o superior; versiones anteriores no reconocen la arquitectura.
- El contexto de 524.288 tokens exige memoria KV considerable; en GPUs de 16 GB habra que limitar la ventana efectiva.
- El autor mantiene las cuantizaciones como investigacion independiente financiada por donaciones; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/mudler/MiniCPM5-15B-A2.5B-APEX-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://www.buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
