# kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF

## Resumen

Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF es una cuantizacion GGUF en formato ROCm-FP4 del modelo base xtools-at/Qwen3.8-27B-CodeForge-3xMerge, publicada por el usuario kingjones777. El paquete esta optimizado para ejecutarse en Super Roc, un motor de inferencia local desarrollado para la plataforma Strix Halo (AMD Ryzen AI Max+ 395, gfx1151), e incluye un proyector multimodal (mmproj) que habilita la entrada de imagenes junto con texto.

El modelo base es un merge de tres variantes del linaje Qwen3.8 de 27B orientado a generacion de codigo (CodeForge), aunque la model card no detalla la composicion exacta del merge ni los datos de entrenamiento. La relevancia de esta publicacion radica en que ofrece una ruta de despliegue local en hardware AMD con memoria unificada de 128 GB, con metricas de rendimiento medidas y verificables: 578,7 tok/s de procesamiento de prompt, 26,55 tok/s de generacion y 32,0 tok/s en generacion de codigo, con una perplejidad de 5,21 en un documento tecnico en ingles de 11K tokens.

El repositorio ocupa 16,2 GB e incluye dos archivos: el GGUF principal cuantizado en Q4_0 con formato ROCm-FP4 (15,3 GB) y el proyector multimodal en BF16 (931 MB). La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Qwen3.8; el paquete GGUF no detalla la arquitectura interna) |
| Parametros totales | no disponible (el identificador menciona 27B, pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (configurado en el comando de ejemplo de Super Roc) |
| Tipos de cuantizacion | Q4_0 con formato ROCm-FP4 (archivo principal); BF16 para el proyector multimodal (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / ggml) |

## Arquitectura y entrenamiento

La model card no proporciona informacion sobre la arquitectura del modelo base (tipo de transformer, mecanismos de atencion, numero de capas o dimensiones). El modelo base es un merge de tres variantes denominado CodeForge-3xMerge, lo que sugiere una combinacion de pesos de tres checkpoints del linaje Qwen3.8-27B, pero no se documenta el metodo de merge ni los datos de entrenamiento, tokens vistos o tecnicas de alineacion (RLHF, DPO) empleados.

La innovacion tecnica destacable de esta publicacion es la cuantizacion ROCm-FP4, un formato de 4 bits disenado para GPUs AMD (ROCm) que permite ejecutar el modelo en memoria unificada de Strix Halo. El paquete incluye un drafter MTP (multi-token prediction) para decodificacion especulativa, con parametros de configuracion `--speculative mtp -d 2 --min-draft-tokens 1` y `--prompt-lookup`. La model card reporta una perplejidad de 5,21 (contexto 4096) frente a 5,14 del Q4_K_M estandar del mismo modelo, lo que indica una degradacion minima por la cuantizacion ROCm-FP4.

## Capacidades

- Generacion de texto y codigo: el modelo esta orientado a tareas de programacion (CodeForge), con 32,0 tok/s medidos en generacion de codigo.
- Razonamiento con modo thinking: la model card menciona "etiquetas think" y permite activar o desactivar el modo de razonamiento por peticion mediante `chat_template_kwargs.enable_thinking`.
- Vision: el pipeline es image-text-to-text y el paquete incluye un proyector multimodal BF16; la model card reporta "Vision: pass" en las pruebas realizadas.
- Tool calling / function calling: la model card reporta 7/8 en tool calls requeridos y 7/8 en modo automatico.
- Soporte de agentes y razonamiento multi-paso: implicito en el soporte de tool calling y en el modo thinking, aunque no se detallan capacidades agenticas especificas.
- Cache de prompt: la model card reporta 6961 de 6985 tokens cacheados en el segundo turno, lo que habilita conversaciones multi-turno eficientes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion local en estaciones de trabajo AMD: el modelo puede ejecutarse en un Ryzen AI Max+ 395 con 128 GB de memoria unificada mediante Super Roc, ofreciendo generacion de codigo a 32,0 tok/s sin depender de la nube, adecuado para entornos con requisitos de privacidad.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling (7/8 en las pruebas) permite integrar el modelo en flujos automatizados de revision de codigo, generacion de tests o sugerencias de parches.
- Analisis de documentacion tecnica con imagenes: gracias al proyector multimodal, el modelo puede procesar diagramas de arquitectura, capturas de pantalla o documentacion escaneada junto con texto, util en tareas de soporte tecnico.
- Atencion al cliente tecnica multi-turno: la cache de prompt (6961/6985 tokens en el segundo turno) y el contexto de 131.072 tokens permiten mantener conversaciones largas con historial extenso sin recalcular el prompt.
- Razonamiento asistido con modo thinking: para tareas de depuracion compleja o analisis de algoritmos, el modo thinking activable por peticion permite obtener cadenas de razonamiento mas elaboradas cuando se necesita.
- Despliegue en entornos de desarrollo con Lemonade: la model card documenta la integracion con Lemonade (`lemonade pull` y `lemonade chat`), lo que facilita probar el modelo en un flujo de trabajo de desarrollo local.
- Evaluacion de modelos en hardware AMD: el paquete sirve como referencia reproducible para medir rendimiento de cuantizaciones ROCm-FP4 en Strix Halo, con metricas publicadas (prompt 578,7 tok/s, generacion 26,55 tok/s).

## Benchmarks y rendimiento

La model card incluye metricas de rendimiento medidas en un Ryzen AI Max+ 395 con 128 GB y Super Roc 0.20.0 (una peticion a la vez, medidas el 2026-11-23):

| Metrica | Valor |
|---|---|
| Tiempo de carga (s) | 21 |
| Prompt tok/s (p1k) | 578,7 |
| Prompt tok/s (p8k) | 615,1 |
| Generacion tok/s (p1k) | 26,55 |
| Generacion tok/s (p8k) | 67,18 |
| Generacion de codigo tok/s | 32,0 (media de 2 prompts de codigo) |
| Tool calls (requeridos / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 (cacheado / tokens de prompt) | 6961 / 6985 |
| Contexto cargado | 131.072 tokens |
| Vision | pass |
| Drafter | mtp |
| Perplejidad (documento tecnico en ingles de 11K tokens, contexto 4096) | 5,21 (Q4_K_M estandar del mismo modelo: 5,14) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo GGUF principal ocupa 15,3 GB y el proyector multimodal 931 MB, por lo que se necesita aproximadamente 16,2 GB de memoria para cargar ambos archivos, mas el espacio de trabajo para el contexto (hasta 131.072 tokens).
- GPU recomendadas: el paquete esta disenado especificamente para AMD Ryzen AI Max+ 395 (Strix Halo, gfx1151) con 128 GB de memoria unificada. No se documenta compatibilidad con GPUs NVIDIA u otras AMD.
- Cabe en GPU consumer: si, en hardware con memoria unificada de al menos 32 GB (el modelo base requiere ~16 GB en Q4_0). No se especifican otras GPUs consumer compatibles.
- Opciones de despliegue: Super Roc (motor principal documentado, con soporte de decodificacion especulativa MTP y prompt lookup), Lemonade (integracion documentada) y llama.cpp/ggml (la model card menciona que Super Roc se basa en llama.cpp/ggml).
- Latencia y throughput: prompt 578,7 tok/s (p1k) y 615,1 tok/s (p8k); generacion 26,55 tok/s (p1k) y 67,18 tok/s (p8k); generacion de codigo 32,0 tok/s; tiempo de carga 21 s. Medido con una peticion a la vez.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF (este) | no disponible (identificador 27B) | 131.072 tokens | 26,55-67,18 tok/s generacion en Strix Halo; perplejidad 5,21 | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.8-27B-CodeForge-3xMerge (base) | no disponible (identificador 27B) | no disponible | no disponible | Apache 2.0 (segun el paquete derivado) | Hugging Face (xtools-at) |
| Q4_K_M estandar del mismo modelo | no disponible | no disponible | perplejidad 5,14 en el mismo documento de prueba | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La unica comparacion disponible es la perplejidad frente al Q4_K_M estandar del mismo modelo (5,21 frente a 5,14).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la model card no documenta sesgos del modelo base ni del merge.
- Riesgo de alucinacion: no se han publicado evaluaciones de fiabilidad o tasas de alucinacion; al ser un merge de tres checkpoints, el comportamiento puede variar respecto a los modelos originales.
- Limitaciones de contexto o idioma: el contexto configurado es de 131.072 tokens, pero no se documenta el rendimiento en contextos largos ni los idiomas soportados. Las metricas de perplejidad se midieron en un documento en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe verificar la licencia del modelo base (xtools-at/Qwen3.8-27B-CodeForge-3xMerge) y de los modelos Qwen3.8 subyacentes, ya que la model card del paquete GGUF no detalla la cadena completa de licencias.
- Compatibilidad de hardware: el paquete esta optimizado para ROCm-FP4 y Strix Halo; no se garantiza su funcionamiento en otras GPUs o backends sin conversion.
- Dependencia de Super Roc: las metricas publicadas se obtuvieron con Super Roc 0.20.0 (release candidate); el rendimiento en otros motores (llama.cpp estandar, vLLM) no esta documentado.
- El recuento de parametros del identificador (27B) no esta verificado; no se deben inferir requisitos de memoria a partir de el sin consultar el tamano real de los archivos (16,2 GB).
- El modo thinking esta desactivado por defecto en el comando de ejemplo; debe activarse explicitamente por peticion.

## Enlaces

- Hugging Face: https://huggingface.co/kingjones777/Qwen3.8-27B-CodeForge-3xMerge-SuperRoc-GGUF
- Modelo base: https://huggingface.co/xtools-at/Qwen3.8-27B-CodeForge-3xMerge
- Repositorio Super Roc: https://github.com/kingjones30/superroc
- Documentacion de Lemonade para Super Roc: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (formatos ROCm-FP4): https://github.com/charlie12345/ROCmFPX
