# ArtificialFrontiers/Arc-5.8-9B

## Resumen

Arc-5.8-9B es un modelo de lenguaje de 8.950 millones de parametros publicado por ArtificialFrontiers en el Hub de Hugging Face, distribuido como cuantizacion GGUF en formato Q4_K_M (aproximadamente 5,3 GB). Segun su model card, esta orientado a tareas de ingenieria de software, auditoria de seguridad, razonamiento logico, ciencia y scripting 3D (Blender, OpenSCAD, Three.js, GLSL), con enfasis en ejecucion local.

El modelo deriva de `saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic`, una variante destilada de la familia Qwen-9B descrita por el autor como un peso base "unaligned" (`heretic`), destinada a investigacion local y pruebas autorizadas. Por sus tag y metadatos, se presenta como un modelo conversacional en ingles, con licencia Apache 2.0 y compatibilidad declarada con endpoints, GGUF y ejecucion en `llama.cpp`, Ollama y LM Studio.

Su relevancia practica reside en el tamano: un modelo de ~9B codificado en Q4_K_M cabe en sistemas con 16 GB o mas de RAM y en GPU de consumo, lo que permite flujos de codigo y seguridad sin depender de la nube. La informacion publicada es escasa: no se detallan arquitectura interna, contexto, datos de entrenamiento ni benchmarks, por lo que los apartados correspondientes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base derivado de Qwen-9B segun la denominacion `MiMo-V2.6-Distill-Qwen-9B-heretic`) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ~5,3 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 5,7 GB; un unico archivo cuantizado descrito) |

## Arquitectura y entrenamiento

No se dispone de informacion tecnica detallada sobre la arquitectura interna del modelo en los materiales publicados. El identificador del modelo base (`saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic`) sugiere una arquitectura tipo transformer densa de ~9B con destilacion sobre una familia Qwen, pero no se documenta el numero de capas, dimension de atencion, tipo de atencion ni vocabulario en la model card.

Tampoco se publican datos sobre volumen o composicion del dataset de entrenamiento, proceso de destilacion, uso de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa. El autor describe el peso base como "unaligned (`heretic`)", un termino que en el ecosistema local se emplea para modelos con ajuste reducido, pero no se da informacion verificable sobre el procedimiento de ajuste ni sobre posibles cautelas adicionales.

## Capacidades

- Generacion de texto conversacional en ingles, con formato de chat y tag `conversational`.
- Programacion y desarrollo de software, segun la model card (`coding`).
- Auditoria y razas de seguridad (`cybersecurity`) para pruebas autorizadas.
- Razonamiento logico y cientifico (`reasoning`, ciencia).
- Scripting y modelado 3D: Blender, OpenSCAD, Three.js y GLSL.
- Ejecucion local compatible con `llama.cpp`, Ollama y LM Studio.
- Compatibilidad declarada con endpoints.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion publicada.

## Casos de uso

