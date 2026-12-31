# aptp/Qwen4-35B-A3B-FITQ2-3bpw-ninfer-R9700

## Resumen

Qwen4-35B-A3B-FITQ2-3bpw-ninfer-R9700 es una cuantizacion de 3 bits (aproximadamente 3,0 bits por peso, con expertos entre 1,75 y 4,5 bits) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario aptp. El modelo esta disenado especificamente para ejecutarse en la GPU AMD Radeon AI PRO R9700 mediante una bifurcacion propia del motor de inferencia (NInfer AMD fork), con el objetivo declarado de maximizar el rendimiento con muchos agentes de programacion en paralelo sobre una sola tarjeta.

La relevancia de esta publicacion radica en que combina una cuantizacion agresiva de los expertos con un motor y unos ajustes optimizados conjuntamente para una tarjeta concreta: el autor reporta 16 agentes simultaneos con 184K tokens de contexto cada uno, todo en VRAM, y una velocidad agregada de 1.248 tok/s en la configuracion de 16 agentes. Segun las mediciones del autor, la calidad de la cuantizacion se situa al nivel de una version de 8 bits (perplejidad 2,012 frente a 2,014 en 162K tokens de codigo y documentacion).

El modelo es solo de texto (sin vision) y su uso practico depende del motor NInfer, no de librerias de inferencia genericas como llama.cpp o vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4-35B-A3B; se infiere transformer con mezcla de expertos por el sufijo A3B, no confirmado en la informacion) |
| Parametros totales | no disponible (35B indicados en el nombre del modelo) |
| Parametros activos | no disponible (3B indicados en el nombre del modelo) |
| Longitud de contexto | 184.320 tokens por configuracion por defecto; hasta 1.048.576 tokens configurables; 2,9 millones de tokens compartidos en VRAM |
| Tipos de cuantizacion | FITQ2: 3 bits por experto de media (rango 1,75 a 4,5 bits); tabla n-grama int8; KV cache tq-k4-v3; estado GDN en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .ninfer (formato propietario del motor NInfer); directorio fitq para los expertos; tabla n-grama int8 |
| Tamano del repositorio | 36,8 GB |
| Biblioteca de inferencia | ninfer |
| Hardware objetivo | Radeon AI PRO R9700, Linux, ROCm 10.1 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Qwen4-35B-A3B (tipo de atencion, composicion exacta de capas, datos de entrenamiento, uso de RLHF o DPO). El nombre sugiere una arquitectura de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, pero esto no se confirma en la model card.

La publicacion se centra en la cuantizacion y el motor de inferencia. La cuantizacion FITQ2 asigna mas bits a los expertos mas relevantes para codigo y trabajo de agentes, con un rango de 1,75 a 4,5 bits y una media de 3 bits por experto. El motor NInfer incluye: decodificacion especulativa con MTP y 4 tokens de borrador, una tabla n-grama (Engram) de 20 GB en RAM o SSD, un pool compartido de KV cache en VRAM, un nivel de contexto en RAM del sistema (system RAM tier) que permite ampliar el contexto por agente, y chunked prefill de 8192 tokens con activacion a8 y prefill-block-score en bf16. El servidor expone una API compatible con OpenAI.

## Capacidades

- Generacion de texto en modo chat completions con API compatible OpenAI.
- Codigo y tareas agenticas: el autor reporta resultados en un benchmark de 76 tareas agenticas largas, con rendimiento igual o ligeramente superior a otras cuantizaciones de Qwen4.
- Soporte de multiples agentes en paralelo: hasta 16 agentes concurrentes con contextos independientes.
- Contexto largo por agente: 184K tokens por defecto, ampliable a 512K con nivel de RAM del sistema, y hasta 1.048.576 tokens como maximo configurable.
- Decodificacion especulativa (MTP) para aumentar el throughput.
- Multilingue: no disponible en la informacion.
- Vision: no disponible; el autor indica explicitamente que es solo texto.
- Herramientas y function calling: la model card no lo menciona de forma explicita, aunque el caso de uso declarado (agentes de programacion) sugiere uso con herramientas.

## Casos de uso

- Enjambre de agentes de programacion en una sola GPU: el modelo esta afinado para ejecutar hasta 16 agentes simultaneos con 184K tokens de contexto cada uno en una Radeon AI PRO R9700, con 1.248 tok/s agregados en la configuracion de 16 agentes. Es adecuado para pipelines tipo multi-agente de edicion de codigo donde cada agente mantiene una conversacion larga y comparten la misma tarjeta.
- Asistente de refactorizacion de repositorios grandes: con contextos de hasta 184K tokens (o 512K con nivel de RAM), el modelo puede cargar varios ficheros o un modulo completo de una base de codigo y proponer cambios coherentes.
- Generacion de tests y documentacion a partir de codigo existente: el autor mide la calidad en 35 ficheros de codigo y documentacion, lo que indica ajuste a ese dominio de entrada.
- Servidor local de chat completions: el motor `ninfer-serve` expone `/v1/chat/completions`, por lo que puede integrarse como backend de aplicaciones existentes que hablan la API de OpenAI.
- Evaluacion de cuantizaciones en entornos de investigacion con AMD: util para comparar calidad (perplejidad, divergencia KL) y velocidad de cuantizaciones de 3 bits frente a 8 bits en la misma GPU.
- Procesado de ventanas de contexto muy largas con offload a RAM del sistema: mediante `--kv-ram-capacity` y `--ttm.pages_limit` el modelo puede atender conversaciones de hasta 512K tokens por agente cuando la VRAM compartida (2,9 millones de tokens) no basta.
- Punto de partida para portar el formato FITQ y el motor NInfer a otras tarjetas AMD: la publicacion documenta el procedimiento de compilacion completo (ROCm 10.1, CMake, Ninja).

