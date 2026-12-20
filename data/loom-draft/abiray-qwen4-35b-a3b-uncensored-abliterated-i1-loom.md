# loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom

## Resumen

Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `Qwen4-35B-A3B-Uncensored-i1-Q4_K_M.gguf`, publicado por el usuario `loom-draft` en Hugging Face. No es un modelo entrenado desde cero, sino una conversion de un GGUF ya existente a un formato nativo del runtime Loom de AMD, orientado a GPUs Strix Halo (APU de AMD con memoria unificada). El modelo subyacente es un Qwen4 de 35B de parametros totales con 3B activos, es decir, una arquitectura Mixture-of-Experts (MoE), en una variante "uncensored / abliterated" que ha sido modificada para reducir los rechazos del modelo original.

El interes de esta ficha es doble: por un lado documenta un modelo MoE de 35B con 3B activos cuantizado a Q4_K_M y con una ventana de contexto declarada de 40.960 tokens por peticion; por otro, documenta un runtime alternativo (Loom, sobre ROCm/hrx-system) que compite con llama.cpp en GPUs AMD Strix Halo, con resultados de decodificacion ligeramente superiores (+11 % a +17 %) pero de prefill muy inferiores (-84 % a -85 %). El paquete esta marcado como "draft runtime": no puede servirse con versiones publicadas de hrx-loom 0.3.0 ni con Lemonade sin compilar `loom-serve` desde un commit concreto de `loom-port`.

La licencia es MIT segun la model card, aunque conviene tener en cuenta que el modelo base es un derivado "abliterated" de un Qwen4 y que la procedencia exacta del checkpoint original no esta documentada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) derivada de Qwen4; detalles de capas, atencion y expertos no disponibles |
| Parametros totales | 35B (segun el identificador del modelo) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 40.960 tokens por peticion (declarado en la model card) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom distribuye el preset derivado de ese GGUF |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen (`Qwen4-35B-A3B-Uncensored-i1-Q4_K_M.gguf`); empaquetado como `.loom` + `model.json` para el runtime Loom |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | `/v1/chat/completions` compatible con OpenAI |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene, segun la model card) |
| Entrada/salida de audio | No aplica |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado (etiquetas think no verificadas) |
| Decodificacion especulativa | No aplica (sin cabecera MTP en el GGUF ni drafter publicado para este modelo) |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen4 de 35B de parametros totales con 3B activos, lo que implica una arquitectura Mixture-of-Experts en la que solo una fraccion de los parametros se ejecuta por token. La informacion disponible no detalla el numero de capas, la dimension del modelo, el numero de expertos ni el mecanismo de enrutamiento; tampoco se documenta la atencion (si es atencion completa, sliding window o hibrida) ni el tipo de normalizacion. El contexto declarado por el runtime es de 40.960 tokens por peticion, cifra que probablemente refleja la ventana efectiva configurada en el preset y no necesariamente el maximo entrenado.

No hay informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de datos ni si hubo fases de RLHF, DPO o similar. La variante "uncensored-abliterated" indica que el checkpoint ha sido modificado mediante tecnicas de abliteration (intervencion sobre direcciones de activacion para suprimir comportamientos de rechazo), pero no se documenta el metodo exacto, el conjunto de datos usado para calcular las direcciones ni el impacto medido en capacidades. El paquete Loom en si no anade entrenamiento: es una reempaquetado del GGUF original con kernels generados por `loom-port` (sin LLM en el bucle) y un preset de ejecucion para GPUs AMD Strix Halo.

## Capacidades

- Generacion de texto autoregresiva sobre un modelo MoE de 35B totales y 3B activos, con contexto declarado de 40.960 tokens por peticion.
- Servidor HTTP compatible con la API OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Concurrencia limitada a 1 peticion simultanea en el preset publicado.
- Maximo de 4.096 tokens de salida por peticion segun el preset `max_tokens`.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado; no hay evidencia de etiquetas think en el paquete.
- Decodificacion especulativa: no aplica, no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo upstream si la tendria segun la model card.
- Audio: no aplica.
- Capacidades multilingues: no disponibles; no se especifican idiomas soportados.
- Muestreo: no determinado (no se documenta si el preset fija temperatura, top-p u otros parametros).

## Casos de uso

- Inferencia local en APUs AMD Strix Halo: el paquete esta pensado para ejecutarse en GPUs con memoria unificada mediante el runtime Loom sobre ROCm/hrx-system. Es util cuando se quiere correr un MoE de 35B (3B activos) en una maquina con memoria compartida y sin GPU dedicada de gran VRAM, siempre que se acepte la penalizacion de prefill del runtime.
- Servicio de chat de un solo usuario con contexto largo: el preset soporta 40.960 tokens por peticion, adecuado para asistentes personales que mantienen conversaciones largas o procesan documentos extensos. La limitacion a 1 peticion concurrente lo hace apto para uso individual, no para servidores multiusuario.
- Evaluacion comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm en el mismo hardware y con los mismos prompts, lo que lo convierte en un banco de pruebas reproducible para comparar motores de inferencia en Strix Halo (decodificacion +11 % a +17 %, prefill -84 % a -85 %).
- Generacion de texto en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion dentro de productos propietarios, siempre que se respeten las condiciones del modelo base (no documentadas en detalle).
- Experimentacion con modelos "abliterated": util para investigacion sobre comportamiento de rechazo, seguridad de modelos y efectos de la abliteration en capacidades, aunque sin benchmarks publicados que cuantifiquen el impacto.
- Prototipado de pipelines de agentes: aunque el tool calling no esta determinado, el endpoint compatible con OpenAI permite conectar el modelo a frameworks que esperan esa interfaz; conviene validar el soporte real de function calling antes de llevarlo a produccion.
- Razonamiento sobre documentos de hasta ~32k tokens: los benchmarks de prefill cubren documentos de 1k a 32k tokens, por lo que el modelo puede usarse para resumen o Q&A sobre textos largos, aceptando que el prefill es ~5-6 veces mas lento que en llama.cpp.

