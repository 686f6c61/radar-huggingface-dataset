# johnlockejrr/Qwen4-35B-A3B-Ora-loom

## Resumen

Qwen4-35B-A3B-Ora-loom es un paquete de inferencia (no un modelo de pesos en si mismo) publicado por el usuario johnlockejrr que permite servir el modelo Qwen4-35B-A3B de Qwen, en su cuantizacion de 3,5 bits por peso de Ora Computing, sobre GPU AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) mediante el runtime Loom de ROCm. El repositorio contiene los kernels en Loom IR y los programas de comando, mientras que los pesos se descargan aparte desde el repositorio GGUF del mismo autor.

El modelo base es un Mixture of Experts de 35.000 millones de parametros totales con 3.000 millones activos (A3B), arquitectura hibrida de 40 capas con 30 capas gated delta-net recurrentes y 10 de atencion QSA, 256 expertos enrutados con top-8 mas un experto compartido, y una ventana de contexto de 1.048.576 tokens. El programa anade soporte para los formatos mixtos de expertos enrutados de Ora (IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S), decodificacion especulativa con dos drafters (MTP y DFlash2) y un servidor compatible con la API de OpenAI para entrada de texto e imagen.

Su relevancia practica es que demuestra que un MoE de 35B puede servirse en hardware consumer de gama alta con memoria unificada (64-128 GB) a velocidades competitivas con llama.cpp, con mejoras de entre 1,4x y 2,6x en decodificacion y prefill segun las mediciones del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 40 capas (30 gated delta-net recurrentes + 10 atencion QSA), 256 expertos enrutados top-8 mas experto compartido, hyper-connections y embeddings por capa |
| Parametros totales | 35B (segun nombre del modelo y modelo base Qwen/Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 3,5 bpw de Ora Computing: expertos enrutados en IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S (formato por capa, gate y up pueden diferir); tensores densos en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (pesos en repositorio separado johnlockejrr/Qwen4-35B-A3B-Ora-GGUF); el paquete Loom incluye kernels y programas, no pesos |

## Arquitectura y entrenamiento

La arquitectura del modelo base combina capas recurrentes gated delta-net (30 de 40) con capas de atencion QSA (10 de 40), lo que reduce el coste de atencion en contextos largos frente a un transformer denso. El componente MoE tiene 256 expertos enrutados con seleccion top-8 mas un experto compartido siempre activo. El paquete anade hyper-connections y embeddings por capa.

El repositorio no documenta datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO), ya que se trata de un paquete de inferencia sobre un modelo preentrenado por Qwen. La innovacion tecnica del paquete es doble: por un lado, kernels de decodificacion y prefill ancho para cada uno de los formatos de cuantizacion mixta de Ora (IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S) con despacho por capa; por otro, decodificacion especulativa con dos drafters (capa MTP y DFlash2) a profundidad 7, configurada en model.json. El autor indica que el coste de un paso especulativo (unos 50 ms para unos 4,5 tokens) se reparte entre los kernels de verificacion y drafting, no entre los expertos.

## Capacidades

