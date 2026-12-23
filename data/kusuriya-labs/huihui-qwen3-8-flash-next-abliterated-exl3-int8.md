# kusuriya-labs/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8

## Resumen

Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8 es una cuantización de precisión mixta (EXL3-INT8, 3,05 bits por peso) del modelo huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. La publica kusuriya-labs y está empaquetada en una única rama (`main`) que incluye los pesos del tronco, la tabla PLE N-gram (per-layer embedding) y el tokenizador, de modo que una sola descarga deja el modelo listo para su motor de inferencia.

El interés de esta ficha radica en que no es un checkpoint estándar: los pesos usan el formato EXL3-INT8 (`mul1 = 0x00DCD12D`) y ngram-q v1, y solo son cargables con el runtime `shelf` de kusuriya-labs. No funcionan con Transformers estándar, vLLM ni ExLlamaV3 upstream. Además, el modelo base ha sido sometido a *abliteration* (eliminación de mecanismos de rechazo), por lo que sus filtros de seguridad están deliberadamente relajados.

El repositorio ocupa 79,94 GiB repartidos en 40 ficheros: 55,36 GiB de pesos del tronco, 24,43 GiB de tablas PLE N-gram y unos 0,23 GiB de tokenizador, plantillas y configuración. El pipeline declarado es `image-text-to-text`, con soporte de visión y MTP (multi-token prediction) también cuantizados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (`self_attn` / `linear_attn` / `indexer`), expertos compartidos (`shared_expert`), hyper connections y PLE (per-layer embedding) con tabla N-gram de 4-gramas; no se detalla si es MoE denso o disperso |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3-INT8 a 3,05 bpw en el tronco (protección 5-bit en `self_attn`, `linear_attn`, `indexer` y `shared_expert`); `embed_tokens` en Int8W32 (escala cada 32 filas); hyper connections en bf16; tablas PLE en ngram-q v1 (4-bit Lloyd-Max con escala FP16 por fila) |
| Idiomas soportados | Inglés y japonés (según la model card) |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | safetensors (7 shards del tronco + 16 tablas PLE), indexados por `model.safetensors.index.json` y `ngram_manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente combina mecanismos de atención lineal (`linear_attn`) con atención clásica (`self_attn`) e `indexer`, más un `shared_expert` y conexiones de tipo hyper connection. Sobre esa base se añade un módulo PLE que inyecta una tabla N-gram de 4-gramas: 16 cabezas de 160 dimensiones, con aproximadamente 320,0 millones de filas en total, codificadas en 4 bits mediante cuantización Lloyd-Max y escalas FP16 por fila. Ese componente se distribuye en 16 ficheros `table_0000.safetensors` a `table_0015.safetensors` y se describe en `ngram_manifest.json`.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo original. Lo que sí documenta la card es el proceso de cuantización: calibración con 250 muestras de 2048 tokens (seed 0, `sigma_reg` 0,025), finalizada el 18 de diciembre de 2026, con asignación tensor a tensor registrada en `quantization_config.json` y el informe de ejecución en `quantize_report.json`. El paso previo de *abliteration* se realizó sobre Qwen/Qwen3.8-Flash-Next con una implementación simplificada que no emplea TransformerLens, según el repositorio remove-refusals-with-transformers.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno, con plantilla de chat propia (`chat_template.jinja`).
- Comprensión de imagen y texto (`image-text-to-text`), con el módulo de visión cuantizado en el mismo formato EXL3-INT8.
- Predicción multi-token (MTP), también cuantizada, orientada a acelerar la decodificación.
- Refuerzo de contexto mediante la tabla PLE N-gram de 4-gramas, que aporta información de secuencias locales al modelo.
- Capacidades multilingües limitadas a inglés y japonés según la model card.
- Comportamiento sin filtros de rechazo (*abliterated*): responde a peticiones que el modelo original rechazaría.
- No hay información disponible sobre soporte de tool calling, function calling ni uso en agentes.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se comporta una versión sin mecanismos de rechazo frente a la original, comparando respuestas en un entorno controlado y con supervisión humana.
- Evaluación de cuantización extrema: con 3,05 bpw en el tronco y 4 bits en las tablas PLE, sirve para medir la degradación de calidad frente al checkpoint bf16 en tareas de generación y visión.
- Procesamiento de documentos con imagen en japonés e inglés: el pipeline `image-text-to-text` permite extraer y resumir texto de capturas o escaneos en esos dos idiomas.
- Prototipado de inferencia con `shelf`: útil para validar el runtime y el formato EXL3-INT8 antes de desplegar variantes más grandes, ya que todo el material llega en una sola descarga sin `--revision`.
- Experimentos de decodificación especulativa con MTP: el módulo multi-token prediction cuantizado permite medir ganancias de throughput en el servidor `shelf-server`.
- Generación creativa sin restricciones temáticas en entornos de prueba cerrados, donde el equipo asume el riesgo de contenido sensible y aplica monitorización en tiempo real.
- Benchmarking de atención lineal frente a atención clásica: la convivencia de `linear_attn`, `self_attn` e `indexer` facilita estudios comparativos de coste y calidad por tipo de capa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 79,94 GiB en disco (55,36 GiB de tronco + 24,43 GiB de tablas PLE + 0,23 GiB de configuración y tokenizador).
- La VRAM necesaria para inferencia no está documentada; como referencia de orden de magnitud, los pesos en disco suman unos 80 GiB, por lo que un despliegue completo exige GPUs con más de 80 GB de memoria (A100 80GB, H100 80GB o H200).
- No cabe en GPUs de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) si se carga el conjunto completo; no hay datos de variantes parciales ni de offload a CPU.
- El único runtime documentado es `shelf` (`./build/shelf-server --model-dir "$MODEL_DIR" --moe-host-experts 384 --port 8080`). No es compatible con Transformers estándar, vLLM ni ExLlamaV3 upstream.
- No se dispone de cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusuriya-labs/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8 | No disponible | No disponible | EXL3-INT8 + ngram-q (solo `shelf`) | Qwen Community License 1.0 | Hugging Face, 25 descargas |
| huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated | No disponible | No disponible | Safetensors sin cuantizar (modelo base) | Qwen Community License 1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Safetensors (modelo original) | Qwen Community License 1.0 | Hugging Face |

La comparativa se limita a la cadena de derivación del propio modelo, ya que no se han proporcionado datos de parámetros, contexto ni rendimiento de alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo está *abliterated*: los filtros de seguridad están relajados de forma deliberada y puede producir contenido sensible o polémico. La propia card desaconseja su uso en espacios públicos o con menores y recomienda entornos de investigación y pruebas controladas.
- No hay garantía de seguridad en las salidas; se recomienda monitorización en tiempo real.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de fidelidad ni de benchmarks.
- Idiomas limitados a inglés y japonés; no hay datos de cobertura en castellano.
- La cuantización a 3,05 bpw en el tronco y 4 bits en las tablas PLE implica una pérdida de precisión no medida frente al checkpoint bf16.
- Los pesos solo son cargables con el runtime `shelf`; no funcionan con Transformers, vLLM ni ExLlamaV3 upstream, lo que restringe las opciones de despliegue.
- La licencia Qwen Community License 1.0 impone condiciones propias que deben revisarse antes de cualquier uso comercial.
- La longitud de contexto no está documentada, por lo que no se puede planificar su uso en tareas de contexto largo.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar tamaño ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kusuriya-labs/Huihui-Qwen3.8-Flash-Next-abliterated-EXL3-INT8
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3.8-Flash-Next-abliterated
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime shelf: https://github.com/kusuriya-labs/shelf
- Implementación de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
