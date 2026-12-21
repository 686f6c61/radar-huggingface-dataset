# loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom

## Resumen

AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom es un paquete de inferencia en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el autor loom-draft a partir del checkpoint GGUF sin modificar AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF, en cuantizacion Q8_0. No se trata de un modelo nuevo ni de un reentrenamiento: es un port de empaquetado que traduce un GGUF ya existente a los programas nativos del runtime Loom, orientado a hardware AMD (ROCm/hrx-system) y, segun la model card, optimizado para APU Strix Halo.

El paquete se genera con la herramienta loom-port (commit `85a695125d`) sin intervencion de un LLM en el bucle, y declara soporte de una API compatible con OpenAI (`/v1/chat/completions`) servida mediante `loom-serve` o Lemonade. Su relevancia es acotada: interesa a quien quiera ejecutar este checkpoint concreto sobre GPUs AMD con el runtime Loom y comparar su rendimiento frente a llama.cpp ROCm, no como modelo generalista nuevo.

El repositorio tiene un tamano de 0,0 GB, 293 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia MIT. La model card advierte explicitamente de que se trata de un runtime en borrador: las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas y es necesario compilar `loom-serve` desde el mismo commit de loom-port.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del checkpoint GGUF base; no se detalla en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); llama.cpp de referencia configurado con `-c 65536` |
| Tipos de cuantizacion | Q8_0 (unico checkpoint referenciado: `FLUX-3-Image-Klein-pup-Uncensored-Q8_0.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen, empaquetado como programas `.loom` + `model.json` para el runtime Loom |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Dispositivo objetivo | AMD (amdgpu via ROCm/hrx-system); benchmarks en Strix Halo a 85 W |
| Backend de API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo subyacente: la model card del paquete Loom no describe capas, atencion, tipo de transformer ni datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Todo lo que se sabe es que el checkpoint de origen es un GGUF cuantizado en Q8_0 publicado por AtomicChat bajo el nombre FLUX-3-Image-Klein-pup-Uncensored, y que el paquete Loom lo consume sin modificar ("unmodified GGUF checkpoint").

La innovacion tecnica del repositorio no esta en el modelo sino en el runtime: loom-port genera programas `.loom` especificos para el grafo del checkpoint, y `loom-serve` los ejecuta sobre ROCm/hrx-system con dos opciones destacadas en la guia de arranque: `completion_spin_ns=4294967295`, que activa espera activa (spin) de las finalizaciones de GPU consumiendo CPU mientras hay trabajo en vuelo, y `--pool_backing=fixed`, que reserva de antemano el pool de memoria del preset en lugar de crecer de forma elastica. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa queda marcada como no aplicable en las mediciones.

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`), con peticiones de tipo chat y campo `messages`.
- Contexto de hasta 40.960 tokens por peticion segun el preset Loom.
- Salida limitada a 4.096 tokens por defecto (`max_tokens` del preset).
- Concurrencia de 1 peticion simultanea.
- Tool calling: estado "no determinado" en la tabla de features de la model card.
- Razonamiento / modo thinking: estado "no determinado".
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable (sin cabezal MTP ni drafter para este checkpoint).
- Entrada de imagen: no soportada por Loom, aunque la model card indica que el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo (sampling): estado "no determinado".
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de rendimiento en APUs AMD Strix Halo: el paquete incluye mediciones frente a llama.cpp ROCm y permite reproducir el benchmark en un runner DevLab Dispatch con el mismo GGUF y los mismos prompts, util para decidir entre motores de inferencia en ese hardware.
- Servicio local de chat con API OpenAI: `loom-serve` expone `/v1/chat/completions` en `127.0.0.1:8080`, de modo que clientes y SDK compatibles con OpenAI pueden apuntar a ese endpoint sin cambios de codigo, con contexto de hasta 40.960 tokens.
- Procesamiento de documentos largos en local: el prefill medido llega a 1.153,5 tok/s con documentos de 2k tokens y 826,6 tok/s con 32k, lo que hace viable resumir o consultar documentos extensos en una unica peticion de hasta 40.960 tokens.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom` permite desplegar el paquete desde el gestor de Lemonade una vez que la version publicada soporte el runtime requerido.
- Banco de pruebas de portabilidad GGUF a Loom: sirve para validar la cadena loom-port + hrx-system sobre un checkpoint concreto y comparar prefill/decode con llama.cpp antes de portar otros modelos.
- Prototipado de pipelines de generacion de texto en estaciones de trabajo con GPU AMD: con 25,0 tok/s de decode en prompt corto y 22,0 tok/s tras 32k de contexto, es adecuado para tareas interactivas de un solo usuario, no para servicio de alta concurrencia (1 peticion concurrente).
- Verificacion de compilacion del runtime: el paquete documenta el comando exacto de Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) para construir `loom-serve` desde el commit de loom-port, util como caso de prueba de builds reproducibles de hrx-system.

## Benchmarks y rendimiento

La model card incluye una comparativa de rendimiento frente a llama.cpp ROCm `llamacpp-rocm/b1412` sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF, mismo runner y mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 25,0 | +0 % |
| Decode tok/s, contexto 2k | 24,6 | -1 % |
| Decode tok/s, contexto 32k | 22,0 | -1 % |
| Prefill tok/s, documento 1k | 1133,8 | +7 % |
| Prefill tok/s, documento 2k | 1153,5 | +4 % |
| Prefill tok/s, documento 8k | 1135,8 | -1 % |
| Prefill tok/s, documento 16k | 1034,7 | -5 % |
| Prefill tok/s, documento 32k | 826,6 | -16 % |
| 4 streams, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia declarada: Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp ROCm con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de tuning en ninguno de los dos motores; sin drafting en ninguna fila de un solo stream; margen dentro de +-3 % considerado empate; roofline no calculado. Medicion del 2026-12-19 en el runner X2-LA05-S01-D03.

Tabla de correctitud (gates) de la model card:

| Gate | Descripcion | Resultado |
|---|---|---|
| `kernel_tests` | Tests unitarios de los kernels generados frente a implementaciones de referencia | sin evidencia |
| `golden` | Referencia de llama.cpp grabada sobre el mismo GGUF: tokens greedy y top-5 log-probs, prompts cortos y documentos de 1k-32k | sin evidencia |
| `compare` | Salida greedy frente a la referencia de llama.cpp, token a token; toda divergencia es un casi-empate | sin evidencia |
| `kl` | Cercania de la distribucion del siguiente token | no disponible (texto cortado en la model card) |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete no publica el tamano del checkpoint Q8_0 ni el consumo de memoria del preset; el repo ocupa 0,0 GB porque solo contiene los programas `.loom` y la tarjeta `model.json`, no los pesos.
- GPU objetivo: AMD con ROCm/hrx-system; las mediciones se hicieron en AMD Strix Halo (APU) con limite de potencia de 85 W.
- GPU recomendadas: no disponible; la unica referencia empirica es Strix Halo en runners DevLab Dispatch. No hay datos para A100, H100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no disponible; el dispositivo declarado es `amdgpu://` y no se menciona soporte CUDA.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde loom-port `85a695125d` con Bazel) y Lemonade (`lemonade pull`). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: decode de 25,0 tok/s en prompt corto, 24,6 tok/s a 2k y 22,0 tok/s a 32k; prefill de 1133,8 tok/s a 1k, 1153,5 tok/s a 2k, 1135,8 tok/s a 8k, 1034,7 tok/s a 16k y 826,6 tok/s a 32k.
- Concurrencia: 1 peticion simultanea; la fila de 4 streams no se midio.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom) | Mismo GGUF en llama.cpp ROCm b1412 | Checkpoint GGUF base AtomicChat |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF directo | GGUF (`Q8_0`) |
| Runtime | hrx-loom / loom-serve (borrador) | llama.cpp ROCm | Cualquier runtime GGUF compatible |
| Decode, prompt corto | 25,0 tok/s | referencia (+0 %) | no disponible |
| Decode, 32k | 22,0 tok/s | referencia (-1 %) | no disponible |
| Prefill, 2k | 1153,5 tok/s | referencia (+4 %) | no disponible |
| Prefill, 32k | 826,6 tok/s | referencia (-16 %) | no disponible |
| Contexto por peticion | 40.960 tokens | 65.536 configurados | no disponible |
| Concurrencia | 1 | `-np 1` en el benchmark | no disponible |
| Entrada de imagen | no soportada por Loom | no disponible | soportada segun la model card |
| Licencia | MIT | MIT (llama.cpp) | MIT |
| Estado | Runtime en borrador, gates de correctitud sin evidencia | Version estable publicada | Publicado en Hugging Face |

