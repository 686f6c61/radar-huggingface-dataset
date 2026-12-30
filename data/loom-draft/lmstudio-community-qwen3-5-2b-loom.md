# loom-draft/lmstudio-community-Qwen3.5-2B-loom

## Resumen

Qwen3.5-2B (Q4_K_M) for AMD Loom es un paquete de ejecucion para la plataforma Loom sobre GPUs AMD (interfaz ROCm/hrx-system) que empaqueta el checkpoint GGUF no modificado `lmstudio-community/Qwen3.5-2B-GGUF` en formato Q4_K_M. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` de forma automatizada, sin un modelo de lenguaje en el bucle de generacion. El resultado son programas `.loom` y una ficha `model.json`, no un modelo nuevo: los pesos y la arquitectura subyacentes son los del Qwen3.5-2B de Qwen.

Su relevancia es de infraestructura, no de modelado: demuestra que un GGUF de 2 mil millones de parametros puede servirse con el runtime Loom en un AMD Strix Halo a 85 W con un rendimiento entre un 1 % y un 49 % superior a llama.cpp ROCm en las metricas medidas por el autor (por ejemplo, 141,6 tok/s de decodificacion en prompt corto y 6706 tok/s de prefill con documento de 1k). Es un paquete en estado de borrador: requiere una revision concreta de `hrx-loom` y no puede servirse con las versiones publicadas de hrx-loom 0.3.0 ni con Lemonade todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del modelo base Qwen3.5-2B; el paquete no documenta la arquitectura) |
| Parametros totales | ~2B segun la denominacion del checkpoint base (cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (en el runtime Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base); paquete `.loom` con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el proceso de entrenamiento, los datos utilizados, ni sobre tecnicas como RLHF, DPO o alineamiento del modelo Qwen3.5-2B en la documentacion proporcionada. El paquete Loom no reentrena ni modifica los pesos: encapsula el GGUF Q4_K_M y genera kernels y artefactos de ejecucion para el runtime de Loom sobre ROCm.

La unica innovacion tecnica documentada pertenece al runtime, no al modelo: el servidor de Loom expone una API compatible con OpenAI (`/v1/chat/completions`), permite espera activa de completaciones en GPU (`completion_spin_ns=4294967295`) y pool de memoria fija (`--pool_backing=fixed`), y admite configuracion de contexto de 65k en llama.cpp o de 40.960 tokens por peticion en Loom. La decodificacion especulativa se marca como no aplicable porque el GGUF no incluye cabeza MTP ni hay drafter publicado para este modelo concreto.

## Capacidades

- Generacion de texto conversacional mediante una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion (hasta 65.536 tokens en llama.cpp con la configuracion de referencia).
- Limite de salida de 4.096 tokens (preset `max_tokens`).
- Concurrencia: 1 peticion simultanea.
- Capacidad de tool calling: no determinada.
- Capacidad de razonamiento / modo thinking: no determinada.
- Esfuerzo de razonamiento: no aplicable en este runtime.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tendria, segun la model card).
- Entrada/salida de audio: no aplicable.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Prototipado de inferencia LLM sobre AMD Strix Halo: este paquete permite levantar un servidor local con un GGUF Q4_K_M de 2B y exponer una API compatible con OpenAI en `127.0.0.1:8080`, util para validar el rendimiento de Loom frente a llama.cpp ROCm.
- Asistente de chat local en APU de bajo consumo: con 141,6 tok/s de decodificacion a 85 W, el modelo puede sostener conversaciones interactivas multi-turno sin GPU discreta.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, permite resumir o pregunta-respuesta sobre documentos de decenas de miles de tokens, con un prefill medido de 6.706 tok/s en documentos de 1k y 4.346 tok/s en 32k.
- Evaluacion comparativa de motores de inferencia: la model card documenta metricas reproducibles (mediana de 6 sesiones, condiciones de llama.cpp `-ngl 99 -cram 0 -c 65536 -np 1`), lo que sirve para benchmarking interno de runtimes.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede sustituir a un cliente OpenAI en scripts existentes con un simple cambio de endpoint y de nombre de modelo (`Qwen/Qwen3.5-2B`).
- Despliegue experimental con Lemonade: la model card propone `lemonade pull loom-draft/lmstudio-community-Qwen3.5-2B-loom`, aunque advierte que la version publicada de Lemonade todavia no sirve estos programas.

## Benchmarks y rendimiento

Rendimiento de inferencia (no son benchmarks academicos) frente a llama.cpp ROCm b1422, medido en AMD DevLab Dispatch con Strix Halo a 85 W el 2026-12-30:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 141,6 | +8 % |
| Decode tok/s, contexto 2k | 135,2 | +3 % |
| Decode tok/s, contexto 32k | 107,8 | +1 % |
| Prefill tok/s, documento 1k | 6706,0 | +41 % |
| Prefill tok/s, documento 2k | 6540,6 | +47 % |
| Prefill tok/s, documento 8k | 6500,6 | +49 % |
| Prefill tok/s, documento 16k | 5421,6 | +33 % |
| Prefill tok/s, documento 32k | 4346,0 | +19 % |
| 4 hilos en paralelo, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de ~2B, pero el autor no publica la huella de memoria.
- GPU medidas: AMD Strix Halo (runner DevLab Dispatch X2-LA03-S04-D08, Linux, limite de 85 W).
- Compatibilidad con GPU de consumo: el paquete esta orientado a AMD Strix Halo con ROCm; no se documenta soporte para otras GPUs, NVIDIA ni Apple Silicon.
- Opciones de despliegue: `loom-serve` (build desde el commit `85a695125d` de loom-port) o Lemonade (con la advertencia de que la version publicada aun no sirve estos programas). El GGUF base puede servirse alternativamente con llama.cpp ROCm, que fue la referencia de comparacion.
- Latencia y throughput: decodificacion de 107,8 a 141,6 tok/s segun contexto; prefill de 4346 a 6706 tok/s segun longitud de documento.
- Concurrencia soportada: 1 peticion simultanea.
- La model card no computa techo de roofline ("Roofline: not computed").

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B (Q4_K_M) for AMD Loom | ~2B | 40.960 tokens por peticion | MIT | Paquete `.loom`; requiere build especifico de `loom-serve` | Especializado en Loom/ROCm sobre Strix Halo |
| lmstudio-community/Qwen3.5-2B-GGUF | ~2B | no disponible | no disponible | Hugging Face GGUF | Mismo checkpoint base, sin empaquetado Loom |
| llama.cpp ROCm (motor, no modelo) | no aplica | 65.536 tokens en la configuracion medida | no disponible | Abierto | Referencia frente a la que se mide Loom; pierde entre 1 % y 49 % en las metricas del autor |
| Otros modelos de 2B comparables | no disponible | no disponible | no disponible | no disponible | No hay datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Paquete en estado de borrador: los programas provienen de loom-port `85a695125d` y no pueden servirse con hrx-loom 0.3.0 ni con Lemonade publicados; hay que construir `loom-serve` desde ese commit.
- No hay evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia"; no se ha verificado la equivalencia numerica frente a la implementacion de referencia.
- Capacidades del modelo sin determinar: tool calling, razonamiento y muestreo aparecen como "not determined".
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream la tendria.
- Concurrencia limitada a una peticion simultanea.
- Sin decodificacion especulativa disponible para este modelo (no hay drafter ni cabeza MTP).
- No se publican sesgos conocidos ni tasas de alucinacion; no hay datos de idiomas soportados.
- Licencia MIT, permisiva para uso comercial, pero la disponibilidad practica depende de un runtime no publicado.
- Rendimiento medido en un unico tipo de dispositivo (Strix Halo, 85 W) y con ruido de medicion de +-3 %; los runners varian entre sesiones.
- El repositorio ocupa 0,0 GB segun la ficha de Hugging Face, aunque el aviso de borrador y la ausencia de likes/descargas indican que es un artefacto experimental, no un paquete listo para produccion.

## Enlaces

- https://huggingface.co/loom-draft/lmstudio-community-Qwen3.5-2B-loom
- https://huggingface.co/lmstudio-community/Qwen3.5-2B-GGUF
- https://github.com/ROCm/hrx-system
- https://github.com/loom-fun/loom-port
- https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- https://github.com/loom-fun/loom-port/actions/runs/52693362039
- https://loom-fun.github.io/loom-dev/
- https://lemonade-server.ai/docs/guide/install/
