# ASPal8/ajoy-150m-bn-spell

## Resumen

`ajoy-150m-bn-spell` es un modelo de 149,06 millones de parámetros desarrollado por ASPal8 (serie Nadi) especializado en corrección ortográfica y de yuktakshor (consonantes conjuntas) en bengalí moderno. Está construido mediante fine-tuning del modelo base `ASPal8/ajoy-150m-base`, un Qwen3 entrenado desde cero para bengalí, y resuelve errores frecuentes en texto real: variantes de matra (`ি/ী`, `ু/ূ`), sibilantes (`শ/ষ/স`), nasales y retroflejas (`ন/ণ`, `র/ড়`, `ঁ`) y halant/yuktakshor (`বিজঞান → বিজ্ঞান`), preservando números, términos técnicos en inglés y texto ya correcto.

Con una ventana de contexto no especificada en la documentación disponible y solo 149 millones de parámetros, el modelo está orientado a despliegue en CPU o navegador: incluye una exportación ONNX con cuantización dinámica QUInt8 (`onnx/model_quantized.onnx`) y `tokenizer.json` con `byte_fallback=True` para `Transformers.js`. Su relevancia actual radica en ser un corrector especializado y ligero para bengalí (idioma con escasa cobertura en herramientas GEC), con métricas publicadas por categoría de error y una licencia Apache-2.0 permisiva, aunque con un corpus upstream sujeto a CC BY-SA 4.0 y ODC-By 1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal estilo Qwen3 (serie Nadi), fine-tuning de `ASPal8/ajoy-150m-base` |
| Parámetros totales | 149.059.584 (~149,06 M) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | QUInt8 dinámica (ONNX); pesos originales en bfloat16/safetensors |
| Idiomas soportados | bengalí (`bn`); el modelo debe preservar texto en inglés técnico sin modificarlo |
| Licencia | Apache-2.0 (sujeta a términos del corpus upstream: Wikipedia CC BY-SA 4.0, FineWeb-2 ODC-By 1.0) |
| Formato de pesos | safetensors, ONNX (`onnx/model_quantized.onnx`), SentencePiece (`spm.model`) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base `ASPal8/ajoy-150m-base`, descrito como un Qwen3 de 149,06 M entrenado desde cero para bengalí dentro de la serie Nadi. El fine-tuning se realizó sobre aproximadamente 100.000 pares autosupervisados de bengalí Chalit limpio, con un 18 % de pares de identidad (entrada ya correcta que debe devolverse sin cambios) y una función de pérdida ponderada por edición a nivel de token con `-100` aplicado únicamente a la respuesta del asistente, de forma que el modelo no aprende a reproducir el texto ruidoso del prompt.

La interfaz de inferencia es generativa con formato ChatML explícito: el prompt se construye como `<|im_start|>user\nবানান ও যুক্তাক্ষর ঠিক করো:\n{texto}<|im_end|>\n<|im_start|>assistant\n` y se decodifica con `do_sample=False` y `max_new_tokens` en torno a 1,25 veces el número de tokens de entrada. No se menciona RLHF ni DPO en la información disponible; el procedimiento descrito es autosupervisado.

## Capacidades

- Corrección ortográfica de bengalí Chalit moderno: matras vocálicas (`ি/ী`, `ু/ূ`), sibilantes (`শ/ষ/স`), nasales y retroflejas (`ন/ণ`, `র/ড়`, `ঁ`), aspiradas y emparejamiento de consonantes.
- Corrección de yuktakshor y halant, por ejemplo `বিজঞান → বিজ্ঞান` y `বৃস্টি → বৃষ্টি`.
- Reordenamiento y espaciado de errores tipográficos de transcripción (categoría `spacing_order`).
- Preservación de entradas correctas: el 18 % de pares de identidad en entrenamiento reduce la sobrecorrección.
- Conservación de números, URLs y términos técnicos en inglés (recomendado acompañarlo con `apply_safe_spell_guard` de `scripts/spell_utils.py`).
- Generación de texto autoregresiva con tokenizador SentencePiece Unigram y compatibilidad con `AutoTokenizer` mediante `tokenizer.json`.
- Exportación cuantizada a ONNX para CPU y ejecución en navegador con `Transformers.js`.
- No se documentan tool calling, capacidades de agente, visión ni audio.

## Casos de uso

- Revisión editorial de artículos en bengalí: el modelo corrige matras, sibilantes y yuktakshor en lotes de texto antes de la publicación, y el guardián safe-edit evita alterar nombres propios, cifras y URLs.
- Preprocesado para búsqueda y recuperación: normalizar consultas y documentos bengalíes antes de indexarlos mejora la coincidencia entre variantes ortográficas erróneas y las formas canónicas.
- Corrección en el navegador: con el ONNX QUInt8 y `Transformers.js`, un editor web puede ofrecer corrección local sin enviar texto a un servidor, lo que resulta útil en formularios, comentarios y CMS.
- Limpieza de corpus para entrenamiento de modelos bengalí: reducir CER y WER en texto scrapeado de redes sociales antes de usarlo en pipelines de entrenamiento.
- Aplicación móvil o de escritorio sin GPU: al ser un modelo de 149 M en ONNX cuantizado, puede ejecutarse en CPU con memoria muy reducida para autocompletado y corrección en tiempo real.
- Normalización de entradas en pipelines de ASR: transcribir voz a texto bengalí y pasar la salida por el corrector para reducir errores de matra y yuktakshor típicos de la transcripción fonética.
- Control de calidad en periodismo y documentación técnica: revisión automática de borradores con la métrica de over-corrección del 1,33 % como salvaguarda frente a falsos positivos.

