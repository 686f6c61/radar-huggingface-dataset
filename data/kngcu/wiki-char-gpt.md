# kngcu/wiki-char-gpt

## Resumen

`kngcu/wiki-char-gpt` es una familia de modelos de lenguaje a nivel de carácter basados en GPT-2, entrenados específicamente para la estimación de *surprisal* contextual (sorpresa léxica) en 26 idiomas. El autor, kngcu, publica un subdirectorio independiente por idioma dentro del repositorio, cada uno con sus propios pesos `model.safetensors`, `config.json` y un vocabulario de caracteres en `characters.json`. No es un modelo generativo de propósito general, sino una herramienta de investigación lingüística y psicolingüística: mide la improbabilidad de cada carácter dado su contexto, y de ahí la de cada palabra.

La arquitectura es un transformer causal tipo GPT-2 extremadamente pequeño: 4 capas, 4 cabezas de atención, dimensión oculta 256 y una ventana de contexto de solo 128 posiciones. El vocabulario es a nivel de carácter Unicode, con tres identificadores especiales reservados (BOS, EOS, PAD) y el resto asignado según el orden de `characters.json` de cada idioma. El entrenamiento se realizó sobre la colección Leipzig Corpora Wikipedia 2021 (1 millón de frases por idioma), excluyendo solapamientos exactos NFC con los prompts de Common Voice.

