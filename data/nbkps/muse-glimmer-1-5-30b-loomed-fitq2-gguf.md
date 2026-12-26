# nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF es una cuantización GGUF del modelo Meta Models Muse-Glimmer-1.5-30B, publicada por el usuario nbKPS el 25 de diciembre de 2026. El modelo base es un transformer híbrido de 27,85B de parámetros con 52 capas y ventana de contexto nativa de 1M de tokens, orientado a generación de texto, razonamiento, código, matemáticas y uso de herramientas. Esta versión cuantizada concentra en un solo repositorio de 14,1 GB un archivo principal de 13,01 GiB (FITQ2 4.01 bpw) y un sidecar opcional de "loop" de 104,4 MiB.

La relevancia de esta ficha radica en dos puntos: primero, el modelo base presume de una ventana de contexto de más de un millón de tokens con atención global NoPE y sliding window de 2048, algo poco común en modelos de este tamaño; segundo, esta cuantización está pensada para ejecutarse en hardware local AMD, NVIDIA, Intel y Apple Silicon mediante el runtime propietario Annul, no con llama.cpp estándar, lo que condiciona fuertemente su adopción. Apenas 4 de 627 tensores difieren del cuantizado "stock" de referencia, así que la mayor parte del valor añadido está en el sidecar de loop.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: sliding-window attention (SWA-2048) más atención global NoPE, 52 capas, GQA 32Q:2KV (ratio 16:1) |
| Parámetros totales | 27,85B (según la model card); los metadatos del Hub informan de 14.345.755.008 parámetros de pesos |
| Parámetros activos | No aplica (no es MoE); el sidecar de loop añade 27.369.472 parámetros |
| Longitud de contexto | 1.048.576 tokens (1M) nativos con KV cache cuantizada (TurboQuant 4-bit) |
| Tipos de cuantización | FITQ2 (FTQ2) 4.01 bpw con trellis tensor payloads; mezcla de Q8_0, Q6_K, F32 y matrices trellis de 3,5 y 2 bits |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF con payload trellis propietario FITQ2 |

## Arquitectura y entrenamiento

Según la model card, el modelo base Muse-Glimmer-1.5-30B es un transformer de 52 capas con atención híbrida: ventana deslizante de 2048 tokens en las capas locales y atención global sin codificación posicional (NoPE) en las capas globales. Usa grouped-query attention con 32 cabezas de query y 2 de key/value (ratio 16:1), lo que reduce drásticamente el tamaño del KV cache. El modelo cuantizado conserva 627 tensores del LM y omite el encoder de visión de ~1,8B del modelo original, por lo que es estrictamente texto.

El "Loomed" del nombre hace referencia a dos refinamientos respecto al cuantizado stock FITQ2 4.01 bpw. En primer lugar, se actualizaron cuatro matrices de output de atención en las capas 48 a 51 (4.096 × 6.656, 109 millones de parámetros) con entrenamiento de turnos completos anclado por KL (KLD held-out de 0,000726, sin PyTorch); los 623 tensores restantes son byte a byte idénticos al stock. En segundo lugar, y de forma opcional, se ofrece un sidecar de 104,4 MiB que re-ejecuta las capas 24 a 27 con una compuerta de rango 64 y salida temprana adaptativa: hasta cuatro pasadas en tokens difíciles y dos en los rutinarios (media de 3,24 pasadas en benchmarks). Toda la cuantización y el entrenamiento se hicieron con el framework `kith-incubator` escrito en Rust.

## Capacidades

- Generación de texto, razonamiento y matemáticas, evaluados en la model card sobre un conjunto interno de 904 preguntas (171 matemáticas, 150 razonamiento, 150 ciencia, 150 código, 150 reparación de software y 133 uso de herramientas).
- Soporte de tool calling y uso de agentes con razonamiento multi-paso, orientado explícitamente a tareas de software y reparación de código.
- Razonamiento de contexto largo gracias a la ventana nativa de 1M de tokens con KV cache de 4 bits (modo `--kv-quant tq4`).
- Refinamiento iterativo mediante el sidecar de loop opcional (etiquetas think) con salida temprana adaptativa.
- Modo de chat con plantilla conversacional heredada del modelo base.
- Idiomas: únicamente inglés.

## Casos de uso

- Reparación de código y software (SWE): el modelo base rinde en tareas de localización y parcheo, y el sidecar de loop aporta pasadas extra en tokens complejos, útil para Agents de mantenimiento de repositorios.
- Asistentes de programación en IDE: con tool calling y una ventana de 1M de tokens puede cargar ficheros extensos y contexto de repositorio completo sin trocear.
- Razonamiento matemático de varios pasos: la salida adaptativa (dos a cuatro pasadas) reduce longitud de razonamiento en tokens rutinarios y concentra cómputo en los difíciles.
- Investigación científica sobre documentos largos: ciencia y literatura académica por la ventana de 1M y el rendimiento documentado en GPQA Diamond (91,6% no limitado en el loop sobre stock).
- Uso de herramientas y orquestación de agentes: 133/133 en la suite interna de tool use según la model card.
- Despliegue local en estaciones con GPU AMD/Apple Silicon strix: el runtime Annul funciona nativamente en esas plataformas, cosa que otros cuantizados GGUF no siempre permiten.

