# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE es un paquete de pesos cuantizados a 3,15 bits por peso (3,1452 bpw en asignación de precisión mixta) derivado del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo de mezcla de expertos (MoE) de la familia Mistral 5 con 95B parámetros totales y 7B activos. Lo publica el usuario abliter8-ai bajo el formato propietario FITQ 2.0 y la variante Crucible, optimizada específicamente para aceleradores AMD Strix Halo `gfx1151` con ROCm Wave32.

El objetivo del paquete es permitir la inferencia de un MoE de 95B parámetros en hardware de gama integrada con memoria unificada, reduciendo el peso a unos 39,46 GiB de shards safetensors, e incluyendo un runtime precompilado (`crucible-gfx1151.tar.gz`) para el motor `engine/fitq2`. Es relevante ahora porque demuestra cuantización sub-4 bits con rotaciones Walsh-Hadamard de 128×128 y refinado de escalas por fila mediante Hessian en FP64, con una pérdida de fidelidad medida muy contenida frente a la referencia MXFP4/BF16 (PPL 1,58817 frente a 1,58841 de techo BF16 y 0,004062 nats/tok de KL mediana).

El repositorio es reciente (creado el 24 de diciembre de 2026), no tiene descargas ni "likes" registrados y no declara licencia ni pipeline en los metadatos de Hugging Face, lo que condiciona su uso en producción fuera de evaluación técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer derivada de Mistral 5; cuantizacion FITQ 2.0 con trellis convolucional y rotaciones Sylvester Walsh-Hadamard de 128×128 |
| Parametros totales | 95B (modelo base `NemoChonk-Nano-95B-A7B-Preview`); recuento sin verificar segun Hugging Face |
| Parametros activos | 7B (según el nombre del modelo base; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 2.0 a 3,15 bpw (3,1452 bpw en precision mixta); 16 codigos (`fq0p5`–`fq6` y `plain8`); escalas rotadas por fila en fp32 (`fitq_srow`) refinadas con Hessian FP64 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors en layout EXL3 (tensores `trellis`, `suh`, `svh`, `.fitq`, `.fitq_srow`); shards de 39,46 GiB; repo total de 42,7 GB |
| Libreria / runtime | `fitq2`, con `modular.hsaco` y runtime `engine/fitq2` precompilados para ROCm `gfx1151` |
| Capas fijas en alta precision | Tronco de atencion y capas compartidas a >= 4,0 bpw; `lm_head` a 6,0 bpw |
| Overlays incluidos | MTP BF16 `s125` calibrado (18/18 tensores, 147,0 MiB); LoRA de abliteracion rango 3 BF16 + edicion de steering (3,23 MiB) |
| Trazabilidad | `qualification.json` y `SHA256SUMS` incluidos en el repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de Mistral 5 con 95B parámetros totales y 7B activos, aunque la model card de este repositorio no detalla el esquema de enrutamiento, el número de expertos ni la composición del dataset. El paquete CruciBLE no reentrena el modelo: cuantiza los pesos del checkpoint `NemoChonk-Nano-95B-A7B-Preview` (referencia upstream en MXFP4/BF16) mediante FITQ 2.0, un esquema de cuantización con trellis de convolución *tail-biting* dividida, 16 niveles de código y rotaciones Walsh-Hadamard de 128×128 en las proyecciones alineadas a 128 para aplanar valores atípicos antes de cuantizar.

La asignación de precisión es mixta y guiada por sensibilidad MoE: los expertos se reparten en cuatro niveles según su sensibilidad, mientras el tronco de atención y las capas compartidas se mantienen en 4,0 bpw o más, y `lm_head` en 6,0 bpw. Las escalas por fila se rotan y se refinan con una refit en forma cerrada del Hessiano en FP64. Se añade un overlay MTP BF16 `s125` que restaura 18/18 tensores originales (diferencia máxima absoluta 0,0) y permite decodificación especulativa de profundidad 2 con una tasa de aceptación del 56,96% (2,139 tokens por ronda). Se incluye además una LoRA de abliteración de rango 3 sobre 72 proyecciones (144 tensores BF16, 2,22 MiB) con un error medio absoluto máximo de 2,09e-06.

## Capacidades

- Generación de texto en modo *thinking* con presupuesto de tokens configurable; la batería de pruebas estándar se ejecutó con un presupuesto de 64 tokens de razonamiento sobre Basalt.
- Programación en Python: 8/10 en el conjunto `coding_10`, igualando la línea base EXL3 de 3,16 bpw.
- Llamada a funciones y herramientas: 16/16 nombres correctos y 14/16 argumentos estrictos en `tool_16`.
- Cumplimiento de formatos y restricciones JSON: 5/6 en `ifeval_json_6`.
- Finalización limpia: 10/10 paradas correctas en `hermes_eng_10`, sin bucles de 8-gramas ni estancamientos por truncamiento en 94 prompts.
- Decodificación especulativa MTP integrada (profundidad 2) gracias al overlay `s125`.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Visión o audio: no disponibles en la información proporcionada.
- Modulación de comportamiento mediante steering LoRA de rango 3 incluida (abliteración).

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete incluye el runtime `modular.hsaco` y `engine/fitq2` ya compilados para `gfx1151` Wave32, de modo que un MoE de 95B con 7B activos puede ejecutarse en memoria unificada de un miniordenador sin GPU discreta, gracias a los 39,46 GiB de pesos.
- Despliegue de agentes con llamada a herramientas: con 14/16 argumentos estrictos correctos en la batería `tool_16`, el modelo es apto para agentes que encadenan llamadas a APIs estructuradas, siempre que se validen los argumentos en el servidor.
- Generación de código en pipelines de desarrollo: 8/10 en el conjunto de código Python lo sitúa como asistente de código local para completar y revisar funciones en repositorios privados sin salida a la nube.
- Decodificación especulativa de alto rendimiento: el overlay MTP BF16 `s125` con 56,96% de aceptación en profundidad 2 reduce el número de rondas de generación y es útil en servicios interactivos con latencia sensible.
- Investigación en cuantización sub-4 bits: el repositorio contiene `qualification.json`, `SHA256SUMS`, la métrica de KL divergencia mediana y el script de verificación de paridad de núcleos, lo que facilita reproducir la metodología FITQ 2.0 y compararla con EXL3.
- Evaluación de modelos "abliterated": la LoRA de rango 3 y la edición de steering permiten estudiar la supresión de mecanismos de rechazo con un error medido de 2,09e-06 frente a la puerta de 8,0e-4.
- Pruebas de conformidad aritmética: la verificación de paridad numérica del motor (coseno 0,9999995, L2 relativo 0,0010431 frente a puertas de 0,9998 y 0,003) sirve como caso de prueba para validar portes a ROCm.

## Benchmarks y rendimiento

Los datos medidos corresponden a evaluaciones *teacher-forced* sobre la misma traza de respuestas frente a la referencia MXFP4/BF16 (PPL 1,54897, techo de redondeo BF16 con KLD mediana 0,00017).

| Metrica | 3.15 bpw FITQ 2.0 | Control 3.16 bpw EXL3 | Notas |
|---|---:|---:|---|
| Perplejidad teacher-forced | 1,58817 | 1,58959 | Menor es mejor |
| KL divergencia mediana (nats/tok) | 0,004062 | 0,004142 | Fidelidad típica |
| KL divergencia media (nats/tok) | 0,025738 | 0,027074 | Sensibilidad a la cola |
| Aceptación MTP `s125` profundidad 2 | 56,96% (2,139 tok/ronda) | No disponible | 18/18 tensores BF16 restaurados |
| Fidelidad LoRA de abliteración rango 3 | 2,09e-06 (error medio abs. máximo) | Puerta < 8,0e-4 | 72 proyecciones, 2,22 MiB |
| Paridad numérica del motor CRUCIBLE | coseno 0,9999995; rel_l2 0,0010431 | Puertas >= 0,9998 y < 0,003 | Cero *spills* |

Pruebas de capacidad con batería de 94 prompts y 64 tokens de presupuesto de *thinking* sobre Basalt:

| Tarea | Resultado | Referencia |
|---|---|---|
| Python (`coding_10`) | 8/10 | Igual que EXL3 3,16 bpw |
| Tool calling estricto (`tool_16`) | 16/16 nombres, 14/16 argumentos estrictos | No disponible |
| Formato y JSON (`ifeval_json_6`) | 5/6 | No disponible |
| Completados limpios (`hermes_eng_10`) | 10/10 | 0/94 bucles o truncamientos |
| Evaluación emparejada 48 preguntas × 3 semillas | 137/144 (95,1%) | Empate con Spark EXL3 3,16 bpw |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: los shards pesan 39,46 GiB (repo total 42,7 GB); con overlays y runtime, el consumo de pesos queda en torno a esos 40 GiB, sin contar la caché KV, cuyo tamaño no se puede calcular sin conocer la longitud de contexto.
- Hardware objetivo principal: AMD Strix Halo `gfx1151` (ROCm Wave32), para el que se compila `modular.hsaco` con cero *spills*.
- No cabe en GPU de consumo con 16–24 GB de VRAM (RTX 4090, RTX 5090) en esta variante de 3,15 bpw; la familia incluye una variante Tier 2 de 1,90 bpw y una variante SNAP-GGUF para ARMv8.6 Oryon, que son las indicadas para esos entornos.
- Variantes de la familia para otros entornos: Canonical (CUDA/PyTorch), Basalt (una GPU + offload de MoE a CPU), Strata (Radeon/Linux y CUDA), HyperFlare `b12x` (Hopper/Blackwell) y Snapdragon GGUF.
- Opciones de despliegue: runtime `fitq2` propio (`engine/fitq2`) con `modular.hsaco` precompilado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y *throughput*: no disponibles; la generación interactiva en Strix Halo no se había ejecutado aún para este paquete, solo la compilación cruzada y la paridad de núcleos muestreados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE (este) | 95B totales / 7B activos | No disponible | PPL 1,58817; KL mediana 0,004062; 137/144 en evaluación emparejada | No disponible | Hugging Face, 0 descargas |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw (Canonical) | 95B / 7B activos | No disponible | Misma metodología FITQ 2.0, orientada a CUDA/PyTorch | No disponible | Hugging Face |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA | 95B / 7B activos | No disponible | Variante para Radeon/Linux y CUDA | No disponible | Hugging Face |
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE | 95B / 7B activos | No disponible | Variante `b12x` para Hopper/Blackwell | No disponible | Hugging Face |
| Control EXL3 3.16 bpw | 95B / 7B activos | No disponible | PPL 1,58959; KL mediana 0,004142; 137/144 | No disponible | Uso como referencia interna |
| Referencia MXFP4/BF16 upstream | 95B / 7B activos | No disponible | PPL 1,54897; techo BF16 KLD 0,00017 | No disponible | Checkpoint base de Mistral |

No se dispone de datos comparativos con modelos de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia no especificada en el repositorio; no debe asumirse uso comercial permitido sin comprobar la licencia del modelo base y los términos del autor.
- Idiomas y pipeline no declarados en los metadatos de Hugging Face, lo que impide confirmar el soporte multilingüe real.
- La verificación en hardware real está pendiente: la model card indica que la generación interactiva completa en Strix Halo no se ha ejecutado para este paquete, solo la compilación cruzada y la paridad numérica en núcleos muestreados.
- El formato FITQ 2.0 es propietario y depende del runtime `engine/fitq2` y de `modular.hsaco`; no hay conversión documentada a GGUF o a otros runtimes estándar.
- Riesgo de alucinación inherente a un modelo cuantizado a 3,15 bpw: la KL divergencia media (0,025738 nats/tok) es seis veces mayor que la mediana (0,004062), lo que indica mayor degradación en tokens atípicos.
- El recuento de parámetros no está verificado en Hugging Face y las métricas de tamaño no deben inferirse de él.
- La LoRA de abliteración modifica el comportamiento de rechazo del modelo; su uso en aplicaciones orientadas al público exige revisión de política y cumplimiento normativo.
- El subconjunto opcional de estrés de recuperación `kittyCart` queda excluido de los criterios de aprobación y no se ha validado; los pesos no dependen de recuperación, pero cualquier copia modificada sí podría.
- Un modelo de 95B parámetros con 7B activos presenta un coste de memoria dominado por los pesos (cerca de 40 GiB), lo que descarta su uso en GPU de consumo de 24 GB en esta variante.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que las decisiones de producción deben apoyarse en evaluaciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-CRUCIBLE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante Canonical 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw
- Variante Basalt 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-BASALT
- Variante Strata 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-STRATA
- Variante HyperFlare 3.15 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FLARE
- Variante Crucible 1.90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-CRUCIBLE
- Variante Canonical 1.90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw
- Variante SNAP-GGUF 1.90 bpw: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-1.9bpw-SNAP-GGUF
- Ficheros de verificación: `qualification.json` y `SHA256SUMS` en el propio repositorio
