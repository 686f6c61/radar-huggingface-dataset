# loom-draft/Hcompany-Holo-3.1-35B-A3B-loom

## Resumen

Holo-3.1-35B-A3B-loom es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por el proyecto loom-port a partir del checkpoint GGUF sin modificar `Hcompany/Holo-3.1-35B-A3B-GGUF` en cuantizacion Q4_K_M. No es un modelo nuevo ni un fine-tune: es un artefacto de runtime que permite ejecutar el modelo base de Hcompany sobre GPUs AMD Strix Halo mediante el motor hrx-loom, con una API compatible con OpenAI (`/v1/chat/completions`).

El interes practico esta en el rendimiento frente a llama.cpp ROCm en el mismo hardware: segun las mediciones del autor, Loom alcanza 78,0 tok/s en decodificacion con prompt corto (+9 % frente al mejor llama.cpp) y hasta 1707,4 tok/s en prefill de 8k tokens (+19 %), con un limite de 40.960 tokens de contexto por peticion y una sola peticion concurrente. Es un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de loom-port, y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servirlo.

El modelo base es un MoE de 35B parametros totales y 3B activos, con capacidad de entrada de imagen en el upstream, aunque Loom no soporta actualmente la entrada de imagenes. La licencia del paquete es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (segun el identificador 35B-A3B del modelo base; detalles de arquitectura no disponibles) |
| Parametros totales | 35B (segun el identificador del modelo base) |
| Parametros activos | 3B (segun el identificador del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`.loom` + `model.json`) generado desde GGUF Q4_K_M |
| Tamano del repo | 0,1 GB |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Pipeline | image-text-to-text (etiqueta de Hugging Face; Loom no soporta entrada de imagen) |
| Modelo base | Hcompany/Holo-3.1-35B-A3B-GGUF |

## Arquitectura y entrenamiento

El paquete no aporta informacion sobre el entrenamiento del modelo base: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo unico deducible del identificador es que el modelo base es un Mixture of Experts de 35B parametros totales con 3B activos, lo que explica que un checkpoint Q4_K_M pueda servirse en un equipo Strix Halo a velocidades de decodificacion de decenas de tokens por segundo.

La innovacion del paquete es de runtime, no de modelo: loom-port genera programas `.loom` especificos para el checkpoint GGUF sin modificar los pesos, y `loom-serve` los ejecuta sobre ROCm con opciones como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). No hay decodificacion especulativa disponible: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo exacto. El paquete se genero con loom-port commit `85a695125d`, compilado contra ROCm/hrx-system `cffb8e5e85`.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con salida maxima de 4.096 tokens.
- Tool calling / function calling: no determinado en la model card del paquete.
- Razonamiento / modo thinking: no determinado.
- Razonamiento multi-paso y agentes: no determinado.
- Multilingue: no disponible (idiomas no declarados).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en un equipo Strix Halo: el modelo responde a peticiones de chat con hasta 40.960 tokens de contexto, adecuado para uso personal o de desarrollo sin depender de la nube.
- Procesamiento de documentos largos en local: el prefill de 1.219,9 tok/s a 32k tokens permite ingerir documentos extensos (informes, contratos, codigo) y hacer preguntas sobre ellos en un solo equipo.
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar un cliente existente cambiando solo la URL base, util para validar integraciones antes de pasar a produccion.
- Evaluacion de motores de inferencia en AMD: el paquete sirve como banco de pruebas para comparar Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts.
- Generacion de codigo asistida en local: un MoE de 3B activos con 40k de contexto es manejable para autocompletado y explicacion de fragmentos de codigo en un entorno de desarrollo sin GPU dedicada de datacenter.
- Resumen y extraccion de informacion de textos largos: con 40k de contexto y prefill rapido, se pueden resumir articulos o transcripciones por lotes en un unico equipo.
- Chat de atencion tecnica interna: la ventana de contexto permite mantener conversaciones largas con historial completo sin truncar, aunque la concurrencia de 1 peticion limita el uso a un usuario o a una cola secuencial.

