# loom-draft/OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom

## Resumen

OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `OBLITERATUS/Inkling-2-Mini-OBLITERATED` (concretamente la variante `Inkling-2-Mini-OBLITERATED-v2e-IQ4_NL.gguf`). No es un modelo nuevo: es una portabilidad del modelo base a la pila de ejecución Loom de ROCm/hrx-system, orientada a GPUs AMD Strix Halo.

El repositorio lo publica el usuario `loom-draft` bajo licencia MIT, con 77 descargas y sin likes en el momento de la consulta. Su interes practico radica en que permite servir el modelo con `loom-serve` o mediante Lemonade con una API compatible con OpenAI (`/v1/chat/completions`), y en que el autor publica mediciones de throughput frente a llama.cpp ROCm en hardware Strix Halo.

Es importante senalar que se trata de un runtime en estado de borrador (*draft*): los programas se generaron con una revision concreta de `loom-port` y no pueden servirse con la version publicada de hrx-loom 0.3.0 ni con Lemonade sin recompilar `loom-serve`. Los datos de arquitectura, parametros, entrenamiento e idiomas del modelo subyacente no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | IQ4_NL (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `model.json` |
| Modelo base | OBLITERATUS/Inkling-2-Mini-OBLITERATED |
| Tamano del repositorio | 0,0 GB (segun metadatos de Hugging Face) |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo upstream si la tiene) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo subyacente (tipo de transformer, numero de capas, dimensiones, atencion, etc.), ni sobre el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO. La tarjeta del paquete no documenta ninguno de estos extremos.

Lo que si documenta la tarjeta es el proceso de generacion del paquete: los programas `.loom` se produjeron con `loom-port` (commit `85a695125d`), construido contra ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime propios, y sin ningun LLM en el bucle de generacion. El checkpoint GGUF de origen no fue modificado. El paquete expone un preset de inferencia con pooling de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que es la configuracion usada en las mediciones de rendimiento. No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con capacidad de procesar documentos largos (se miden prefills de hasta 32k tokens).
- Salida maxima de 4.096 tokens por peticion segun el preset.
- Tool calling: estado no determinado en la tarjeta.
- Razonamiento / modo thinking: estado no determinado en la tarjeta.
- Esfuerzo de razonamiento configurable: estado no determinado.
- Muestreo (sampling): estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplica.
- Concurrencia: 1 peticion concurrente (el benchmark de 4 streams se realizo con ambos motores cargados y 4 peticiones en paralelo, pero la tarjeta declara 1 peticion concurrente en el preset).

## Casos de uso

- Servicio de chat local en GPUs AMD Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y se sirve con `loom-serve` exponiendo `/v1/chat/completions`, lo que permite integrarlo como backend local de asistentes conversacionales en equipos con GPU AMD sin depender de CUDA.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto y un throughput de prefill medido de 64,4 tok/s a 32k tokens, es viable resumir o extraer informacion de documentos extensos en un entorno de escritorio con GPU integrada.
- Evaluacion de la pila Loom frente a llama.cpp: el repositorio incluye un benchmark reproducible (mismo GGUF, mismo runner, mismos prompts) que sirve para comparar motores de inferencia en ROCm y decidir que runtime desplegar en produccion.
- Prototipado de aplicaciones con API OpenAI-compatible: al aceptar el esquema de OpenAI, se puede apuntar un cliente existente a `http://127.0.0.1:8080/v1` cambiando solo la URL base y el nombre de modelo.
- Despliegue en entornos con restricciones de licencia permisivas: la licencia MIT del paquete facilita su redistribucion e integracion en productos propietarios, siempre que se respete la licencia del modelo base.
- Investigacion sobre portabilidad de GGUF a runtimes alternativos: el flujo `loom-port` + `loom-fetch` documentado permite reproducir el empaquetado de otros checkpoints GGUF y estudiar el rendimiento de kernels generados frente a implementaciones de referencia.

## Benchmarks y rendimiento

