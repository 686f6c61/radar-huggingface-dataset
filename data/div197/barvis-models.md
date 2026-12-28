# div197/BARVIS-Models

## Resumen

BARVIS-Models es un repositorio de distribucion de pesos GGUF para los modelos on-device de la familia B.A.R.V.I.S., desarrollados por Divyanshu Singh Chouhan (Vidhyamitra Research). Incluye dos artefactos cuantizados en Q8_0 pensados para ejecucion local en dispositivos iOS y Android mediante llama.rn y llama.cpp (version 0.8.0 o superior con soporte nativo de la arquitectura trihibrida Lfm3ForCausalLM).

El modelo principal, VGI-Nar-1.7B, tiene 1.728.801.600 parametros y ocupa 1,72 GiB en Q8_0; el segundo, VGI-Narayan-2.2B, ocupa 2,23 GiB. Ambos estan orientados a inferencia conversacional en movil, con requisitos de memoria de 6 a 8 GB y de 8 a 12 GB de RAM respectivamente.

Su relevancia reside en la licencia propietaria VGI-FML-1.0, que prohibe explicitamente cuantizaciones lossy por debajo de 8 bits (Q4, Q5, Q6, IQ, INT4, NF4, etc.) y designa a vidhyamitra.com como API alojada exclusiva. No obstante, el repositorio no publica informacion sobre arquitectura detallada, idiomas, contexto ni benchmarks, lo que limita la evaluacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM trihibrida (segun llama.cpp y model card); no se detalla composicion interna |
| Parametros totales | 1.728.801.600 (VGI-Nar-1.7B); VGI-Narayan-2.2B no disponible en metadatos |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 exclusivamente; sub-8 bits prohibido por licencia (seccion 3(e)) |
| Idiomas soportados | no disponible |
| Licencia | VGI-FML-1.0 (propietaria, licencia "other") |
| Formato de pesos | GGUF (llama.cpp >= v0.8.0) |

## Arquitectura y entrenamiento

La model card indica que los modelos se ejecutan con la arquitectura nativa `Lfm3ForCausalLM`, descrita como trihibrida, lo que sugiere una combinacion de componentes tipo Liquid Foundation Model (LFM). Sin embargo, el repositorio no proporciona el desglose de capas, el mecanismo de atencion, el numero de tokens de entrenamiento ni la composicion del dataset.

Tampoco se documenta si hubo entrenamiento con RLHF, DPO u otras tecnicas de alineacion, ni si se aplicaron innovaciones como decodificacion especulativa o atencion lineal. La unica informacion tecnica verificable es el tamano de los pesos, el formato GGUF y la precision Q8_0 obligatoria.

## Capacidades

- Generacion de texto conversacional para interfaces de asistente en movil.
- Ejecucion completamente local en iOS y Android mediante llama.rn y llama.cpp.
- Soporte de descarga reanudable via HTTP Range (206 Partial Content) sin autenticacion.
- Compatibilidad con endpoints tipo OpenAI (tag "endpoints_compatible").
- Integracion en aplicaciones con requisitos de memoria de 6-8 GB (VGI-Nar-1.7B) o 8-12 GB (VGI-Narayan-2.2B).
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling, agentes ni pensamiento extendido.

## Casos de uso

- Asistente conversacional en aplicaciones iOS/Android: los GGUF Q8_0 pueden cargarse con llama.rn en el dispositivo, manteniendo los datos en local sin depender de un servidor externo, siempre que el terminal tenga 6-8 GB de RAM (Nar-1.7B) o 8-12 GB (Narayan-2.2B).
- Procesamiento de voz a texto con pipeline local: combinado con un ASR en el dispositivo, el modelo puede encargarse de la fase de respuesta conversacional en asistentes de movil con restricciones de privacidad.
- Descarga y actualizacion de pesos en produccion: el soporte de HTTP Range con codigos 206 permite reanudar descargas interrumpidas en redes moviles, util para distribuir modelos a gran escala.
- Verificacion de integridad en despliegues: los SHA-256 publicados permiten validar los ficheros tras la descarga antes de cargarlos en el runtime, algo relevante en pipelines de aprovisionamiento de dispositivos.
- Prototipado de asistentes personales con requisitos de soberania de datos: el enfasis en on-device y la restriccion de la API alojada a un proveedor unico pueden encajar en escenarios que exigen control estricto de donde se ejecuta la inferencia.
- Integracion en backends compatibles con la API de OpenAI: el tag "endpoints_compatible" sugiere que servidores como llama.cpp server u otros wrappers pueden exponer el modelo con un esquema OpenAI, facilitando pruebas en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 6-8 GB de RAM para VGI-Nar-1.7B en Q8_0 (1,72 GiB de pesos); 8-12 GB para VGI-Narayan-2.2B (2,23 GiB de pesos), segun la model card.
- GPUs recomendadas: no disponible. El repositorio esta orientado a dispositivos moviles con llama.rn y a llama.cpp.
- Cabe en GPU de consumo: no se documenta; en teoria un GGUF de 1,72 GiB cargaria en GPUs de consumo con 4-6 GB de VRAM, pero no hay datos oficiales sobre ejecucion en GPUs de escritorio.
- Opciones de despliegue: llama.cpp (>= v0.8.0), llama.rn (iOS/Android), servidores compatibles con la API de OpenAI (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| VGI-Nar-1.7B | 1.728.801.600 | no disponible | VGI-FML-1.0 propietaria | GGUF Q8_0 | Hugging Face (div197/BARVIS-Models) |
| VGI-Narayan-2.2B | no disponible | no disponible | VGI-FML-1.0 propietaria | GGUF Q8_0 | Hugging Face (div197/BARVIS-Models) |
| Alternativas de 1-2B on-device (p. ej. Llama 3.2 1B/3B, Gemma 2B, Phi-3 mini) | 1-3,8B | 8k-128k segun modelo | licencias abiertas | GGUF, safetensors | Hugging Face |

La comparativa detallada con alternativas no esta respaldada por datos publicados en el repositorio: no hay benchmarks ni contexto declarado para VGI-Nar, por lo que no puede establecerse una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados, lo que impide conocer su rendimiento real en tareas estandar.
- No se documento la longitud de contexto, los idiomas soportados ni los datos de entrenamiento.
- La licencia VGI-FML-1.0 es propietaria y restringe el uso: prohibe cuantizaciones por debajo de 8 bits (Q4, Q5, Q6, IQ, INT4, NF4, TQ, etc.) y designa a vidhyamitra.com como API alojada exclusiva, lo que puede limitar despliegues comerciales.
- La arquitectura Lfm3 trihibrida es poco comun; la compatibilidad depende de llama.cpp >= v0.8.0 con soporte nativo de `Lfm3ForCausalLM`, y versiones anteriores fallaran al cargar los pesos.
- Riesgo de alucinacion desconocido por falta de documentacion sobre alineacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- El autor esta vinculado a Vidhyamitra Research y el repositorio se presenta como distribucion oficial; no se ofrecen referencias independientes sobre el proceso de entrenamiento.

## Enlaces

- [Repositorio Hugging Face: div197/BARVIS-Models](https://huggingface.co/div197/BARVIS-Models)
- [Sitio del autor/organizacion: Vidhyamitra](https://vidhyamitra.com)
- [Sitio asociado: ABC Steps](https://abcsteps.com)
- [Llama.cpp](https://github.com/ggml-org/llama.cpp)
- [Llama.rn](https://github.com/mybigday/llama.rn)