## Benchmarks y rendimiento

Los datos de la model card:

| Configuración | Suite interna 904 preguntas | Uso de tokens vs stock | GPQA Diamond |
|---|---|---|---|
| Refinado L48-51 + Loop (capas 24-27, 2-4 pasadas, media 3,24) | 903/904 (99,9%) | -27.914 tokens (653.316 -> 625.402) | no disponible |
| Loop sobre stock puro | 902/904 (99,8%) | -20.414 tokens | 175/191 (91,62%) vs stock 174/191 (91,10%) |

Fidelidad de cuantización FITQ2 v2 4.01 bpw frente a BF16, sobre 16 prompts de tool use (5.074 tokens):

| Métrica | Valor |
|---|---|
| KLD medio vs BF16 | 0,01837 |
| Mismo Top-1 token | 95,09% |
| Delta de perplejidad | +0,91% |
| Deriva de logits | 0,0165 |

La verificación post-cuantizado sobre los ficheros entregados incluye una puerta de seguridad "Care" aprobada (según texto truncado de la model card). No se aportan comparativas externas con modelos de terceros.

## Requisitos de hardware

- VRAM estimada: los 13,01 GiB del GGUF más el sobrecoste del KV cache. Con contexto de 1M y KV cache TurboQuant 4 bits (`--kv-quant tq4 --kv-blendq swa-f16,full-k=tq8`) el sobrecoste es el mínimo documentado; para contextos largos conviene reservar varios GiB extra.
- GPU recomendadas: H100 o A100 para contextos muy largos; RTX 4090 (24 GB) para contexto estándar o largo con caché cuantizada; Apple Silicon con 16-32 GB unificados; también AMD e Intel según el soporte de Annul.
- Consumer GPU: cabe en 16 GB de VRAM en modelos como RTX 4080, RTX 4080 Super, RTX 4090, o en Apple M-series con memoria unificada suficiente, siempre que se use KV cache cuantizada para ventanas grandes.
- Opciones de despliegue: **solo** runtime Annul (`annul_muse_serve` en C++20) con la flag de loop opcional. Las builds estándar de llama.cpp no leen los tensores trellis FITQ2 ni el sidecar de loop.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Runtime |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Loomed-FITQ2 (este) | 27,85B | 1M | FITQ2 4,01 bpw | Apache 2.0 | Annul (exclusivo) |
| Muse-Glimmer-1.5-30B-FITQ2-GGUF (stock, mismo autor) | 27,85B | 1M | FITQ2 4,01 bpw | Apache 2.0 | Annul (exclusivo) |
| Muse-Glimmer-1.5-30B (base, Meta) | 27,85B + 1,8B visión | 1M | BF16/MXFP4 | no disponible | múltiples |

La novedad respecto al stock es solo el sidecar de loop y los cuatro tensores refinados; cualquier comparación con modelos GGUF compatibles con llama.cpp exige re-cuantizar el base a formatos estándar (no disponible en la información).

## Limitaciones y advertencias

- **Compatibilidad restringida**: sólo funciona con Annul. No es seguro para pipelines basados en llama.cpp, Ollama, vLLM, TGI ni transformers.
- **Sin visión**: el encoder de ~1,8B fue eliminado; tareas multimodales no son posibles.
- **Solo inglés**: entrenado o evaluado en inglés, sin garantía para castellano.
- **Modelo base de origen incierto**: `meta-models/Muse-Glimmer-1.5-30B` no es un repositorio publicado bajo el ecosistema habitual de Meta; conviene verificar la procedencia antes de uso produccional.
- **Datos de benchmarks internos**: los resultados 99,9% y 91,62% y el KLD provienen del propio autor, sin suite pública asociada; tómalos como indicativos.
- **Sidecar de loop opcional**: si se activa, modifica las salidas y añade latencia; evalúalo con tu propio tráfico antes de habilitarlo.
- **Cero descargas y cero likes en el Hub** en el momento de la consulta; el fichero tiene menos de un día de vida.
- **Repositorio con nombre inusual** ("Kith Precision Services", `annul_muse_serve`): conviene revisar el código del runtime y los binarios antes de desplegar en producción.

## Enlaces

- [Modelo en Hugging Face: nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF](https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-Loomed-FITQ2-GGUF)
- [Modelo base: meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Cuantizado stock de referencia: Muse-Glimmer-1.5-30B-FITQ2-4.01bpw.gguf](https://huggingface.co/nbKPS/Muse-Glimmer-1.5-30B-FITQ2-GGUF)
- [Framework de cuantización y entrenamiento: kith-incubator](https://github.com/Kith-Precision-Services/kith-incubator)
- [Runtime de inferencia: Annul](https://github.com/Kith-Precision-Services/annul)
- [Licencia Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0)
