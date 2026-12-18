# aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP2

## Resumen

`aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP2` es un paquete de inferencia precompilado para el runtime Hyperflare (`flare`) de NVIDIA, derivado del checkpoint `local-inference-lab/Qwen4-35B-A3B-NVFP4`. No es un modelo entrenado desde cero ni un fine-tune clasico: es un "core" empaquetado con pesos y artefactos de ejecucion optimizados especificamente para el hardware NVIDIA GB10 (`sm_121`), la plataforma que integra el sistema DGX Spark. El paquete esta configurado en paralelismo de tensores TP=2, es decir, dos rangos de ejecucion que reparten el modelo entre dos dispositivos o nodos.

El modelo base es un Qwen4 de 35B de parametros totales con arquitectura MoE y aproximadamente 3B de parametros activos por token (segun la nomenclatura A3B). El paquete declara una longitud de contexto de 1.048.576 tokens, chunk de prefill de 4.096 tokens, hasta 32 peticiones concurrentes y decodificacion especulativa con anchos de 1 a 6. El payload ocupa 44,8 GiB distribuidos en 93 blobs, y el repositorio completo pesa 48,2 GB.

Su relevancia es operativa: permite desplegar un modelo de razonamiento de 35B en cuantizacion NVFP4 (FP4 nativo de las GPU Blackwell) sobre DGX Spark sin tener que compilar ni calibrar el runtime, con verificacion de firma Ed25519 del publicador antes de descargar los blobs de pesos. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun la nomenclatura del checkpoint base Qwen4-35B-A3B |
| Parametros totales | 35B (aproximado, segun el identificador del checkpoint) |
| Parametros activos | ~3B por token (aproximado, segun el identificador A3B) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (formato FP4 de NVIDIA Blackwell); no se detallan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Blobs propietarios del runtime Hyperflare (`flare`), 93 payloads, 44,8 GiB; no se distribuye en safetensors ni GGUF |
| Hardware objetivo | NVIDIA GB10 (`sm_121`), rama `gb10` |
| Paralelismo | Tensor parallel TP=2 (2 rangos) |
| Chunk de prefill | 4.096 tokens |
| Concurrencia maxima | 32 peticiones |
| Decodificacion especulativa | Anchos 1, 2, 3, 4, 5 y 6 |
| Publicador | `aliasocracy`, huella de clave `dc259b77079e483dca2e23214648330e383bfa25c159d0c57763b3189f4b52b2` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al checkpoint `local-inference-lab/Qwen4-35B-A3B-NVFP4`, un modelo de la familia Qwen4 con diseno de mezcla de expertos: 35B de parametros totales de los cuales se activan aproximadamente 3B por token. Este patron reduce el coste computacional por token frente a un modelo denso del mismo tamano, a cambio de requerir memoria para todos los expertos. El checkpoint base ya viene cuantizado en NVFP4, el formato de coma flotante de 4 bits introducido en la generacion Blackwell de NVIDIA, que combina escalas por bloque para mantener precision util con un factor de compresion cercano a 4x respecto a FP16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF, DPO u otras tecnicas de alineacion. Tampoco se documenta en la model card si el checkpoint original emplea atencion lineal, atencion hibrida o algun mecanismo de atencion dispersa para sostener el contexto de 1.048.576 tokens; ese dato no esta disponible.

La innovacion principal de este paquete concreto no esta en el modelo sino en el empaquetado: Hyperflare genera un "core" especifico para `sm_121` con kernels precompilados, plan de ejecucion TP=2, tamanos de chunk de prefill ajustados y perfiles de decodificacion especulativa con seis anchos distintos. El runtime valida la firma Ed25519 del publicador antes de descargar los blobs de pesos, lo que anade una capa de integridad en la cadena de suministro del modelo.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens, adecuada para documentos extensos, repositorios de codigo completos o historiales largos de conversacion.
- Razonamiento y resolucion de problemas en varios pasos, potenciado por la arquitectura MoE con ~3B de parametros activos por token.
- Generacion y comprension de codigo, si se hereda del checkpoint Qwen4-35B-A3B base; la model card no detalla capacidades especificas por tarea.
- Decodificacion especulativa configurable con anchos de 1 a 6, que acelera la generacion cuando el modelo acepta tokens candidatos.
- Servicio concurrente de hasta 32 peticiones simultaneas con chunk de prefill de 4.096 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede cargar un repositorio de codigo mediano en una sola pasada y responder preguntas de arquitectura, dependencias o localizacion de bugs sin trocear el contenido.
- Asistentes de documentacion tecnica: indexar manuales, RFCs y especificaciones extensas para responder consultas con citas al texto original, aprovechando el contexto largo y la concurrencia de 32 peticiones para servir a varios usuarios.
- Despliegue en DGX Spark para entornos de desarrollo locales: el paquete esta optimizado para GB10 (`sm_121`) y TP=2, de modo que un equipo con dos dispositivos GB10 puede ejecutar el modelo con `flare run` sin compilar kernels ni calibrar cuantizacion.
- Procesamiento por lotes de documentos largos: resumen, extraccion de entidades y clasificacion sobre contratos, informes o expedientes que superan ampliamente los 100.000 tokens, con prefill en chunks de 4.096 tokens para controlar el pico de memoria.
- Generacion de codigo asistida en IDE o pipeline interno: si el checkpoint base mantiene las capacidades de codigo de la familia Qwen, el modelo puede integrarse como backend de autocompletado o generacion de tests servido por Hyperflare con decodificacion especulativa.
- Razonamiento multi-paso en tareas de analisis: la combinacion de MoE con ~3B activos y especulacion de hasta ancho 6 permite cadenas de razonamiento largas con menor coste por token que un modelo denso de 35B.
- Evaluacion comparativa de cuantizacion NVFP4: util para investigadores que quieran medir la perdida de calidad de FP4 frente a FP16/BF16 sobre el mismo checkpoint, usando el paquete como referencia reproducible en hardware Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput medidos.

