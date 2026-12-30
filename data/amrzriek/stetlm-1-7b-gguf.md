# AmrZriek/StetLM-1.7B-GGUF

## Resumen
StetLM 1.7B es un ajuste fino (fine-tuning) de LiquidAI/LFM3-1.7B orientado a corrección de textos: proofreading, corrección gramatical, ortográfica y reescritura controlada. Lo desarrolla AmrZriek como modelo de soporte para Stet v2.0.0, una aplicación de escritorio de corrección local escrita en Rust para Windows y macOS (Apple Silicon), que utiliza llama.cpp como motor de inferencia.

El modelo se distribuye en formato GGUF con dos cuantizaciones (UD-Q4_K_XL y Q8_0, 1,29 GiB y 1,76 GiB respectivamente) y funciona completamente en local, sin conexión. Su salida está diseñada para ser JSON estricto con el esquema `{"corrected": "..."}` en tareas de edición, y texto plano en los turnos de chat del asistente integrado en la aplicación.

Es relevante porque combina un tamaño reducido (1.728.801.600 pesos, según metadatos del Hub) con comportamiento de edición estructurado y resistente a inyección de prompt, pensado para ejecutarse en GPU de consumo como una RTX 3060 Laptop de 6 GB. La licencia es la LFM Open License v1.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 (transformador híbrido de LiquidAI, según el modelo base; el repo no detalla la composición interna) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no es MoE, no se indica en la información disponible) |
| Longitud de contexto | Entrenamiento con max_length de 3072; verificación local con `--ctx-size 8192`; evaluación de velocidad con contexto 2048 |
| Tipos de cuantizacion | GGUF: UD-Q4_K_XL (embeddings y shortconv en Q8_0, atención y ffn_down en Q6_K, resto Q4_K, normas/conv en F32) y Q8_0 (154 tensores Q8_0, 133 F32) |
| Idiomas soportados | Inglés (entrenado principalmente en inglés; calidad en otros idiomas no evaluada) |
| Licencia | LFM Open License v1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
El modelo deriva de `LiquidAI/LFM3-1.7B` y conserva su arquitectura `lfm3`, con 1.728.801.600 parámetros. El ajuste fino se realizó con LoRA en BF16 con rango 16, alpha 32 y dropout 0,08, incluyendo las proyecciones `in_proj` y `out_proj` de `shortconv`; se entrenaron 16,1 millones de parámetros, que después se fusionaron y se exportaron a GGUF con calibración mediante `llama-imatrix` sobre 420 muestras ChatML de LFM3.

El conjunto de datos de entrenamiento consta de 6.949 filas en inglés de múltiples dominios, más 183 filas de desarrollo estrictamente fuera de distribución y 153 casos de benchmark no vistos para el gate de publicación. El entrenamiento completó 435 de 435 pasos (1,0 época) con learning rate 6e-5 y longitud máxima de 3072. Los valores por defecto incrustados en el GGUF son `general.sampling.penalty_repeat = 1.0` y `general.sampling.temp = 0.1`. La evaluación valida JSON estricto, ausencia de etiquetas think, preservación de tokens protegidos y saltos de línea en 141 casos de edición estructurada y 12 de chat/identidad.

## Capacidades
- Edición de texto estructurada: recibe `{"draft": "..."}` y devuelve JSON `{"corrected": "..."}` con el texto corregido.
- Corrección gramatical, ortográfica y de puntuación en inglés.
- Reescritura concisa o densa manteniendo el significado y el tono originales según el prompt de sistema.
- Preservación de placeholders `[PROTECTEDN]`, saltos de línea y formato Markdown existente.
- Instrucciones de refinamiento multirronda: soporta al menos conversaciones de 3 turnos de refinamiento.
- Chat en texto plano sin envoltorio JSON para el asistente integrado de la aplicación.
- Salida resistente a inyección de prompt (verificado en el smoke test local).
- Mode de razonamiento desactivable: se recomienda `--reasoning off`; el modelo cumple la métrica de cero etiquetas think.
- No está orientado a código, matemáticas ni investigación de contexto largo.