El autor publica mediciones de throughput del paquete Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1412`) en runners AMD DevLab Dispatch Strix Halo a 85 W de limite de potencia, con el mismo GGUF y los mismos prompts. Valores medianos de 3 sesiones:

| Metrica | Loom (tok/s) | Margen vs mejor llama.cpp |
|---|---|---|
| Decode, prompt corto | 59,1 | +34 % |
| Decode, contexto 2k | 49,3 | +32 % |
| Decode, contexto 32k | 27,5 | +22 % |
| Prefill, documento 1k | 467,1 | -38 % |
| Prefill, documento 2k | 362,4 | -53 % |
| Prefill, documento 8k | 231,5 | -69 % |
| Prefill, documento 16k | 132,8 | -80 % |
| Prefill, documento 32k | 64,4 | -89 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia relevantes: Loom se sirve con espera activa y el preset del paquete; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto de compilacion, sin barrido de ajuste en ninguno de los dos motores. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. La medicion se realizo el 2026-12-20 en un runner X2-LA05-S01-D07. El roofline no se calculo.

Las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la tarjeta, por lo que la fidelidad numerica de los kernels generados frente a la implementacion de referencia de llama.cpp no esta verificada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El checkpoint esta cuantizado en IQ4_NL, pero no se indica el numero de parametros del modelo base, por lo que no se puede estimar la huella de memoria.
- GPU objetivo declarada: AMD Strix Halo (APU con memoria unificada), con mediciones a 85 W de limite de potencia.
- Compatibilidad con GPU consumer NVIDIA: no documentada; la pila Loom se construye contra ROCm/hrx-system, por lo que el despliegue es especifico de AMD.
- Opciones de despliegue: `loom-serve` (requiere compilar desde el commit `85a695125d` de `loom-port` con Bazel, ya que hrx-loom 0.3.0 publicado no sirve estos programas) y Lemonade (`lemonade pull loom-draft/OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom`), con la misma salvedad de version.
- Latencia y throughput: ver la tabla de benchmarks; decode de 59,1 tok/s con prompt corto y 27,5 tok/s a 32k de contexto en Strix Halo a 85 W.
- Concurrencia: 1 peticion concurrente en el preset; el benchmark de 4 streams no tiene valor registrado.

## Comparativa con modelos similares

No se dispone de datos de parametros, contexto ni rendimiento de modelos comparables en la informacion proporcionada. La unica comparacion disponible es a nivel de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo | Mismo GGUF IQ4_NL | Mismo GGUF IQ4_NL |
| Decode, prompt corto | 59,1 tok/s | ~44 tok/s (inferido del margen +34 %) |
| Decode, 32k contexto | 27,5 tok/s | ~22,5 tok/s (inferido del margen +22 %) |
| Prefill, 32k | 64,4 tok/s | ~586 tok/s (inferido del margen -89 %) |
| Estado | Runtime en borrador, requiere compilacion | Version estable publicada |
| API | `/v1/chat/completions` | Servidor OpenAI-compatible |

Los valores de llama.cpp son inferidos a partir de los margenes publicados y no aparecen de forma explicita en la tarjeta.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de `loom-port` y no pueden servirse con hrx-loom 0.3.0 publicado ni con Lemonade sin recompilar `loom-serve` desde el commit indicado.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", de modo que no hay verificacion publicada de que la salida coincida con la implementacion de referencia.
- Prefill notablemente mas lento que llama.cpp: entre un 38 % y un 89 % por debajo segun el tamano del documento, lo que penaliza cargas con prompts largos.
- Concurrencia limitada a 1 peticion en el preset; no hay medicion publicada de throughput agregado con 4 streams.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo upstream si la tiene.
- Tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en produccion sin probarlo.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo.
- Restriccion de hardware: la pila Loom se construye contra ROCm/hrx-system y las mediciones son en Strix Halo; no hay datos de funcionamiento en NVIDIA u otras GPU.
- Datos del modelo base ausentes: no se conocen parametros, arquitectura, idiomas ni sesgos del modelo subyacente, lo que impide evaluar riesgos de alucinacion o sesgo con datos concretos.
- Licencia MIT del paquete, pero conviene verificar la licencia del modelo base `OBLITERATUS/Inkling-2-Mini-OBLITERATED` antes de un uso comercial, ya que la informacion proporcionada no la detalla.
- Tamano de repositorio reportado como 0,0 GB en los metadatos de Hugging Face, lo que sugiere que los pesos no estan alojados en este repositorio o que el calculo de metadatos no es fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/OBLITERATUS-Inkling-2-Mini-OBLITERATED-loom
- Modelo base: https://huggingface.co/OBLITERATUS/Inkling-2-Mini-OBLITERATED
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50617407924): https://github.com/loom-fun/loom-port/actions/runs/50617407924