- Generacion de texto con razonamiento activable o desactivable (modo thinking on/off).
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text).
- Razonamiento multi-paso y cadenas aritmeticas.
- Seguimiento de estado en conversaciones largas.
- Contexto de hasta 1.048.576 tokens.
- Servidor compatible con la API de OpenAI (endpoint /v1/chat/completions).
- Decodificacion especulativa con dos drafters para acelerar la generacion.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agentes: no documentadas en la informacion disponible.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Servicio local de chat multimodal en estacion de trabajo: el paquete expone un servidor OpenAI-style en 127.0.0.1:8212 que acepta texto e imagen, adecuado para prototipos y uso personal en una maquina con Ryzen AI Max+ 395 y 64-128 GB de memoria unificada.
- Analisis de documentos largos: con 1M de tokens de contexto, permite cargar libros tecnicos, codigos o expedientes completos y hacer preguntas sobre ellos; el prefill medido a 256k tokens es de 84,8 s, viable para tareas por lotes.
- Razonamiento estructurado y extraccion de datos: la decodificacion alcanza 235,7 tok/s en salida estructurada con thinking off, lo que lo hace apto para generar JSON, tablas o registros normalizados a alta velocidad.
- Generacion de codigo asistida: con 181,8 tok/s en salida de codigo (thinking off) y 99,0% en la categoria de razonamiento del suite Sparkbench, es util para autocompletado y refactorizacion en entornos de desarrollo locales.
- Evaluacion de modelos y benchmarking: el paquete incluye suites de tests de kernels (motif, expert, compose, wide prefill, decode) y scripts de benchmark HTTP, util para investigadores que quieran medir rendimiento de MoE cuantizados en ROCm.
- Despliegue en hardware AMD sin CUDA: para equipos con GPU AMD Strix Halo, es una alternativa a llama.cpp en ROCm que ofrece mayor throughput en prefill (hasta 3.206 tok/s a 8k) y decodificacion (85-88 tok/s en texto general).
- Investigacion sobre decodificacion especulativa: el codigo y la configuracion de los drafters MTP y DFlash2 sirven como referencia para estudiar aceptacion de tokens y coste por paso en MoE cuantizados.

## Benchmarks y rendimiento

Rendimiento de decodificacion y prefill (Ryzen AI Max+ 395, Radeon 8060S gfx1151, 128 GB, greedy, 512 tokens nuevos):

| Metrica | llama.cpp b12966 | llama.cpp + MTP | Loom (este repo) |
|---|---|---|---|
| Decode | 53,8 tok/s | 61-62 tok/s | 85-88 tok/s |
| Prefill ~550 tokens | 1.351 tok/s | 923 tok/s | 1.639 tok/s |
| Prefill ~2k tokens | 1.324 tok/s | 1.177 tok/s | 2.667 tok/s |
| Prefill ~8k tokens | 1.219 tok/s | 1.415 tok/s | 3.206 tok/s |

Decodificacion por tipo de salida (Sparkbench, T=0,7, 400 tokens):

| Tipo de salida | 1 stream | 2 streams (agregado) | 4 streams (agregado) |
|---|---|---|---|
| Estructurada (thinking off) | 235,7 tok/s | 243,8 | 394,0 |
| Codigo (thinking off) | 181,8 | 176,4 | 245,9 |
| Prosa (thinking off) | 96,6 | 129,1 | 193,0 |
| Prosa (thinking on, 1024 tokens) | 83,5 | 116,4 | 171,4 |

Prefill y tiempo hasta el primer token (una peticion):

| Prompt | Prefill | TTFT |
|---|---|---|
| 4k | 4.211 tok/s | 1,40 s |
| 16k | 3.394 tok/s | 5,26 s |
| 64k | 3.225 tok/s | 20,7 s |
| 128k | 3.190 tok/s | 41,5 s |
| 256k | 3.108 tok/s | 84,8 s |

Calidad (Sparkbench, concurrencia 4, perfil por defecto, 96,3% global, IC 95% 95,2-97,2):

| Categoria | Aprobados | Puntuacion | IC 95% |
|---|---|---|---|
| QA | 144/150 | 96,0% | 91,5-98,2 |
| Razonamiento | 198/200 | 99,0% | 96,4-99,7 |
| Cadena aritmetica | 199/200 | 99,5% | 97,2-99,9 |
| Seguimiento de estado | 190/197 | 96,4% | 92,8-98,3 |
| GSM8K (Platinum) | 187/188 | 99,5% | 97,0-99,9 |
| MMLU-Pro | 253/290 | 87,2% | 82,9-90,6 |

