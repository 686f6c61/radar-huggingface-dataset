# mradermacher/Colossus-2.2-Code-UC-GGUF

## Resumen

Colossus-2.2-Code-UC-GGUF es la distribucion en formato GGUF del modelo Colossus-2.2-Code-UC, un modelo de lenguaje especializado en generacion de codigo desarrollado originalmente por KSTRLAI y cuantizado por mradermacher. El modelo base cuenta con 4.022.468.096 parametros (aproximadamente 4 mil millones), lo que lo situa en la categoria de modelos compactos optimizados para tareas de programacion en una amplia variedad de lenguajes: Python, JavaScript, TypeScript, Java, C#, C++, Go, Rust, PHP, Kotlin, Swift, SQL, Luau y desarrollo web en general, incluyendo Roblox.

Esta publicacion resuelve el problema de despliegue eficiente del modelo original en entornos con recursos limitados. mradermacher ofrece un conjunto de cuantizaciones estaticas que van desde Q2_K (1,8 GB) hasta f16 (8,2 GB), pasando por opciones intermedias como Q4_K_M (2,6 GB) o Q8_0 (4,4 GB), lo que permite ejecutar el modelo en hardware de consumo. El modelo esta publicado bajo licencia Apache 2.0, lo que facilita su uso comercial sin restricciones adicionales.

La relevancia actual de esta ficha radica en que los modelos de codigo de ~4B parametros representan un punto dulce entre capacidad y coste computacional: son suficientemente capaces para autocompletado, generacion de funciones y tareas de refactorizacion, y a la vez lo bastante ligeros para ejecutarse localmente en una GPU de consumo o incluso en CPU con cuantizaciones agresivas. El formato GGUF y la compatibilidad con endpoints lo hacen adecuado para integraciones en herramientas de desarrollo y pipelines de CI/CD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el formato de pesos safetensors del modelo original; no se detalla en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 (estaticas); existen cuantizaciones con imatrix en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo original en safetensors) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base KSTRLAI/Colossus-2.2-Code-UC en la documentacion proporcionada. El modelo cuenta con 4.022.468.096 parametros y esta orientado a tareas de generacion de codigo, con etiquetas que cubren un amplio espectro de lenguajes de programacion (Python, JavaScript, TypeScript, Java, C#, C++, Go, Rust, PHP, Kotlin, Swift, SQL, Luau, Roblox, web). El pipeline declarado en los metadatos de Hugging Face no esta disponible, y la model card del repositorio GGUF no incluye detalles sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO.

La contribucion tecnica de esta publicacion concreta es la cuantizacion estatica del modelo original mediante el flujo de trabajo de mradermacher, que genera 12 variantes GGUF con distintos niveles de compresion. Ademas, se ofrece un repositorio paralelo (i1-GGUF) con cuantizaciones ponderadas/imatrix, que suelen ofrecer mejor calidad por tamano que las cuantizaciones estaticas equivalentes. El proceso de conversion es de tipo hf (Hugging Face a GGUF) y el modelo esta etiquetado como compatible con endpoints conversacionales.

## Capacidades

- Generacion de codigo en multiples lenguajes: Python, JavaScript, TypeScript, Java, C#, C++, Go, Rust, PHP, Kotlin, Swift, SQL, Luau y desarrollo web/Roblox.
- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y "endpoints_compatible", lo que indica soporte para interacciones de chat.
- Razonamiento sobre codigo: tecnicamente puede abordar tareas de explicacion, refactorizacion y correccion de fragmentos de codigo, aunque no se detallan capacidades especificas en la informacion.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Autocompletado de codigo en editores: con cuantizaciones Q4_K_M (2,6 GB) el modelo cabe en GPUs de consumo y puede ofrecer sugerencias en tiempo real dentro de IDEs, aprovechando su entrenamiento especifico en multiples lenguajes.
- Generacion de funciones y modulos: el modelo puede generar funciones completas a partir de descripciones en lenguaje natural, adecuado para prototipado rapido en Python, JavaScript o Go.
- Asistente de refactorizacion: integrado en pipelines de revision, puede proponer mejoras de estilo y estructura en fragmentos de codigo existentes.
- Generacion de consultas SQL: su etiqueta de lenguaje SQL permite usarlo para traducir requisitos en lenguaje natural a consultas SQL, util en herramientas de analitica interna.
- Desarrollo de scripts para Roblox/Luau: es uno de los pocos modelos con etiqueta explicita para Luau y Roblox, lo que lo hace adecuado para equipos de desarrollo de videojuegos en esa plataforma.
- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q2_K (1,8 GB) y Q3_K_S (2,0 GB), puede ejecutarse en CPU o GPUs con poca VRAM mediante llama.cpp u Ollama, sin depender de servicios en la nube.
- Integracion en CI/CD para generacion de tests: el modelo puede generar casos de prueba unitarios a partir de funciones existentes en los lenguajes soportados, insertandose en pipelines automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~1,8 GB; Q3_K_S ~2,0 GB; Q4_K_S ~2,5 GB; Q4_K_M ~2,6 GB; Q5_K_M ~3,0 GB; Q6_K ~3,4 GB; Q8_0 ~4,4 GB; f16 ~8,2 GB (los tamanos indicados corresponden al peso de los ficheros; la VRAM real debe sumar el espacio para el contexto KV).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060/4060 o superiores para Q5/Q6; RTX 4070/4080 o A100/H100 para f16 (aunque f16 es calificado como "overkill" por el autor).
- Cabe en GPU de consumo: si, practicamente todas las cuantizaciones hasta Q8_0 caben en GPUs de consumo modernas (8 GB o mas); las cuantizaciones Q2-Q3 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo esta etiquetado como endpoints_compatible. Para el modelo original en safetensors, transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Se puede senalar que, por tamano (~4B parametros) y orientacion a codigo, el modelo se situa en la misma categoria que otros modelos de codigo compactos, pero no se dispone de datos verificables para establecer la comparacion en esta ficha.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para ingles ("en"); el rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- Contexto: no se ha publicado la longitud de contexto del modelo, lo que impide planificar su uso en tareas que requieran ventanas largas (por ejemplo, analisis de repositorios completos).
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede producir APIs inexistentes, funciones inventadas o codigo sintacticamente valido pero logicamente incorrecto; se recomienda validacion y tests automatizados en produccion.
- Sesgos: no se dispone de informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento, lo que limita la evaluacion de riesgos.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero conviene revisar las condiciones del modelo base original (KSTRLAI/Colossus-2.2-Code-UC) por si anade restricciones adicionales.
- Cuantizaciones agresivas: Q2_K y Q3_K_S reducen el tamano pero degradan la calidad; el autor califica Q3_K_M como "lower quality" y recomienda Q4_K_S/Q4_K_M para uso general y Q6_K/Q8_0 cuando la calidad es prioritaria.
- Ausencia de benchmarks: no hay datos publicados de rendimiento que permitan comparar objetivamente con alternativas, lo que dificulta la seleccion en entornos de produccion.
- Modelo derivado: esta publicacion es una cuantizacion; cualquier problema de calidad subyacente proviene del modelo base, sobre el que no se ofrece documentacion tecnica detallada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Colossus-2.2-Code-UC-GGUF
- Modelo base: https://huggingface.co/KSTRLAI/Colossus-2.2-Code-UC
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Colossus-2.2-Code-UC-i1-GGUF
- Pagina de descripcion del modelo (mradermacher): https://hf.tst.eu/model#Colossus-2.2-Code-UC-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