## Requisitos de hardware

- Hardware objetivo declarado: NVIDIA GB10 (`sm_121`), rama `gb10`, con tensor parallel TP=2 sobre dos rangos. El caso de uso previsto es NVIDIA DGX Spark.
- Tamano del payload: 44,8 GiB en 93 blobs; el repositorio completo ocupa 48,2 GB. La memoria necesaria para pesos debe cubrir ese payload repartido entre los dos rangos de TP=2, mas las estructuras de KV cache para el contexto configurado.
- Contexto de 1.048.576 tokens: la KV cache a esa longitud es el factor dominante de memoria; no se proporcionan cifras de memoria por token de contexto, por lo que no se puede estimar el consumo real a contexto maximo.
- GPU consumer: no disponible. El paquete esta compilado para `sm_121` (GB10) y no se declara compatibilidad con RTX 4090, RTX 5090 u otras arquitecturas; los blobs de Hyperflare son especificos de la rama `gb10`.
- Opciones de despliegue: exclusivamente el runtime Hyperflare (`flare`), mediante `flare run aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP2 --hosts <PEER_HOST>`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no es safetensors ni GGUF.
- Latencia y throughput: no disponibles. La configuracion incluye decodificacion especulativa con anchos de 1 a 6 y concurrencia maxima de 32 peticiones, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| `aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP2` | 35B totales, ~3B activos | 1.048.576 | NVFP4 | Apache 2.0 | Blobs Hyperflare, solo GB10 `sm_121` | Repo Hugging Face, 0 descargas |
| `local-inference-lab/Qwen4-35B-A3B-NVFP4` (modelo base) | 35B totales, ~3B activos | no disponible en esta ficha | NVFP4 | Apache 2.0 (heredada) | Checkpoint base del que deriva este paquete | Repo Hugging Face referenciado |
| Modelos MoE de ~30-40B de la familia Qwen (generaciones anteriores) | ~30B totales, ~3B activos | hasta 32.768 en versiones previas | BF16, FP8, GGUF, AWQ | Apache 2.0 en la mayoria de variantes | safetensors, GGUF | Amplia disponibilidad |

La comparativa con modelos de la misma categoria queda limitada porque la informacion proporcionada no incluye datos de rendimiento del checkpoint base ni de alternativas. Lo diferencial de este paquete frente al checkpoint base es el empaquetado para GB10 con TP=2 y la verificacion de firma; frente a otras variantes cuantizadas, la restriccion es que solo funciona en hardware Blackwell `sm_121` a traves de Hyperflare.

## Limitaciones y advertencias

- Dependencia total del runtime Hyperflare y del hardware GB10 (`sm_121`): los pesos no estan en safetensors ni GGUF, por lo que no se pueden cargar en vLLM, llama.cpp, Ollama ni TGI sin reconvertir desde el checkpoint base.
- El paquete esta configurado para TP=2; ejecutarlo con otro numero de rangos o en un solo dispositivo no esta documentado.
- La cuantizacion NVFP4 de 4 bits introduce perdida de precision frente a BF16/FP16; no se publican evaluaciones que cuantifiquen esa degradacion.
- El contexto declarado de 1.048.576 tokens no viene acompanado de cifras de memoria de KV cache ni de rendimiento a esa longitud; en la practica el contexto util dependera de la memoria disponible en los dos rangos.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; no hay evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se puede confirmar el soporte multilingue del checkpoint base a partir de esta ficha.
- La licencia Apache 2.0 permite uso comercial, pero el autor del paquete no ofrece garantias sobre el checkpoint base ni sobre el cumplimiento de licencias de terceros en los datos de entrenamiento.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-18 con un segundo de diferencia; se trata de un artefacto recien publicado y sin validacion comunitaria.
- La verificacion Ed25519 protege la integridad de los blobs descargados, pero no valida la calidad ni la seguridad del modelo en si.
- No se documenta el pipeline de la tarea (`pipeline: no disponible`), por lo que no se puede confirmar si el checkpoint esta orientado a generacion de texto, chat u otra modalidad.

## Enlaces

- Repositorio del paquete: https://huggingface.co/aliasocracy/Qwen4-35B-A3B-NVFP4-Flare-GB10-TP2
- Checkpoint base: https://huggingface.co/local-inference-lab/Qwen4-35B-A3B-NVFP4
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