## Benchmarks y rendimiento

Métricas publicadas en la model card (bengalí, conjunto de evaluación autosupervisado):

| Modo | F0.5 | Precision | Recall | Reducción CER | Reducción WER | Over-Corr % | Clean Keep % | Velocidad |
|---|---|---|---|---|---|---|---|---|
| Generación directa | 0,7855 | 0,7787 | 0,8142 | -4,4 % | +63,2 % | 2,90 % | 57,0 % | 25,3 palabras/s |
| + Safe-Edit Guard | **0,8570** | **0,8682** | **0,8148** | **+69,1 %** | **+73,2 %** | **1,33 %** | **64,6 %** | 25,3 palabras/s |

Recall por categoría con guardián activado:

| Categoría | Soporte | Corregidos | Recall |
|---|---|---|---|
| `matra_vowel` | 717 | 589 | 82,2 % |
| `sibilant` | 111 | 87 | 78,4 % |
| `nasal_retroflex` | 410 | 354 | 86,3 % |
| `juktakshor_halant` | 327 | 245 | 74,9 % |
| `aspiration_consonant` | 291 | 243 | 83,5 % |
| `spacing_order` | 24 | 14 | 58,3 % |
| `other` | 4 | 3 | 75,0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 0,3 GB solo para los pesos de 149 M parámetros, más el overhead de activaciones y caché KV, por lo que el consumo total es inferior a 1 GB en la mayoría de configuraciones.
- Exportación ONNX QUInt8: aproximadamente 0,15 GB de pesos, apta para CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU consumer sirve; el modelo cabe holgadamente en RTX 3060, RTX 4090, T4, A100 o H100 sin necesidad de sharding.
- Cabe en GPU consumer y también en CPU, Raspberry Pi de gama media-alta y en el navegador con `Transformers.js` con WebGPU o WASM.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime, `Transformers.js`, Text Generation Inference (el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad), vLLM y llama.cpp no están confirmados explícitamente en la información disponible.
- Rendimiento declarado: 25,3 palabras por segundo en el entorno de evaluación del autor; la latencia real depende del hardware y del modo (PyTorch bfloat16 frente a ONNX QUInt8).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ASPal8/ajoy-150m-bn-spell` | 149,06 M | no disponible | Corrección ortográfica y yuktakshor en bengalí | Apache-2.0 | Hugging Face, ONNX QUInt8 |
| `ASPal8/ajoy-150m-base` | 149,06 M aprox. | no disponible | Modelo base generativo en bengalí | Apache-2.0 | Hugging Face |
| Otros correctores bengalíes ligeros | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables de la misma categoría (correctores ortográficos o GEC ligeros para bengalí) con los que contrastar métricas de forma fiable.

## Limitaciones y advertencias

- Alcance limitado al bengalí Chalit moderno; los pasajes en Sadhu Bhasha (siglo XIX) quedaron excluidos del entrenamiento en la versión 1 y pueden recibir correcciones incorrectas.
- Riesgo de sobrecorrección del 2,90 % sin el guardián y del 1,33 % con él; en producción se recomienda aplicar `apply_safe_spell_guard` para no tocar números, URLs ni palabras en inglés.
- Tasa de conservación de texto limpio del 64,6 % con guardián: aún se modifican entradas correctas, algo crítico en aplicaciones de publicación directa.
- Recall más bajo en `spacing_order` (58,3 %) y `juktakshor_halant` (74,9 %), categorías donde cabe esperar más errores residuales.
- El modelo es generativo auto-regresivo, por lo que, además de corregir, podría introducir texto adicional o alucinaciones si el prompt o la longitud generada no están bien controlados.
- Licencia Apache-2.0 en pesos y código, pero el corpus de entrenamiento proviene de Wikimedia Wikipedia (CC BY-SA 4.0) y FineWeb-2 (ODC-By 1.0); conviene revisar obligaciones de atribución y compartición si se redistribuye el modelo.
- No hay información sobre sesgos, cobertura dialectal fuera de Chalit, ni sobre comportamiento con bengalí romanizado o mezcla de idiomas más allá de la conservación de términos ingleses.
- Solo 57 descargas y 1 like en el Hub en el momento de la consulta: es un modelo reciente con validación externa limitada.
- El prompt debe formatearse en ChatML de forma explícita, sin tokenizador de chat estándar, y la generación requiere `do_sample=False` para reproducir los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ASPal8/ajoy-150m-bn-spell
- Modelo base: https://huggingface.co/ASPal8/ajoy-150m-base
- Repositorio con utilidades de corrección (`spell_utils.py`): https://github.com/AnandaSP/bn-spell-corrector/blob/main/scripts/spell_utils.py
- Dataset Wikimedia Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
