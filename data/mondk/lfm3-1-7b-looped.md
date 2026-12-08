# mondk/LFM3-1.7B-Looped

## Resumen

LFM3-1.7B-Looped es una modificación training-free del modelo base LiquidAI/LFM3-1.7B-Base, publicada por el usuario mondk (con referencias en la model card a vaultpls) bajo la licencia LFM Open License v1.0. La intervención consiste en duplicar una vez el bloque de capas 8 a 11, de forma que dichas capas se ejecutan dos veces, cada pasada aportando medio paso residual mediante el escalado por 0,5 de las post-norms de atención y de FFN. No se añaden parámetros nuevos ni se realiza fine-tuning, mezcla o calibración de datos: el resultado es un transformer híbrido de 28 capas que genera con una caché KV convencional y es compatible con llama.cpp.

El modelo pasa de 1,73B a 1,97B parámetros (1.972.198.656 según safetensors) y de 24 a 28 capas, manteniendo la arquitectura original de LFM3: 2048 dimensiones ocultas, 7680 en la FFN, atención de ventana deslizante cada cuarta capa y mezcla de convolución corta (shortconv) con atención. La innovación es puramente de inferencia: aplica dos veces el punto fijo amortiguado h ← h + 0,5 · (G(h) − h), donde G es el bloque de cuatro capas, lo que incrementa la profundidad efectiva de cómputo sin alterar los pesos.

Su relevancia radica en que demuestra mejoras medibles de razonamiento y modelado de lenguaje con coste cero de entrenamiento: +8,4 pp en ARC-Easy 5-shot, +4,1 pp en ARC-Challenge 5-shot y una reducción del 4,5% en perplejidad sobre wikitext, a cambio de un ~11% menos de velocidad de decodificación y un ~14% más de tamaño de fichero. Es un caso de estudio útil para investigadores interesados en técnicas de profundidad recurrente y en la evaluación rigurosa de modificaciones arquitectónicas sin reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM3 (shortconv + atención con ventana deslizante cada 4 capas), 28 capas tras duplicar el bloque 8-11 |
| Parametros totales | 1.972.198.656 (1,97B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configuración de ejemplo en llama-server con `-c 131072`) |
| Tipos de cuantizacion | GGUF Q8_0 (fichero de 2,10 GB); otros tipos no disponibles en la información |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (hereda del modelo base; uso comercial limitado por el umbral de ingresos de la Sección 5) |
| Formato de pesos | safetensors (transformers, con `trust_remote_code`), GGUF |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B-Base, un transformer híbrido de 24 capas con 2048 dimensiones ocultas, 7680 en la FFN y atención de ventana deslizante aplicada cada cuarta capa, combinada con convoluciones cortas (shortconv). La modificación duplica el bloque de capas 8 a 11 como nuevas capas 12 a 15, renumera las posteriores y multiplica por 0,5 los tensores `post_attention_norm.weight` y `post_ffw_norm.weight` tanto en las originales como en las copias, de modo que cada pasada del bloque aporta medio paso residual. El damping se sitúa en las post-norms porque estas se aplican a la salida de la rama antes de la suma residual, tanto en el código de HF como en `lfm3.cpp` de llama.cpp; escalar `o_proj` o `w2` en su lugar quedaría dividido por la RMSNorm posterior.

No hay entrenamiento: no se usan gradientes, ni parámetros nuevos, ni datos de calibración. La verificación reportada es exacta (max|Δlogit| = 0.0 frente a un wrapper de referencia en runtime, y factor 0,5 en cada tensor escalado del GGUF). El método está inspirado en el artículo arXiv 2605.23872 sobre looping training-free con sub-pasos amortiguados. El modelo base conserva sus datos de entrenamiento originales, no detallados en la información disponible.

## Capacidades

