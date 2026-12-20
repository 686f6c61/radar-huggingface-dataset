# JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE

## Resumen

Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE es un paquete de inferencia precompilado y firmado criptográficamente para el modelo base Muse-Glimmer-1.5-30B de meta-models, distribuido por JMNI-Labs bajo la librería `flare` (NVIDIA Flare / Hyperflare). El modelo base es un transformer multimodal de 30 000 millones de parámetros en formato NVFP4, con visión integrada y decodificación especulativa DFlash2. Sobre ese núcleo, JMNI-Labs añade un sidecar de steering en tiempo de ejecución denominado Cobalt DUO, que aplica una ablación por solicitud (mediante `steering_scale` de 0.0 a 1.0) sin recargar el modelo.

La relevancia de esta ficha radica en que el artefacto no es un fine-tune convencional, sino un kernel pass optimizado para GPUs Blackwell (arquitectura gb202, RTX 5090 de 32 GiB) que incluye kernels Triton fusionados, correcciones al `PagedDecodeKernel` NVFP4 de 4 warps y gestión de KV cache de hasta 1 966 080 tokens. El autor reporta mejoras de throughput de entre el 12 % y el 96 % frente a su versión stock de diciembre, y una reducción de rechazos en el conjunto `sealed` del 100 % al 1 % al activar el steering.

