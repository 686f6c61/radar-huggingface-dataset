# FujitsuPolycom/Inkling-2-Mini-Jetson-Flare

## Resumen

Inkling-2-Mini-Jetson-Flare es una cuantización específica y optimizada para el SoC NVIDIA Jetson Orin Nano (arquitectura SM87 / ga10b) del modelo multimodal Inkling-2-Mini de Thinking Machines. Mantiene el núcleo transformer MoE con bucles (looped MoE transformer) del modelo original, pero reemplaza los expertos por versiones ternarias con escalas afines de 8 bits por grupo (`b4b_10_u8s`), la atención y la visión en `Q4_0`, y añade un mecanismo de decodificación especulativa propio (`DSpark MTP`) junto con una caché de embeddings en GPU de 16.384 posiciones.

Su relevancia radica en que demuestra que un modelo multimodal con MoE y contexto largo puede ejecutarse de forma nativa en `flare`, sin dependencias de Python ni PyTorch, sobre un dispositivo de 8 GB de memoria unificada. El repositorio ocupa 20,1 GB, pero la descarga efectiva es de unos 6,2 GiB gracias a la deduplicación de pesos compartidos entre variantes (Xet/LFS). Se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped-transformer), multimodal visión + texto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE; el número de expertos activos no se detalla) |
| Longitud de contexto | Hasta 94,2K tokens en `ga10b`; 81,4K en `@c2`; 116,0K en `@text-only` (con `--memory-limit 0.95` y heap trimming `#1272`) |
| Tipos de cuantizacion | Expertos ternarios QAD con escalas afines 8-bit por grupo (`b4b_10_u8s`); atención, visión y DSpark MTP en `Q4_0`; KV attention en `K4V4` (trunk) y `K4V8` (draft rings); `FWHT-128` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye `kernels.safetensors` de 1,57–1,67 MiB compilados para SM87) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica una cuantización post-entrenamiento (`block_ptq1_0`) orientada a la GPU integrada del Jetson Orin Nano. Los expertos MoE se comprimen a valores ternarios con transformada de Walsh-Hadamard de 128 puntos (`FWHT-128`) y escalas afines de 8 bits por grupo (`b4b_10_u8s`). Las capas de atención global paginada (4) y de atención local con ventana deslizante en anillo (20) usan kernels directos `K4V4` que eliminan el staging en memoria compartida y reducen la contención de bancos, con cero derrames de registros SASS en los 1.008 kernels SM87 compilados. El prefill MoE `v6` elimina conversiones `I2FP` mediante desempaquetado de escalas con `PRMT`/`FADD` en registros uniformes, y el decode `v9` fusiona `W13 -> SwiGLU + FWHT-128 + Q8_128` para `M=1`.

La decodificación especulativa se implementa con `DSpark MTP` (multi-token prediction) y anillos de draft en `K4V8`, con 3 tokens de draft en las variantes con visión y 5 en la variante solo texto. Los embeddings se descargan a NVMe y se cachean en GPU mediante una tabla de 16.384 posiciones con asociatividad de 4 vías en `Q4_0`. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text).
- Procesamiento de imágenes y texto combinados (visión + texto).
- Soporte de tool calling / function calling (verificado con Tool-Call PASS en las variantes `ga10b` y `text-only`).
- Razonamiento multi-paso y agentes, con contexto largo de hasta 94,2K–116,0K tokens según variante.
- Decodificación especulativa integrada (`DSpark MTP`) para acelerar la generación.
- Capacidad de OCR: 4/4 en pruebas de reconocimiento de texto en imagen (2,72 s en `ga10b`, 2,23 s en `@c2`).
- Recuperación en contexto largo (NIAH) verificada hasta 65,1K tokens en frío en `@c2`.
- Ejecución sin runtime de Python ni PyTorch mediante el CLI `flare`.

## Casos de uso

