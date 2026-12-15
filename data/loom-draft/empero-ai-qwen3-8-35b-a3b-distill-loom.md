# loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom

## Resumen

`loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Contiene programas `.loom` y un `model.json` generados automáticamente con la herramienta `loom-port` a partir del checkpoint GGUF sin modificar `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF` (concretamente el fichero `Qwen3.8-35B-A3B-Q4_K_M.gguf`). El autor del paquete es `loom-draft` y el modelo base es una destilación de Qwen3.8 de 35B de parámetros totales con 3B activos, lo que indica una arquitectura Mixture of Experts (MoE) con cuantización Q4_K_M.

El problema que resuelve es la ejecución del GGUF original sobre GPU AMD Strix Halo mediante el stack Loom (`loom-serve`, `hrx-loom`), ofreciendo una API compatible con `/v1/chat/completions` de OpenAI y un rendimiento comparable a llama.cpp ROCm en decodificación y ligeramente superior en prefill. Es relevante ahora porque el paquete se publica como *draft runtime*: requiere compilar `loom-serve` desde un commit concreto de `loom-port` (`40c6eb6cf9`) y no funciona todavía con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin ese paso previo. El repositorio tiene un tamaño de 0,0 GB en Hugging Face, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es Qwen3.8-35B-A3B, presumiblemente transformer MoE; no se detalla en la informacion proporcionada) |
| Parametros totales | 35B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset de Loom); el modelo base permite hasta 65.536 en llama.cpp segun los argumentos de benchmark |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint `Qwen3.8-35B-A3B-Q4_K_M.gguf`) empaquetado como programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base ni sobre su proceso de entrenamiento en la informacion disponible. El nombre `Qwen3.8-35B-A3B-Distill` sugiere una destilacion de un modelo Qwen3.8 de 35B con 3B activos (patron MoE), pero no hay datos confirmados sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

Lo que si se detalla es la capa de despliegue: el paquete se genera con `loom-port` (commit `40c6eb6cf9`) contra `ROCm/hrx-system` (`4804a0259e`), sin LLM en el bucle de generacion. El runtime Loom sirve el GGUF sin modificarlo y expone una API OpenAI-style. En los benchmarks se indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no aplica (`n/a`).

## Capacidades

- Generacion de texto mediante API OpenAI-style `/v1/chat/completions`.
- Contexto de 40.960 tokens por peticion en el preset de Loom.
- Concurrencia de 1 peticion simultanea.
- Maximo de 4.096 tokens de salida (preset `max_tokens`).
- Tool calling: no determinado (`?`).
- Razonamiento / thinking: no determinado (`?`).
- Reasoning effort: no aplicable.
- Decodificacion especulativa: no aplicable (sin MTP head ni drafter).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la tiene).
- Entrada/salida de audio: no aplicable.
- Muestreo: no determinado (`?`).
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia local en GPU AMD Strix Halo: el paquete esta disenado para servir el GGUF Q4_K_M en runners Strix Halo via `loom-serve`, con 70,7 tok/s de decodificacion en prompt corto y 1.320 tok/s de prefill en documento de 1k, lo que lo hace adecuado para prototipado local en ese hardware.
- Servicio de chat con API compatible con OpenAI: al exponer `/v1/chat/completions`, se puede integrar como backend en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el cliente.
- Procesado de documentos largos: el prefill de 1.551 tok/s en documentos de 2k y 1.591 tok/s en 8k, junto con 40.960 tokens de contexto, permite resumir o analizar documentos extensos en una sola peticion.
- Evaluacion comparativa de runtimes: el paquete incluye benchmarks frente a llama.cpp ROCm (`llamacpp-rocm/b1408`) con la misma GPU y los mismos prompts, util para decidir entre motores de inferencia en produccion.
- Desarrollo y pruebas de kernels Loom: al incluir programas `.loom` generados, sirve como caso de prueba para validar `loom-serve` y el stack `hrx-system` en GPU AMD.
- Integracion con Lemonade: el flujo `lemonade pull loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom` permite desplegar el paquete desde el gestor de Lemonade una vez que la version publicada de `hrx-loom` incluya el commit requerido.

## Benchmarks y rendimiento

Los datos disponibles comparan Loom frente a llama.cpp ROCm `llamacpp-rocm/b1408` en AMD DevLab Dispatch Strix Halo a 85 W. Valores medianos de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 70,7 | -2 % |
| Decode tok/s, contexto 2k | 68,3 | -2 % |
| Decode tok/s, contexto 32k | 50,7 | -12 % |
| Prefill tok/s, documento 1k | 1.320,1 | +4 % |
| Prefill tok/s, documento 2k | 1.551,3 | +15 % |
| Prefill tok/s, documento 8k | 1.591,6 | +14 % |
| Prefill tok/s, documento 16k | 1.379,3 | +7 % |
| Prefill tok/s, documento 32k | 1.126,8 | +0 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | n/a | n/a |

Metodologia: mismos prompts, mismo runner y mismo GGUF en ambos motores; Loom con espera activa (`completion_spin_ns=4294967295`); llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos. Un margen dentro de +-3 % se considera empate. Medido el 2026-12-15 en runner X2-LA03-S01-D04. No se calculo roofline.

Las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card, lo que indica que no hay evidencia publicada de validacion frente a la referencia de llama.cpp.

## Requisitos de hardware

- GPU probada: AMD Strix Halo (DevLab Dispatch runner X2-LA03-S01-D04), limite de potencia de 85 W.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: AMD Strix Halo (unico hardware medido); no hay datos para A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: no confirmado; el unico hardware validado es Strix Halo, que es un SoC con memoria unificada, no una GPU discreta de consumo.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde `loom-port` commit `40c6eb6cf9`), Lemonade (`lemonade pull`), y llama.cpp ROCm como referencia comparativa.
- Latencia y throughput: decode 70,7 tok/s (prompt corto), 68,3 tok/s (2k), 50,7 tok/s (32k); prefill 1.320,1 tok/s (1k), 1.551,3 tok/s (2k), 1.591,6 tok/s (8k), 1.379,3 tok/s (16k), 1.126,8 tok/s (32k).
- Nota de despliegue: el paquete es un *draft runtime*; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia. Hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom` | 35B totales / 3B activos (segun nombre) | 40.960 tokens en Loom; 65.536 en llama.cpp | 70,7 tok/s decode, 1.320-1.591 tok/s prefill en Strix Halo | MIT | Paquete Loom en Hugging Face; requiere compilar `loom-serve` |
| `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF` (modelo base) | 35B totales / 3B activos (segun nombre) | no disponible | no disponible | no disponible | Hugging Face, GGUF Q4_K_M |
| llama.cpp ROCm `llamacpp-rocm/b1408` (motor, no modelo) | n/a | 65.536 (configurado en benchmark) | Referencia: Loom queda entre -12 % y +15 % segun metrica | n/a | Disponible como build ROCm |