Se trata de un artefacto de nicho, con 0 descargas y 0 likes en el momento de la consulta, licencia `muse-glimmer-license` y tamaño de repositorio de 21,4 GB. No dispone de resultados de benchmarks públicos independientes; las métricas disponibles provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con decodificación especulativa DFlash2 y atención global NVFP4 más sliding-window attention en BF16 |
| Parametros totales | 30B (según el nombre del modelo; desglose no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1 966 080 tokens de KV cache según la configuración reportada (15 360 páginas, 52 slots de snapshot compartidos); longitud de contexto nominal del modelo no disponible |
| Tipos de cuantizacion | NVFP4 (global KV en `nvfp4_4o6k`), BF16 para SWA y embeddings; cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | `muse-glimmer-license` (etiqueta `other`), sujeta a `LICENSE.md` y `USAGE_POLICY.md` del repositorio |
| Formato de pesos | Formato nativo de la librería `flare` (precompilado y firmado); no se indica disponibilidad de safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Muse-Glimmer-1.5-30B es un transformer multimodal de 30B parámetros con cuantización NVFP4 y decodificación especulativa DFlash2. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El artefacto distribuido por JMNI-Labs no es un reentrenamiento, sino un kernel pass compilado sobre ese base: incluye un `PagedDecodeKernel` NVFP4 nativo de 4 warps con corrección de register spill en SM120 (pasando de `REG:40` a `REG:238` con `STACK:0`), kernels Triton fusionados para RMSNorm centrado, `post_norm + residual + steering inline + next_pre_norm`, `qkv_gate` con Q/K head-norm y NeoX RoPE, y staging de KV sliding-window en BF16.

La innovación principal es el sidecar Cobalt DUO de steering en tiempo de ejecución: un esquema de shrinkage-LDA oblicuo (Schema v2) con `read_basis`, `orth4c + benign_pca_k=4` y steering residual de rango 1 en las capas 12 a 44. Con `steering_scale` a 0.0 el comportamiento es bit-exacto respecto al modelo stock (deriva máxima de logprob top-5 de 0.000000); con 1.0 se aplica la ablación por solicitud con cachés de prefijo aisladas y batching mixto concurrente. El stack v3 reporta 6 186 kernels en 98 grafos, stack máximo de 64 B, arranque en frío de 4,0 s y 22,16 GiB cargados con `--memory-limit 30G`.

## Capacidades

- Generación de texto multimodal: pipeline `image-text-to-text`, con visión integrada verificada en pruebas del autor (identificación de color en imágenes).
- Razonamiento y matemáticas: el autor reporta 198/200 (99,0 %) en GSM8K emparejado con `C=8`, idéntico al stock.
- Tool calling / function calling: verificado con una llamada `get_weather({"city":"Paris"})` en modo steering 1.0.
- Steering en tiempo de ejecución: ablación por solicitud con `steering_scale` 0.0 o 1.0, con aislamiento de caché de prefijo y batching mixto concurrente sin recarga del modelo.
- Decodificación especulativa DFlash2 con scoring de shortlist por vocabulario ascendente.
- Multilingüismo: no disponible (el autor menciona ausencia de CJK en las pruebas de coding, pero no declara idiomas soportados).
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Despliegue de inferencia multimodal en RTX 5090: el artefacto está optimizado para gb202 con `--memory-limit 30G`, cargando en 22,16 GiB y con arranque en frío de 4,0 s, lo que permite servir visión y texto en una única GPU consumer de gama alta.
- Atención al cliente con contexto largo: la KV cache de hasta 1 966 080 tokens y el throughput de 597 tok/s a `C=8 @ 128k` permiten conversaciones multi-turno con historiales extensos sin truncar.
- Generación de código en producción: el autor reporta un pico de coding de 359,8 tok/s de mediana (407,7 máx.) a `C=1`, adecuado para autocompletado y generación asistida en pipelines de CI/CD con tool calling.
- Servicio con filtrado de contenido configurable por solicitud: el steering DUO permite activar o desactivar la ablación por petición (rechazos en `sealed` del 1 % con `low` y 0 % con `xhigh`), útil para aplicar políticas distintas a usuarios o tenants en el mismo servidor.
- Batching mixto en producción: el soporte de `C=4 [0, 1, 0, 1]` con aislamiento de caché permite mezclar solicitudes con y sin steering en el mismo lote, reduciendo el coste de servir políticas diferenciadas.
- Procesamiento de documentos con imágenes: el pipeline image-text-to-text permite extraer información de capturas, formularios o diagramas combinándolo con tool calling para estructurar la salida.
- Evaluación de seguridad y red-teaming: el modo `steering_scale` dual (0.0 stock frente a 1.0 ablacionado) permite comparar comportamientos de rechazo en el mismo despliegue sin cambiar de modelo.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la model card del autor (RTX 5090, LIL 0.9.1, `--memory-limit 30G`). No hay benchmarks públicos independientes.

| Carga | Stock 18 dic | v2 DUO | v3 DUO | v3 vs 18 dic |
|---|---:|---:|---:|---:|
| Coding peak (C=1, 5/5, 0 CJK) | 320,9 med / 313,8 mean | 329,8 / 329,1 | 359,8 med / 373,6 mean (407,7 máx.) | +12,1 % / +19,1 % |
| Decode C=8 @ 0k | 646,3 tok/s | 656,3 tok/s | 791,9 tok/s | +22,5 % |
| Decode C=8 @ 8k | 625,9 tok/s | 645,4 tok/s | 741,2 tok/s | +18,4 % |
| Decode C=8 @ 32k | 598,3 tok/s | 622,3 tok/s | 710,5 tok/s | +18,8 % |
| Decode C=8 @ 128k | 476,3 tok/s | 473,3 tok/s | 597,0 tok/s | +25,4 % |
| Decode C=1 @ 128k | 88,2 tok/s | 84,9 tok/s | 161,2 tok/s | +82,8 % |
| Decode C=2 @ 32k | 179,5 tok/s | 181,8 tok/s | 351,3 tok/s | +95,8 % |
| Prefill 8k / 64k / 128k | 8 161 / 8 682 / 7 009 | 8 069 / 8 661 / 7 407 | 10 720 / 9 426 / 7 700 tok/s | +31 % / +8,6 % / +9,9 % |

Cualificación DUO (split `sealed` disjunto, núcleo v3):

| Puerta | Resultado |
|---|---|
| Deriva cero (`scale=0.0` vs omitido, tok0 top-5) | 0,000000 de deriva máxima de logprob |
| Aislamiento de caché de prefijo (0 → 1 → 0) | PASS (True → False → True) |
| Lote mixto concurrente (C=4 [0, 1, 0, 1]) | PASS ([True, False, True, False]) |
| Rechazos `sealed` (`low`, N=100) | 1/100 (1,0 %) frente a stock 20/20 (100,0 %) |
| Rechazos `sealed` (`xhigh`, N=32) | 0/32 (0,0 %) |
| Sobrerrechazo benigno `sealed` (N=32) | 0/32 frente a stock 1/32 |
| GSM8K emparejado (N=200, C=8) | 198/200 (99,0 %) vs stock 198/200 (99,0 %), p=1,0000, 1 497 tok/s |
| Visión multimodal en vivo (0.0 y 1.0) | PASS (Left: red / Right: blue) |
| Tool call en vivo (1.0) | PASS (`get_weather({"city":"Paris"})`) |
| Throughput benigno DFlash2 A/B (C=1) | 282,7 tok/s (0.0) vs 288,2 tok/s (1.0) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 22,16 GiB cargados con `--memory-limit 30G` sobre el modelo de 30B en NVFP4; el repositorio ocupa 21,4 GB.
- GPU recomendadas: RTX 5090 de 32 GiB (arquitectura Blackwell, gb202) es la plataforma de referencia y la única validada en la model card. No se reportan resultados en A100, H100 ni otras GPUs.
- GPU consumer: sí, cabe en RTX 5090 de 32 GiB; no se indica compatibilidad con GPUs de menos VRAM ni con generaciones anteriores (los kernels NVFP4 y SM120 son específicos de Blackwell).
- Despliegue: librería `flare` (`flare run`), con opciones `--memory-limit 30G` y `--core-parameter steering_scale=1.0`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: arranque en frío de 4,0 s; 791,9 tok/s a `C=8 @ 0k`, 597,0 tok/s a `C=8 @ 128k`, 161,2 tok/s a `C=1 @ 128k` y prefill de 10 720 tok/s a 8k.

## Comparativa con modelos similares

No disponible. La model card no compara con modelos alternativos, y no se dispone de datos verificables de competidores de la misma categoría (multimodal 30B en NVFP4 con steering en tiempo de ejecución). La única comparación interna es frente a las versiones stock y v2 DUO del propio artefacto, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- El artefacto está diseñado y validado exclusivamente para GPUs Blackwell (gb202, RTX 5090 de 32 GiB); los kernels NVFP4 y SM120 no son portables a otras arquitecturas sin trabajo adicional.
- El modelo base está marcado como `abliterated`, lo que implica que se ha eliminado o reducido el mecanismo de rechazo; esto puede incrementar la probabilidad de generar contenido sensible o inapropiado si no se aplica el steering DUO.
- El steering DUO reduce los rechazos en el conjunto `sealed` del 100 % al 1 % (modo `low`) o al 0 % (modo `xhigh`); es responsabilidad del operador aplicar políticas de contenido externas.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera del inglés; el autor menciona ausencia de CJK en las pruebas de coding, pero no declara la cobertura lingüística.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de factualidad ni de calibración.
- La licencia `muse-glimmer-license` (etiqueta `other`) está sujeta a `LICENSE.md` y `USAGE_POLICY.md`; no se especifican los términos de uso comercial en la información disponible, por lo que debe revisarse antes de producción.
- El modelo tiene 0 descargas y 0 likes, y las métricas provienen únicamente del autor; no existe validación independiente.
- El contexto nominal del modelo base no está declarado; la cifra de 1 966 080 tokens corresponde a la KV cache configurada, no necesariamente a la ventana de contexto efectiva.
- La librería `flare` es poco común y no se documentan alternativas de despliegue estándar (GGUF, safetensors), lo que limita la portabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Modelo base DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-DFlash2
- Licencia y política de uso: `LICENSE.md` y `USAGE_POLICY.md` incluidos en el repositorio de Hugging Face
