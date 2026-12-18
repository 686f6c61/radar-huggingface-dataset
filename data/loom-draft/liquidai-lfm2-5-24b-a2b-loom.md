# loom-draft/LiquidAI-LFM2.5-24B-A2B-loom

## Resumen

`loom-draft/LiquidAI-LFM2.5-24B-A2B-loom` es un paquete de ejecucion para el runtime AMD Loom (proyecto `ROCm/hrx-system`) que empaqueta el checkpoint GGUF sin modificar `LiquidAI/LFM2.5-24B-A2B-Q4_K_M.gguf`, publicado por LiquidAI. No es un modelo nuevo: es una distribucion en formato `.loom` (programas y una tarjeta `model.json`) generada con la herramienta `loom-port` a partir del GGUF oficial de LFM2.5-24B-A2B, un modelo Mixture-of-Experts con 24.000 millones de parametros totales y aproximadamente 2.000 millones activos por token (de ahi el sufijo A2B).

Su relevancia es de infraestructura: permite servir el modelo en GPUs AMD Strix Halo (APU con memoria unificada) mediante `loom-serve` y el servidor Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). La model card reporta mediciones de rendimiento frente a llama.cpp ROCm sobre runners AMD DevLab Dispatch con limite de 85 W, con ventajas de entre el 3 % y el 13 % en decode y prefill en varios escenarios, aunque con retrocesos en contexto largo.

El paquete se publica bajo licencia MIT y esta marcado explicitamente como runtime en borrador (*draft*): las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base: LiquidAI/LFM2.5-24B-A2B; el sufijo A2B indica Mixture-of-Experts con ~2B parametros activos) |
| Parametros totales | 24.000 millones (segun el nombre del modelo) |
| Parametros activos | Aproximadamente 2.000 millones (segun el sufijo A2B) |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base) empaquetado como programas `.loom` + `model.json` |
| Tamano del repo | 0,0 GB (segun metadatos de Hugging Face) |
| Concurrencia | 1 peticion concurrente |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| API | Estilo OpenAI `/v1/chat/completions` |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base LFM2.5-24B-A2B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo unico deducible del nombre y de los metadatos es que se trata de un modelo Mixture-of-Experts de 24.000 millones de parametros totales con unos 2.000 millones activos por token, distribuido por LiquidAI en formato GGUF.

