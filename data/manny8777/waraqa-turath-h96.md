# manny8777/waraqa-turath-h96

## Resumen

`waraqa-turath-h96` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto árabe clásico, desarrollado por manny8777 (Al-Jami' / hadith.dev) como un fine-tuning ampliado del modelo base `ieasybooks-org/waraqa`. Está diseñado específicamente para patrimonio islámico clásico (*Turath*), colecciones de hadices, textos de fiqh y libros impresos con vocalización densa (*tashkeel* completo), desde prensas tipográficas de Bulaq de 1893 hasta ediciones críticas modernas.

El modelo emplea una arquitectura CTC (Connectionist Temporal Classification) puramente visual con 33,1 millones de parámetros y una altura de línea de 96 píxeles (`H = 96`), escalada desde el modelo base mediante `Net2WiderNet` con preservación de identidad (de `H: 64` a `96`, `d_model: 384` a `512`, `layers: 6` a `10`). Se distribuye en formato ONNX (FP16 de 64,1 MB y FP32 de 127 MB) y es totalmente compatible como reemplazo directo del paquete `waraqa`.

Su relevancia radica en su precisión sobre texto árabe clásico vocalizado: reporta un 0,60 % de CER base y un 4,05 % de CER estricto (con harakat completos) en 65 páginas clásicas verificadas manualmente, frente al 4,62 % / 7,81 % del `Waraqa v1` original, con un tamaño 85 veces menor y una velocidad 29 veces mayor que alternativas basadas en LLM como `Nuqta-4B`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal CTC para OCR de líneas (image-to-text), escalada desde `ieasybooks-org/waraqa` mediante Net2WiderNet |
| Parámetros totales | 33,1 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de lectura de líneas; `max_width=3072` píxeles según metadatos ONNX) |
| Tipos de cuantización | FP16 (ONNX, 64,1 MB) y FP32 (ONNX 127 MB y safetensors 126,2 MB) |
| Idiomas soportados | Árabe (`ar`), con énfasis en árabe clásico y vocalización completa |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (FP16 y FP32) y safetensors (FP32) |

## Arquitectura y entrenamiento

El modelo es un lector CTC de líneas de texto de alta resolución (`H = 96`, `d_model = 512`, 10 capas) derivado del modelo base `ieasybooks-org/waraqa` mediante un calentamiento `Net2WiderNet` que preserva la identidad funcional de la red original. La arquitectura es puramente visual y no incorpora un modelo de lenguaje generativo, lo que elimina el riesgo de alucinación o bucles de repetición propios de los enfoques basados en LLM.

Se entrenó sobre 107.157 líneas de patrimonio de múltiples épocas sin fugas de datos, con un 18 % de aumento por intrusión de descendentes de la línea superior (para inmunidad frente al "mordisco" de descendentes) y cinco tipografías Naskh árabes clásicas: Amiri/Bulaq, Traditional Arabic/Halabi Monotype, Arabic Typesetting, Scheherazade New y Noto Naskh Arabic. El repositorio incluye además un modelo de lenguaje de caracteres de 6-gramas opcional (`turath_char_lm6.pkl.gz`, 7,5 MB) que se aplica únicamente a caracteres inciertos (`mean_conf < 0.96` o `min_conf < 0.78`) con `beam_alpha=0.09`.

## Capacidades

- Reconocimiento OCR de líneas de texto árabe clásico impreso, incluyendo texto densamente vocalizado (tashkeel completo).
- Lectura de símbolos de transmisión de hadices (*al-Rumuz al-Hadithiyyah*: `ثنا`, `نا`, `أنا`, `أبنا`, `ح`) de forma literal.
- Fidelidad al texto impreso sin autocorrección ni alucinación (modelo CTC puro, sin LLM generativo).
- Inmunidad frente a la intrusión de descendentes de la línea superior en escaneos densos.
- Procesamiento de páginas completas de libros y PDF mediante el pipeline `waraqa.book` (análisis de página, orden de lectura en marcos, limpieza de escaneos en escala de grises).
- Compatibilidad directa con los runtimes Python y Rust de `waraqa` (detección automática de `line_height=96` y `max_width=3072` desde los metadatos ONNX).
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de audio o visión general más allá del OCR.

## Casos de uso

