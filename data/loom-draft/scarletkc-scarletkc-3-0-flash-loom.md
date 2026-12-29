# loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom

## Resumen

ScarletKc-ScarletKc-3.0-Flash-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por el usuario `loom-draft` a partir del checkpoint GGUF sin modificar `ScarletKc/ScarletKc-3.0-Flash-GGUF`, en su variante `Q4_K_M`. No se trata de un modelo nuevo: es un empaquetado que traduce el grafo computacional del GGUF a programas ejecutables por el runtime Loom (`hrx-loom`), orientado a GPUs AMD Strix Halo (APUs con memoria unificada).

El paquete fue generado de forma automatica con `loom-port` (commit `85a695125d`), sin intervencion de un LLM en el bucle, y se publica bajo licencia MIT. Su relevancia es acotada pero tecnica: permite servir el modelo con el stack Loom en lugar de llama.cpp sobre hardware AMD, con un rendimiento de decodificacion ligeramente superior (+5 % a +14 % segun contexto) pero un prefill sustancialmente peor (-84 % a -86 %) en las mediciones publicadas.

El estado del paquete es de borrador: depende de un runtime no publicado (hrx-loom 0.3.0 y Lemonade no pueden servirlo todavia) y las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no documenta la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `ScarletKc/ScarletKc-3.0-Flash-GGUF`: la model card del paquete no describe si es un transformer denso, MoE o hibrido, ni el numero de parametros, tokens de entrenamiento o metodo de alineacion (RLHF, DPO, etc.).

Lo que si documenta la tarjeta es la capa de despliegue: `loom-port` compila el grafo del GGUF a programas `.loom` que ejecuta `loom-serve` sobre `amdgpu://` mediante ROCm/hrx-system. El paquete fija dos opciones de ejecucion relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecimiento elastico). El preset limita la concurrencia a 1 peticion y la salida maxima a 4.096 tokens.

## Capacidades

- API compatible con OpenAI (`/v1/chat/completions`) servida por `loom-serve` en `127.0.0.1:8080`.
- Contexto de hasta 40.960 tokens por peticion.
- Concurrencia de 1 peticion simultanea (sin batching paralelo en el preset).
- Salida maxima de 4.096 tokens (`max_tokens` del preset).
- Tool calling: no determinado.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no determinado.
- Decodificacion especulativa: no aplicable (el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto).
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado.

## Casos de uso

- Servir el modelo en APUs AMD Strix Halo con el stack Loom: el paquete esta pensado para `loom-serve` sobre `amdgpu://` con memoria unificada, donde evita la sobrecarga de llama.cpp en decodificacion de contexto largo (+14 % a 32k tokens).
- Evaluacion comparativa de runtimes: util como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF, los mismos prompts y el mismo runner (DevLab Dispatch), con la salvedad de que el prefill de Loom es un 84-86 % mas lento.
- Chat interactivo de un solo usuario: con 57,3 tok/s de decodificacion en prompt corto y 55,8-56,2 tok/s en contextos de 2k-32k, es adecuado para conversacion en tiempo real de un unico cliente.
- Procesamiento de documentos largos con restricciones: el contexto de 40.960 tokens permite cargar documentos extensos, pero el prefill de ~165 tok/s implica unos 100 segundos para un prompt de 16k tokens, por lo que solo es viable si la latencia de arranque no es critica.
- Integracion en pipelines con API OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que hablan el protocolo OpenAI sin adaptadores, siempre que se acepte el limite de una peticion concurrente.
- Pruebas de portabilidad de checkpoints GGUF: sirve para validar el flujo `loom-port` -> `loom-fetch` -> `loom-serve` con un modelo concreto antes de portar otros checkpoints.
- Despliegue en entornos con licencia permisiva: la licencia MIT del paquete facilita su redistribucion interna, aunque las obligaciones del modelo base deben verificarse por separado (no disponible en la informacion).