El autor advierte de que seguimiento de estado y MMLU-Pro estuvieron parcialmente limitados por presupuesto, que no hay ejecucion del mismo suite sobre el modelo BF16 original (por lo que no es una cifra de retencion) y que Ora reporta 99,7% de retencion de precision para sus archivos originales de 3,5 bpw. Frente a llama.cpp con el GGUF original de Ora (greedy, seis prompts de 100 tokens), 2 de 6 salidas son identicas y 4 divergen a mitad; el autor atribuye la divergencia a cambios de token casi empatados por los tensores densos Q8_0 y la numerica de verificacion especulativa, sin aislarlo con comparacion de logprobs.

## Requisitos de hardware

- Memoria: el autor solo probo en una maquina de 128 GB; la tarjeta del paquete estima 64 GB suficientes para el modelo.
- GPU: AMD Strix Halo (Ryzen AI Max+ 395, Radeon 8060S, gfx1151). No se documenta soporte para NVIDIA ni otras GPUs AMD.
- Memoria del pool KV: con --pool_backing=fixed se reserva memoria al arranque para el pool KV completo de 1M de contexto.
- Software: hrx-loom 0.3.0 y ROCm.
- Despliegue: loom-serve con --device=amdgpu://?completion_spin_ns=4294967295 y --pool_backing=fixed; descarga de pesos con loom-fetch. llama.cpp (b12966 con ROCm, -ngl 99, -fa 1) se usa como referencia comparativa con el mismo GGUF.
- Latencia y throughput: decodificacion de 85-88 tok/s en texto general, hasta 235,7 tok/s en salida estructurada; TTFT de 1,40 s a 4k tokens y 84,8 s a 256k tokens.
- Consumer GPU: cabe en equipos con memoria unificada de 64 GB o mas del ecosistema Strix Halo; no se documenta compatibilidad con GPUs consumer discretas de NVIDIA o AMD de menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Ora-loom | 35B totales / 3B activos | 1.048.576 | Apache-2.0 | Paquete Loom para Strix Halo; pesos GGUF separados |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.048.576 | Apache-2.0 (segun este paquete) | Repositorio de Qwen |
| Qwen4-35B-A3B-Ora-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 (segun este paquete) | GGUF de Ora Computing, ejecutable con llama.cpp |

La comparativa se limita a variantes del mismo modelo base; no hay en la informacion disponible datos de modelos de otros fabricantes con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- El repositorio no contiene pesos: el tamano del repo es 0,0 GB y los pesos se descargan con loom-fetch desde otro repositorio.
- Solo se ha probado en una maquina con Ryzen AI Max+ 395 y 128 GB; la estimacion de 64 GB suficientes no esta verificada por el autor.
- No hay soporte documentado para GPUs NVIDIA ni para otras arquitecturas AMD distintas de gfx1151.
- loom-serve no tiene autenticacion: debe escucharse en 127.0.0.1 o colocar un proxy delante.
- La primera peticion es lenta porque carga los pesos.
- El objetivo de 250-300 tok/s de decodificacion solo se alcanza en salida muy estructurada; en prosa y codigo de un solo stream se queda en 85-180 tok/s.
- No se pudo obtener perfil por kernel porque rocprofv3 no ve los kernels de Loom.
- Las divergencias frente a llama.cpp (4 de 6 prompts) no se han aislado con comparacion de logprobs; el autor no descarta cambios de token casi empatados por la cuantizacion Q8_0 de tensores densos y la numerica especulativa.
- Los tests de kernels requieren fixtures generados por scripts no publicados (make_*_fixtures.py), lo que impide reproducirlos sin trabajo adicional.
- Las cifras de calidad de Sparkbench no son una medida de retencion frente al modelo BF16 original.
- Sesgos conocidos, riesgo de alucinacion e idiomas soportados: no documentados en la informacion disponible.
- Uso comercial: la licencia declarada es Apache-2.0, sin restricciones adicionales documentadas en el paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-loom
- Pesos GGUF: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Ora-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Documentacion de Loom: https://rocm.github.io/hrx-system/loom