- Generación de texto autoregresiva en 16 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco).
- Razonamiento y sentido común mejorados respecto al base en tareas de opción múltiple (ARC, WinoGrande) y en modelado de lenguaje (perplejidad wikitext).
- Modo de pensamiento: al aplicar la plantilla de chat emite una traza de razonamiento (campo `reasoning_content`); puede desactivarse con `chat_template_kwargs: {"enable_thinking": false}`.
- Compatibilidad con decodificación especulativa mediante un drafter DSpark separado (block size 8), con taps auxiliares recolocados en `[3, 11, 23, 27]`.
- Inferencia con caché KV estándar en llama.cpp (arquitectura LFM3, master ≥ `1014775c8`) y en transformers con `trust_remote_code`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el modo thinking permite cadenas de razonamiento.
- Capacidades de visión o audio: no disponible (modelo solo de texto).

## Casos de uso

- Evaluación de técnicas de profundidad recurrente: investigadores pueden reproducir el experimento de duplicar el bloque 8-11 y medir el impacto en benchmarks con el mismo pipeline de evaluación emparejada, sirviendo como referencia metodológica para estudios de looping training-free.
- Razonamiento de sentido común en producción ligera: el modelo mejora +8,4 pp en ARC-Easy 5-shot, por lo que resulta adecuado para tareas de clasificación y respuesta a preguntas de opción múltiple desplegadas en GPUs de consumo con llama.cpp y cuantización Q8_0.
- Generación de texto multilingüe: con soporte para 16 idiomas, puede emplearse en pipelines de redacción o resumen en entornos donde no se requiere instruction tuning y se prefiere el endpoint `/v1/completions` para texto plano.
- Aceleración con decodificación especulativa en JSON estructurado: el drafter DSpark reporta +112% de throughput en JSON estructurado (+172% con n-max 6), lo que lo hace útil para generación de salidas estructuradas en pipelines de datos de un solo stream.
- Investigación en perplejidad y modelado de lenguaje: la reducción del 4,5% en perplejidad wikitext (HF) y del 2,3% (llama.cpp Q8) permite usarlo como modelo de referencia en estudios de compresión y cuantización.
- Base para fine-tuning posterior: al ser un checkpoint base con mejor rendimiento que el original, puede servir como punto de partida para ajuste supervisado o DPO en tareas específicas, aunque el autor no lo valida para ello.
- Despliegue en entornos con contexto largo: la ventana de 131.072 tokens permite procesar documentos extensos en tareas de continuación o evaluación de coherencia a larga distancia.

## Benchmarks y rendimiento

| Benchmark | Base | Este modelo | Delta |
|---|---|---|---|
| ARC-Easy 5-shot (n=1000) | 60,8 | 69,2 | +8,4 pp (p=2,4e-9) |
| ARC-Challenge 5-shot (n=1000) | 30,0 | 34,1 | +4,1 pp |
| HellaSwag 0-shot (n=10042) | 53,6 | 54,3 | +0,7 pp (p=0,006) |
| WinoGrande 0-shot (n=1267) | 54,7 | 57,4 | +2,7 pp (p=0,014) |
| ARC-Easy 0-shot (n=2376) | 38,5 | 41,0 | +2,5 pp (p=0,0001) |
| ARC-Challenge 0-shot (n=1172) | 26,1 | 27,7 | +1,6 pp (p=0,073) |
| PIQA 0-shot (n=1838) | 60,3 | 60,6 | +0,3 pp (no significativo) |
| BoolQ 0-shot (n=3270) | 75,4 | 74,8 | −0,6 pp (no significativo) |
| wikitext PPL (HF) | 24,73 | 23,62 | −4,5% |
| wikitext PPL (llama.cpp Q8) | 18,29 | 17,87 | −2,3% |