No hay datos suficientes para comparar con alternativas de la misma categoria (otros modelos MoE de ~35B con ~3B activos) porque la informacion proporcionada no incluye especificaciones ni benchmarks de terceros.

## Limitaciones y advertencias

- Draft runtime: el paquete no funciona con `hrx-loom` 0.3.0 publicado ni con Lemonade sin compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`. Es un riesgo importante para produccion.
- Correctitud no validada: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay evidencia publicada de que la salida coincida token a token con la referencia de llama.cpp.
- Sin decodificacion especulativa: no hay MTP head en el GGUF ni drafter publicado para este modelo exacto.
- Concurrencia limitada a 1 peticion simultanea en el preset; el rendimiento con 4 streams no se midio.
- Entrada de imagen no soportada por Loom aunque el modelo upstream la tenga.
- Tool calling, razonamiento/thinking y muestreo marcados como "no determinado": no se puede asumir su funcionamiento en produccion.
- Contexto limitado a 40.960 tokens por peticion en el preset de Loom, inferior a los 65.536 que admite el modelo en llama.cpp.
- Licencia MIT declarada por el autor del paquete; no se especifica la licencia del modelo base en la informacion disponible, por lo que conviene verificar la del checkpoint `empero-ai/Qwen3.8-35B-A3B-Distill-GGUF` antes de uso comercial.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada al respecto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; tamano del repo 0,0 GB, lo que sugiere que los pesos no estan alojados en este repositorio.
- Benchmarks medidos en un unico tipo de hardware (AMD Strix Halo a 85 W) con runners que varian entre sesiones; no son extrapolables a otras GPU.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/empero-ai-Qwen3.8-35B-A3B-Distill-loom
- Modelo base: https://huggingface.co/empero-ai/Qwen3.8-35B-A3B-Distill-GGUF
- Repositorio `loom-port` (commit usado): https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/49463825396
- `info.json` con throughput y fuentes de medicion: referenciado en la model card como `info.json` dentro del repositorio.
