# local-inference-lab/Inkling-2-Mini-FLARE

## Resumen

Inkling 2 Mini FLARE es un paquete de inferencia empaquetado y firmado para el runtime Flare, preparado a partir del modelo base `thinkingmachines/Inkling-2-Mini` (revision `ed40e7da625f594fc9c4990f5f66be24873c22d7`). No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion optimizada de pesos y kernels CUDA compilados que permite servir el modelo multimodal (texto e imagen) sobre hardware NVIDIA DGX Spark con arquitectura GB10/SM121. Lo publica `local-inference-lab` bajo licencia Apache 2.0.

El paquete esta disenado exclusivamente para el runtime Flare, escrito en Rust y desarrollado por NVIDIA, que carga pesos preparados y grafos de ejecucion CUDA capturados sin Python ni compilacion en tiempo de ejecucion. Esto implica que el formato no es compatible con Transformers, vLLM, SGLang ni llama.cpp: es un artefacto de despliegue cerrado a ese runtime y a esa plataforma de hardware concreta.

La relevancia actual reside en que demuestra un flujo de despliegue de modelos multimodales de contexto muy largo (hasta 1.048.576 tokens por peticion) en un unico equipo local con memoria unificada de 121 GiB, con decodificacion especulativa DSpark y una API compatible con OpenAI. El repositorio pesa 20,5 GB e incluye el paquete `gb10` de 19,08 GiB distribuido en 30 ficheros de carga de hasta 3,0 GiB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision); vision tower de 23 capas en BF16; detalles del backbone de texto no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M) por peticion |
| Tipos de cuantizacion | Pesos preparados con formatos NVFP4 y MXFP8 (segun tags); KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete propietario de Flare (pesos preparados + kernels CUDA compilados + grafos de ejecucion capturados + metadatos firmados); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, un modelo multimodal de tipo image-text-to-text. La informacion disponible no detalla la arquitectura interna del backbone de lenguaje (numero de capas, dimension oculta, mecanismo de atencion), pero si confirma que incorpora una torre de vision de 23 capas en BF16 capaz de procesar hasta 4 imagenes concurrentes. El paquete FLARE no anade entrenamiento: redistribuye los pesos del modelo base en formatos NVFP4 y MXFP8 optimizados para los tensor cores de la arquitectura GB10/SM121.

La innovacion tecnica principal del paquete es el uso del runtime Flare: kernels CUDA precompilados, grafos de ejecucion capturados y verificacion de firmas del publicador antes de cargar. Ademas incorpora decodificacion especulativa DSpark con hasta 7 tokens de borrador (`mtp-draft-tokens 7`), lo que eleva la tasa de aceptacion y el throughput en decodificacion. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de texto e imagen (hasta 4 imagenes concurrentes).
- Procesamiento de contexto muy largo: hasta 1.048.576 tokens por peticion, adecuado para documentos extensos o bases de codigo completas.
- Decodificacion especulativa DSpark con hasta 7 tokens de borrador, que acelera la generacion.
- Servicio mediante API compatible con OpenAI en la ruta `/v1`, bajo el nombre de modelo `inkling-2-mini`.
- Concurrencia configurable (hasta `--max-concurrency 16` en el ejemplo de lanzamiento).
- Capacidades de codigo y razonamiento de multiples pasos demostradas en la prueba de coding largo (Tetris PS4) citada en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking explicito: no disponible (la model card no menciona etiquetas think).

## Casos de uso

- Asistencia sobre documentacion extensa: con 1M tokens de contexto, el modelo puede ingerir manuales tecnicos, contratos o expedientes completos en una sola peticion y responder preguntas cruzadas sin trocear el material.
- Analisis de imagenes tecnicas: la torre de vision de 23 capas y el soporte de hasta 4 imagenes concurrentes permiten procesar capturas de pantalla, diagramas o fotografias junto a instrucciones textuales en tareas de soporte o documentacion.
- Generacion de codigo en local: la prueba de coding largo (48.117 tokens de razonamiento y 11.883 de codigo a 78,80 tok/s) indica que el modelo puede abordar tareas de programacion de varios pasos en un equipo DGX Spark sin salir a la nube.
- Despliegue de API interna compatible con OpenAI: al exponer `/v1` con el nombre `inkling-2-mini`, se puede integrar como backend en herramientas que ya hablan el protocolo OpenAI (clientes, orquestadores de agentes, frameworks de evaluacion) sin adaptadores.
- Procesamiento por lotes con concurrencia moderada: con `--max-concurrency 16` y 4,29M tokens de KV cache FP8 en vivo, es viable atender varias conversaciones simultaneas en un solo equipo; medido a `c=8` alcanza 125,5 tok/s agregados.
- Prototipado de agentes con contexto largo: la combinacion de contexto de 1M tokens, decodificacion especulativa y API compatible permite construir agentes que mantengan historiales extensos y trazas de herramientas en memoria sin resumir.
- Investigacion en entornos air-gapped: la verificacion de firmas y la ausencia de dependencias Python facilitan desplegar el modelo en redes aisladas con garantias de integridad del paquete.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de precision (MMLU, HumanEval, GSM8K, etc.) y afirma explicitamente que no se ha ejecutado una evaluacion exhaustiva de exactitud sobre este nucleo preparado. Si se publican mediciones de rendimiento de inferencia en un unico DGX Spark GB10 (TP1, reserve 8G, 4,29M tokens KV FP8, `mtp-draft-tokens 7`):