## Benchmarks y rendimiento

Los unicos datos de rendimiento disponibles son los del runtime Loom frente a llama.cpp ROCm b1412, medidos en AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, mismo runner y mismos prompts. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) publicados en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 60,2 | +11 % |
| Decode tok/s, contexto 2k | 59,0 | +11 % |
| Decode tok/s, contexto 32k | 58,1 | +17 % |
| Prefill tok/s, documento 1k | 171,3 | -84 % |
| Prefill tok/s, documento 2k | 170,4 | -84 % |
| Prefill tok/s, documento 8k | 169,3 | -85 % |
| Prefill tok/s, documento 16k | 168,1 | -85 % |
| Prefill tok/s, documento 32k | 167,2 | -85 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia segun la model card: valores medianos de 3 sesiones (4 muestras para decode_2k, 1 muestra para el resto); Loom con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como (Loom / max(ROCm, Vulkan) - 1) × 100 %; ruido de misma ejecucion ±3 %; medicion del 2026-12-19 en runner X2-LA05-S01-D03. El roofline no se calculo. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra explicita. Con 35B parametros en Q4_K_M (aproximadamente 4,5-5 bits por peso efectivos) el peso del modelo ronda los 20-22 GB, a lo que hay que sumar KV cache para hasta 40.960 tokens de contexto; en Strix Halo la memoria es unificada, por lo que el modelo comparte el pool de memoria del sistema.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun los benchmarks en AMD DevLab Dispatch Strix Halo a 85 W. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en el sentido de que Strix Halo es hardware de consumo profesional; no hay datos de ejecucion en RTX 4090 ni en GPUs NVIDIA.
- Opciones de despliegue: runtime Loom (`loom-serve` desde `hrx-loom[hf]==0.3.0` o, obligatoriamente para este paquete, `loom-serve` compilado desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), Lemonade (`lemonade pull loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom`), y `loom-fetch` para descargar el paquete. El GGUF original tambien podria servirse con llama.cpp ROCm, que es el baseline de la comparativa.
- Latencia y throughput: decode ~58-60 tok/s en Strix Halo a 85 W; prefill ~167-171 tok/s. La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU. El paquete esta marcado como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom (este) | 35B totales / 3B activos (MoE) | 40.960 tokens | Decode ~58-60 tok/s y prefill ~167-171 tok/s en Strix Halo (runtime Loom); sin benchmarks de calidad | MIT (segun model card) | Hugging Face, 150 descargas, 0 likes; runtime en estado draft |
| Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF (modelo base) | 35B totales / 3B activos (MoE) | no disponible | No disponible en la informacion proporcionada | no disponible | Hugging Face (referenciado como base_model) |
| llama.cpp ROCm b1412 sirviendo el mismo GGUF | 35B totales / 3B activos (MoE) | 65.536 tokens configurados (`-c 65536`) | Decode ~53-54 tok/s y prefill ~1.100-1.120 tok/s en Strix Halo (derivado de los margenes publicados) | MIT del paquete; licencia del GGUF no disponible | Disponible como runtime estable |

No se dispone de datos de otros modelos Qwen4, de otros MoE de tamano similar ni de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta marcado como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlo; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`. Esto lo hace inadecuado para produccion sin un proceso de build propio.
- Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card: no hay verificacion publicada de que las salidas coincidan con la referencia de llama.cpp.
- El prefill es entre un 84 % y un 85 % mas lento que llama.cpp ROCm en el mismo hardware, lo que penaliza cargas con prompts largos (RAG, resumen de documentos, contexto de 32k).
- Concurrencia limitada a 1 peticion simultanea y maximo de 4.096 tokens de salida por peticion en el preset publicado.
- Tool calling, razonamiento/thinking, esfuerzo de razonamiento y parametros de muestreo figuran como "no determinados": no se puede asumir su funcionamiento en produccion sin validacion previa.
- La entrada de imagen no esta soportada por Loom aunque el modelo upstream la tenga, segun la model card.
- El modelo es una variante "uncensored-abliterated": la abliteration suprime comportamientos de rechazo, lo que aumenta el riesgo de generar contenido danino o inapropiado y puede degradar capacidades no medidas. No hay benchmarks que cuantifiquen ese impacto.
- No hay informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base, por lo que no se pueden evaluar sesgos conocidos ni cobertura linguistica.
- La licencia MIT se declara para el paquete Loom, pero la licencia y condiciones del checkpoint GGUF original no estan documentadas en la informacion disponible; conviene verificarlas antes de uso comercial.
- Las mediciones se hicieron en un unico tipo de hardware (Strix Halo a 85 W) y con un numero reducido de muestras (1 muestra en la mayoria de filas), con ruido declarado de ±3 %; los runners varian entre sesiones.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks de calidad ni evaluaciones de fidelidad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/Abiray-Qwen4-35B-A3B-Uncensored-abliterated-i1-loom
- Modelo base (GGUF): https://huggingface.co/Abiray/Qwen4-35B-A3B-Uncensored-abliterated-i1-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor de inferencia): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch run 50519870170): https://github.com/loom-fun/loom-port/actions/runs/50519870170
- Fichero de metricas crudas: `info.json` dentro del repositorio del modelo en Hugging Face