## Benchmarks y rendimiento

Calidad (medida sobre 35 ficheros de codigo y documentacion, 162K tokens; menor es mejor):

| Pesos | Perplejidad | Mean NLL |
|---|---:|---:|
| Esta cuantizacion, expertos de 3 bits | 2,012 | 0,699 |
| GGUF de 8 bits (Q8_0), llama.cpp | 2,014 | 0,700 |

Divergencia KL frente al GGUF de 8 bits (con tabla n-grama de 16 bits, mismas 35 entradas):

| Metrica | Valor |
|---|---:|
| KL divergencia media por token | 0,033 |
| KL divergencia mediana | 0,0009 |
| 90 % de tokens por debajo de | 0,094 |
| 99 % de tokens por debajo de | 0,40 |
| Mismo token mas probable | 95,5 % |

Velocidad de generacion en turnos reales de agentes de codigo, una R9700 a 210 W:

| Agentes simultaneos | Tokens por agente (tok/s) | Agregado (tok/s) |
|---:|---:|---:|
| 1 | 247 | 247 |
| 2 | 201 | 403 |
| 4 | 150 | 598 |
| 8 | 110 | 879 |
| 12 | 89 | 1.067 |
| 16 | 78 | 1.248 |

Tiempo hasta el primer token al anadir un resultado de herramienta a una conversacion de 72K tokens:

| Tokens nuevos | Time to first token |
|---:|---:|
| 94 | 53 ms |
| 244 | 82 ms |
| 544 | 120 ms |
| 1.044 | 187 ms |

El autor indica ademas que, en su benchmark de 76 tareas agenticas largas, el resultado fue similar o ligeramente mejor que otras cuantizaciones de Qwen4 probadas, sin publicar la tabla detallada.

## Requisitos de hardware

- GPU: Radeon AI PRO R9700 (requisito indicado por el autor). ROCm 10.1, Ubuntu 26.04 (entorno de prueba).
- RAM del sistema: aproximadamente 23 GB libres recomendados (3 GB para el motor y 20 GB para la tabla n-grama en RAM). Sin `--ngram-ram-capacity`, la tabla se lee del SSD y solo son necesarios 3 GB, con generacion mas lenta.
- VRAM: no se indica una cifra explicita de VRAM; el autor indica que 16 agentes con 184K tokens cada uno caben en la VRAM de la R9700 con el pool compartido de 2,9 millones de tokens.
- Contexto extendido: con 64 GB de RAM del hosts, 16 agentes de hasta 512K tokens mediante `--max-context 524288 --kv-ram-capacity 36096 --kv-idle-timeout 0`, mas el parametro de kernel `ttm.pages_limit=10485760`.
- Librerias y sistemas: vLLM, llama.cpp u Ollama no se mencionan como soportados; el modelo usa el formato `.ninfer` y requiere el fork `ninfer-amd-r9700`.
- Latencia y throughput: 53 a 187 ms de TTFT segun tokens nuevos; 247 tok/s con un agente, 78 tok/s por agente y 1.248 tok/s agregados con 16 agentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta cuantizacion (FITQ2, 3 bits) | 35B A3B (segun nombre) | 184K por defecto, hasta 1.048.576 | Perplejidad 2,012 en 162K tokens | Apache 2.0 | Solo Radeon AI PRO R9700 con motor NInfer |
| Qwen/Qwen4-35B-A3B (base) | 35B A3B (segun nombre) | no disponible | no disponible | Apache 2.0 (la model card hereda la del base) | Hugging Face, librerias de inferencia genericas |
| GGUF Q8_0 de la misma base, llama.cpp | 35B A3B (segun nombre) | no disponible | Perplejidad 2,014 en 162K tokens | Apache 2.0 | llama.cpp (no verificado) |

## Limitaciones y advertencias

- Solo texto: el autor indica explicitamente que el modelo no tiene vision.
- Dependencia total del motor: los ficheros y los numeros publicados requieren el fork NInfer AMD, la Radeon AI PRO R9700, Linux y ROCm 10.1. No hay soporte mencionado para vLLM, llama.cpp, Ollama ni TGI.
- Cuantizacion agresiva: 3 bits de media en los expertos, con rango 1,75 a 4,5 bits. Aunque la perplejidad se acerca a la de 8 bits, la divergencia KL del 1 % de tokens supera 0,40, lo que implica colas de error apreciables en casos concretos.
- Idiomas soportados: no disponible, por lo que no se puede garantizar el comportamiento multilingue.
- Sesgos y alucinaciones: no hay informacion especifica en la model card; el riesgo de alucinacion no esta medido de forma independiente.
- Requisitos de sistema del host: alrededor de 23 GB de RAM libre recomendados, ajuste de permisos de GPU (`render`, `video`) y, para contexto extendido, cambiar el limite de RAM del driver TTM por kernel (`ttm.pages_limit`).
- Licencia Apache 2.0: permite uso comercial segun la propia licencia, sin restricciones adicionales indicadas por el autor.
- Coste de contexto extendido: el nivel de RAM del sistema serializa parcialmente los agentes cuando el contexto total supera la cache compartida en VRAM (2,9 millones de tokens), lo que reduce el paralelismo efectivo.
- Popularidad baja: 19 descargas y 1 like en el momento de la consulta; la validacion por terceros es limitada.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/aptp/Qwen4-35B-A3B-FITQ2-3bpw-ninfer-R9700
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia NInfer AMD fork: https://github.com/a-ptp/ninfer-amd-r9700
- Repositorio de ROCm de AMD (usado en la instalacion): https://stable.repo.amd.com/rocm/gpg/packages.gpg