Throughput en RTX 4070, Q8_0, `-ngl 99`, llama-bench aislado: pp512 18.184 → 16.699 t/s; tg128 160,31 → 142,55 t/s. Con decodificación especulativa DSpark (Q8_0, single stream, greedy, contexto 16k, generaciones de 160 tokens, baseline ~183 t/s): +45% en prosa, +112% en JSON estructurado (+172% con n-max 6) y +95% en aritmética; aceptación del drafter ~34% en prosa y ~66% en JSON.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q8_0 ocupa 2,10 GB (frente a 1,84 GB del base), por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más.
- GPU recomendadas: RTX 4070 (mediciones reportadas), RTX 4090, A100, H100; cualquier GPU con soporte de llama.cpp y suficiente VRAM para el contexto deseado.
- Cabe en GPU de consumo: sí, con cuantización Q8_0 en GPUs de 8 GB en adelante; a mayor contexto, la caché KV de 131.072 tokens incrementa los requisitos de memoria.
- Opciones de despliegue: llama.cpp (llama-server, llama-bench) con la arquitectura LFM3 (master ≥ `1014775c8`), transformers con `trust_remote_code` y el código custom incluido en `hf/`; decodificación especulativa con el drafter DSpark mediante `--spec-type draft-dspark`.
- Latencia y throughput: en RTX 4070 Q8_0, pp512 de 16.699 t/s y tg128 de 142,55 t/s sin drafter; con drafter, hasta +112% en JSON estructurado en single stream. El drafter penaliza ~26% del throughput agregado con `--parallel 8` y caché KV unificada, por lo que se recomienda solo en single stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Looped | 1,97B | 131.072 | ARC-Easy 5-shot 69,2; PPL wikitext 23,62 | LFM Open License v1.0 | Hugging Face (mondk/vaultpls) |
| LiquidAI/LFM3-1.7B-Base | 1,73B | no disponible | ARC-Easy 5-shot 60,8; PPL wikitext 24,73 | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| LFM3-1.7B-DSpark-loop-taps | ~316M (drafter) | no disponible | Aceleración especulativa, no modelo generativo autónomo | Apache-2.0 | Hugging Face (vaultpls) |

La comparación directa con modelos de otras familias del mismo tamaño no está disponible en la información proporcionada. El único contraste cuantitativo documentado es frente al modelo base original, que pierde en todos los benchmarks reportados salvo BoolQ y PIQA, donde las diferencias no son significativas.

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: con la plantilla de chat emite una traza de razonamiento y devuelve `content` vacío si `max_tokens` es demasiado pequeño; para texto plano debe usarse `/v1/completions` o desactivar el thinking.
- Las ganancias dependen de la configuración: +8,4 pp en ARC-Easy 5-shot frente a +2,5 pp en 0-shot; no se ejecutaron los ajustes canónicos de 25-shot en ARC ni 10-shot en HellaSwag.
- Los bucles en capas tardías degradan el modelo; no se debe desplazar la ventana al último cuarto sin volver a medir.
- Coste: ~11% más lento en decodificación y ~14% más grande el fichero respecto al base.
- No se aplicó ajuste de seguridad más allá del que trae el modelo base; riesgo de sesgos y alucinaciones heredado del checkpoint original.
- La licencia LFM Open License v1.0 limita el uso comercial según el umbral de ingresos de la Sección 5; es necesario revisar `LICENSE` y `NOTICE`.
- El modelo no está afiliado ni respaldado por Liquid AI; "LFM" se usa solo para describir el origen de los pesos.
- La decodificación especulativa no produce texto bit-idéntico al run sin drafter en modo greedy, por lo que debe desactivarse para benchmarks reproducibles.
- El uso con `trust_remote_code` requiere ejecutar código custom (`modeling_lfm3.py`, `configuration_lfm3.py`, `lfm3_conv.py`), lo que implica revisión de seguridad previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mondk/LFM3-1.7B-Looped
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Drafter DSpark: https://huggingface.co/vaultpls/LFM3-1.7B-DSpark-loop-taps
- Referencia del método (arXiv 2605.23872): no disponible como URL directa en la información proporcionada
