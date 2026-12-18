# loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `MaziyarPanahi/Qwen3-30B-A3B-GGUF`, en concreto el fichero `Qwen3-30B-A3B.Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha producido con la herramienta `loom-port` (sin LLM en el bucle), orientada al ecosistema Loom de ROCm/hrx-system. No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado y compilacion de kernels para ejecutar Qwen3-30B-A3B sobre GPUs AMD, especificamente Strix Halo.

El modelo subyacente es Qwen3-30B-A3B, un transformer de tipo Mixture-of-Experts con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que permite inferencia con coste computacional cercano al de un modelo de 3B pese a su capacidad total. El paquete esta pensado para ofrecer una alternativa de runtime a llama.cpp ROCm en hardware AMD integrado, con un rendimiento comparable en decodificacion de contexto corto y algo inferior en contextos largos y prefill.

Su relevancia actual es doble: por un lado, demuestra la viabilidad de servir modelos MoE de 30B en un SoC AMD Strix Halo a 85 W; por otro, expone el estado incipiente del ecosistema Loom, con un runtime en estado de borrador que aun no esta integrado en las versiones publicadas de hrx-loom ni en Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (heredada de Qwen3-30B-A3B) |
| Parametros totales | 30B (aprox., segun el nombre del checkpoint base) |
| Parametros activos | 3B (aprox., segun el nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por peticion (preset Loom); el GGUF base soporta hasta 65.536 en la configuracion de llama.cpp usada en el benchmark |
| Tipos de cuantizacion | Q4_K_M (unico incluido en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-compatible `/v1/chat/completions` |

## Arquitectura y entrenamiento

El paquete no introduce cambios en los pesos: reutiliza el GGUF Q4_K_M de `MaziyarPanahi/Qwen3-30B-A3B-GGUF`, que a su vez deriva de Qwen3-30B-A3B. La arquitectura subyacente es un transformer con capas de mezcla de expertos (MoE) de 30B parametros totales y unos 3B activos por token, lo que reduce el coste por token frente a un modelo denso del mismo tamano. No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens vistos, ni si hubo fases de RLHF o DPO en el modelo base.

La innovacion tecnica de este artefacto no esta en el modelo sino en el runtime: `loom-port` genera programas `.loom` y kernels compilados contra ROCm/hrx-system (`4804a0259e`), con backports de runtime del commit `c78994a957` de `loom-port`. El paquete incluye un preset de memoria con `pool_backing=fixed` (reserva fija del pool en lugar de crecimiento elastico) y recomienda `completion_spin_ns=4294967295` para espera activa de finalizaciones de GPU. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no aplica.

## Capacidades

- Generacion de texto conversacional mediante API OpenAI-compatible (`/v1/chat/completions`).
- Razonamiento y modo thinking: el modelo base Qwen3 lo soporta, pero en este paquete la model card marca el soporte como "not determined".
- Tool calling / function calling: soportado por el modelo base Qwen3, pero marcado como "not determined" en este runtime.
- Capacidades multilingues: no disponibles en la informacion del paquete.
- Vision y audio: no aplicables (el checkpoint es solo texto).
- Decodificacion especulativa: no aplicable (sin drafter ni cabeza MTP).
- Contexto de hasta 40.960 tokens por peticion en el preset Loom.
- Concurrencia limitada a una peticion simultanea.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el paquete permite servir Qwen3-30B-A3B en un SoC AMD integrado a 85 W con una API OpenAI-compatible, util para prototipos de asistente personal sin GPU dedicada.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion, el modelo puede resumir o responder preguntas sobre documentos extensos (contratos, informes, codigo) sin salir del equipo.
- Evaluacion de runtimes alternativos a llama.cpp: investigadores que comparan motores de inferencia en ROCm pueden usar el paquete como base reproducible, ya que incluye benchmark y metodologia publicados.
- Generacion de codigo en entornos sin conexion: el modelo base Qwen3-30B-A3B es competente en codigo; el paquete permite ejecutarlo en local para autocompletado o explicacion de fragmentos, aunque el soporte de tool calling en este runtime no esta confirmado.
- Desarrollo de agentes y flujos multi-paso: al ser un MoE de 3B activos, el coste por token es bajo, lo que facilita iteraciones de razonamiento encadenado, siempre que se valide el soporte de tool calling en el runtime.
- Investigacion sobre compilacion de kernels y portabilidad: el paquete y su generador `loom-port` sirven para estudiar como se traduce un GGUF a programas `.loom` y comparar su rendimiento frente a llama.cpp ROCm.
- Despliegue en entornos educativos o de laboratorio: la licencia MIT y el formato abierto facilitan su uso en aulas y proyectos academicos con hardware AMD.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan Loom frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF, el mismo runner AMD DevLab Dispatch Strix Halo a 85 W y los mismos prompts. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 84,6 | +8 % |
| Decode tok/s, contexto 2k | 73,7 | +2 % |
| Decode tok/s, contexto 32k | 25,9 | -29 % |
| Prefill tok/s, documento 1k | 1377,0 | -16 % |
| Prefill tok/s, documento 2k | 1461,7 | -11 % |
| Prefill tok/s, documento 8k | 1320,7 | -7 % |
| Prefill tok/s, documento 16k | 929,7 | -17 % |
| Prefill tok/s, documento 32k | 615,9 | -23 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: llama.cpp se ejecuto con `-ngl 99 -cram 0 -c 65536 -np 1`; Loom con el preset del paquete y espera activa. Medicion del 2026-12-17 en un runner AMD Strix Halo (X2-LA03-S03-D06), Linux, hrx-loom `loom-serve` del commit `c78994a957` de loom-port. La roofline no se calculo. Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: el checkpoint Q4_K_M de un MoE de 30B ocupa aproximadamente 17-19 GB en disco; el pool fijo de Loom reserva memoria de forma anticipada, por lo que se recomienda al menos 24 GB de memoria unificada o VRAM.
- GPU objetivo: AMD Strix Halo (memoria unificada), unico hardware validado en los benchmarks publicados.
- GPU consumer: no hay datos de ejecucion en NVIDIA ni en GPUs AMD discretas; el runtime Loom esta orientado a ROCm/amdgpu.
- Opciones de despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port) y Lemonade (`lemonade pull loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom`), aunque la model card advierte que las versiones publicadas de hrx-loom y Lemonade aun no pueden servir estos programas.
- Latencia y throughput: 84,6 tok/s en decode con prompt corto y 25,9 tok/s con contexto de 32k en Strix Halo a 85 W; prefill entre 615,9 y 1461,7 tok/s segun longitud del documento.
- Concurrencia: 1 peticion simultanea en el preset; no hay medicion de 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3-30B-A3B (GGUF original) | 30B totales / 3B activos | hasta 65.536 en llama.cpp | MIT (heredada) | GGUF, llama.cpp | Referencia de rendimiento en los benchmarks; mismo modelo sin empaquetar |
| MaziyarPanahi/Qwen3-30B-A3B-GGUF | 30B totales / 3B activos | no disponible en la ficha | MIT | GGUF | Checkpoint base exacto usado por este paquete |
| Este paquete (Loom) | 30B totales / 3B activos | 40.960 por peticion | MIT | `.loom` + `model.json` | Runtime en borrador, solo AMD Strix Halo validado |

No se dispone de comparativas con otros modelos de la misma categoria (por ejemplo, otros MoE de ~30B) en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas provienen de `loom-port` `c78994a957` y requieren compilar `loom-serve` desde ese commit; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos todavia.
- Correctitud no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la model card, por lo que no hay garantia publicada de que la salida coincida con la matematica exacta del modelo.
- Rendimiento inferior a llama.cpp en contextos largos: -29 % en decode a 32k y entre -7 % y -23 % en prefill segun longitud.
- Concurrencia limitada a una peticion; no apto para cargas de servidor con multiples usuarios simultaneos.
- Soporte de tool calling, razonamiento y sampling marcado como "not determined"; no asumir estas capacidades en produccion sin validacion previa.
- Sin decodificacion especulativa: no hay drafter ni cabeza MTP en el GGUF.
- Hardware restringido: solo validado en AMD Strix Halo; no hay datos en NVIDIA, AMD discretas ni CPU.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; aplican los del modelo base Qwen3-30B-A3B.
- Idiomas soportados no documentados en este paquete.
- Licencia MIT: permite uso comercial, pero el estado de borrador del runtime desaconseja su uso en produccion sin pruebas adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/loom-draft/MaziyarPanahi-Qwen3-30B-A3B-loom
- Checkpoint base GGUF: https://huggingface.co/MaziyarPanahi/Qwen3-30B-A3B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50169545584