## Casos de uso
- Corrección de textos en aplicaciones de escritorio offline: Stet envía el borrador como JSON y el modelo devuelve el texto corregido con el esquema `corrected`, sin conexión y con latencia baja (129 tokens/s solo, 497 con drafter especulativo en RTX 3060 Laptop 6 GB).
- Reescritura de documentación técnica y notas en Markdown: el modelo preserva el formato existente y los saltos de línea (`\n`/`\n\n`/`\n\n\n` evaluados en 131/131/132 casos), lo que permite editings sobre ficheros Markdown sin romper la estructura.
- Protección de fragmentos sensibles editados en local: los tokens `[PROTECTEDN]` permiten proteger URLs, código o identificadores que no deben modificarse (25/25 preservados en evaluación).
- Asistente de chat en la aplicación de corrección: los turnos de chat devuelven prosa plana sin JSON (12/12 casos sin JSON no deseados), adecuado para una conversación de apoyo al usuario sin exponer datos a la nube.
- Refinamiento iterativo de propuestas de edición: soporta instrucciones de tres turnos, útil para flujos donde el usuario pide ajustes sucesivos al texto corregido.
- Despliegue en entornos con GPU modestas o sin GPU potente: las cuantizaciones Q4_K_XL (1,29 GiB) y Q8_0 (1,76 GiB) caben en GPUs de portátil de 6 GB y permiten ejecutar la app en equipos de consumo mediante llama.cpp.

## Benchmarks y rendimiento

Evaluación en 153 casos no vistos:

| Variante | Tamano (MiB) | JSON valido (sin constrenir / con esquema) | Cero etiquetas think | Tokens protegidos | Saltos `\n`/`\n\n`/`\n\n\n` | Semantica en no vistos | Chat sin JSON | Identidad StetLM |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UD-Q4_K_XL (recomendada) | 1.286,8 | 141/141 · 141/141 | 141/141 | 25/25 | 131/131/132 | 134/141 (95,0 %) | 12/12 | 6/6 |
| Q8_0 | 1.760,7 | 141/141 · 141/141 | 141/141 | 25/25 | 131/131/132 | 133/141 (94,3 %) | 12/12 | 6/6 |

Benchmarks comparativos con el modelo base y modelos de tamaño similar:

| Benchmark | StetLM 1.7B Q4_K_XL | StetLM 1.7B Q8_0 | StetLM 1.7B BF16 | LFM3 1.7B BF16 (base) | Minico-M2 1.7B BF16 | MiniCPM5 2B BF16 |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| BEA-2019 F0.5 | 39,21 | 38,11 | 38,21 | 38,95 | 39,53 | 42,72 |
| BEA-2019 F0.5, frases editadas | 42,05 | 40,73 | 40,85 | 41,44 | 41,95 | 45,43 |
| BEA-2019 F0.5, inglés nativo | 34,62 | 34,55 | 34,26 | 33,76 | 33,43 | 38,51 |
| JFLEG GLEU | 39,93 | 39,87 | 39,81 | 40,21 | 40,29 | 40,36 |
| Texto limpio dejado intacto (%) | 83,9 | 86,1 | 86,1 | 87,2 | 87,8 | 86,9 |
| Mismo resultado en segunda pasada (%) | 96,7 | 96,7 | 97,3 | 93,3 | 98,0 | 90,7 |
| IFEval estricto, por prompt | 63,3 | 66,7 | 64,2 | 64,2 | 71,7 | 87,5 |
| IFEval estricto, por instrucción | 71,8 | 76,2 | 72,9 | 73,5 | 79,0 | 90,6 |
| Velocidad (tokens/s, solo modelo) | 129 | 110 | 67 | 67 | 67 | 16 |
| Velocidad con drafter especulativo | 497 | 458 | 364 | 276 | no ejecutado | 86 |