Su relevancia actual es acotada pero específica: cubre 26 idiomas con un mismo diseño reproducible, lo que permite comparaciones controladas de surprisal entre lenguas y su uso como señal en estudios de duración de palabra o de procesamiento del habla. El repositorio pesa 0,4 GB en total y no requiere GPU para inferencia. La licencia aún no está definida en la model card, lo que limita su uso comercial hasta que el autor la concrete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (`GPT2LMHeadModel`), 4 capas, 4 cabezas, hidden size 256 |
| Parametros totales | no disponible (no declarado; coherente con un modelo de 4 capas y 256 de hidden size, del orden de pocos millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 posiciones (los fragmentos de entrada se limitan a 126 code points + BOS/EOS) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 26: bg, ca, cs, el, es, fi, fr, hi, hu, hy, id, it, ko, nl, pl, pt, ro, ru, sl, sr, sv, ta, tr, uk, vi, zh |
| Licencia | no disponible (la model card indica que se añadirá al publicarse) |
| Formato de pesos | `safetensors` (un subdirectorio por idioma con `model.safetensors`, `config.json`, `generation_config.json`, `characters.json`) |

## Arquitectura y entrenamiento

Cada idioma es un modelo GPT-2 causal independiente de 4 capas y 4 cabezas de atención, con dimensión oculta 256 y 128 posiciones de contexto. La tokenización es a nivel de carácter Unicode: los IDs 0, 1 y 2 están reservados para BOS, EOS y PAD, y los caracteres del idioma se mapean a partir del ID 3 en el orden que fija `characters.json`. La entrada se trocea en fragmentos de como máximo 126 code points, anteponiendo BOS a cada fragmento y añadiendo EOS solo al último. Los prompts que contienen caracteres fuera del vocabulario se descartan.

El entrenamiento usó la colección Leipzig Corpora Wikipedia 2021, 1 millón de frases por idioma, excluyendo las oraciones con solapamiento exacto NFC respecto a los prompts de Common Voice (se conserva el Unicode original, los espacios y los duplicados). Se realizó una sola época con batch size 64, optimizador AdamW (lr = 3e-4, weight decay 0.01, gradient clipping 1.0) y semilla 42. No se documenta RLHF, DPO ni ajuste por instrucciones; el objetivo es puramente de modelado de lenguaje a nivel de carácter. Las estadísticas por idioma (tamaño de vocabulario, número de frases y tokens, pasos y pérdida media de entrenamiento) están en `training_records.json` del repositorio.

## Capacidades

- Modelado de lenguaje causal a nivel de carácter en 26 idiomas, orientado a calcular surprisal (bits) por carácter y por palabra.
- Estimación de surprisal léxica: se suman las probabilidades logarítmicas negativas en base 2 de cada carácter, asignando el espacio en blanco inmediatamente anterior al siguiente token no espacial y excluyendo EOS y el espacio final.
- Soporte multilingüe amplio con el mismo diseño: lenguas germánicas, romances, eslavas, ugrofinesas, además de griego, armenio, hindi, tamil, coreano, vietnamita, indonesio y mandarín.
- Generación de texto técnicamente posible (es un LM causal), pero sin ajuste por instrucciones ni calidad conversacional.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.
- Sirve como extractor de características para pipelines de psicolingüística y de procesamiento del habla (por ejemplo, predicción de duración de palabra).

## Casos de uso

- Investigación en psicolingüística: calcular la surprisal de cada palabra en corpus experimentales y correlacionarla con tiempos de lectura o de reconocimiento, aprovechando la cobertura de 26 idiomas con un diseño idéntico.
- Modelado de duración de palabra en síntesis de voz: usar la surprisal contextual como variable predictora en sistemas TTS o en estudios de prosodia, tal como sugiere el repositorio complementario `fncokg/word-dur-info`.
- Estudios comparativos entre lenguas: al compartir arquitectura, hiperparámetros y semilla, los modelos permiten comparar la entropía y la surprisal medias entre idiomas sin confundir el efecto con diferencias de arquitectura.
- Evaluación de corpus y detección de anomalías textuales: puntuar la improbabilidad de secuencias a nivel de carácter para localizar texto corrupto, ruido de OCR o cambios de dominio en corpus multilingües.
- Docencia y experimentación de bajo coste: el modelo cabe en CPU y en cualquier GPU consumer, lo que facilita réplicas en entornos académicos con recursos limitados.
- Baseline para modelos de lenguaje a nivel de carácter: referencia reproducible frente a la que comparar tokenizadores BPE o modelos de mayor tamaño en tareas de modelado de carácter.
- Análisis de vocabulario y cobertura Unicode: el fichero `characters.json` permite estudiar qué caracteres cubre cada idioma y qué textos quedan fuera del vocabulario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo referencia estadísticas de entrenamiento (pérdida media por época) en `training_records.json`, sin métricas de evaluación estándar como MMLU, HumanEval o GSM8K, que además no aplicarían a un modelo de este tamaño y propósito.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 4 capas y hidden size 256, el modelo cabe holgadamente en menos de 1 GB en fp32 y en unos pocos cientos de MB en fp16. El repositorio completo pesa 0,4 GB para los 26 idiomas.
- GPU recomendadas: no requiere GPU; funciona en CPU sin problema. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es más que suficiente y aporta margen de sobra.
- Cabe en cualquier GPU consumer e incluso en dispositivos de borde o en entornos sin acelerador.
- Opciones de despliegue: `transformers` con `GPT2LMHeadModel.from_pretrained` y subfolder por idioma; también es viable exportarlo a ONNX o a llama.cpp si se convierte, aunque no se documentan pesos GGUF.
- Latencia y throughput estimados: no disponibles. Por el tamaño, la inferencia en CPU para fragmentos de 126 caracteres debería ser del orden de milisegundos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Nivel de token | Idiomas | Licencia |
|---|---|---|---|---|---|
| kngcu/wiki-char-gpt | no disponible (4 capas, 256 hidden) | 128 | Carácter | 26 | no disponible |
| GPT-2 small (referencia) | 124 M | 1024 | BPE | 1 (inglés) | MIT |
| Modelos de surprisal tipo GPT-2 por idioma | variable | variable | BPE o carácter | variable | variable |

La comparación directa es difícil porque los modelos de surprisal suelen publicarse por idioma y con tokenizadores BPE, mientras que este usa carácter y cubre 26 lenguas con un único diseño. Frente a GPT-2 small, el modelo de kngcu es mucho más pequeño y de contexto más corto, pero está especializado en surprisal a nivel de carácter y es multilingüe. No se dispone de datos de rendimiento comparables publicados.

## Limitaciones y advertencias

- No es un modelo de propósito general: no está ajustado por instrucciones y su calidad generativa es baja; usarlo como chatbot o asistente produciría resultados pobres.
- Contexto muy corto (128 posiciones, 126 code points por fragmento): no puede modelar dependencias de largo alcance ni documentos completos.
- Vocabulario cerrado por idioma: los textos con caracteres ausentes de `characters.json` se descartan, lo que puede excluir emojis, símbolos raros o variantes ortográficas.
- Riesgo de alucinación y de sesgo heredado del corpus Wikipedia 2021 de Leipzig, con la consiguiente sobrerrepresentación de registros enciclopédicos y de determinadas variedades lingüísticas.
- La licencia no está definida ("se añadirá al publicarse"), por lo que no se recomienda uso comercial hasta que el autor la concrete.
- Un solo epoch de entrenamiento y un modelo muy pequeño implican una calibración de probabilidades limitada; conviene validar la surprisal contra corpus de referencia antes de usarla en producción.
- No se documentan evaluaciones de sesgo, robustez ni calidad multilingüe más allá de las estadísticas de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/kngcu/wiki-char-gpt
- Código (entrenamiento, scoring y análisis): https://github.com/fncokg/word-dur-info
- Datos de análisis y resultados congelados: https://doi.org/10.5281/zenodo.25035945
- Paper: pendiente de cita según la model card (no disponible)
