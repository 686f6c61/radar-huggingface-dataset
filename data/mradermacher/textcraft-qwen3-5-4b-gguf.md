# mradermacher/textcraft-qwen3.5-4b-GGUF

## Resumen

Textcraft-qwen3.5-4b es un modelo de lenguaje especializado en la generacion de codigo para Minecraft, afinado mediante DPO (Direct Preference Optimization) a partir de una base Qwen 3.5 de 4.000 millones de parametros. Lo desarrolla el usuario tnguyen2002 y esta pensado para asistir en la creacion de scripts, datapacks, comandos y logica de comportamiento dentro del ecosistema de Minecraft. La version aqui descrita es una cuantizacion GGUF producida por mradermacher, que permite ejecutar el modelo en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo resuelve el problema de la generacion de codigo especifico de dominio para Minecraft, donde los modelos generalistas suelen producir sintaxis incorrecta o desconocer las APIs y convenciones del juego. Con 4.205.751.296 parametros y una licencia Apache 2.0, se posiciona como una opcion ligera y desplegable localmente para tareas de asistencia a modders y creadores de contenido tecnico.

La relevancia actual radica en su tamano contenido (4B) combinado con cuantizaciones que van desde 2,1 GB (Q2_K) hasta 8,5 GB (f16), lo que lo hace accesible en GPUs de consumo. No se dispone de informacion publica sobre la longitud de contexto ni sobre resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen 3.5, segun el nombre del modelo base) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es tnguyen2002/textcraft-qwen3.5-4b, una adaptacion de Qwen 3.5 de 4B parametros. Segun las etiquetas de la model card, el afinado se realizo mediante DPO (Direct Preference Optimization), una tecnica de alineacion que optimiza el modelo hacia respuestas preferidas sin necesidad de un modelo de recompensa separado. El dominio de especializacion es Minecraft, con etiquetas que indican minecraft, code-generation, dpo y textcraft.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases adicionales de RLHF o SFT. La cuantizacion GGUF la realiza mradermacher con cuantizaciones estaticas (static quants); el autor indica que las cuantizaciones ponderadas con imatrix no estan disponibles por el momento. Se incluyen archivos mmproj (multi-modal supplement) en Q8_0 y f16, lo que sugiere que el modelo base podria tener capacidades multimodales, aunque no se detalla su alcance.

## Capacidades

- Generacion de codigo especifico de Minecraft: scripts, datapacks, comandos y logica de comportamiento.
- Generacion de texto general en ingles.
- Afinado por preferencias (DPO) orientado a la calidad del codigo de dominio.
- Soporte multimodal potencial: los archivos mmproj incluidos indican una posible componente de vision, aunque no se especifica su funcionamiento.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia a modders de Minecraft: el modelo genera fragmentos de codigo para datapacks y scripts, reduciendo el tiempo de iteracion en el desarrollo de mods y mecanicas personalizadas.
- Generacion de comandos complejos: util para crear cadenas de comandos de Minecraft con sintaxis correcta, aprovechando el afinado especifico del dominio.
- Educacion y aprendizaje: sirve como tutor para explicar la logica de scripts y la estructura de datapacks a usuarios que se inician en el desarrollo para Minecraft.
- Prototipado rapido de mecanicas de juego: permite generar borradores de comportamiento (por ejemplo, sistemas de misiones o eventos) que luego se refinan manualmente.
- Despliegue local en estaciones de trabajo: gracias a sus cuantizaciones de 2,1 a 4,6 GB, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp.
- Integracion en herramientas de edicion: puede incorporarse como backend de autocompletado o generacion en IDE y editores orientados a modding de Minecraft.
- Generacion de documentacion tecnica: el modelo puede redactar explicaciones y comentarios sobre codigo de Minecraft en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB (Q2_K), 2,7-2,8 GB (Q4_K_S, IQ4_XS, Q4_K_M), 3,2 GB (Q5_K_M), 4,6 GB (Q8_0) y 8,5 GB (f16), sin contar el overhead del runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones Q4; RTX 3060, RTX 4060 o superiores para Q5/Q6; RTX 4090 o A100/H100 para f16 sin necesidad, dado el reducido tamano.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM; las cuantizaciones Q2/Q3 pueden ejecutarse incluso en iGPU o CPU.
- Opciones de despliegue: llama.cpp, Ollama, y cualquier runtime compatible con GGUF; el modelo base usa transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| textcraft-qwen3.5-4b (este) | 4,2B | no disponible | Apache 2.0 | Codigo Minecraft (DPO) |
| Qwen 3.5 4B (base) | ~4B | no disponible | no disponible | Generalista |
| Modelos de codigo 3-7B genericos | 3-7B | variable | variable | Codigo general |

No se dispone de datos de rendimiento comparativo ni de modelos directamente equivalentes especializados en Minecraft en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo esta entrenado y documentado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Dominio estrecho: su especializacion en Minecraft puede degradar el rendimiento en tareas de codigo general o conversacion abierta frente a modelos generalistas del mismo tamano.
- Riesgo de alucinacion: como todo modelo generativo, puede producir APIs, comandos o sintaxis inexistentes en Minecraft; se recomienda validacion manual del codigo generado.
- Sesgos: no se documentan evaluaciones de sesgo; el dataset de preferencias DPO podria introducir sesgos de estilo o de practicas de codigo concretas.
- Contexto: se desconoce la longitud de contexto soportada, lo que limita la planificacion para tareas con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen 3.5 y de los datos de entrenamiento originales.
- Cuantizaciones: las versiones Q2_K y Q3_K pueden degradar notablemente la calidad; el autor recomienda Q4_K_S o Q4_K_M para un equilibrio calidad/velocidad.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/textcraft-qwen3.5-4b-GGUF
- Modelo base: https://huggingface.co/tnguyen2002/textcraft-qwen3.5-4b
- Pagina de descargas del autor: https://hf.tst.eu/model#textcraft-qwen3.5-4b-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Empresa del cuantizador: https://www.nethype.de/
