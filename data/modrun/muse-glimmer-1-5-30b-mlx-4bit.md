# modrun/Muse-Glimmer-1.5-30B-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario modrun (TweakLabs). Convierte los pesos oficiales BF16 de Meta (licencia Apache 2.0) a cuantizacion afin de 4 bits con `group_size=64` y escalas/sesgos en BF16, repartidos en 4 shards safetensors alineados a 16 bytes para carga zero-copy mediante `mmap`. El objetivo es ejecutar un modelo de 30 000 millones de parametros con capacidades de imagen-a-texto en Macs Apple Silicon de 24-36 GB o mas.

La relevancia de esta ficha radica en que permite inferencia local de un modelo multimodal de escala 30B en hardware de consumo Apple, algo inviable en BF16. El repositorio ocupa 16,9 GB (16,86 GB segun la model card, con unos 15,6 GB de pesos de lenguaje) e incluye la torre de vision. La cuantizacion esta pensada para el motor `river` v0.2.0 (Swift 6 + Metal 4) y para runtimes MLX estandar.

No es un modelo nuevo: es un artefacto de cuantizacion. Las especificaciones de arquitectura, entrenamiento y benchmark del modelo base no se detallan en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base `muse_glimmer`; se preserva torre de vision y layout `model.language_model.*`, `lm_head.*`) |
| Parametros totales | Nombre del modelo indica 30B; recuento sin verificar, no confirmado en la model card |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine MLX (`group_size=64`, escalas/sesgos BF16); existe variante MLX-8bit del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` de Meta incluido en el repositorio) |
| Formato de pesos | Safetensors MLX, 4 shards, cabeceras alineadas a 16 bytes (0 tensores desalineados) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (tipo de transformer, atencion, datos de entrenamiento, tokens, RLHF/DPO u otras innovaciones). Lo unico verificable es que el artefacto es una cuantizacion post-entrenamiento: pesos BF16 oficiales de Meta convertidos a 4-bit affine MLX con `group_size=64` y escalas/sesgos en BF16, manteniendo el layout de claves original, incluida la torre de vision.

El pipeline declarado es `image-text-to-text`, lo que confirma que el modelo base es multimodal (entrada de imagen y texto, salida de texto). El repositorio incluye 4 shards safetensors con un total de 16,86 GB, de los cuales aproximadamente 15,6 GB corresponden a pesos de lenguaje. La carga zero-copy via `mmap` tarda 0,025 s en `river` v0.2.0. No se detalla si el modelo base emplea Mixture of Experts, atencion lineal u otras tecnicas.

## Capacidades

- Generacion de texto conversacional multimodal: el pipeline es `image-text-to-text`, por lo que admite imagen y texto como entrada.
- Razonamiento y modo "thinking": la model card menciona que el servidor HTTP de `river` soporta chat, razonamiento y herramientas; se infiere soporte de etiquetas think, aunque no se detalla.
- Tool calling / function calling: el servidor OpenAI-compatible de `river` declara soporte de herramientas.
- Servidor OpenAI-compatible con HTTP/SSE y hasta 4 slots (`--max-slots 4`) para servir conversaciones.
- Decodificacion especulativa: compatible con un drafter DFlash-2 de 4 bits (`block=16`) para acelerar la generacion con paridad greedy exacta.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente multimodal local en Mac Apple Silicon: permite consultar imagenes y texto sin enviar datos a la nube, aprovechando la torre de vision incluida y el motor `river`.
- Servidor OpenAI-compatible en estacion de trabajo: `river serve` expone endpoints HTTP/SSE con hasta 4 slots, integrable en aplicaciones existentes que usan el formato OpenAI.
- Aceleracion con decodificacion especulativa: cargando el drafter DFlash-2 (`--draft-block-size 16`) se alcanzan 90-120 tok/s en tareas de codigo y JSON en M5 Max, utiles para generacion interactiva.
- Analisis de documentos con imagen: al ser `image-text-to-text`, puede procesar capturas, diagramas o paginas escaneadas junto a instrucciones de texto.
- Prototipado y evaluacion local de un modelo 30B multimodal: uso en investigacion con un checkpoint de 16,9 GB en lugar de pesos BF16 de decenas de gigabytes.
- Extraccion estructurada tipo JSON: la model card reporta 119,9 tok/s en salida JSON greedy con decodificacion especulativa, escenario tipico de pipelines de extraccion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de rendimiento inferencial en `river` v0.2.0 sobre Apple M5 Max (128 GB):

| Configuracion | JSON (greedy) | Python (greedy) | Math (`low`) |
|---|---:|---:|---:|
| 4-bit MLX + DFlash-2 (`block=16`) | 119,9 tok/s | 90,4 tok/s | 70,4 tok/s |
| 4-bit MLX (M=1 sin drafter) | — | 28,7 tok/s | — |

Se indica paridad greedy exacta del 100% con decodificacion especulativa y carga zero-copy de 0,025 s.

## Requisitos de hardware

- Tamano en disco del repositorio: 16,9 GB (16,86 GB segun la model card); ~15,6 GB son pesos de lenguaje.
- VRAM/unified memory estimada: la model card apunta a Macs Apple Silicon de 24-36 GB o mas. No se infiere VRAM exacta a partir del recuento de parametros no verificado.
- GPUs recomendadas: hardware Apple Silicon (M-series) con Metal 4; se midio en Apple M5 Max de 128 GB.
- No cabe en GPU consumer NVIDIA segun el formato: los pesos son MLX, orientados a Apple Silicon; no se ofrecen variantes GGUF ni CUDA en la informacion.
- Opciones de despliegue: `river` v0.2.0 (Swift 6 + Metal 4, binario macOS arm64) y runtimes MLX estandar de Apple.
- Latencia y throughput: 28,7 tok/s en Python greedy (M=1) y hasta 119,9 tok/s en JSON con decodificacion especulativa.
- Para mayor precision: existe `modrun/Muse-Glimmer-1.5-30B-MLX-8bit` para Macs de 48-128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-4bit (esta ficha) | 30B (sin verificar) | No disponible | MLX 4-bit affine | Apache 2.0 | Apple Silicon / Metal |
| modrun/Muse-Glimmer-1.5-30B-MLX-8bit | 30B (sin verificar) | No disponible | MLX 8-bit | Apache 2.0 | Apple Silicon / Metal, 48-128 GB |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (sin verificar) | No disponible | BF16 | Apache 2.0 | General (pesos oficiales) |
| Alternativas de terceros de 30B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es una cuantizacion de 4 bits: introduce perdida de precision frente a BF16; para tareas sensibles se recomienda la variante 8-bit o los pesos base.
- El recuento de parametros no esta verificado y no debe derivarse de el ni el tamano de pesos ni la VRAM.
- Dependencia de Apple Silicon y Metal: no hay artefactos GGUF, CUDA ni TGI/vLLM en la informacion disponible.
- Licencia Apache 2.0, pero el repositorio incluye `USAGE_POLICY.md` de Meta que conviene revisar antes de uso comercial en produccion.
- Riesgo de alucinacion y sesgos del modelo base: no se documentan evaluaciones de seguridad ni sesgos en la informacion disponible.
- Idiomas soportados y contexto maximo no disponibles: no asumir cobertura multilingue ni ventanas largas.
- El modelo tiene 0 descargas y 0 likes y se creo el 31-12-2026; es un artefacto muy reciente y sin validacion comunitaria visible.
- La aceleracion con DFlash-2 requiere descargar y emparejar el drafter `modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit`; sin el, el rendimiento cae a ~28,7 tok/s en Python.

## Enlaces

- Modelo cuantizado: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-4bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante 8-bit: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-MLX-8bit
- Drafter DFlash-2: https://huggingface.co/modrun/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Motor `river`: https://huggingface.co/modrun/river
- Repositorio `river`: https://github.com/tweak-labs/river
- Coleccion Muse Glimmer 1.5 para Apple Silicon: https://huggingface.co/collections/modrun/muse-glimmer-15-for-apple-silicon-river
- TweakLabs: https://tweaklabs.org/models/
- Autor: https://huggingface.co/modrun
