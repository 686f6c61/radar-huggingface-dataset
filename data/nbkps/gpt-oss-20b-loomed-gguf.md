# nbKPS/gpt-oss-20b-Loomed-GGUF

## Resumen

gpt-oss-20b Loomed es una variante GGUF del modelo abierto `openai/gpt-oss-20b` publicada por nbKPS bajo la licencia Apache 2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por OpenAI, con 20.914.757.184 parametros totales y arquitectura orientada a codigo, razonamiento y uso de herramientas. La aportacion de esta ficha no es un nuevo entrenamiento, sino un refinamiento de los pesos en formato GGUF (cuantizacion MXFP4) junto con un sidecar de bucle con compuerta que reejecuta las capas 10 a 14 dos o tres veces por token, y una plantilla de chat Harmony corregida.

El modelo esta pensado para generacion de texto en ingles: programacion, ingenieria de software, matematicas y razonamiento, y flujos agenticos con tool calling. Segun el autor, los 72 tensores de expertos MXFP4 son identicos byte a byte a los del modelo original de OpenAI; unicamente se ha refinado la atencion de las capas superiores. No se ha realizado ablacion de rechazos ni desensurado, y el comportamiento de seguridad original se mantiene.

Es relevante porque demuestra una via de personalizacion ligera sobre un modelo abierto ya publicado: en lugar de reentrenar, se combinan pesos cuantizados con un mecanismo de bucle gated y una plantilla de chat mas fiel a las instrucciones de sistema y desarrollador. El contexto probado es de 32K tokens, aunque la arquitectura base admite 131K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con sidecar de bucle gated sobre capas 10-14 |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K probados; arquitectura base admite 131K |
| Tipos de cuantizacion | MXFP4 (pesos principales), KV cache FP16 recomendado; 4-bit KV degrada calidad en codigo |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer con mezcla de expertos. En esta variante, los 72 tensores de expertos en MXFP4 se mantienen byte-identicos al original, y la atencion de las capas superiores ha sido refinada. La innovacion principal es el sidecar `loop-gated-10-14.gguf` (45,18 MiB), que reejecuta de forma controlada las capas 10 a 14 dos o tres veces por token, de modo que el modelo "piensa un poco mas" en cada paso de decodificacion. El numero de pasadas se configura con `--passes 3` (calidad, por defecto) o `--passes 2` (rendimiento).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en esta variante. El autor indica explicitamente que no se ha realizado ablacion de rechazos ni desensurado, y que las preguntas de evaluacion no aparecieron en entrenamiento. La plantilla de chat Harmony incluida separa mensajes `system` y `developer`, preserva instrucciones intermedias de ambos roles y renderiza las salidas de herramientas como JSON sin doble escapado.

## Capacidades

- Generacion de texto en ingles orientada a codigo y ingenieria de software.
- Razonamiento matematico y cientifico.
- Razonamiento multi-paso con modo de esfuerzo configurable (`reasoning_effort`).
- Tool calling y function calling con esquemas JSON estandar.
- Trabajo agentico y flujos de varios pasos.
- Plantilla de chat Harmony con roles `system` y `developer` diferenciados.
- Identidad de modelo configurable por peticion mediante `model_identity`.
- Solo texto: no soporta vision ni audio.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, apoyandose en tool calling y en un contexto de 32K tokens.
- Asistencia a desarrolladores en IDE: con `reasoning_effort` bajo y temperatura 0.3 se obtienen respuestas directas y codigo idiomatico, adecuado para autocompletado y explicaciones breves.
- Automatizacion de tareas de ingenieria de software: el soporte de agentes y multi-step reasoning permite encadenar lecturas de repositorio, edicion y verificacion.
- Razonamiento matematico y cientifico asistido: util para resolver problemas paso a paso y explicar el procedimiento, con el modo de bucle aumentando la profundidad de razonamiento por token.
- Atencion al cliente tecnica en ingles: conversaciones multi-turno con contexto largo y preservacion de instrucciones de sistema y desarrollador a lo largo del dialogo.
- Despliegue local en estaciones de trabajo: al estar en GGUF, puede ejecutarse con llama.cpp en Metal, CUDA, Vulkan, ROCm o CPU, lo que facilita prototipos sin infraestructura en la nube.
- Servicio con multiples slots: con Annul y `--slots 16` se pueden atender peticiones concurrentes en un solo servidor con alias OpenAI-compatible.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre una suite interna de 904 preguntas (matematicas, razonamiento, ciencia, codigo, SWE y agentico) con esfuerzo de razonamiento bajo (temperatura 0.3, top_p 0.85, top_k 40). La tabla de la model card aparece truncada en la informacion disponible, por lo que solo se puede confirmar el dato de la linea base.

