# AlAIAl/Muse-Glimmer-1.5-30B-abliterated-FLARE

## Resumen

Muse-Glimmer-1.5-30B-abliterated-FLARE es un core de inferencia empaquetado y firmado por el usuario AlAIAl a partir de dos modelos base: los pesos BF16 "abliterated" de `mrfakename/Muse-Glimmer-1.5-30B-abliterated` y la referencia de política de cuantización NVFP4 de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. El resultado es un artefacto distribuido en formato `core.safetensors` (directorio con 59 payloads, ~20 GB) pensado para el motor `hyperflare`/`flare` sobre GPUs SM120 (RTX 5090, RTX PRO 6000 Blackwell).

El modelo conserva la modalidad image-text-to-text (visión integrada) del modelo base, añade un drafter MTP DFlash2 empaquetado en MXFP8 para decodificación especulativa y aplica una cuantización mixta: MLPs de texto en NVFP4 (W4A4), atención/embed/lm_head/vision fc1 en W4A16_NVFP4, la mayor parte de la atención y fc2 de visión en MXFP8, y normas más torre de visión en BF16. La ventana de contexto declarada alcanza 1.048.576 tokens con un coste de KV de ~3 GiB gracias a un esquema hybrid-GDN.

Su relevancia es de nicho pero práctica: ofrece un paquete listo para ejecutar con firma Ed25519 verificable, receta de re-bake incluida y métricas medidas en una RTX 5090 (~498 t/s de decodificación con MTP activo). No es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue reproducible sobre un modelo base de 30B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención híbrida GDN; no se detalla más en la información disponible |
| Parametros totales | 30B (según nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Mixta: NVFP4 (W4A4) en MLPs de texto; W4A16_NVFP4 en atención/embed/lm_head/vision fc1; MXFP8 en atención y fc2 de visión; BF16 en normas y torre de visión; drafter MTP en MXFP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `core.safetensors/` (directorio con 59 payloads, ~20 GB); repo total 21.4 GB; incluye `MANIFEST.sha256` y `publisher.json` |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: reempaqueta los pesos BF16 abliterated de `mrfakename/Muse-Glimmer-1.5-30B-abliterated` siguiendo la geometría y escalas de la referencia `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, y le añade un drafter MTP `z-lab/Muse-Glimmer-30B-DFlash2` (pin `b54ffdd11fa9cfe2af370012e5763d492c904128`) empaquetado en MXFP8. El repack se realiza con `recipe/quant_qad.py` (718 tensores, error relativo L2 máximo de 0.1016 frente a la referencia BF16) y se cuece con `ignition export` sobre una RTX 5090, seguido de `ignition sign` para producir la firma de producción.

La política de cuantización es mixta y sensible a la capa: NVFP4 W4A4 en MLPs de texto, W4A16_NVFP4 en atención, embeddings, `lm_head` y `fc1` de visión, MXFP8 en la mayoría de atención y `fc2` de visión, y BF16 en normas y torre de visión. La decodificación especulativa se apoya en el drafter DFlash2 (ancho 6), con 259 de 436 tokens de borrador aceptados en la medición publicada. La "abliteration" (eliminación de direcciones de rechazo) proviene íntegramente del modelo base de mrfakename; el autor del repo solo actúa como transporte y reempaquetado.

## Capacidades

- Generación de texto en inglés con ventana de contexto de hasta 1.048.576 tokens.
- Entrada de imagen (pipeline `image-text-to-text`); se reportan pruebas de humo de forma y OCR superadas mediante `/v1/chat/completions`.
- Decodificación especulativa con drafter MTP DFlash2 integrado (ancho 6).
- Comportamiento "uncensored" derivado de la abliteración del modelo base (menor rechazo a peticiones).
- No se documentan tool calling, function calling, modo agente ni capacidades de audio en la información disponible.
- Multilingüismo: solo inglés declarado.

## Casos de uso

- Inferencia local de alta velocidad en RTX 5090: el core está optimizado para SM120 y reporta ~498 t/s de decodificación con MTP activo, adecuado para asistentes interactivos de baja latencia en una sola GPU consumer.
- Procesamiento de documentos largos con OCR: la ventana de 1.048.576 tokens y la torre de visión permiten ingerir imágenes de páginas escaneadas y mantener contexto extenso en una misma conversación.
- Análisis de imágenes con contexto masivo: al combinar visión y contexto de un millón de tokens, encaja en tareas de inspección de capturas, diagramas o documentos técnicos acompañados de texto extenso.
- Despliegue reproducible con verificación de integridad: el paquete incluye `MANIFEST.sha256`, `publisher.json` y firma Ed25519, útil en entornos donde se exige cadena de custodia del artefacto antes de servir el modelo.
- Re-bake y ajuste de cuantización: la carpeta `recipe/` (con `quant_qad.py`, `quant_w4a16.py` y `RECIPE_NOTES.md`) permite regenerar el core para otras builds del motor o validar el round-trip de cuantización.
- Investigación sobre abliteración y cuantización extrema: sirve como banco de pruebas para evaluar el impacto de W4A4/W4A16/MXFP8 mixto en un modelo multimodal de 30B con decodificación especulativa.
- Servicio HTTP local compatible con API de chat: se expone con `flare run core.safetensors --gpus 0 --host 127.0.0.1 --port 8081` y acepta peticiones en `/v1/chat/completions`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas métricas reportadas son de inferencia y cuantización:

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion (wall) | ~498 t/s | RTX 5090, C=4, MTP activo (DFlash2 ancho 6) |
| Tokens de borrador aceptados | 259 / 436 | Drafter DFlash2 |
| Coste de KV a contexto completo | ~3 GiB | Hybrid-GDN, 1.048.576 tokens |
| Error rel-L2 max vs BF16 | 0.1016 | Repack de 718 tensores |
| Pruebas de vision | Forma y OCR superadas | Via `/v1/chat/completions` |

## Requisitos de hardware

- VRAM estimada: ~20 GB de pesos en el core (repo de 21.4 GB); a contexto completo se añaden ~3 GiB de KV, por lo que en torno a 24 GB resulta ajustado y conviene una GPU de 32 GB o más para margen.
- GPU recomendadas: RTX 5090 (SM120, `gb202-tp1`) y RTX PRO 6000 Blackwell; el core está "family-baked" para ambas.
- Compatibilidad: exclusivamente SM120; no está pensado para A100, H100 ni RTX 4090.
- Motor de despliegue: `flare`/`hyperflare` (`flare run core.safetensors --gpus 0 --host 127.0.0.1 --port 8081`), con pin de binario `flare 0.5.0-r1` (sha256 `ff1d8d68...b6bd1`) y commit `1ed15f3d` de `Raydius/flare-local-inference`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~498 t/s de decodificación wall en RTX 5090 con C=4 y MTP activo; no se reporta latencia de prefill ni throughput de prompt.
- Verificación: requiere añadir la entrada de confianza en `~/.config/flare/trust.toml` (fingerprint `daee3376...418148`, namespace `AlAIAl`) para que `flare run` acepte la firma sin flags de omisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AlAIAl/Muse-Glimmer-1.5-30B-abliterated-FLARE | 30B | 1.048.576 | Texto + imagen | Apache-2.0 | Core FLARE firmado, solo SM120 |
| mrfakename/Muse-Glimmer-1.5-30B-abliterated | 30B | No disponible | Texto + imagen | No disponible | Pesos BF16 en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | Texto + imagen | No disponible | Referencia de cuantización NVFP4 |

La comparativa se limita a los modelos de la cadena de procedencia, ya que no se dispone de datos de alternativas externas en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en SM120 (RTX 5090 y RTX PRO 6000 Blackwell); no es portable a otras arquitecturas sin re-bake.
- El pin del binario es estricto: una build distinta de `flare` rechaza el manifiesto ("missing protobuf image profile"); para otra build hay que re-cocer desde `recipe/`.
- La abliteración puede degradar la calidad del modelo base y aumentar la probabilidad de respuestas inapropiadas; la calidad del "surgery" es responsabilidad de mrfakename, no del autor del repo.
- Solo inglés declarado; no hay evidencia de rendimiento multilingüe.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks publicados.
- La reproducibilidad del re-bake está verificada en la máquina del autor, pero debe validarse en otras builds del motor según `RECIPE_NOTES.md`.
- La firma Ed25519 es obligatoria: sin la entrada en `trust.toml`, `flare` rechaza el core; no se debe usar con flags de omisión de verificación en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica adopción muy limitada y poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlAIAl/Muse-Glimmer-1.5-30B-abliterated-FLARE
- Modelo base abliterated: https://huggingface.co/mrfakename/Muse-Glimmer-1.5-30B-abliterated
- Referencia NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter MTP: https://huggingface.co/z-lab/Muse-Glimmer-30B-DFlash2
- Recetas hyperflare: https://github.com/Raydius/hyperflare-recipes (rama `deploy`, receta `muse_glimmer_1_5_nvfp4`)
- Motor flare (fork): https://github.com/Raydius/flare-local-inference/tree/deploy
- Motor upstream: https://github.com/NVIDIA/hyperflare-inference
- Commit de pin: https://github.com/Raydius/flare-local-inference/commit/1ed15f3d568c3ee819eeadbd30708fc905504187
