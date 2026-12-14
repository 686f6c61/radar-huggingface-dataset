# BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg es una cuantizacion EXL3 de terceros del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por el usuario BobClawblaw. El modelo base es un transformer MoE de DeepSeek con 384 expertos enrutados y top-6, que en su version nativa se distribuye con proyecciones densas en FP8 (escalas UE8M0 de 32x32) y expertos enrutados en FP4, con un total de 475,3 GiB de checkpoint.

La cuantizacion aplica EXL3 con codebook `mcg` y esquema mixto: 2,5 bits por peso (bpw) en los expertos MoE enrutados (`halves=5`, `mcg_5`), 6,0 bpw en las proyecciones densas (`attn.*`, `shared_experts.*`, `engram.wkv`, `halves=12`) y 8,0 bpw en el `lm_head` (`halves=16`, `mul1_16`, SNR de 42,98 dB). El objetivo declarado es ejecutar el modelo completo, con ventana de contexto de 1.048.576 tokens (1M), cache KV CSA2 para 4 streams y el drafter DSpark, dentro de la memoria unificada de 256 GB de un Apple Silicon (M3 Ultra / M5 Ultra), dejando las tablas Engram empaquetadas en SSD NVMe sin ocupar RAM cableada.

El resultado es un checkpoint de 175,3 GiB (167,3 GiB de pesos cableados) frente a los 475,3 GiB del original. La relevancia actual es que permite inferencia local de un modelo de escala frontera con contexto de 1M en hardware consumer de Apple Silicon, a costa de una degradacion medible de perplejidad (alrededor del 2 % global) y de depender de un runtime especifico (TensorFold `dsv41_metal`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 384 expertos enrutados y top-6, capas densas y tablas Engram externas; base `deepseek_v41` |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no se debe inferir de los pesos) |
| Parametros activos | No disponible (top-6 de 384 expertos enrutados, sin cifra oficial de parametros activos) |
| Longitud de contexto | 1.048.576 tokens (1M) bajo TensorFold `dsv41_metal` |
| Tipos de cuantizacion | EXL3 mixta con codebook `mcg`: 2,5 bpw en expertos MoE enrutados, 6,0 bpw en proyecciones densas, 8,0 bpw en `lm_head`; embeddings, norms, routers, torre de vision y `mtp.0..2` DSpark sin modificar (BF16/FP8+FP4 nativos) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3); tablas Engram empaquetadas en formato TensorFold para streaming desde SSD |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados y seleccion top-6, proyecciones densas en atencion y expertos compartidos, y una torre de vision. Incluye tres modulos `mtp.0..2` de tipo DSpark (drafter para decodificacion especulativa) y tablas Engram externas (`L1`, `L14`) almacenadas en los shards `model-00047/00048`, que en esta cuantizacion se mantienen sin modificar y se transmiten por streaming desde NVMe. La atencion usa cache CSA2 y el modelo base se distribuye en FP8 (escalas UE8M0 de 32x32) para capas densas y FP4 para expertos enrutados.

Esta cuantizacion no modifica el entrenamiento del modelo base; solo aplica cuantizacion post-entrenamiento con EXL3. La calibracion se realizo con Hessianos completos en cascada sobre 256 muestras mixtas de prosa, codigo, matematicas y razonamiento. El codebook `mcg` (`halves=5` en expertos, `halves=12` en densas, `halves=16` en `lm_head`) se eligio para habilitar los kernels Metal 4 NAX de MoE enrutado sin sobrecoste ALU (`mcg_5`) en TensorFold. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en contexto largo, hasta 1.048.576 tokens bajo TensorFold `dsv41_metal`.
- Generacion de codigo: el split de codigo obtiene Top-1 del 95,19 % y Top-5 del 99,66 % frente al modelo nativo en la evaluacion de logits.
- Razonamiento tecnico y matematico: el split "Technical" obtiene Top-1 del 88,60 % y Top-5 del 99,45 %.
- Capacidad de vision: la torre de vision se mantiene sin cuantizar y el servidor se arranca con la bandera `--vision`.
- Decodificacion especulativa mediante el drafter DSpark (`mtp.0..2`), configurable con `TF_DSV41_DRAFT_PLAIN_STREAMS=9`.
- Concurrencia: el servidor admite `--parallel 4` con cache KV CSA2 de 1M por stream en 256 GB, o `--parallel 2` con mas margen de memoria.
- Capacidades de tool calling, function calling y agentes: no disponibles en la informacion proporcionada.
- Multilingue: no disponible (idiomas no declarados).

## Casos de uso

