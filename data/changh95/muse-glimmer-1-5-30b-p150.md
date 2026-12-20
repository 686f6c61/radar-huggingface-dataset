# changh95/Muse-Glimmer-1.5-30B-p150

## Resumen

Muse-Glimmer-1.5-30B-p150 es un paquete de despliegue (port de terceros) que permite ejecutar el modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs sobre una única tarjeta Tenstorrent Blackhole p150. El modelo base es un LLM causal denso de 29,8B parámetros (27,85B de texto más un codificador de visión ViT-G/14 de 1,92B y 50 capas) con una ventana de contexto nativa de 1.048.576 tokens (1M), orientado a flujos agénticos, generación de código, razonamiento y comprensión de imágenes.

El paquete no contiene pesos propios: descarga los checkpoints originales de `meta-models/Muse-Glimmer-1.5-30B` (59,6 GB) y el modelo borrador oficial DFlash-2 `Muse-Glimmer-1.5-30B-assistant` (5,54 GB) bajo Apache-2.0, y los convierte localmente en imágenes de pesos para dispositivo. La ejecución se realiza con `tt-lab-muse-glimmer` v1.1, un programa C++20 bare-metal con firmware RISC-V BRISC/TRISC embebido, sin Python, PyTorch, tt-metal ni Docker en tiempo de ejecución.

