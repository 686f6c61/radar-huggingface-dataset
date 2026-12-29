# karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0

## Resumen

VX-Qwen4-35B-A3B-KO-Q8_0 es una cuantización GGUF de referencia en 8 bits (`Q8_0`) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario karwin7664 dentro de su ecosistema VoltaXceed/CUDAXceed. Se trata de un modelo de tipo Mixture of Experts (MoE) con adaptador LoRA de coreano (`m=0.15`) fusionado en las proyecciones densas y con la actualización oficial MTP del 7 de diciembre de 2026 incrustada (`blk.40`).

El repositorio pesa 49,7 GB y se descompone en dos shards: un núcleo de GPU de 38,13 GB (`00001-of-00002`) en `Q8_0` y un shard PLE de 11,52 GB (`00002-of-00002`) en `IQ4_NL` pensado para residir en RAM. El modelo está orientado a su despliegue en GPUs Volta (V100/Titan V) mediante el motor VoltaXceed, así como en `llama.cpp` estándar, al emplear únicamente tipos de tensor estándar (`Q8_0`, `BF16`, `F32`, `IQ4_NL`).

Su relevancia radica en ser la referencia de calidad ("teacher-forcing") para la escalera de cuantizaciones `VX-Qwen4-35B-A3B-KO-FITQ-*` de 7 niveles, y en incluir decodificación especulativa con el drafter MTP oficial, lo que permite acelerar la generación en hardware Volta sin Tensor Cores de nueva generación. Los idiomas declarados son coreano, inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con capa MTP incrustada (`blk.40`) |
| Parametros totales | 56.376.690.560 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (la denominación indica A3B, 3B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (núcleo), IQ4_NL (shard PLE), BF16, F32 |
| Idiomas soportados | coreano (ko), inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards: 38,13 GB + 11,52 GB; total del repo 49,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B` (identificador interno `qwen4exp`) y mantiene la arquitectura MoE del original. Sobre esa base se ha fusionado un LoRA de coreano con `m=0.15` en las proyecciones densas, y se ha incrustado la actualización oficial MTP del 7 de diciembre de 2026 (`Qwen/Qwen4-35B-A3B@e45bb95`), un drafter de predicción de múltiples tokens en la capa `blk.40` que habilita decodificación especulativa. El vocabulario se amplía a 64K con `qwen4_ko_vocab64k_ids.txt` y es compatible con el modelo `karwin7664/Qwen4-35B-A3B-KO-DMTP-v3`.

La cuantización emplea únicamente tipos de tensor estándar de GGUF, lo que garantiza compatibilidad con `llama.cpp` y con el motor VoltaXceed (que incluye decodificación coalesced Q8_0/BF16 para Tensor Cores Volta `sm_70` y prefill T64). Dado que el shard PLE en `IQ4_NL` (11,52 GB) se separa del núcleo de GPU, el diseño favorece su residencia en RAM del host. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni proceso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en coreano, inglés y chino.
- Razonamiento y respuestas multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Decodificación especulativa mediante el drafter MTP incrustado (`blk.40`).
- Cuantización de referencia para evaluación de calidad (teacher-forcing) frente a cuantizaciones de menor bitwidth.
- Compatibilidad con endpoints estándar (`endpoints_compatible`).
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- Servicio de chat en coreano con hardware Volta: el modelo puede desplegarse en 4× V100-16GB sin fallos de offload, gracias a la separación entre núcleo en GPU y PLE en RAM, lo que lo hace idóneo para entornos que solo disponen de V100 y no pueden acceder a GPUs más modernas.
- Evaluación de cuantizaciones de producción: actúa como métrica de referencia (`KO-Q8_0`) contra la que se mide la divergencia KL de cada nivel de la escalera FITQ, útil para equipos que calibran modelos comprimidos y necesitan un patrón de calidad.
- Inferencia en memoria limitada: con la escalera de ofloading de 3 niveles de VoltaXceed y al menos 16 GB de RAM del host para el shard PLE de 11,52 GB, puede ejecutarse en 1× o 2× V100-16GB, adecuado para prototipado en estaciones con VRAM reducida.
- Generación acelerada por decodificación especulativa: al integrar el MTP drafter oficial, el modelo reduce el número de pasos de decodificación en tareas de generación larga, útil en aplicaciones de atención al cliente con respuestas extensas.
- Investigación en arquitecturas MoE cuantizadas: los metadatos de la escalera FITQ (KL medio, KL mediano y tasa de argmax sobre 4.946 posiciones) permiten reproducir experimentos de sensibilidad a la cuantización en proyectos de investigación.
- Migración de pipelines desde `llama.cpp` estándar: al emplear solo tensores Q8_0/BF16/F32/IQ4_NL, puede integrarse en flujos existentes de `llama.cpp` sin cambios de runtime, útil en equipos que ya mantienen una infraestructura de inferencia basada en GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card proporciona métricas de fidelidad de cuantización frente a este modelo de referencia (`KO-Q8_0`), resumidas en la siguiente tabla:

| Nivel FITQ | Tamano núcleo | KL_mean vs KO-Q8_0 | KL_med | Argmax (4.946 pos) | VRAM recomendada |
|---|---:|---:|---:|---:|---|
| FITQ-2.2bpw | 12,46 GB | 0,51530 [0,4609, 0,5677] | 0,20507 | 74,20% (3.670/4.946) | 1×16G |
| FITQ-2.8bpw | 15,15 GB | 0,28141 [0,2438, 0,3269] | 0,08513 | 81,58% (4.035/4.946) | 1×32G / 2×16G |
| KO-Q8_0 (este) | 38,13 GB + 11,52 GB PLE | referencia | 0 | 100% | 4×V100-16GB / 2×V100-32GB |

## Requisitos de hardware

- VRAM estimada: 38,13 GB para el núcleo en `Q8_0` en GPU, más 11,52 GB del shard PLE en `IQ4_NL` que puede residir en RAM del host (total 49,65 GB).
- GPU recomendadas: 4× V100-16GB (64 GB de VRAM, 0 fallos), 2× V100-32GB, o 1×/2× V100-16GB con el ofloading de 3 niveles de VoltaXceed.
- Hardware Volta soportado nativamente (`sm_70`) por VoltaXceed, con decodificación coalesced Q8_0/BF16 y prefill T64.
- Opciones de despliegue: VoltaXceed (nativo en Volta), `llama.cpp` estándar, y los forks del ecosistema CUDAXceed para Turing, Ampere, Ada, Hopper y Blackwell.
- RAM del host: al menos 16 GB para alojar el shard PLE de 11,52 GB.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo de cuantización | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-Q8_0 (este) | Q8_0 + IQ4_NL (PLE) | 49,65 GB (38,13 GPU + 11,52 RAM) | ko, en, zh | Apache 2.0 | Hugging Face (`karwin7664`) |
| VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw | FITQ 2.8 bits/peso | 15,15 GB + 11,52 GB PLE | ko, en, zh | Apache 2.0 | Hugging Face (`karwin7664`) |
| VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw | FITQ 2.2 bits/peso | 12,46 GB + 11,52 GB PLE | ko, en, zh | Apache 2.0 | Hugging Face (`karwin7664`) |
| Qwen/Qwen4-35B-A3B (base) | BF16 (original) | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo en la información disponible; el ajuste LoRA de coreano puede introducir sesgos específicos de ese dominio lingüístico.
- Riesgo de alucinación: no cuantificado; tratándose de un modelo conversacional generativo, aplican las precauciones habituales en producción.
- Contexto: la longitud de contexto no está especificada en la información disponible, lo que impide dimensionar aplicaciones con ventanas largas.
- Idiomas: soporte declarado solo para coreano, inglés y chino; el rendimiento en castellano no está verificado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor redistribuye un modelo derivado con LoRA fusionado y drafter MTP incrustado; conviene verificar la compatibilidad del vocabulario ampliado de 64K con licencias de terceros.
- Despliegue: requiere más de 49 GB en disco y al menos 16 GB de RAM del host para el shard PLE; el soporte completo en Volta depende del fork VoltaXceed, no de `llama.cpp` estándar.
- Ecosistema: el modelo forma parte de una cadena incentivada por el autor (CUDAXceed, VoltaXceed, etc.) con enlaces de patrocinio; evaluar la dependencia de estos repositorios antes de adoptarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CUDAXceed (hub unificado): https://github.com/wjsghk7664/CUDAXceed
- Repositorio VoltaXceed (fork Volta): https://github.com/wjsghk7664/VoltaXceed
- Simulador de configuración GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio: https://github.com/sponsors/wjsghk7664
- Modelo relacionado DMTP: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
- FITQ-2.2bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- FITQ-2.8bpw: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.8bpw