No se dispone de datos de otros modelos de la misma categoria para comparar parametros, contexto o calidad.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de loom-port `85a695125d` y las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos; hay que compilar `loom-serve` desde ese commit con Bazel.
- Ausencia de evidencia de correctitud: los gates `kernel_tests`, `golden` y `compare` figuran como "sin evidencia" y el gate `kl` aparece incompleto en la model card; no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Sin benchmarks de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares para el modelo subyacente en la informacion proporcionada.
- Capacidades sin determinar: tool calling, modo thinking/razonamiento y muestreo figuran como "no determinado", por lo que no deben asumirse en produccion.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga: la funcionalidad multimodal queda fuera en este paquete.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens: no apto para servicios multiusuario sin escalado externo.
- Caida de rendimiento en contextos largos: el prefill a 32k queda un 16 % por debajo de llama.cpp y el margen empeora al crecer el documento.
- Dependencia de hardware AMD: el dispositivo declarado es `amdgpu://`; no hay informacion de soporte en NVIDIA ni en CPU.
- Repositorio sin pesos: el tamano de 0,0 GB indica que solo contiene programas y tarjeta, no el GGUF; el despliegue depende de descargar el checkpoint base por separado.
- Licencia MIT declarada, sin restricciones comerciales explicitas en la informacion disponible, pero el nombre del checkpoint incluye "Uncensored", lo que implica ausencia de filtros de seguridad y riesgo de generar contenido inapropiado; conviene evaluar requisitos regulatorios antes de uso en produccion.
- Sesgos conocidos y riesgo de alucinacion: no disponibles; no hay evaluaciones publicadas.
- Idiomas soportados: no disponibles.
- Advertencia de seguridad de la propia model card: los programas se generaron con loom-port sin LLM en el bucle; no hay auditoria de seguridad de los kernels generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion del benchmark (DevLab Dispatch run 50526158043): https://github.com/loom-fun/loom-port/actions/runs/50526158043
- `info.json` con throughput bruto y fuentes de medicion: https://huggingface.co/loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom/blob/main/info.json