Su relevancia radica en que demuestra inferencia multimodal de contexto 1M y decodificación especulativa completamente en dispositivo sobre hardware Tenstorrent, con cifras concretas: 1.058 tok/s de prefill en frío a 8K, 416 tok/s a 142K en Needle-in-a-Haystack y hasta 71,1 tok/s de generación con DFlash-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso multimodal; 52 capas de texto con esquema `[SWA, SWA, SWA, Global]` (39 capas sliding-window de 2.048 con NeoX-RoPE y 13 capas Global NoPE de contexto completo) más ViT-G/14 de 50 capas |
| Parametros totales | 29,8B (27,85B LLM de texto + 1,92B codificador de visión) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantizacion | BF16 para los anillos SWA-2048 (39) y BFP8 para las capas Global NoPE KV (13); imágenes de pesos de dispositivo de 18,48 GiB (`default`) y 14,89 GiB (`fast`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (sujeta a `USAGE_POLICY.md` de Meta) |
| Formato de pesos | Checkpoints originales en el repositorio upstream; imágenes de pesos de dispositivo generadas localmente en `~/.cache/tt-model/muse-glimmer-1.5-30b-p150/device-images/` |

Otras especificaciones del LLM: `H = 6.656`, SwiGLU `I = 19.968`, GQA `32 Q / 2 KV`, `head_dim = 128`, vocabulario de 202.048 tokens, gated attention output, scaleless QK-RMSNorm y logit softcap de 20,0.

## Arquitectura y entrenamiento

La arquitectura del LLM es un transformer causal denso con atención híbrida: de las 52 capas de texto, 39 usan atención de ventana deslizante de 2.048 tokens con NeoX-RoPE y 13 son capas Global NoPE de contexto completo, lo que permite sostener 1M de tokens sin que el coste de atención crezca de forma cuadrática en todas las capas. El modelo incorpora GQA con 32 cabezas de consulta y 2 de clave/valor, SwiGLU, gated attention output, QK-RMSNorm sin escala y logit softcap de 20,0. La torre de visión es un ViT-G/14 de 50 capas y 1,92B parámetros que se ejecuta en el propio dispositivo.

El paquete incluye decodificación especulativa DFlash-2 con el modelo borrador oficial `Muse-Glimmer-1.5-30B-assistant`, con `block_size = 16`, convolución agrupada en la SFPU de hardware y QK-norm/RoPE en dispositivo, con paridad greedy bit-exacta 64/64. También soporta decodificación restringida por gramática JSON Schema 2020-12 y caché de prefijo en dispositivo (48-64 ranuras de snapshot SWA) y en host (hasta 6 GiB de snapshots).

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card remite a la ficha original de Meta para los detalles de entrenamiento. El modelo base expone un parámetro `reasoning_effort` configurable.

## Capacidades

- Generación de texto y razonamiento con `reasoning_effort` configurable.
- Generación y comprensión de código, con decodificación especulativa optimizada para código Python (hasta 71,1 tok/s).
- Comprensión de imágenes mediante el codificador ViT-G/14 de 50 capas en dispositivo (TTFT de 985-992 ms para una imagen de 448 x 448).
- Contexto ultra largo de 1.048.576 tokens, validado con Needle-in-a-Haystack a 142K.
- Tool calling y flujos agénticos de múltiples pasos.
- Generación estructurada con gramática JSON Schema 2020-12.
- Decodificación especulativa DFlash-2 en dispositivo con paridad greedy bit-exacta.
- Caché de prefijo en dispositivo y en host con reutilización en caliente sub-segundo a 8K-32K.
- Compatibilidad con clientes OpenAI y Anthropic para servir el modelo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar contratos, informes o bases de código de hasta 1M de tokens en una sola pasada, con prefill de 416 tok/s a 142K, lo que permite preguntas sobre documentos completos sin troceado ni recuperación.
- Generación de código en producción: con tool calling y JSON Schema 2020-12, puede integrarse en pipelines de CI/CD para generar parches, validar salidas estructuradas y ejecutar llamadas a herramientas con formato garantizado.
- Agentes autónomos multi-paso: el soporte de tool calling, razonamiento con `reasoning_effort` y contexto de 1M permite mantener el estado de tareas largas y el historial completo de herramientas sin resumir.
- Comprensión de imágenes en local: el ViT-G/14 en dispositivo (985-992 ms de TTFT a 448 x 448) permite clasificar, describir o extraer información de imágenes en entornos aislados u offline.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y caché de prefijo en caliente (replay sub-segundo a 8K-32K) reducen la latencia en sesiones repetidas.
- Servido local u offline en hardware Tenstorrent: el binario bare-metal sin Python ni Docker permite desplegar en entornos restringidos desde clientes compatibles con OpenAI o Anthropic.
- Extracción de datos estructurados: la decodificación restringida por gramática JSON Schema 2020-12 garantiza salidas válidas para ingestión en bases de datos o APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card remite a la ficha original de Meta. Sí se publican métricas de rendimiento del port:

| Metrica | Valor |
|---|---|
| Prefill en frío HTTP a 8K | 1.058 tok/s |
| Prefill PF2 en dispositivo a 8K | 1.202 tok/s |
| Prefill a 32K | 814 tok/s |
| Prefill a 142K (Needle-in-a-Haystack) | 416 tok/s |
| TTFT de visión (448 x 448) | 985-992 ms |
| Generación con DFlash-2 (`default`) | 61,5-71,1 tok/s |
| Generación con DFlash-2 (`fast`) | 70,4 tok/s |
| Paridad greedy DFlash-2 | 64/64 bit-exacta |
| RSS del servidor tras arranque | 166 MiB (714 MiB pico en 142K + visión) |
| Arranque en caliente (`fast` / `default`) | ~38,6 s / ~50,6 s en almacenamiento de red a 480 MiB/s |

## Requisitos de hardware

- Una tarjeta Tenstorrent Blackhole p150 con los 120 tiles Tensix utilizables y el driver tt-kmd 2.10 o superior.
- Linux x86-64 con AVX2 y glibc 2.35 o superior (Ubuntu 22.04 o posterior).
- Una hugepage libre de 1 GiB por servidor (`/sys/kernel/mm/hugepages/hugepages-1048576kB/free_hugepages` >= 1), usada como búfer DMA de host.
- Memoria de host: 16 GB mínimo, 32 GB recomendado; hasta 6 GiB adicionales para snapshots de caché de prefijo.
- Disco: unos 86 GiB para el perfil `default` y 82 GiB para `fast` (checkpoint base de 59,6 GB, borrador DFlash-2 de 5,54 GB e imágenes de dispositivo de 18,48 GiB / 14,89 GiB más 1,45 GiB de imágenes DFlash-2 cacheadas).
- No cabe en GPU de consumo: requiere hardware Tenstorrent Blackhole p150; no se documenta despliegue en GPU NVIDIA ni en llama.cpp, Ollama, vLLM o TGI.
- Despliegue mediante `tt-model pull` / `serve` / `check` / `stop` (tt-model-manager v6) o bash con `install.sh` / `run.sh`; el binario `bin/tt-lab-muse-glimmer` es precompilado para GLIBC_2.35.
- Carga de pesos por DMA PCIe de 8 canales en paralelo (>11 GB/s de DMA de dispositivo), limitada por el ancho de banda del almacenamiento.
- Primer arranque: descarga de checkpoints y conversión local en CPU de las imágenes de pesos (~4 min, determinista y reanudable).

## Comparativa con modelos similares

No hay datos de benchmarks de calidad del modelo base en la información disponible, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Vision | Licencia | Dispositivo de despliegue |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 29,8B denso | 1.048.576 | Si (ViT-G/14) | Apache-2.0 (con USAGE_POLICY de Meta) | No especificado en la informacion |
| Muse-Glimmer-1.5-30B-p150 | 29,8B denso | 1.048.576 | Si (ViT-G/14) | Apache-2.0 (con USAGE_POLICY de Meta) | Tenstorrent Blackhole p150 |
| Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | No disponible | Apache-2.0 (con USAGE_POLICY de Meta) | Borrador DFlash-2 sobre p150 |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Es un port de terceros no afiliado ni respaldado por Meta; la ficha original de Meta es la referencia para detalles de entrenamiento y benchmarks base.
- La licencia Apache-2.0 está sujeta al `USAGE_POLICY.md` de Meta, que condiciona el uso comercial y debe revisarse antes de producción.
- Hardware exclusivo: solo funciona en una Tenstorrent Blackhole p150 con driver tt-kmd 2.10 o superior; no hay soporte documentado para GPU NVIDIA, AMD ni CPU.
- Requisitos de disco elevados (82-86 GiB) y de una hugepage de 1 GiB libre por servidor; el servidor se niega a arrancar sin ella.
- El primer arranque requiere descarga de 65 GB y conversión local de ~4 minutos; los arranques posteriores dependen del ancho de banda del almacenamiento (~38,6-50,6 s en almacenamiento de red a 480 MiB/s).
- El repositorio tiene 0 descargas y 0 likes, y el tamaño del repo es 0,0 GB: no hay validación comunitaria del paquete.
- Riesgo de alucinación y sesgos del modelo base: no disponible en la información proporcionada.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- El modelo borrador DFlash-2 es opcional (`--no-dflash`); sin él se pierde la aceleración de decodificación especulativa.
- La paridad bit-exacta publicada (64/64) es en modo greedy; no se documenta el comportamiento en muestreo.

## Enlaces

- Repositorio del paquete: https://huggingface.co/changh95/Muse-Glimmer-1.5-30B-p150
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Código fuente incluido en el paquete: `extra_code/tt_lab_muse_glimmer/`
