# mradermacher/gemma-4-E4B-it-bokko-v1-GGUF

## Resumen

Gemma-4-E4B-it-bokko-v1-GGUF es una cuantización en formato GGUF del modelo Akimite/gemma-4-E4B-it-bokko-v1, un ajuste fino (QLoRA) del modelo Gemma 4 de Google orientado a roleplay en japones. El trabajo de cuantización lo firma mradermacher, un conocido publicador de cuantizaciones GGUF para llama.cpp y derivados, y se distribuye bajo licencia Apache 2.0.

El modelo base es un Gemma 4 de la variante E4B con aproximadamente 7.518 millones de parametros totales, según los datos de safetensors del repositorio. El ajuste fino se realizo con QLoRA y la model card lo etiqueta explicitamente como orientado a roleplay y al idioma japones, por lo que su proposito principal es la generacion de dialogo conversacional y narrativo en ese idioma, no tareas generales de codigo o razonamiento matematico.

La relevancia de esta ficha radica en que el repositorio ofrece una bateria completa de cuantizaciones estaticas (de Q2_K a f16, ademas de IQ4_XS y los ficheros mmproj multimodales) que permiten ejecutar el modelo en hardware de consumo. El repositorio tiene 76,7 GB y no registra descargas ni likes en el momento de la consulta, por lo que se trata de una publicacion reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), segun tags del modelo base |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, ademas de mmproj-f16 y mmproj-Q8_0 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de la variante E4B, una arquitectura transformer de aproximadamente 7.500 millones de parametros. El ajuste fino se realizo mediante QLoRA, una tecnica de adaptacion de bajo rango sobre pesos cuantizados, segun los tags del repositorio (unsloth, qlora). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

La innovacion practica de este repositorio no esta en el entrenamiento sino en la distribucion: mradermacher genera cuantizaciones estaticas con llama.cpp, incluyendo ficheros mmproj que preservan la capacidad multimodal del modelo base (proyeccion de vision). No se han publicado cuantizaciones con imatrix o ponderadas para este modelo en el momento de la consulta, segun indica el propio autor.

## Capacidades

- Generacion de texto conversacional y narrativo en japones, con enfasis en roleplay segun la model card.
- Capacidad multimodal potencial: el repositorio incluye ficheros mmproj (proyeccion multimodal), lo que sugiere soporte de entrada de imagenes heredado del modelo base.
- Conversacion multi-turno (tag conversational en el repositorio).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al japones segun el campo language del repositorio.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay conversacional en japones: el ajuste fino esta especificamente orientado a este escenario, por lo que es el uso principal y mas adecuado del modelo.
- Prototipado de chatbots japoneses en local: las cuantizaciones Q4_K_M (5,4 GB) permiten ejecutar el modelo en una GPU de consumo para pruebas de concepto sin depender de APIs.
- Generacion de dialogos para videojuegos o narrativa interactiva en japones: el modelo puede producir respuestas de personaje coherentes en conversaciones multi-turno.
- Investigacion sobre ajuste fino QLoRA: sirve como caso de estudio de como un adaptador de bajo rango sobre Gemma 4 modifica el comportamiento conversacional del modelo base.
- Evaluacion de cuantizaciones: la bateria completa de cuantizaciones (de Q2_K a f16) permite comparar la degradacion de calidad en un modelo de roleplay japones.
- Despliegue en entornos con recursos limitados: las variantes Q3_K_S (4,8 GB) y Q2_K (4,5 GB) permiten ejecucion en CPU o GPUs con poca VRAM, a costa de calidad.
- Procesamiento de imagenes con contexto conversacional: el uso conjunto de los ficheros mmproj con el modelo principal permite entrada multimodal en japones, si el modelo base conserva esa capacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de fichero y overhead de contexto): Q2_K ~5-6 GB, Q4_K_M ~6-7 GB, Q8_0 ~9-10 GB, f16 ~16-17 GB.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M; RTX 4090 o A100 para Q8_0 y f16; H100 para despliegues de alto throughput en f16.
- Cabe en GPU de consumo: si, las cuantizaciones Q2_K a Q5_K_M caben en GPUs de 8-12 GB; Q6_K y Q8_0 requieren 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-E4B-it-bokko-v1-GGUF (este) | ~7,5 B | no disponible | Apache 2.0 | GGUF | Roleplay en japones, cuantizaciones estaticas |
| Akimite/gemma-4-E4B-it-bokko-v1 | ~7,5 B | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que deriva este |
| Gemma 4 E4B original (Google) | ~7,5 B | no disponible | no disponible | safetensors | Modelo generalista sin ajuste de roleplay |

No se dispone de datos de benchmarks que permitan comparar el rendimiento real frente a alternativas.

## Limitaciones y advertencias

- El modelo esta ajustado para japones y roleplay; su rendimiento en otros idiomas o tareas (codigo, matematicas, razonamiento formal) no esta documentado y probablemente sea inferior al del Gemma 4 original.
- Riesgo de alucinacion inherente a los modelos generativos, agravado en un ajuste fino de roleplay donde la coherencia narrativa prima sobre la factualidad.
- No se han publicado evaluaciones de sesgos ni de seguridad para este ajuste fino.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma de Google puede tener condiciones adicionales de uso que conviene verificar antes de desplegar en produccion.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_S) degradan notablemente la coherencia, especialmente en un modelo de roleplay donde el estilo importa.
- No hay cuantizaciones imatrix disponibles, lo que limita la calidad maxima alcanzable en tamanos pequenos.
- El repositorio no registra descargas ni validacion de la comunidad; no hay evidencia externa de calidad.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/gemma-4-E4B-it-bokko-v1-GGUF
- Modelo base: https://huggingface.co/Akimite/gemma-4-E4B-it-bokko-v1
- Pagina de descargas del autor: https://hf.tst.eu/model#gemma-4-E4B-it-bokko-v1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