## Benchmarks y rendimiento

Mediciones publicadas en la model card, en AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1418` con el mismo GGUF, runner y prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 57,3 | +6 % |
| Decode tok/s, contexto 2k | 55,8 | +5 % |
| Decode tok/s, contexto 32k | 56,2 | +14 % |
| Prefill tok/s, documento 1k | 164,9 | -84 % |
| Prefill tok/s, documento 2k | 163,7 | -86 % |
| Prefill tok/s, documento 8k | 167,5 | -86 % |
| Prefill tok/s, documento 16k | 166,4 | -86 % |
| Prefill tok/s, documento 32k | 165,5 | -85 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones; Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. El techo roofline no se calculo. Medicion del 2026-12-26 en el runner X2-LA03-S01-D06.

No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible (el paquete no declara el tamano del checkpoint Q4_K_M; en Strix Halo se usa memoria unificada en lugar de VRAM dedicada).
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), ejecutada via `amdgpu://` con ROCm/hrx-system.
- GPU consumer: no hay datos para RTX 4090, A100 ni H100; el runtime documentado es exclusivamente AMD.
- Despliegue: `loom-serve` (hrx-loom) o Lemonade (`lemonade pull loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom`), con la advertencia de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Throughput: 57,3 tok/s de decode en prompt corto, 55,8-56,2 tok/s en contextos de 2k-32k, y 163,7-167,5 tok/s de prefill, medidos a 85 W en Strix Halo.
- Memoria: el preset usa `--pool_backing=fixed`, que reserva el pool completo al arrancar; el tamano del pool no se detalla.

## Comparativa con modelos similares

No hay datos del modelo base (parametros, contexto nativo, calidad) que permitan compararlo con alternativas de su categoria. La comparativa disponible es de runtime, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1418 |
|---|---|---|
| Mismo GGUF | Si (Q4_K_M) | Si (Q4_K_M) |
| Decode, prompt corto | 57,3 tok/s | ~54 tok/s (inferido del +6 %) |
| Decode, 32k contexto | 56,2 tok/s | ~49 tok/s (inferido del +14 %) |
| Prefill, 16k | 166,4 tok/s | ~1.189 tok/s (inferido del -86 %) |
| Concurrencia | 1 peticion | configurable con `-np` |
| Madurez | Borrador, requiere build propio | Release estable |
| Licencia del paquete | MIT | MIT |

Los valores de llama.cpp son inferidos a partir de los margenes publicados, no medidos directamente en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado de borrador: hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port con Bazel.
- Sin evidencia de correccion: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia", por lo que no hay garantia publicada de que la salida coincida con la de llama.cpp.
- Prefill muy lento: entre un 84 % y un 86 % por debajo de llama.cpp, lo que penaliza cargas con prompts largos (un documento de 16k tokens tarda ~100 s en procesarse).
- Concurrencia limitada a 1 peticion, lo que impide servir a varios usuarios simultaneos con este preset.
- Sin decodificacion especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Capacidades del modelo base no verificadas: tool calling, modo thinking, esfuerzo de razonamiento y muestreo figuran como "no determinado".
- Vision no disponible en Loom aunque el modelo upstream la soporte.
- Idiomas, sesgos y riesgo de alucinacion del modelo base: no disponible.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU, algo a tener en cuenta en sistemas con pocos nucleos.
- El paquete tiene 45 descargas y 0 likes; no hay evidencia de uso en produccion.
- La licencia MIT cubre el paquete Loom; las condiciones del modelo base `ScarletKc/ScarletKc-3.0-Flash-GGUF` no se detallan en la informacion disponible.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom
- Modelo base GGUF: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash-GGUF
- Repositorio loom-port (commit de generacion): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade (servidor): https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/51909797336
- `info.json` del paquete (throughput y techos roofline): https://huggingface.co/loom-draft/ScarletKc-ScarletKc-3.0-Flash-loom/blob/main/info.json