| Escenario | Metrica | Valor |
|---|---|---|
| Decodificacion mono-flujo (`c=1`, 512 tok) | Throughput | 55,9 tok/s |
| Decodificacion mono-flujo (`c=1`, 512 tok) | TTFT | 135,7 ms |
| Prefill en frio (8.707 tokens, chunks de 8.192) | Throughput | 4.321 tok/s |
| Prefill en frio (8.707 tokens, chunks de 8.192) | TTFT | 2,02 s |
| Decodificacion concurrente `c=4` (256 tok/flujo) | Agregado | 78,7 tok/s |
| Decodificacion concurrente `c=8` (256 tok/flujo) | Agregado | 125,5 tok/s |
| Coding largo Tetris PS4 (60K tokens) | Global | 60,45 tok/s |
| Coding largo Tetris PS4 (razonamiento) | 48.117 tokens | 57,15 tok/s |
| Coding largo Tetris PS4 (codigo) | 11.883 tokens | 78,80 tok/s |
| Coding largo Tetris PS4 | Tokens/paso medio | 5,08 |
| Coding largo Tetris PS4 | Pico | 131,04 tok/s |

## Requisitos de hardware

- Plataforma soportada: un unico NVIDIA DGX Spark con arquitectura GB10/SM121, Linux ARM64 (`aarch64`) y 121 GiB de memoria unificada. Es la unica revision publicada (`gb10`).
- VRAM / memoria: el paquete `gb10` ocupa 19,08 GiB en disco (30 ficheros de carga de hasta 3,0 GiB). Con `reserve = 8G` y `C=16`, la KV cache FP8 en vivo alcanza 4.292.608 tokens (83,6 GiB).
- GPU recomendadas: DGX Spark (GB10/SM121). No hay soporte declarado para A100, H100 ni RTX 4090; los kernels estan compilados para SM121.
- Cabe en GPU de consumo: no disponible; el paquete esta atado a la plataforma GB10.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare-inference`, instalable desde `https://ppa.local-inference-lab.ai`), mediante `flare download` y `flare run`. No es compatible con vLLM, llama.cpp, Ollama, TGI, SGLang ni Transformers.
- Latencia y throughput: medidos en un unico Spark; 55,9 tok/s en decodificacion mono-flujo con TTFT de 135,7 ms, y 125,5 tok/s agregados con `c=8`. El prefill en frio de 8.707 tokens tarda 2,02 s (4.321 tok/s).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros modelos comparables ni resultados de precision que permitan una comparacion rigurosa. Como referencia estructural, este paquete se diferencia de las distribuciones convencionales del mismo modelo base en que no es portable: solo funciona sobre Flare y hardware GB10, mientras que las versiones en safetensors o GGUF del modelo base `thinkingmachines/Inkling-2-Mini` podrian cargarse en otros runtimes, aunque con menor optimizacion para esa plataforma.

## Limitaciones y advertencias

- Formato no portable: los pesos preparados, kernels y grafos capturados solo los carga el runtime Flare; no se pueden convertir ni usar en vLLM, llama.cpp, Ollama, TGI, SGLang o Transformers.
- Dependencia de hardware concreto: la revision `gb10` esta compilada para SM121/GB10 (DGX Spark, Linux ARM64). No hay garantia de funcionamiento en otras GPU NVIDIA.
- Ausencia de evaluacion de exactitud: la model card afirma que no se ha ejecutado una evaluacion exhaustiva de precision sobre este nucleo preparado, por lo que el rendimiento cualitativo del modelo base no esta validado en este paquete.
- Idiomas soportados no documentados: no se puede confirmar cobertura multilingue ni calidad por idioma.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, debe asumirse y mitigarse con verificacion externa en produccion.
- Sesgos: no documentados.
- Uso comercial: la licencia Apache 2.0 del repositorio lo permite, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` y del runtime Flare, que pueden tener terminos propios.
- Verificacion de firmas: el runtime exige firmas del publicador; alterar el paquete o los metadatos impedira la carga.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia (2026-12-03), por lo que no hay historial de uso en produccion.
- Concurrencia y memoria: la KV cache FP8 de 4,29M tokens depende de `reserve = 8G` y `C=16`; configuraciones con mayor concurrencia reduciran el contexto efectivo disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/Inkling-2-Mini-FLARE
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base referenciada: `ed40e7da625f594fc9c4990f5f66be24873c22d7`
- Configuracion de plataforma `gb10`: https://huggingface.co/local-inference-lab/Inkling-2-Mini-FLARE/blob/gb10/README.md
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Repositorio del paquete de instalacion: https://ppa.local-inference-lab.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