| Configuracion | Raw Pass (/904) | Formato normalizado | Notas |
|---|---:|---:|---|
| `openai/gpt-oss-20b` original (1 pasada, Metal) | 884/904 (97.8%) | no disponible | Linea base |
| `gpt-oss-20b Loomed` (3 pasadas, Metal) | no disponible (tabla truncada) | no disponible | — |

Rendimiento de decodificacion declarado en modo throughput (`--passes 2`): 54,6 tok/s con concurrencia C=1 y 202,6 tok/s agregados con C=16. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF principal ocupa 11,536 GiB, por lo que se necesita al menos esa cantidad mas el espacio de KV cache; con KV en FP16 y contexto de 32K el consumo adicional es apreciable.
- GPU recomendadas: el autor documenta ejecucion en Metal (Apple) y en AMD Strix Halo con el bundle de kernels `catalyst_hearth_gfx1151.hsaco`; tambien es compatible con CUDA, Vulkan y ROCm a traves de llama.cpp.
- GPU de consumo: al tratarse de un GGUF de unos 11,5 GiB, cabe en GPUs consumer con 16 GB o mas de VRAM; con menos memoria habria que recurrir a offload parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-server`) para inferencia de una pasada; Annul v6 para ejecucion multi-pasada con `--loop-sidecar`; alias compatible con la API de OpenAI.
- Latencia y throughput: 54,6 tok/s en C=1 y 202,6 tok/s agregados en C=16 en modo de dos pasadas; no se dispone de cifras para el modo de tres pasadas.
- Nota: el modo de bucle solo esta soportado nativamente por Annul; `llama-server` estandar ejecuta una unica pasada sobre el GGUF principal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gpt-oss-20b Loomed (esta ficha) | 20.914.757.184 | 32K probados (131K arquitectura) | Apache 2.0 | GGUF + sidecar | Refinamiento de atencion y bucle gated sobre el base |
| `openai/gpt-oss-20b` | 20.914.757.184 | 131K | Apache 2.0 | safetensors | Modelo base original, sin bucle ni plantilla corregida |
| Otros modelos de ~20B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo admite texto; no hay vision ni audio.
- Entrenado y evaluado principalmente en ingles; el rendimiento en castellano no esta documentado.
- El contexto probado es de 32K tokens, inferior a los 131K que admite la arquitectura base.
- La cuantizacion de KV cache a 4 bits degrada la calidad en tareas de codigo con modelos de 20B; se recomienda FP16.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas especificas.
- El modelo se presenta como ChatGPT por defecto salvo que se configure `model_identity`; conviene sobrescribirlo en produccion.
- Es un derivado independiente de Kith Precision Services, no hecho ni respaldado por OpenAI.
- El modo de bucle multi-pasada requiere el servidor Annul; con llama.cpp estandar se pierde esa ventaja.
- La tabla de benchmarks del autor esta truncada en la informacion disponible, lo que impide verificar la mejora frente al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero deben conservarse los avisos de licencia y atribucion correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nbKPS/gpt-oss-20b-Loomed-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Servidor Annul (repositorio): https://github.com/Kith-Precision-Services/annul