- Analisis de repositorios completos: con 1M de contexto se puede cargar un codebase de gran tamano y hacer preguntas de arquitectura o refactorizacion sin trocear, aprovechando el split de codigo con Top-1 del 95,19 %.
- Asistencia de programacion local en Mac: ejecutar el modelo en un M3 Ultra / M5 Ultra de 256 GB permite autocompletado y generacion de codigo sin salida a la nube, con el drafter DSpark acelerando la decodificacion.
- Procesamiento de documentacion tecnica extensa: el split "Technical" mantiene Top-1 del 88,60 %, adecuado para resumir y consultar manuales, RFC o papers largos dentro de una sola ventana.
- Razonamiento multi-paso con contexto persistente: los 1M tokens y la cache KV CSA2 permiten mantener conversaciones largas y agentes con memoria de trabajo amplia; la concurrencia de 4 streams sirve para atender varias sesiones a la vez.
- Analisis de imagenes combinado con texto: la torre de vision sin cuantizar y el flag `--vision` habilitan tareas de vision-lenguaje (descripcion de capturas, extraccion de datos de diagramas) junto a razonamiento de texto.
- Evaluacion de cuantizaciones y reproducibilidad: el checkpoint incluye la evaluacion FP64 completa sobre 65.472 tokens y 129.280 de vocabulario, util como referencia para medir el impacto de EXL3 en tareas de investigacion.
- Servidor local de inferencia para desarrollo: `tensorfold-dsv41 serve` expone una API HTTP en el puerto 8888 con contexto de 1M, `--max-tokens 65536` y cache de prompt de 8 GiB, apta para integrarse en flujos de desarrollo internos.

## Benchmarks y rendimiento

Evaluacion de logits en FP64 sobre 65.472 tokens y el vocabulario completo de 129.280 tokens, comparando la cuantizacion `2.5 bpw mcg` con el modelo nativo `1214` FP8+FP4:

| Split | PPL nativo | PPL 2.5 bpw mcg | Delta PPL | KL FP64 | Rev KL | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overall | 7,191 | 7,331 | +1,953 % | 0,0683 | 0,0704 | 90,19 % | 99,43 % |
| Code | 2,222 | 2,244 | +0,984 % | 0,0465 | 0,0492 | 95,19 % | 99,66 % |
| Technical | 12,522 | 12,739 | +1,738 % | 0,0666 | 0,0673 | 88,60 % | 99,45 % |
| C4 | 13,492 | 13,785 | +2,175 % | 0,0753 | 0,0769 | 88,26 % | 99,22 % |
| Wiki | 7,123 | 7,331 | +2,926 % | 0,0849 | 0,0883 | 88,69 % | 99,38 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; la model card indica que la cualificacion con `recipe-harness --plan quick` a 1M de contexto en un M5 Ultra de 256 GB y los benchmarks `bench_dsv41.py` estan en progreso.

## Requisitos de hardware

- Memoria: objetivo de 256 GB de memoria unificada en Apple Silicon (M3 Ultra / M5 Ultra). El checkpoint ocupa 175,3 GiB, de los que 167,3 GiB son pesos cableados; hay que sumar la cache KV CSA2 de 1M por stream y el drafter DSpark. En Macs de 512 GB se puede aumentar la concurrencia.
- Ajuste del limite de memoria cableada de Metal: `sudo sysctl iogpu.wired_limit_mb=235520` antes de arrancar en equipos de 256 GB.
- Almacenamiento: las tablas Engram empaquetadas (`model-00047/00048`, unos 188 GiB) se transmiten desde SSD NVMe y no ocupan RAM cableada; se requiere un SSD rapido y espacio libre suficiente.
- GPU: no hay datos de despliegue en GPU NVIDIA (A100, H100, RTX 4090); el runtime documentado es TensorFold `dsv41_metal` sobre Metal 4 NAX, exclusivo de Apple Silicon.
- Opciones de despliegue: `tensorfold-dsv41 serve` con variables `TF_EXPERIMENTAL=deepseek`, `TF_DSV41_ENGRAM_DIR`, `TF_DSV41_ASSETS`, `TF_EXL3_FAST=1`, `TF_DSV41_CSA2_SGMM=1`, `TF_DSV41_DRAFT_PLAIN_STREAMS=9` y `TF_DSV41_CALIB=measure`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que las mediciones de cualificacion y throughput estan en progreso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo) | No disponible | No disponible en la informacion | FP8 denso + FP4 expertos, 475,3 GiB | No disponible en la informacion | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg | No disponible | 1.048.576 tokens | EXL3 safetensors, 175,3 GiB | MIT | Hugging Face (BobClawblaw) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad por cuantizacion: la perplejidad global sube un 1,953 % y la KL FP64 es de 0,0683; en Wiki el incremento llega al 2,926 %. El Top-1 baja al 90,19 % global y al 88,26 % en C4.
- Dependencia de runtime: requiere TensorFold `dsv41_metal` con Metal 4 NAX y kernels `mcg_5`; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI, lo que limita el despliegue a Apple Silicon.
- Dependencia de las tablas Engram: hay que empaquetar las tablas `1214` con el packer de TensorFold y apuntar `TF_DSV41_ENGRAM_DIR` / `TF_DSV41_ASSETS` al directorio correcto; las tablas de la version `1017` no son compatibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo base es de tipo generativo y las cuantizaciones agresivas (2,5 bpw en expertos) pueden aumentar errores en tareas sensibles.
- Sesgos: no evaluados ni documentados.
- Idiomas: no declarados; no se puede garantizar calidad multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y sus componentes (torre de vision, tablas Engram) deben verificarse por separado en el repositorio original.
- Estado del proyecto: la model card indica que la cualificacion a 1M de contexto y los benchmarks estandar estan en progreso; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.5bpw-dense6bpw-mcg
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- TensorFold PR #7717 (soporte Metal 4 NAX `dsv41_metal`): https://github.com/ashhart/TensorFold/pull/7717
