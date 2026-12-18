# loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom

## Resumen

ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF` (fichero `Qwen3.8-27B-Omnimerge-v6-Q4_K_M.gguf`). El autor del paquete es `loom-draft`, y el modelo base es un fine-tune de Qwen3.8 de 27.000 millones de parametros publicado por el usuario `ManniX-ITA`.

El paquete no contiene pesos nuevos ni un reentrenamiento: es un artefacto de despliegue que traduce el GGUF original a un runtime especifico para GPUs AMD, en concreto Strix Halo (APU con memoria unificada), bajo la pila ROCm/hrx-system. Su relevancia radica en que ofrece un camino de ejecucion alternativo a llama.cpp sobre hardware AMD, con mejoras medidas de hasta un 51 % en prefill y una paridad aproximada en decodificacion, ademas de exponer una API compatible con OpenAI.

El estado del artefacto es de borrador: el runtime publicado (`hrx-loom` 0.3.0) y Lemonade todavia no pueden servirlo, y las pruebas de correctitud (kernel_tests, golden, compare, kl) figuran sin evidencia. El repositorio ocupa 0,0 GB en el momento de la consulta, lo que sugiere que los artefactos pueden no estar completos o no haberse contabilizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8 de 27B; no se detalla en la informacion proporcionada) |
| Parametros totales | 27B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); paquete Loom con programas `.loom` y `model.json` |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | `/v1/chat/completions` compatible con OpenAI |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Qwen3.8-27B-Omnimerge-v6-MTP`. Por el nombre se infiere que deriva de Qwen3.8 de 27B y que incorpora "Omnimerge" (probablemente una fusion de modelos) y "MTP" (multi-token prediction, una cabeza de prediccion de multiples tokens), pero ninguno de estos extremos se detalla en la informacion proporcionada. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

El artefacto publicado es un paquete de runtime, no un modelo entrenado. `loom-port` (commit `c78994a957`) genera los programas `.loom` a partir del GGUF sin modificar, contra ROCm/hrx-system `4804a0259e` con backports de runtime. El paquete se sirve mediante `loom-serve` y se distribuye tambien a traves de Lemonade. El preset configura `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con concurrencia limitada a 1 peticion simultanea.
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento (reasoning effort): no determinado.
- Decodificacion especulativa: no aplicable (sin cabeza MTP en el GGUF ni drafter publicado).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada y salida de audio: no aplicable.
- Muestreo (sampling): no determinado.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en Strix Halo: el paquete permite servir un modelo de 27B cuantizado en Q4_K_M sobre una APU AMD con memoria unificada, con una ventana de 40.960 tokens por peticion y una API compatible con OpenAI, lo que simplifica la integracion con clientes existentes.
- Procesamiento de documentos largos en local: el prefill medido alcanza 386,1 tok/s con documentos de 32k tokens y 519,1 tok/s con documentos de 1k, por lo que es adecuado para resumir o extraer informacion de documentos extensos sin salir del equipo.
- Evaluacion de runtimes alternativos a llama.cpp en AMD: el paquete incluye un benchmark reproducible contra llama.cpp ROCm b1411 en el mismo runner, util para equipos que quieran comparar motores de inferencia sobre hardware ROCm.
- Prototipado de pipelines RAG: con 40.960 tokens de contexto y una API estandar, se puede conectar un generador de embeddings y un almacen vectorial para responder preguntas sobre corpus propios en un entorno local.
- Integracion con Lemonade: el comando `lemonade pull` permite desplegar el paquete en entornos gestionados por Lemonade, util para equipos que ya usan esa plataforma de servidores locales.
- Base para desarrollo de kernels y portabilidad: al ser un paquete generado automaticamente por `loom-port`, sirve como referencia para portar otros GGUF al formato Loom y para validar la pila hrx-system en nuevas revisiones.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D03) a 85 W, comparado con llama.cpp ROCm `llamacpp-rocm/b1411` usando el mismo GGUF, el mismo runner y los mismos prompts. Loom se sirve con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 13,3 | +2 % |
| Decode tok/s, contexto 2k | 13,1 | +2 % |
| Decode tok/s, contexto 32k | 10,9 | -4 % |
| Prefill tok/s, documento 1k | 519,1 | +51 % |
| Prefill tok/s, documento 2k | 531,1 | +50 % |
| Prefill tok/s, documento 8k | 497,9 | +40 % |
| Prefill tok/s, documento 16k | 458,3 | +33 % |
| Prefill tok/s, documento 32k | 386,1 | +21 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas metodologicas: no hay decodificacion especulativa en ninguno de los dos motores (sin cabeza MTP en el GGUF ni drafter publicado); los margenes dentro de +-3 % se consideran empate; la roofline no se calculo. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), con la pila ROCm/hrx-system. Las mediciones se realizaron en runners AMD DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un modelo de 27B, por lo que se espera un uso en torno a 16-20 GB de memoria, aunque no se confirma en la informacion proporcionada.
- GPU recomendadas: Strix Halo (unico hardware validado en la informacion disponible). No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en Strix Halo, que es una APU de consumo con memoria unificada; no hay datos para GPUs discretas de consumo.
- Despliegue: `loom-serve` (requiere compilar desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade (`lemonade pull loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom`). `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlo todavia.
- Latencia y throughput: 13,3 tok/s de decode en prompt corto, 10,9 tok/s a 32k de contexto y entre 386,1 y 531,1 tok/s de prefill segun la longitud del documento.
- Concurrencia: 1 peticion simultanea con el preset incluido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom | 27B (Q4_K_M) | 40.960 tokens (preset Loom) | 13,3 tok/s decode, 519,1 tok/s prefill (Strix Halo, 85 W) | MIT | Paquete Loom en borrador; runtime no publicado |
| ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF | 27B (Q4_K_M) | no disponible | Referencia de llama.cpp en el mismo runner | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm b1411 sobre el mismo GGUF | 27B (Q4_K_M) | 65.536 tokens (`-c 65536`) | Inferior en prefill (hasta -51 %) y paridad en decode | MIT (llama.cpp) | Disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con `loom-port` `c78994a957` contra ROCm/hrx-system `4804a0259e`; `hrx-loom` 0.3.0 publicado y Lemonade no pueden servirlos todavia y hay que compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay validacion publicada frente a la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento/thinking, reasoning effort y muestreo no estan determinados.
- Sin vision: Loom no soporta entrada de imagen, aunque el modelo upstream si la soporta.
- Concurrencia limitada a 1 peticion simultanea con el preset incluido.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Hardware restringido: solo se ha validado en AMD Strix Halo con ROCm; no hay datos para otras GPUs.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada.
- Licencia MIT: permite uso comercial, pero el modelo base y los componentes de la pila pueden tener condiciones adicionales no detalladas aqui.
- Repositorio de 0,0 GB: los metadatos indican tamano nulo, lo que puede indicar artefactos incompletos o no contabilizados.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/ManniX-ITA-Qwen3.8-27B-Omnimerge-v6-MTP-loom
- Modelo base GGUF: https://huggingface.co/ManniX-ITA/Qwen3.8-27B-Omnimerge-v6-MTP-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50163539900