- **Asistencia de codigo local en estaciones de trabajo**: al pesar ~5,3 GB en Q4_K_M, el modelo puede cargarse en un portatil con 16 GB de RAM y servir como copiloto para refactorizacion, generacion de pruebas y completado de funciones sin enviar codigo a la nube. Es un caso realista para entornos con requisitos de confidencialidad.
- **Revision de codigo y auditoria de seguridad en pipelines internos**: el autor lo presenta como especializado en `cybersecurity`; se usaria como revisor preliminar de diffs y de configuraciones en busca de patrones de riesgo (inyeccion, manipulacion de deserializacion, exposicion de secretos) antes de la revision humana.
- **Generacion de scripts 3D para Blender**: el modelo cubre Blender, OpenSCAD, Three.js y GLSL, por lo que resultaria util para convertir descripciones de modelado en script iterativo y para ajustar materiales GLSL.
- **Soporte de herramientas CAD parametricas con OpenSCAD**: permitiria generar y modificar modelos parametricos a partir de requisitos textuales, acelerando prototipado de piezas mecanicas y disenos imprimibles.
- **Apoyo a tareascientificas y matematicas locales**: con la etiqueta `reasoning` y ciencia, el modelo puede resolver problemas paso a paso en documentos internos, con el beneficio de no enviar datos sensibles a servidores externos.
- **Pruebas de investigacion en entornos controlados**: la model card indica que esta pensado para investigacion local y pruebas autorizadas, de modo que encaja en laboratorios que comparan variantes "heretic" de modelos abiertos frente a sus versiones alineadas.
- **Despliegue en estaciones Apple Silicon**: el peso reducido y el soporte GGUF permiten ejecutarlo en Mac con memoria unificada, por ejemplo con Ollama o LM Studio, para prototipado rapido sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5,3 GB en Q4_K_M; se debe anadir espacio para la ventana de contexto y el batch, por lo que en practica se recomienda 8 GB de VRAM o 16 GB de RAM para GPU o Apple Silicon respectivamente.
- GPU recomendadas: no se enumeran en la documentacion; la carga Q4_K_M (~5,3 GB) es compatible con GPU de consume de 8-16 GB VRAM (por ejemplo, RTX 3060 Ti/3070/4070/4080/4090). No se proporcionan pruebas especificas para A100 ni H100.
- ¿Cabe en GPU de consumo? Si, segun el propio autor el modelo "cabe comodamente en sistemas con 16 GB o mas de RAM y va muy bien en Apple Silicon" en cuantizacion Q4_K_M.
- Opciones de despliegue: `llama.cpp`, Ollama y LM Studio, segun la model card; tambien se afirma compatibilidad con endpoints. El soporte explicito de vLLM o TGI no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado tablas comparativas en la informacion disponible. Se incluye una comparativa estructural basada unicamente en metadatos del propio surtidor, marcando como no disponible cualquier dato que no se conozca.

| Modelo | Parametros | Contexto | Licencia | Formatos | Benchmarks |
|---|---|---|---|---|---|
| Arc-5.8-9B (ArtificialFrontiers) | ~9B | No disponible | Apache-2.0 | GGUF (Q4_K_M) | No disponible |
| `saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic` (base) | no disponible | No disponible | no disponible | no disponible | no disponible |
| Qwen 2.5 7B Instruct / Qwen 3 8B (orientativos por familia) | ~7-8B | no disponible | Apache-2.0 (Qwen) | safetensors, GGUF | no disponible |

La comparativa real con alternativas como Qwen, Llama 8B o Mistral 7B no puede establecerse de forma fiable porque el modelo publicado no ofrece benchmarks propios y no se han verificado sus pesos originales.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo solo en ingles, el rendimiento en otros idiomas, incluido el espanol, es incierto y cabe esperar degradacion.
- Riesgo de alucinacion no evaluado: no hay benchmarks de veracidad ni de codigo que permitan calibrar el comportamiento.
- Al estar entrenado solo en ingles, las respuestas en castellano pueden mezclar idiomas y empeorar en tareas tecnicas.
- El autor describe el base como "unaligned (`heretic`)": puede presentar menor adherencia a politicas de seguridad de lo habitual, algo que ademas de ser un riesgo para despliegues con usuarios finales complica el cumplimiento de guias de uso responsable.
- Licencia Apache-2.0: permite uso comercial sin restriccion expresa del autor, pero la procedencia y las condiciones del modelo encadenado (`saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic`) no se verifican en esta ficha.
- Empaquetado limitado a GGUF Q4_K_M; para evaluacion o ajuste se necesitaran los pesos completos del base, no publicados en este repo.
- Longitud de contexto desconocida: no es posible garantizar la robustez en contextos largos (documentos extensos, bases de codigo grandes).
- Modelo con 0 descargas y 0 me gusta en el momento de la revision; presencia ecosistema minimo y sin validacion comunitaria.
- En produccion conviene evaluar exhaustivamente la salida (especialmente en seguridad y codigo) antes de integrarlo en pipelines automaticos.

## Enlaces

- Hugging Face: https://huggingface.co/ArtificialFrontiers/Arc-5.8-9B
- Modelo base: https://huggingface.co/saidutta69/MiMo-V2.6-Distill-Qwen-9B-heretic
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Sitio de Ollama: https://ollama.com
- Sitio de LM Studio: https://lmstudio.ai
- Repositorio de Qwen (familia de referencia del base, no verificado en esta ficha): https://github.com/QwenLM/Qwen3