- Asistente multimodal en el borde (edge): el modelo procesa imagen y texto en un Jetson Orin Nano de 8 GB, permitiendo aplicaciones de inspección visual o asistencia en campo sin conexión a la nube, gracias a sus 6,07 GiB de huella de VRAM y su ejecución nativa en `flare`.
- Atención al cliente con contexto largo: con hasta 94,2K tokens de KV en `ga10b` y 116,0K en `@text-only`, puede mantener conversaciones multi-turno extensas o procesar documentos largos en un dispositivo embebido.
- Generación de código asistida en entornos aislados: el soporte de tool calling verificado permite integrarlo en pipelines locales de CI/CD o asistentes de código sin dependencias de Python.
- Procesamiento de documentos con OCR: la capacidad de reconocimiento de texto en imagen (4/4 en pruebas) lo hace apto para digitalización y extracción de información en dispositivos de bajo consumo.
- Razonamiento agéntico multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa permite desplegar agentes locales que encadenan llamadas a herramientas.
- Prototipado e investigación en modelos MoE cuantizados: sirve como referencia reproducible para estudiar cuantización ternaria QAD, kernels SM87 y decodificación especulativa en hardware Jetson.
- Servicio concurrente de visión: la variante `@c2` con concurrencia C=2 y 59,2 tok/s agregados a 16K permite atender dos sesiones simultáneas de visión en el mismo dispositivo.

## Benchmarks y rendimiento

| Variante | Prefill en frío | Decode | Contexto máximo (KV) | Calidad |
|---|---|---|---|---|
| `ga10b` (por defecto) | 827 tok/s (2K) | 47,9 tok/s pico (D=3) | 94,2K tokens | 4/4 OCR (2,72 s), Tool-Call PASS |
| `c2` (`@c2`) | 773 tok/s (16K) | 59,2 tok/s agg (C=2, 16K) | 81,4K tokens | 4/4 OCR (2,23 s), NIAH 65,1K PASS, 0 leak |
| `text-only` (`@text-only`) | 827 tok/s (2K) | 44,2 tok/s pico (D=5) | 116,0K tokens | Tool-Call PASS |

Medido en Jetson Orin Nano Super 8 GB (SM87, 8 SMs, 1020 MHz bloqueado, chunk de prefill de 2.048 tokens, `cached_tokens=0`, `T=1.0`). Prefill en frío a 2K/8K/16K: 827/804/773 tok/s en `ga10b` y `text-only`; 827/804/763–773 tok/s en `c2`. Con `flare` estándar (`651d2b764989`), la capacidad KV usable es de 51,2K (`ga10b`), 53,4K (`c2`) y 97,5K (`text-only`). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,07 GiB en `ga10b`, 6,08 GiB en `@c2`, 5,88 GiB en `@text-only`.
- GPU recomendada: NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b); también funciona en AGX Orin de 32 GB o 64 GB con JetPack estándar.
- Cabe en GPU de consumo: sí, específicamente en Jetson Orin Nano 8 GB con `MAXN_SUPER` a 25 W; se recomienda la imagen `local-inference-lab/jetson-orin-slim` para disponer de 7.940 MiB de RAM unificada.
- Almacenamiento: SSD NVMe local (descarga de ~6,2 GiB); evitar microSD o recursos de red para las tablas de embeddings descargadas a disco.
- Opciones de despliegue: CLI `flare` (`651d2b764989` o posterior), con `@ga10b` explícito hasta que llegue la autodetección NVML de Tegra. No requiere Python ni PyTorch.
- Latencia y throughput: prefill de 827 tok/s a 2K y decode de 47,9 tok/s pico en `ga10b`; 59,2 tok/s agregados en `c2` a 16K; 44,2 tok/s pico en `text-only`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Jetson-Flare | no disponible (MoE) | 94,2K–116,0K | 47,9 tok/s decode, 827 tok/s prefill (Jetson Orin Nano) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`thinkingmachines/Inkling-2-Mini`) |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base `thinkingmachines/Inkling-2-Mini`, del que este repositorio es una cuantización optimizada para Jetson. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo base es un LLM multimodal y cabe esperar el riesgo habitual, pero no hay evaluación publicada.
- Limitaciones de contexto: la capacidad KV depende de la variante y de la versión de `flare`; con `flare` estándar baja a 51,2K–97,5K tokens. La variante `@c2` reduce el contexto máximo a 81,4K.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini`.
- Requiere hardware específico: solo funciona en Jetson Orin (SM87 / ga10b); no es portable a otras GPU sin recompilación de kernels.
- Dependencia de versión de runtime: algunas capacidades (94,2K de KV, heap trimming) requieren builds de `flare` con el PR `#1272`; en `flare` estándar la capacidad es menor.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- El repositorio tiene 19 descargas y 0 likes, lo que indica un modelo muy reciente y poco validado por la comunidad.
- En el dispositivo de 8 GB es necesario vaciar las cachés de página de Linux antes del arranque y pasar `@ga10b` explícitamente.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Inkling-2-Mini-Jetson-Flare
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
