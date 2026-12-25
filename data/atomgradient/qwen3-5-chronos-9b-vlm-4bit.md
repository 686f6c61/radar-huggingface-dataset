# AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit

## Resumen

Qwen3.5-Chronos-9B-VLM-4bit es un paquete de modelo multimodal (LLM/VLM) en cuantizacion de 4 bits publicado por AtomGradient sobre una base Qwen 3.5 de 9B parametros, orientado a inferencia en dispositivo (on-device) y aprendizaje continuo (continual learning). El repositorio integra el modelo con el runtime propietario Chronos v0.7.0, que expone un enrutador de backend (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con seleccion automatica en menos de 2 ms.

Su relevancia radica en el enfoque de despliegue: en lugar de distribuir unicamente pesos, el paquete define un "bridge" de manifold de roles continuo de 256 dimensiones firmado, junto con arbitraje `VSP1` sin texto (Tier-2) y relay Path B. Esto apunta a escenarios de agentes y orquestacion multi-modelo en local, aunque la documentacion publicada es muy escueta y no detalla la arquitectura interna ni los datos de entrenamiento.

El modelo se publica con licencia Apache 2.0 para el paquete, con ficheros separados `NOTICE.md` y `LICENSE-weights.txt` para la atribucion de los pesos upstream. El tamano del repositorio es de 6.0 GB y las descargas registradas son 49.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `llm_vlm`; base Qwen 3.5) |
| Parametros totales | 9B (segun el nombre del modelo; no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con `LICENSE-weights.txt` adicional para los pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna del modelo base mas alla de las etiquetas del repositorio: `qwen3_5`, `llm_vlm`, `chronos`, `on-device` y `continual-learning`. El identificador sugiere una base Qwen 3.5 de 9B parametros adaptada como modelo vision-lenguaje (VLM) y cuantizada a 4 bits.

El componente diferencial documentado es el runtime Chronos v0.7.0, que actua como capa de orquestacion: enrutador `AUTO` entre backends de computo (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia de routing inferior a 2 ms, arbitraje `VSP1` sin texto en Tier-2 y relay Path B. Se menciona un "signed 256d continuous role-manifold bridge", es decir, una representacion continua de roles de 256 dimensiones firmada, destinada a coordinar agentes o especializaciones. No se han publicado datos sobre numero de tokens de entrenamiento, composicion del dataset, ni uso de RLHF, DPO o tecnicas equivalentes.

## Capacidades

- Generacion de texto y capacidades de modelo de lenguaje (base Qwen 3.5, segun etiquetas).
- Capacidades de vision por la etiqueta `llm_vlm` (modelo vision-lenguaje).
- Enrutamiento automatico de backend de ejecucion entre Metal, CUDA, OpenVINO, Vulkan y CPU SIMD con latencia inferior a 2 ms.
- Arbitraje `VSP1` sin texto (Tier-2) y relay Path B para coordinacion multi-agente o multi-rol.
- Soporte de aprendizaje continuo (etiqueta `continual-learning`), sin detalles publicados del mecanismo.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo de razonamiento extendido (thinking): no disponible.

## Casos de uso

- Despliegue en dispositivo (on-device): el paquete 4-bit y el enrutador `AUTO` permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada, seleccionando automaticamente Metal, Vulkan o CPU SIMD segun el hardware disponible.
- Orquestacion multi-agente en local: el bridge de manifold de roles de 256 dimensiones y el arbitraje `VSP1` sin texto permiten coordinar varios roles o especializaciones dentro de un mismo flujo, sin depender de un servidor central.
- Prototipado de aprendizaje continuo: la etiqueta `continual-learning` y el runtime Chronos apuntan a flujos donde el modelo se adapta a nuevos datos en local; es adecuado para experimentacion en investigacion, no para produccion sin validacion.
- Inferencia multimodal en estaciones de trabajo: al ser un `llm_vlm` cuantizado a 4 bits, encaja en tareas de descripcion de imagenes, extraccion de informacion de documentos o asistencia visual en entornos con VRAM limitada.
- Routing heterogeneo en clusters mixtos: el enrutador entre CUDA, OpenVINO y Metal permite desplegar el mismo paquete en parques con GPU NVIDIA, aceleradores Intel y Apple Silicon sin recompilar.
- Evaluacion comparativa de runtimes: util como banco de pruebas para medir latencia de arranque y throughput entre backends, dado el routing sub-2 ms documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es la latencia de enrutamiento `AUTO` inferior a 2 ms entre backends; no hay cifras de MMLU, HumanEval, GSM8K ni de throughput de generacion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 6.0 GB en safetensors 4-bit; el consumo real en inferencia depende de la arquitectura, la longitud de contexto y el overhead del runtime Chronos, datos no publicados.
- GPU recomendadas: no disponibles. El runtime declara soporte para CUDA (NVIDIA), Apple Metal, OpenVINO (Intel), Vulkan y CPU SIMD.
- Cabe en GPU de consumo: no confirmado; con 6.0 GB de pesos en 4-bit es plausible en GPUs de 8-12 GB de VRAM, pero no hay datos oficiales que lo verifiquen.
- Opciones de despliegue: runtime Chronos (`chronos-infer==0.7.0`, `chronos-learn==0.7.0`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: solo se documenta la latencia de routing `AUTO` (< 2 ms); no hay cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones verificadas de arquitectura que permitan una comparativa rigurosa. A modo orientativo, se comparan caracteristicas declaradas frente a alternativas de la misma categoria (modelos VLM de ~9B cuantizados a 4 bits):

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen3.5-Chronos-9B-VLM-4bit | 9B (no verificado) | no disponible | 4-bit | Apache 2.0 | Chronos v0.7.0 |
| Qwen2.5-VL-7B-Instruct | 7B | 32K (segun documentacion upstream) | 4-bit disponible via GGUF/AWQ | Apache 2.0 | vLLM, llama.cpp, Ollama |
| InternVL2.5-8B | 8B | no disponible | 4-bit disponible | MIT/Apache (segun variante) | vLLM, LMDeploy |
| Llama-3.2-11B-Vision | 11B | 128K | 4-bit disponible | Llama Community License | vLLM, llama.cpp |

La principal diferencia de este paquete no es el modelo base, sino la capa Chronos de orquestacion y aprendizaje continuo, que no ofrecen las alternativas. Los datos de la comparativa de terceros son orientativos y no provienen de la informacion proporcionada en esta ficha.

## Limitaciones y advertencias

- Documentacion muy escasa: la model card no detalla arquitectura, datos de entrenamiento, contexto, idiomas ni benchmarks; no es posible evaluar el modelo con rigor antes de desplegarlo.
- Dependencia de un runtime propietario: la inferencia requiere `chronos-learn==0.7.0` y `chronos-infer==0.7.0`, lo que limita la portabilidad frente a runtimes estandar como vLLM o llama.cpp.
- Parametros no verificados: el tamano de 9B proviene del nombre del modelo; el propio aviso de Hugging Face indica que el recuento de parametros no esta verificado.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks publicados no hay evidencia de fiabilidad en tareas de razonamiento o factualidad.
- Sesgos: no disponibles; no se documenta composicion del dataset ni evaluaciones de sesgo.
- Licencia: Apache 2.0 para el paquete, pero existe un `LICENSE-weights.txt` adicional para los pesos que debe revisarse antes de uso comercial.
- Adopcion minima: 49 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento comunitario.
- Idiomas no declarados: no se puede asumir soporte multilingue sin verificacion.
- Fecha de creacion futura en los metadatos (2026-12-16): conviene verificar la procedencia y autenticidad del repositorio antes de confiar en los artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit
- `NOTICE.md` (atribucion upstream): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit/blob/main/NOTICE.md
- `LICENSE-weights.txt` (licencia de pesos): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-9B-VLM-4bit/blob/main/LICENSE-weights.txt
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
