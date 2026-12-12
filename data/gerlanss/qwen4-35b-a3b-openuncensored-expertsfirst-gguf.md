# gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF

## Resumen

Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF es una cuantizacion GGUF de precision mixta del checkpoint OpenUncensored/Qwen4-35B-A3B-Uncensored, un modelo de mezcla de expertos (MoE) de la familia Qwen 4 afinado para eliminar restricciones de contenido. El autor de la cuantizacion es gerlanss, que publica el modelo bajo licencia Apache 2.0 con el empaquetado propietario ExpertsFirst y el runtime RustingStrata. El resultado es un artefacto de 23,59 GB disenado explicitamente para inferencia local en una GPU de consumo con 12 GB de VRAM y 32 GB de RAM de sistema.

El modelo declara 55.518.065.792 parametros totales en el checkpoint de safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros con aproximadamente 3 mil millones activos por token, un patron habitual en arquitecturas MoE eficientes. La ficha oficial no desglosa la cifra de parametros activos ni la longitud de contexto nativa, por lo que esos datos se marcan como no disponibles. La relevancia actual del artefacto reside en su estrategia de cuantizacion: los tensores de expertos enrutados se comprimen a IQ2_XS e IQ2_S, mientras que la tabla de embeddings por capa se mantiene en IQ4_NL, y el proyector de vision se sirve como archivo Q8_0 separado.

El pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada de imagen y texto, aunque la model card no detalla la arquitectura del proyector ni el volumen de datos de entrenamiento multimodal. El modelo base fue afinado por OpenUncensored y la cuantizacion conserva 804 tensores del build original ExpertsFirst y recuantiza 78 tensores editados en el fork. La publicacion incluye un preset de despliegue y datos de benchmark local medidos sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, familia Qwen 4; 40 capas MoE segun la model card |
| Parametros totales | 55.518.065.792 (checkpoint safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura sugiere ~3B activos, sin confirmacion en la model card) |
| Longitud de contexto | no disponible como spec nativa; el preset de benchmark configura 65.536 tokens de capacidad |
| Tipos de cuantizacion | GGUF mixta: IQ2_XS (gate y up de expertos enrutados), IQ2_S (down de expertos), IQ4_NL (tabla de embeddings por capa), Q8_0 (proyector de vision, archivo separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en 3 shards (23,59 GB) mas proyector de vision Q8_0 de 614 MB |
| Tamano del repositorio | 24,2 GB |
| Cache KV | Q8 en el preset de referencia |
| Runtime de referencia | RustingStrata 1.5.1/1.6.1 (Windows x86_64, CUDA) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos con 40 capas MoE, segun la propia model card. El reparto de tensores en los shards revela la estructura interna: 75 tensores de expertos enrutados en el primer shard, 45 tensores de expertos enrutados mas el resto de pesos en el segundo, y una tabla de embeddings por capa de 11,52 GB en el tercero. Las proyecciones gate y up de los expertos enrutados usan IQ2_XS y las proyecciones down usan IQ2_S, una eleccion coherente con la mayor sensibilidad de las proyecciones down a la cuantizacion agresiva.

El proceso de cuantizacion combina dos fuentes: los 78 tensores editados en el fork OpenUncensored se cuantizan desde los pesos BF16 del fork, y los 804 tensores sin cambios reutilizan las cargas cuantizadas del build original ExpertsFirst. La model card menciona el uso de imatrix, aunque no detalla la calibracion. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el afinado upstream; el prefijo "OpenUncensored" indica un ajuste orientado a reducir rechazos, pero no se documenta la metodologia. Tampoco se detalla la arquitectura del proyector de vision mas alla de su formato Q8_0.

El empaquetado ExpertsFirst y el runtime RustingStrata son la innovacion operativa destacable: el preset habilita host share para las 40 capas MoE, lo que permite descargar parte de los expertos a RAM del sistema y mantener en VRAM solo lo necesario para el forward pass. El preset usa contexto de 65.536 tokens, cache KV Q8, una peticion simultanea, 4 hilos, host share 2 y MTP desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno, segun el tag conversational.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante proyector de vision Q8_0 separado.
- Razonamiento con modo thinking desactivable: el benchmark se ejecuto con reasoning disabled, lo que confirma que el modelo soporta un modo de razonamiento opcional.
- Mezcla de expertos con enrutamiento por token, lo que permite activar solo una fraccion de los parametros por paso.
- Comportamiento "uncensored": el afinado upstream reduce las negativas a responder, aunque no se documenta el alcance exacto.
- Compatibilidad con endpoints estilo OpenAI: el preset expone la API en http://127.0.0.1:18787/v1.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta calibrado para una RTX 3060 de 12 GB con 32 GB de RAM, usando host share en las 40 capas MoE. Es adecuado para desarrolladores que quieren ejecutar un MoE de gran tamano sin GPU de datacenter, aceptando el coste de latencia del offload.

- Procesamiento de documentos largos con imagen: con 65.536 tokens de capacidad configurada y entrada image-text-to-text, el modelo puede resumir o extraer datos de PDFs escaneados, capturas de pantalla o diagramas tecnicos en una sola pasada, manteniendo el contexto completo del documento.

- Asistente conversacional con contexto extenso: la ventana de 65.536 tokens y la cache KV Q8 permiten mantener historiales largos de conversacion. El benchmark con 32.744 tokens de prompt y reutilizacion de cache caliente (0,197 s de time to first token) demuestra viabilidad para chat interactivo con prompts grandes.

- Analisis de imagenes tecnicas en local: el proyector de vision Q8_0 separado permite cargar solo el proyector cuando se necesita vision, reduciendo el uso de VRAM en flujos donde la imagen es opcional. Util para inspeccion de capturas de UI, graficos o fotografia de producto.

- Prototipado de aplicaciones sin censura editorial: el afinado OpenUncensored reduce rechazos en dominios creativos, roleplay o analisis de contenido sensible. Adecuado para entornos controlados donde el operador asume la responsabilidad del filtrado posterior.

- Laboratorio de cuantizacion y evaluacion de MoE: el modelo sirve como banco de pruebas para comparar precision mixta IQ2/IQ4 frente a cuantizaciones uniformes, gracias a que la model card documenta el reparto exacto de tensores por tipo de cuantizacion y publica datos de benchmark con hash del ejecutable.

- Despliegue en Windows con API compatible OpenAI: el preset strata.toml y el binario rustingstrata-windows-x86_64.exe permiten levantar un endpoint local en http://127.0.0.1:18787/v1 para integrar el modelo en herramientas que hablan el protocolo OpenAI sin infraestructura Linux.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones locales del autor sobre Windows 11 Pro, Intel Core i7-9700F, 32 GB de RAM y RTX 3060 de 12 GB, con RustingStrata v1.5.1, contexto de 65.536 tokens, cache KV Q8, una peticion simultanea, 4 hilos, host share 2 y MTP desactivado. Cada ejecucion uso un prompt de texto de 32.744 tokens y genero 256 tokens con razonamiento desactivado.

| Cache de prompt | Ejecuciones | Tokens/s de decodificacion | Time to first token |
|---|---:|---:|---:|
| Fria | 1 | 50,03 | 34,78 s |
| Caliente | 3 | 65,32 (mediana) | 0,197 s (mediana) |

Las muestras de decodificacion en caliente, en orden de ejecucion, fueron 58,99, 65,32 y 67,47 tokens/s. La ejecucion en frio reutilizo cero tokens del prompt; cada repeticion en caliente reutilizo 32.739 tokens. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB es el objetivo declarado. Los dos primeros shards suman 12,07 GB y se cargan en la arena de VRAM; el tercer shard (tabla de embeddings de 11,52 GB en IQ4_NL) y parte de los expertos se sirven desde RAM del sistema mediante host share.
- RAM de sistema: 32 GB recomendados por el autor; el preset aplica host share 2 sobre las 40 capas MoE.
- GPU recomendadas: RTX 3060 de 12 GB es el hardware de referencia validado. GPUs con mas VRAM (RTX 4090, A100, H100) reducirian o eliminarian la necesidad de offload, pero no hay mediciones publicadas en esas configuraciones.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB con 32 GB de RAM, con las tasas de decodificacion indicadas (50-67 tokens/s).
- Opciones de despliegue: RustingStrata 1.6.1 (Windows x86_64, CUDA) con el preset strata.toml incluido y API compatible OpenAI en el puerto 18787. No se documenta compatibilidad con llama.cpp, vLLM, Ollama o TGI; el formato GGUF es estandar, pero el empaquetado ExpertsFirst y la cuantizacion mixta pueden requerir el runtime de referencia.
- Latencia y throughput: time to first token de 34,78 s en frio y 0,197 s en caliente con cache de prompt; decodificacion de 50,03 tokens/s en frio y mediana de 65,32 tokens/s en caliente.
- Limitacion operativa: el preset usa una sola peticion simultanea y 4 hilos, por lo que no esta pensado para servir concurrencia alta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF | 55,5B totales (MoE) | 65.536 configurado en preset | GGUF mixta IQ2/IQ4/Q8 | Apache 2.0 | Local en 12 GB VRAM, sin censura |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 55,5B totales (MoE) | no disponible | BF16 | Apache 2.0 | Checkpoint de referencia sin cuantizar |
| Build original ExpertsFirst (sin OpenUncensored) | 55,5B totales (MoE) | no disponible | GGUF mixta IQ2/IQ4 | Apache 2.0 | Misma receta de cuantizacion, pesos sin editar |
| Qwen 4 base (familia) | no disponible en la informacion | no disponible | no disponible | no disponible | Modelo original sin afinado |

La comparativa se limita a variantes del mismo linaje porque la informacion proporcionada no incluye modelos de otros desarrolladores con los que contrastar rendimiento. No hay datos de benchmarks estandar que permitan comparar calidad frente a alternativas de tamano similar.

## Limitaciones y advertencias

- El prefijo "OpenUncensored" implica un afinado que reduce rechazos; el operador debe implementar su propio filtrado y moderacion si el despliegue es publico.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de tasas de alucinacion.
- La cuantizacion IQ2_XS e IQ2_S en los expertos enrutados es agresiva y puede degradar la calidad respecto al checkpoint BF16; no se publica comparativa de perplejidad entre el original y la version cuantizada.
- La tabla de embeddings por capa de 11,52 GB en IQ4_NL se sirve desde RAM del sistema en el preset de referencia, lo que penaliza la latencia en funcion del ancho de banda de memoria.
- El preset limita a una peticion simultanea y 4 hilos; no es adecuado para servir concurrencia sin reconfiguracion.
- El runtime de referencia es RustingStrata en Windows x86_64 con CUDA; no se documenta soporte en Linux ni en otros backends, lo que limita el despliegue en servidores.
- No se documentan idiomas soportados; el rendimiento fuera de ingles y chino es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el afinado upstream pueden arrastrar obligaciones adicionales no detalladas en la informacion disponible.
- El modelo no tiene likes ni validacion comunitaria significativa (0 likes, 2.258 descargas en la fecha de creacion), por lo que la calidad del artefacto no esta contrastada por terceros.
- El benchmark publicado es una sola ejecucion en frio y tres en caliente sobre un unico hardware; la varianza y la reproducibilidad en otras configuraciones son desconocidas.

## Enlaces

- Hugging Face: https://huggingface.co/gerlanss/Qwen4-35B-A3B-OpenUncensored-ExpertsFirst-GGUF
- Checkpoint base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Revision del checkpoint base usada: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored/tree/0b86787a3396095bc19ab2746ac58040ee53cc01
- Runtime RustingStrata: https://github.com/RustingStudio/RustingStrata
- Release RustingStrata 1.6.1: https://github.com/RustingStudio/RustingStrata/releases/tag/v1.6.1
- PR de correccion CUDA host share en Windows: https://github.com/RustingStudio/RustingStrata/pull/227
- Apoyo al autor: https://ko-fi.com/otimitare