El paquete Loom en si no modifica los pesos: la model card indica que los programas `.loom` se generaron con `loom-port` (commit `c78994a957`) a partir del GGUF `LFM2.5-24B-A2B-Q4_K_M.gguf` sin intervencion de un LLM en el bucle de generacion. El runtime se construyo contra `ROCm/hrx-system` (commit `4804a0259e`) con backports propios de `loom-port`. No se menciona decodificacion especulativa: la model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, y marca la decodificacion especulativa como no aplicable.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion.
- Salida de hasta 4.096 tokens por peticion (preset `max_tokens`).
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado". No se confirma soporte de etiquetas think.
- Esfuerzo de razonamiento: no aplicable segun la model card.
- Decodificacion especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion simultanea.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio local de chat en APU AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` con memoria unificada, lo que permite desplegar un MoE de 24B en cuantizacion Q4_K_M en equipos sin GPU discreta de gran VRAM.
- Integracion con Lemonade: `lemonade pull loom-draft/LiquidAI-LFM2.5-24B-A2B-loom` descarga y sirve el modelo como endpoint compatible con OpenAI, util para prototipos de asistentes locales en estaciones de trabajo.
- Procesamiento de documentos de hasta 32k tokens: con 40.960 tokens de contexto y un prefill medido de 1.787 tok/s a 32k, es adecuado para resumir o responder preguntas sobre documentos largos en un unico turno.
- Evaluacion de rendimiento de runtimes AMD: el paquete incluye mediciones frente a llama.cpp ROCm con metodologia detallada, por lo que sirve como banco de pruebas reproducible para comparar motores de inferencia en Strix Halo.
- Desarrollo de pipelines de inferencia con API OpenAI: al exponer `/v1/chat/completions`, se puede conectar a clientes y frameworks existentes sin adaptadores propios.
- Experimentacion con cuantizacion Q4_K_M en MoE: util para estudiar el equilibrio entre calidad y velocidad de un modelo de 24B con ~2B activos en hardware de consumo con memoria unificada.
- Pruebas de correctitud de kernels generados: la model card define puertas de validacion (`kernel_tests`, `golden`, `compare`, `kl`) que permiten auditar la fidelidad numerica del runtime frente a llama.cpp y a una ejecucion f32 de referencia.

## Benchmarks y rendimiento

La model card incluye mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1411`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts. No se publican benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 108,0 | +11 % |
| Decode tok/s, contexto 2k | 104,2 | +13 % |
| Decode tok/s, contexto 32k | 66,7 | -7 % |
| Prefill tok/s, documento 1k | 1.906,0 | -18 % |
| Prefill tok/s, documento 2k | 2.311,8 | +3 % |
| Prefill tok/s, documento 8k | 2.579,2 | +5 % |
| Prefill tok/s, documento 16k | 2.199,6 | -1 % |
| Prefill tok/s, documento 32k | 1.787,1 | -11 % |
| 4 streams, decode agregado | no medido | no disponible |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia resumida: medianas de 3 sesiones; Loom servido con espera activa (`completion_spin_ns=4294967295`) y `--pool_backing=fixed`; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores; margen calculado como (Loom / max(ROCm, Vulkan) - 1) x 100 %. Medicion del 17 de diciembre de 2026 en un runner X2-LA03-S03-D07. Los margenes dentro de +-3 % se consideran empate. El techo roofline no se calculo.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (APU con memoria unificada), segun la model card y las mediciones en runners AMD DevLab Dispatch.
- VRAM estimada: no disponible de forma explicita. Un MoE de 24B en Q4_K_M ocupa del orden de 13-14 GB de pesos, pero la informacion proporcionada no confirma la cifra ni el consumo total del runtime.
- GPUs recomendadas: no se indican modelos concretos; el runtime es especifico de AMD (`amdgpu://`) y no se menciona soporte para NVIDIA.
- Cabe en GPU de consumo: si, en APUs Strix Halo con memoria unificada; no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: `loom-serve` (instalado via `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que la version publicada 0.3.0 no puede servir estos programas y hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel) y Lemonade (`lemonade pull loom-draft/LiquidAI-LFM2.5-24B-A2B-loom`, con la misma advertencia de borrador).
- Latencia y throughput: decode de 108,0 tok/s en prompt corto, 104,2 tok/s a 2k y 66,7 tok/s a 32k; prefill entre 1.787,1 y 2.579,2 tok/s segun longitud del documento, medidos a 85 W en Strix Halo.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la informacion proporcionada para una comparativa de calidad. La unica comparacion disponible es de motor de inferencia, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1411 |
|---|---|---|
| Modelo | LFM2.5-24B-A2B Q4_K_M | LFM2.5-24B-A2B Q4_K_M |
| Hardware | Strix Halo, 85 W | Strix Halo, 85 W |
| Decode, prompt corto | 108,0 tok/s | ~97 tok/s (inferido del +11 %) |
| Decode, 2k | 104,2 tok/s | ~92 tok/s (inferido del +13 %) |
| Decode, 32k | 66,7 tok/s | ~72 tok/s (inferido del -7 %) |
| Prefill, 1k | 1.906,0 tok/s | ~2.324 tok/s (inferido del -18 %) |
| Prefill, 8k | 2.579,2 tok/s | ~2.456 tok/s (inferido del +5 %) |
| Prefill, 32k | 1.787,1 tok/s | ~2.008 tok/s (inferido del -11 %) |
| Estado | Draft runtime | Version estable |

Los valores de llama.cpp son aproximados y se derivan de los margenes porcentuales publicados; la model card no incluye las cifras absolutas de llama.cpp.

## Limitaciones y advertencias

- Runtime en borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `c78994a957` de `loom-port`.
- Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) aparecen como "sin evidencia" en la model card, por lo que no hay validacion publicada de fidelidad numerica frente a la referencia.
- Concurrencia limitada a 1 peticion simultanea; no apto para cargas con multiples usuarios concurrentes sin escalado horizontal.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Tool calling y modo de razonamiento sin determinar; no se deben asumir en produccion sin pruebas previas.
- Sin soporte de imagen ni audio.
- Rendimiento inferior a llama.cpp en contexto largo (decode a 32k: -7 %; prefill a 32k: -11 %; prefill a 1k: -18 %).
- Especifico de hardware AMD (`amdgpu://`); no hay indicacion de soporte para NVIDIA u otras plataformas.
- La licencia MIT del paquete Loom no necesariamente cubre los pesos del modelo base; la model card del paquete no detalla la licencia de `LiquidAI/LFM2.5-24B-A2B-GGUF`, por lo que conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones de calidad, sesgo o seguridad del modelo base en la informacion disponible.
- El repositorio muestra 0,0 GB de tamano y 79 descargas, lo que sugiere que los artefactos pueden no estar completos o que las cifras de metadatos no reflejan el contenido real.
- Los resultados de busqueda web obtenidos corresponden a productos no relacionados (Loom de grabacion de video, Loom de moda), por lo que no aportan informacion tecnica sobre este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-24B-A2B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50128246742