- Digitalización de colecciones de hadices: el modelo lee líneas de ediciones críticas y prensas históricas (como *Sahih Muslim* de 1955) preservando literalmente los símbolos de transmisión y las grafías raras, lo que permite generar transcripciones fiables para corpus académicos.
- Procesamiento de libros de fiqh y *Turath* vocalizados: con un 0,57 % de CER base en impresos con un 32 % de harakat, es adecuado para digitalizar ediciones clásicas densamente vocalizadas donde otros OCR pierden las marcas diacríticas.
- Pipeline de digitalización de libros completos: integrado en `waraqa.book` (análisis de página, post-procesador de orden de lectura en marcos y limpiador de escaneos en escala de grises), permite convertir PDFs escaneados de época (Bulaq 1893, otomano 1911) en texto estructurado.
- Corrección y verificación de transcripciones existentes: al ser un lector CTC literal sin autocorrección, sirve como referencia para auditar transcripciones humanas o de otros motores OCR en pasajes con trampas tipográficas de un punto o de prensa.
- Investigación en humanidades digitales: investigadores pueden usar el modelo para construir corpus de árabe clásico vocalizado con métricas de confianza por carácter (útil para filtrar pasajes dudosos con el LM de 6-gramas).
- Despliegue en entornos con recursos limitados: con 64,1 MB en FP16 ONNX y 0,21 s por página en una RTX 4080S, es viable en CPU o GPU de consumo para proyectos de digitalización con presupuesto reducido.
- Fine-tuning adicional: el checkpoint FP32 en safetensors (126,2 MB) sirve como punto de partida para adaptar el modelo a tipografías o colecciones específicas.

## Benchmarks y rendimiento

Datos publicados en la model card sobre 88 páginas ciegas verificadas manualmente (0 % pseudo-GT, 0 % solapamiento con entrenamiento):

| Modelo | Tamaño | Runtime | CER estricto (65p, con tashkeel) | CER base (65p) | Seemorg Full-Tashkeel 20 (base / estricto) | Gold-24 Hadith 1-Dot | Velocidad (RTX 4080S) |
|---|---:|---|---:|---:|---:|---:|---:|
| `waraqa-turath-h96` (+LM6 +FramedLayout) | 64,1 MB | ONNX | 4,05 % | 0,60 % | 0,57 % / 4,54 % | 23/24 (95,8 %) | 0,21 s/p |
| Stock `Waraqa v1` | 24,3 MB | ONNX | 7,81 % | 4,62 % | 7,64 % / 10,37 % | 12/24 (50,0 %) | 0,11 s/p |
| `Nuqta-4B` (Q8_0) | 5,51 GB | llama.cpp | 9,08 % | 1,93 % | 4,49 % / 9,65 % | 18/24 (75,0 %) | 6,13 s/p |
| `dots.ocr` (Q8_0) | 4,42 GB | llama.cpp | 16,34 % | 5,58 % | 9,33 % / 24,66 % | 12/24 (50,0 %) | 4,3 s/p (dato parcial en la información disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 ONNX (modelo de 64,1 MB); aproximadamente 0,5 GB en FP32 ONNX (127 MB).
- GPU recomendadas: cualquier GPU moderna; el benchmark se realizó en una RTX 4080S. Funciona también en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en CPU.
- Opciones de despliegue: runtime `waraqa` (Python y Rust) con ONNX Runtime; pipeline `waraqa.book` para páginas completas; exportación FP32 en safetensors para PyTorch.
- Latencia y throughput: 0,21 s por página en RTX 4080S con el modelo FP16 ONNX (frente a 0,11 s/p del `Waraqa v1` stock y 6,13 s/p de `Nuqta-4B`).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto / resolución | CER base (65p) | CER estricto (65p) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `waraqa-turath-h96` | 33,1 M / 64,1 MB FP16 | H=96, max_width=3072 | 0,60 % | 4,05 % | Apache-2.0 | Hugging Face + GitHub |
| Stock `Waraqa v1` | No disponible / 24,3 MB | H=64 (según escalado del base) | 4,62 % | 7,81 % | Apache-2.0 (base) | Hugging Face |
| `Nuqta-4B` (Q8_0) | 4 B / 5,51 GB | No disponible | 1,93 % | 9,08 % | No disponible | llama.cpp |
| `dots.ocr` (Q8_0) | No disponible / 4,42 GB | No disponible | 5,58 % | 16,34 % | No disponible | llama.cpp |

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se centra en árabe clásico impreso con tipografías Naskh; el rendimiento en árabe moderno, manuscritos o tipografías no incluidas puede degradarse.
- Riesgo de alucinación: bajo por diseño (CTC puro sin LLM generativo), pero el LM de 6-gramas opcional puede introducir correcciones en caracteres inciertos; se recomienda desactivarlo si se requiere fidelidad literal absoluta.
- Limitaciones de contexto o idioma: solo árabe; no soporta otros idiomas ni texto manuscrito no visto en entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `ieasybooks-org/waraqa` y de los datos de entrenamiento.
- Caveats para producción: no aplicar binarización agresiva (Otsu/Sauvola de 1 bit) a escaneos antiguos; usar el limpiador de escala de grises incluido. El repositorio aparece con 0 descargas y 0 likes, lo que sugiere un modelo recién publicado sin validación comunitaria amplia.
- El tamaño del repo en Hugging Face figura como 0.0 GB, lo que puede indicar metadatos incompletos o archivos no contabilizados.

## Enlaces

- Hugging Face: https://huggingface.co/manny8777/waraqa-turath-h96
- GitHub (código, post-procesador de layout, limpiador de escaneos, trainer e issues): https://github.com/Manny8777/waraqa-turath-h96
- Modelo base: https://huggingface.co/ieasybooks-org/waraqa
- Sitio del autor: https://hadith.dev
