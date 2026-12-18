# loom-draft/ornith-ai-Ornith-1.5-9B-loom

## Resumen

Ornith-1.5-9B (Q4_K_M) for AMD Loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `ornith-ai/Ornith-1.5-9B-GGUF`, concretamente el fichero `Ornith-1.5-9B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (el generador, sin LLM en el bucle), orientada al ecosistema Loom para GPUs AMD y, en particular, a Strix Halo.

El modelo subyacente es un Ornith-1.5-9B de aproximadamente 9.000 millones de parametros en cuantizacion Q4_K_M, con una ventana de contexto de 40.960 tokens por peticion segun la configuracion del preset. Su relevancia ahora es operativa: permite servir el GGUF con `loom-serve` sobre ROCm con un backend propio que, segun las mediciones del autor, mejora el prefill frente a llama.cpp ROCm entre un 30 % y un 55 % segun la longitud del documento.

Se trata, sin embargo, de un runtime en estado de borrador: los programas se generaron contra una revision concreta de `hrx-system` y no los pueden servir todavia la version publicada de `hrx-loom` 0.3.0 ni Lemonade sin recompilar `loom-serve` desde el mismo commit de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Ornith-1.5-9B en GGUF; el paquete solo describe el runtime Loom) |
| Parametros totales | ~9B (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` en `127.0.0.1:8080` |
| Dispositivo objetivo | AMD Strix Halo (amdgpu via ROCm/hrx-system) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Ornith-1.5-9B: no se indica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de atencion. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si documenta el paquete es la capa de ejecucion: los programas `.loom` se generaron con `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios. El preset usa `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elastico). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion, suficiente para documentos de hasta 32k tokens procesados en prefill.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking mode: estado "no determinado" en la model card; no se documenta el uso de etiquetas think.
- Razonamiento con esfuerzo configurable: no aplica segun la model card.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la soporta.
- Entrada/salida de audio: no aplica.
- Muestreo: no determinado.
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplica (sin MTP ni drafter).

## Casos de uso

- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill de 1.229,6 tok/s a 32k tokens, el modelo es adecuado para resumir, extraer entidades o responder preguntas sobre informes extensos en una maquina Strix Halo sin GPU dedicada.
- Asistente conversacional de un solo usuario: el preset admite una peticion concurrente con hasta 4.096 tokens de salida, encajando en escenarios de escritorio o estacion de trabajo personal donde no se necesita servir a varios clientes a la vez.
- Evaluacion de rendimiento de runtimes AMD: el paquete incluye metodologia reproducible (mediana de 3 sesiones, mismos prompts, mismo runner) y es util como banco de pruebas para comparar Loom frente a llama.cpp ROCm o Vulkan en Strix Halo.
- Prototipado de pipelines RAG: el prefill de 1.578,4 tok/s a 1k tokens y 1.447,1 tok/s a 16k permite inyectar contexto recuperado en cada consulta con latencias de procesamiento contenidas.
- Despliegue en entornos sin CUDA: al ejecutarse sobre ROCm/amdgpu, cubre estaciones con APU AMD Strix Halo donde no hay GPU NVIDIA disponible.
- Integracion via cliente HTTP: al exponer un endpoint OpenAI-style, puede conectarse a clientes y frameworks existentes (curl, SDK de OpenAI con base URL personalizada) sin adaptadores propios.
- Banco de pruebas de correctitud: la model card define gates (`kernel_tests`, `golden`, `compare`, `kl`) que permiten validar la fidelidad numerica de los kernels generados frente a llama.cpp y frente a una ejecucion f32 de referencia.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S04-D05, limite de 85 W, Linux, 2026-12-18), comparando Loom contra llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, runner, job y prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,6 | +1 % |
| Decode tok/s, contexto 2k | 38,7 | +1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1578,4 | +55 % |
| Prefill tok/s, documento 2k | 1615,3 | +52 % |
| Prefill tok/s, documento 8k | 1545,0 | +44 % |
| Prefill tok/s, documento 16k | 1447,1 | +40 % |
| Prefill tok/s, documento 32k | 1229,6 | +30 % |
| 4 streams, decode agregado | no medido | no aplica |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Notas de metodologia: valores como mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`; una muestra para el resto); Loom cronometrado por el cliente y llama.cpp por su servidor; sin barrido de tuning en ninguno de los dos motores; argumentos de llama.cpp ROCm `-ngl 99 -cram 0 -c 65536 -np 1`; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Un margen dentro de ±3 % se considera empate. El roofline no se calculo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Un checkpoint de ~9B en Q4_K_M ocupa del orden de 5-6 GB de pesos, pero el paquete no publica la cifra exacta ni el consumo del pool fijo.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), via `amdgpu://` sobre ROCm/hrx-system.
- GPU recomendadas: no disponibles; el unico dispositivo medido es Strix Halo en runners DevLab Dispatch a 85 W.
- Compatibilidad con GPU de consumo: no documentada para NVIDIA ni para GPUs AMD discretas; el paquete esta orientado a Strix Halo.
- Opciones de despliegue: `loom-serve` (con `--device=amdgpu://?completion_spin_ns=4294967295 --pool_backing=fixed`), Lemonade (`lemonade pull loom-draft/ornith-ai-Ornith-1.5-9B-loom`, aunque la model card advierte que Lemonade no puede servir estos programas todavia) y compilacion propia de `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Latencia y throughput: decode de 32,5 a 39,6 tok/s segun longitud de contexto; prefill de 1.229,6 a 1.615,3 tok/s segun tamano del documento (ver tabla de benchmarks).
- Concurrencia: 1 peticion simultanea en el preset.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de 9B en la informacion proporcionada. La unica comparacion documentada es de motor de ejecucion, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1411 |
|---|---|---|
| Modelo | Ornith-1.5-9B Q4_K_M | Ornith-1.5-9B Q4_K_M |
| Dispositivo | AMD Strix Halo | AMD Strix Halo |
| Decode corto (tok/s) | 39,6 | ~39,2 (margen +1 %) |
| Prefill 1k (tok/s) | 1578,4 | ~1018 (margen +55 %) |
| Prefill 32k (tok/s) | 1229,6 | ~946 (margen +30 %) |
| Estado | Runtime en borrador | Release estable |
| Licencia del paquete | MIT | MIT |

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `c78994a957` y no los sirven `hrx-loom` 0.3.0 ni Lemonade; es necesario compilar `loom-serve` desde ese commit.
- Correctitud sin evidencia: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay validacion publicada de fidelidad numerica frente a llama.cpp o frente a una ejecucion f32.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined"; no deben asumirse en produccion.
- Sin vision: la entrada de imagen no esta soportada por Loom aunque el modelo upstream si la soporte.
- Concurrencia limitada a 1 peticion y salida maxima de 4.096 tokens por defecto.
- Sin decodificacion especulativa: no hay cabecera MTP en el GGUF ni drafter publicado para este modelo exacto.
- Datos del modelo base ausentes: no se documentan arquitectura, idiomas, composicion del entrenamiento ni sesgos conocidos de Ornith-1.5-9B.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplican las cautelas habituales de un modelo de ~9B cuantizado a Q4_K_M.
- Licencia MIT declarada en el paquete; las condiciones del modelo base deben verificarse en `ornith-ai/Ornith-1.5-9B-GGUF`.
- Mediciones en hardware concreto: los benchmarks corresponden a runners DevLab Dispatch Strix Halo a 85 W y pueden variar entre sesiones y equipos.
- El margen frente a llama.cpp en decode es de +1 % o +0 %, dentro del ruido de ±3 % declarado por el autor: no hay ventaja significativa en generacion, solo en prefill.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-9B-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.5-9B-GGUF
- Repositorio loom-port (commit usado): https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion DevLab Dispatch de referencia: https://github.com/loom-fun/loom-port/actions/runs/50220267973
- Fichero `info.json` del paquete (throughput y fuentes de medida): https://huggingface.co/loom-draft/ornith-ai-Ornith-1.5-9B-loom/blob/main/info.json