## Benchmarks y rendimiento

Rendimiento medido por el autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D08, limite de 85 W) frente a llama.cpp ROCm `llamacpp-rocm/b1412`, mismo GGUF y mismas prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 78,0 | +9 % |
| Decodificacion tok/s, contexto 2k | 75,3 | +7 % |
| Decodificacion tok/s, contexto 32k | no medido | — |
| Prefill tok/s, documento 1k | 1442,7 | +11 % |
| Prefill tok/s, documento 2k | 1656,2 | +20 % |
| Prefill tok/s, documento 8k | 1707,4 | +19 % |
| Prefill tok/s, documento 16k | 1483,6 | +13 % |
| Prefill tok/s, documento 32k | 1219,9 | +6 % |
| 4 streams, decodificacion agregada | no medido | — |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; margen dentro de +-3 % considerado empate. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint es Q4_K_M de un MoE de 35B, y las mediciones se hicieron en un equipo AMD Strix Halo con memoria unificada, no en GPU discreta.
- GPU recomendadas: AMD Strix Halo (unica plataforma validada en la model card); no hay datos para A100, H100 ni RTX 4090.
- GPU de consumo: no hay datos de compatibilidad con GPUs consumer NVIDIA o AMD discretas; el runtime depende de ROCm y del backend hrx-loom.
- Despliegue: `loom-serve` (compilado desde loom-port commit `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o Lemonade (`lemonade pull loom-draft/Hcompany-Holo-3.1-35B-A3B-loom`), aunque la model card advierte que hrx-loom 0.3.0 y Lemonade publicados todavia no pueden servirlo.
- Latencia y throughput: 78,0 tok/s de decodificacion con prompt corto y 75,3 tok/s a 2k de contexto; prefill entre 1219,9 y 1707,4 tok/s segun longitud, a 85 W en Strix Halo.
- Concurrencia: 1 peticion simultanea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Holo-3.1-35B-A3B-loom (este paquete) | 35B totales / 3B activos | 40.960 tokens | 78,0 tok/s decodificacion, 1707,4 tok/s prefill (Strix Halo) | MIT | Paquete Loom en HF; runtime en borrador |
| Hcompany/Holo-3.1-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Referencia base; Loom reporta +6 % a +20 % sobre llama.cpp ROCm | no disponible | GGUF publico en HF |
| llama.cpp ROCm b1412 con el mismo GGUF | 35B totales / 3B activos | 65.536 tokens configurados (`-c 65536`) | Inferior a Loom entre un 6 % y un 20 % segun metrica | MIT (llama.cpp) | Ampliamente disponible |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir el paquete; hay que compilar `loom-serve` desde un commit concreto de loom-port.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin soporte de imagen: aunque el modelo upstream es image-text-to-text, Loom no admite entrada de imagenes.
- Concurrencia de 1 peticion: no apto para servir a multiples usuarios simultaneos sin encolar.
- Tool calling y modo de razonamiento sin determinar: no se puede asumir su funcionamiento en produccion.
- Idiomas no declarados: no hay informacion sobre cobertura multilingue.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni tasas de alucinacion del modelo base en esta informacion.
- Sesgos conocidos: no disponible.
- Licencia MIT declarada en el paquete; la licencia del modelo base Hcompany/Holo-3.1-35B-A3B-GGUF no se indica en la informacion disponible, por lo que conviene verificarla antes de uso comercial.
- Hardware validado limitado a AMD Strix Halo con ROCm; no hay datos para otras GPUs.
- La model card incluye un ejemplo de peticion con el identificador `Qwen/Qwen3.6-35B-A3B` y un directorio de salida `Qwen3.6-35B-A3B`, lo que sugiere nombres heredados de la plantilla y no coincide con el modelo real; hay que revisar el identificador antes de desplegar.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/Hcompany-Holo-3.1-35B-A3B-loom
- Modelo base GGUF: https://huggingface.co/Hcompany/Holo-3.1-35B-A3B-GGUF
- Repositorio de loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50563444121
