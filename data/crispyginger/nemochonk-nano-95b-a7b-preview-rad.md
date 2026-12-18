# Crispyginger/NemoChonk-Nano-95B-A7B-Preview-RAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-RAD es un contenedor de pesos en formato Radiance (`.rad`) publicado por el usuario Crispyginger a partir del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 95B de parametros totales y 7B activos, orientado exclusivamente a texto (se omiten los tensores del codificador de vision del modelo original) y con una ventana de contexto maxima configurada de 262.144 tokens.

El valor diferencial de este repositorio no es el entrenamiento, sino el empaquetado: los expertos enrutados se conservan en formato nativo OCP MXFP4 sin recuantizacion y el tronco (trunk) en BF16 bit a bit, junto con una cabeza MTP (multi-token prediction) nativa para decodificacion especulativa de 3 tokens. El repositorio ocupa 59,8 GB en disco y contiene un unico archivo de pesos de 55,68 GiB con 30.777 tensores.

Es relevante para desarrolladores que trabajen sobre GPUs AMD Radeon (gfx1030, ROCm) y quieran ejecutar un modelo MoE grande con decodificacion especulativa integrada y un motor especifico, `opengfx1030/radiance`. No obstante, el modelo depende de ese motor, no declara idiomas soportados y su licencia es la Mistral 5 Ecosystem Open Weight License, con restricciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con cabeza MTP para decodificacion especulativa |
| Parametros totales | 95B (segun el nombre del modelo) |
| Parametros activos | 7B (segun el nombre del modelo) |
| Longitud de contexto | 262.144 tokens (max-model-len en la configuracion de ejemplo) |
| Tipos de cuantizacion | Expertos enrutados en OCP MXFP4 nativo; tronco en BF16; KV cache configurable en fp8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other`) |
| Formato de pesos | Radiance (`.rad`), contenedor nativo; no se distribuyen safetensors ni GGUF en este repo |
| Tamano del repo | 59,8 GB (archivo `.rad` de 55,68 GiB / 59.797.868.544 bytes) |
| Vocabulario | Tekken v15, 262K tokens |
| Plantilla de chat | `nemochonk-v15.jinja` (2,6 KiB), con etiquetas think y tool calling |
| Modalidad | Solo lenguaje (vision encoder omitido) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 95B de parametros totales y 7B activos por token, heredado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El repositorio no documenta el proceso de entrenamiento del modelo base: no hay datos sobre numero de tokens, composicion del dataset, RLHF, DPO ni fases de post-entrenamiento. Tampoco se describe si el modelo base emplea atencion lineal, atencion completa o una combinacion hibrida.

La innovacion tecnica documentada en este repositorio es de empaquetado e inferencia. Por un lado, la conversion a Radiance se hizo sin recuantizacion: los expertos enrutados mantienen el formato OCP MXFP4 nativo y el tronco se preserva en BF16 bit a bit, lo que evita la perdida de calidad asociada a una segunda cuantizacion. Por otro, se incluye una cabeza MTP nativa que permite decodificacion especulativa con 3 tokens candidatos por paso, configurable mediante `num-speculative-tokens: 3`, `draft-window: adaptive` y `draft-hybrid: "on"`. La configuracion de ejemplo tambien usa `tp: 4` (tensor parallel en 4 GPUs), `tp-wire: wht6`, `p2p: "off"`, `kv-cache-dtype: fp8` y `prefix-cache-mib: 4096`.

## Capacidades

- Generacion de texto en un unico flujo y en flujos concurrentes (hasta 8 streams en las pruebas publicadas).
- Razonamiento con modo think, mediante plantilla Tekken v15 con etiquetas think.
- Tool calling / function calling, con plantilla que define `[AVAILABLE_TOOLS]`, `[TOOL_CALLS]`, `[ARGS]` y `[TOOL_RESULTS]`.
- Generacion de codigo, con pruebas verificadas en C++20.
- Razonamiento matematico, con pruebas verificadas en turnos de matematicas y de herramientas.
- Contexto largo: pruebas de needle-in-a-haystack a 128K y prefill/decode a 4K, 16K, 64K y 128K.
- Decodificacion especulativa nativa con cabeza MTP de 3 tokens.
- Capacidad multimodal: no disponible en este repositorio (los tensores de vision fueron omitidos).
- Soporte multilingue: no disponible (no se declaran idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno con hasta 262.144 tokens de contexto y usar tool calling para consultar sistemas internos (pedidos, estado de cuenta) mediante la plantilla Tekken v15.
- Generacion de codigo en produccion: con tool calling y contexto largo, puede integrarse en pipelines de revision o generacion de parches C++20; las pruebas publicadas reportan 114,9 tok/s en decodificacion de codigo C++20.
- Analisis de documentos extensos: la ventana de 262K tokens permite resumir o consultar contratos, informes o bases de codigo completas; las pruebas de needle a 128K pasan con ~981 tok/s de prefill.
- Agentes multi-paso: la combinacion de tool calling, modo think y contexto largo permite orquestar tareas con varias llamadas a herramientas y razonamiento intermedio.
- Servicio de inferencia concurrente: con 8 streams simultaneos el modelo alcanza 284,9 tok/s agregados (37,6-41,7 tok/s por stream), adecuado para un backend compartido de baja concurrencia.
- Razonamiento matematico asistido: las pruebas de matematicas y tool turn alcanzan 125,8-129,7 tok/s con TTFT de 80 ms, util para asistentes de calculo o verificacion.
- Despliegue en infraestructura AMD ROCm: es una de las pocas rutas documentadas para ejecutar un MoE de 95B en 4x AMD Radeon PRO V620 (gfx1030) con 128 GiB de VRAM.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de rendimiento de inferencia (no benchmarks academicos como MMLU o HumanEval), obtenidas en `opengfx1030/radiance` con 4x AMD Radeon PRO V620 (gfx1030), 128 GiB de VRAM, limite de 180W y `p2p: "off"`:

| Carga de trabajo | Velocidad | Notas |
|---|---|---|
| Decodificacion en un flujo (matematicas / tool turn 2) | 125,8 - 129,7 tok/s | TTFT = 80 ms; salida exacta `97408265472` |
| Decodificacion en un flujo (codigo C++20) | 114,9 tok/s | TTFT = 80 ms |
| Prefill / decode frio a 4K (`RUBY-6402`) | 1.899 tok/s prefill / 111,7 tok/s decode | PASS |
| Prefill / decode frio a 16K (`EMERALD-8812`) | 1.787 tok/s prefill / 114,0 tok/s decode | PASS |
| Prefill / decode frio a 64K (`SAPPHIRE-3141`) | 1.380 tok/s prefill / 95,5 tok/s decode | PASS |
| Needle a 128K (`OBSIDIAN-4209`, 134K tokens) | ~981 tok/s (136,95 s) | PASS |
| Decodificacion concurrente de 4 streams | 214,8 tok/s agregados | 56,6 - 63,2 tok/s por stream |
| Decodificacion concurrente de 8 streams | 284,9 tok/s agregados | 37,6 - 41,7 tok/s por stream |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 55,68 GiB; con KV cache en fp8 y prefill de hasta 4.096 tokens en batch, la configuracion verificada usa 128 GiB de VRAM repartidos en 4 GPUs (`tp: 4`). No se documenta una estimacion para menos GPUs.
- GPU recomendadas: 4x AMD Radeon PRO V620 (gfx1030) de 32 GiB cada una, con ROCm; es la unica configuracion verificada en la model card.
- GPU consumer: no disponible; no se documenta ejecucion en GPUs consumer ni en NVIDIA.
- Opciones de despliegue: exclusivamente `opengfx1030/radiance` con soporte de arquitectura NemoChonk; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF ni safetensors en el repositorio.
- Latencia y throughput: TTFT de 80 ms en un flujo; 114,9-129,7 tok/s en decodificacion de un flujo; 284,9 tok/s agregados con 8 streams; prefill de 1.899 tok/s a 4K y ~981 tok/s en needle a 128K.
- Otros parametros de la configuracion verificada: `max-model-len: 262144`, `max-num-seqs: 8`, `max-num-batched-tokens: 4096`, `checkpoint-interval: 4096`, `prefix-cache-mib: 4096`, `tp-wire: wht6`, `tp-wire-min-kb: 1024`, `embedding-placement: vram`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-RAD (este) | 95B totales / 7B activos | 262.144 tokens | Radiance (`.rad`) | Mistral 5 Ecosystem Open Weight License | Hugging Face, requiere motor Radiance |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open Weight License | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas como otros MoE de ~100B.

## Limitaciones y advertencias

- Dependencia de motor: el modelo solo es ejecutable con `opengfx1030/radiance` con soporte de arquitectura NemoChonk; no hay pesos en safetensors ni GGUF para vLLM, llama.cpp, Ollama o TGI.
- Solo lenguaje: los tensores del codificador de vision y del adaptador vision-lenguaje fueron omitidos, por lo que no soporta entrada de imagenes.
- Idiomas no declarados: la model card no especifica que idiomas soporta el modelo.
- Licencia restrictiva: se rige por la Mistral 5 Ecosystem Open Weight License; deben revisarse las condiciones de uso comercial en `LICENSE.md` antes de desplegarlo en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad, tasas de alucinacion ni benchmarks academicos que permitan cuantificarlo.
- Sesgos: no hay informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el mantenimiento y la continuidad del proyecto no estan garantizados.
- Hardware verificado limitado: las unicas mediciones publicadas corresponden a 4x AMD Radeon PRO V620 (gfx1030) con 128 GiB de VRAM; no hay datos de rendimiento en otras configuraciones.
- Prefill a 128K: la prueba de needle a 128K tarda 136,95 s, lo que puede ser un cuello de botella en cargas con contextos muy largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Crispyginger/NemoChonk-Nano-95B-A7B-Preview-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Radiance: https://github.com/opengfx1030/radiance
- Licencia (referenciada en el repo): `LICENSE.md` en el repositorio Hugging Face
