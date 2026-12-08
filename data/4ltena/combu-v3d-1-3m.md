# 4ltena/combu-v3d-1.3m

## Resumen

Combu v3d-1.3M es un modelo de lenguaje de generación de texto de 1,3 millones de parámetros desarrollado por el usuario 4ltena, diseñado específicamente para la conversión de texto en japonés (IME, *Input Method Editor*). Forma parte de la familia Combu v3 (DeltaStream), una propuesta de arquitectura "Zero-Transformer" que prescinde de la atención tradicional, de la caché KV y de la función softmax, sustituyéndolas por mezcladores temporales recurrentes y convolucionales.

El modelo se presenta como la variante 100 % densa (sin MoE) de la familia, pensada para regímenes en los que el modelo completo cabe en caché L2 (~1,3M de parámetros). Según el autor, en pruebas con un motor propio en Rust sobre entradas idénticas, esta variante densa alcanza una latencia p50 de 0,72 ms y p95 de 1,78 ms, superando a una variante Micro-MoE de la misma familia (0,80 ms) y a un transformer denso de 1,49M con batching de 4 tokens (0,93 ms).

Es relevante por su enfoque radicalmente distinto al *transformer* estándar y por su orientación a *edge AI*: estado recurrente constante de ~28 KB en FP32 y ausencia total de caché KV. No obstante, en el momento de redactar esta ficha el repositorio es solo un andamiaje (*scaffold*): contiene configuración, código de modelado, tokenizador y model card, pero los pesos entrenados (`safetensors` / `Q8_0 .dsv3`) aún no se han subido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeltaStream (Zero-Attention, Zero-KV-Cache, Zero-Softmax); FFN densa SwiGLU |
| Parametros totales | 1.296.049 (~1,30M); embedding factorizado con pesos atados 8.704 x 40 -> 160 |
| Parametros activos | No aplica (100 % denso, 0 % MoE); tronco activo por token ~0,89M |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (formato `.dsv3`); otros no disponibles |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` y `Q8_0 .dsv3` (anunciados, aún no publicados) |

## Arquitectura y entrenamiento

La arquitectura DeltaStream abandona el mecanismo de atención: no hay atención, ni caché KV, ni softmax. El modelo consta de 4 capas físicas con 2 bucles de pesos atados (8 capas efectivas, patrón `0101`), combinando MinGRU y DeltaNet. Los mezcladores temporales son un Causal ConvGate aislado por segmentos con kernel k=5, un MinGRU y un DeltaNet con compuerta de bajo rango (H=4, d_k=16, d_v=32). La FFN es 100 % densa con SwiGLU (dense_ff = 288, cero expertos enrutados).

Incorpora una memoria léxica de tipo *engram* de bigramas con 3 hashes en la capa 0 (1.024 x 16 x 3, espacio de direcciones virtual de 1,07B) y un estado recurrente constante de ~28 KB en FP32 (0 B de caché KV). El tokenizador es `kototok-ime-8k` con vocabulario V = 8.704 y tokens especiales BOS=8698, REV_BOS=8699, EOS=8700, PAD=8697. El *scoring* usa Shifted Self-Norm aprendible (S_NRM) y Bidirectional Divergence-Span (BiDIV). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto orientada a conversión de entrada japonesa (IME): predicción y transformación de candidatos de texto.
- Modelado de lenguaje causal con logits por token (pipeline `text-generation`).
- Estado recurrente constante, adecuado para inferencia de baja latencia en dispositivos con recursos limitados.
- Memoria léxica de bigramas mediante engram de hashes para capturar dependencias locales.
- Soporte de *scoring* bidireccional (BiDIV) y normalización aprendible (S_NRM).
- Capacidades multilingües: solo japonés declarado.
- Tool calling, agentes, visión, audio y modo *thinking*: no disponibles.

## Casos de uso

- Conversión IME en teclados móviles y de escritorio: el modelo convierte lecturas kana en candidatos kanji con latencia sub-milisegundo (p50 0,72 ms), adecuado para integración en el motor de entrada sin bloquear la interfaz.
- Predicción de siguiente carácter en editores de texto japoneses: el estado recurrente de ~28 KB permite mantener contexto entre pulsaciones sin caché KV, reduciendo el consumo de memoria en el cliente.
- Autocompletado en aplicaciones de mensajería: dado su tamaño de 1,3M de parámetros, puede ejecutarse íntegramente en CPU o en GPU integrada dentro de una app móvil.
- Corrección ortográfica y normalización de texto japonés: el engram de bigramas y el scoring BiDIV permiten puntuar variantes de una misma lectura y elegir la más probable.
- Filtrado y puntuación de candidatos en pipelines de procesamiento de lenguaje natural en el borde (*edge*): el modelo puede actuar como *reranker* ligero de hipótesis generadas por otros sistemas.
- Prototipado e investigación de arquitecturas sin atención: sirve como banco de pruebas reproducible para estudiar alternativas al transformer en regímenes de caché L2, gracias a su licencia Apache 2.0 y a su código de modelado incluido en el repositorio.
- Inferencia en dispositivos embebidos: con estado recurrente constante y sin caché KV, encaja en entornos con memoria muy restringida donde un transformer equivalente no cabría.

## Benchmarks y rendimiento

El autor publica comparativas de latencia (no de calidad) medidas con un motor propio en Rust sobre entradas idénticas (`real_250_items.tsv`, `S_NRM`):

| Modelo | Latencia p50 | Latencia p95 | Notas |
|---|---|---|---|
| Combu v3d-1.3M (denso) | 0,72 ms | 1,78 ms | 100 % denso, sin sobrecarga de router |
| Combu v3 Micro-MoE (1+7) | 0,80 ms | no disponible | Con enrutado y gather |
| Transformer denso 1,49M (batch 4) | 0,93 ms | no disponible | 1,30x más lento que v3d-1.3M |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB en FP32 para los 1,3M de parámetros, más ~28 KB de estado recurrente; en Q8_0, del orden de 1,3 MB para los pesos.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo está pensado para CPU y aceleradores de borde (NPU, GPU integradas).
- Cabe en cualquier GPU de consumo e incluso en microcontroladores con suficiente memoria; no requiere A100 ni H100.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (según el quickstart del autor); el formato `.dsv3` sugiere un motor propio en Rust. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: p50 0,72 ms y p95 1,78 ms por elemento según el autor, en régimen residente en caché L2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Combu v3d-1.3M | 1,30M (denso) | no disponible | Apache 2.0 | Scaffold; pesos pendientes |
| Combu v3 Micro-MoE (1+7) | no disponible | no disponible | no disponible | Misma familia; p50 0,80 ms |
| Transformer denso 1,49M (referencia del autor) | 1,49M | no disponible | no disponible | Referencia de benchmark; p50 0,93 ms con batch 4 |

No se dispone de comparativas con modelos de la misma categoría fuera de la familia Combu en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un andamiaje: los pesos entrenados no están publicados, por lo que el modelo no es utilizable todavía para inferencia real.
- Solo soporta japonés; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada; el diseño recurrente sugiere contexto limitado.
- Sin datos de calidad (benchmarks de precisión, evaluación humana); solo se publican métricas de latencia.
- Riesgo de alucinación y sesgos: no evaluado ni documentado por el autor.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del repositorio; conviene auditar el código de modelado antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de pesos y de evaluación limita su aplicabilidad práctica.
- Las etiquetas think y modos de razonamiento extendido no están disponibles en este modelo.

## Enlaces

- Hugging Face: https://huggingface.co/4ltena/combu-v3d-1.3m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