Mediciones de velocidad en RTX 3060 Laptop (6 GB), llama.cpp b13368, contexto 2048, temperatura 0 y ahorro de energía desactivado; MiniCPM5 2B se ejecutó parcialmente en CPU. Drafter: DFlash2, salvo DSpark para MiniCPM5. BEA-2019: muestra de 1.000 frases de dev; JFLEG: test completo de 747; IFEval: muestra de 120 prompts.

## Requisitos de hardware
- VRAM estimada: aproximadamente 1,3 GiB para UD-Q4_K_XL (1.286,80 MiB) y unos 1,8 GiB para Q8_0 (1.760,72 MiB), más overhead de contexto KV.
- Cabe en GPUs de consumo: verificado en RTX 3060 Laptop de 6 GB con contexto 2048; con `--ctx-size 8192` se recomienda `--fit on` y `--gpu-layers auto`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_XL; las cuantizaciones son lo suficientemente pequeñas para portátiles de gama media.
- Opciones de despliegue: llama.cpp (llama-server), con flags recomendados `--ctx-size 8192 --parallel 1 --fit on --gpu-layers auto --flash-attn on --jinja --reasoning off --repeat-penalty 1.0`. No se especifican otros motores.
- Latencia y throughput: 129 tokens/s solo modelo y 497 tokens/s con drafter especulativo en RTX 3060 Laptop (Q4_K_XL); 110 y 458 respectivamente para Q8_0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEA-2019 F0.5 | JFLEG GLEU | IFEval estricto (instrucción) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| StetLM 1.7B (UD-Q4_K_XL) | 1,73 P | 3072 entrenamiento / 8192 verificado | 39,21 | 39,93 | 71,8 | LFM Open License v1.0 | GGUF en HF |
| LiquidAI/LFM3-1.7B (base) | 1,73 P | no disponible | 38,95 | 40,21 | 73,5 | LFM Open License v1.0 | HF |
| Minico-M2 1.7B | 1,7 P | no disponible | 39,53 | 40,29 | 79,0 | no disponible | citado en benchmarks |
| MiniCPM5 2B | 2 P | no disponible | 42,72 | 40,36 | 90,6 | no disponible | citado en benchmarks |

StetLM 1.7B supera al modelo base en BEA-2019 (39,21 frente a 38,95) y en frases editadas (42,05 frente a 41,44), y mejora la tasa de mismo resultado en la segunda pasada (96,7 % frente a 93,3 %), a costa de algo de precisión en IFEval y GLEU. MiniCPM5 2B obtiene mejores puntuaciones en BEA-2019 y IFEval, pero con menor velocidad (16 tokens/s frente a 129 en la misma prueba).

## Limitaciones y advertencias
- Entrenado principalmente en inglés; la calidad en otros idiomas no se ha evaluado.
- Diseñado para edición de texto local y chat conciso; no es fiable en programación abierta, matemáticas ni tareas de investigación de contexto largo.
- Mejor rendimiento únicamente con los prompts `structured-edit-v1` de Stet y con `--reasoning off` y `--repeat-penalty 1.0`; fuera de ese patrón puede bajar el cumplimiento del esquema JSON.
- Riesgo de alucinación en contenido abierto: aunque la salida es JSON, el contenido semántico se apoya en el texto de entrada; la tasa de acierto semántico en casos no vistos fue del 95,0 % (Q4_K_XL).
- Licencia LFM Open License v1.0: no es una licencia open source estándar; antes de uso comercial conviene revisar el texto de la licencia en el repositorio de LiquidAI/LFM3-1.7B.
- Modelo de nicho: el repositorio tiene pocas descargas (923) y un único like, por lo que la comunidad y el soporte son limitados.
- Calidad dependiente del hardware: la evaluación de velocidad con drafter especulativo requiere el drafter externo (DFlash2 o DSpark); sin él el throughput baja a 129 tokens/s en el equipo de prueba.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AmrZriek/StetLM-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Repositorio Stet (aplicación): https://github.com/AmrZriek/Stet
- Página comercial en Gumroad: https://amrzriek.gumroad.com/l/stet
