# litert-community/Qwen3.5-2B

## Resumen

Qwen3.5-2B en formato LiteRT-LM es una conversión del modelo base Qwen/Qwen3.5-2B de Alibaba al runtime on-device de Google (LiteRT-LM, el renombrado TensorFlow Lite), distribuida por la comunidad litert-community. El objetivo es ejecutar inferencia local en dispositivos de borde — móviles Android, iPhone, Mac, PC con GPU y hasta una Raspberry Pi 5 — sin depender de la nube, con pesos cuantizados a int8 que ocupan entre 1,93 GB y 3,15 GB según la variante.

La arquitectura subyacente es híbrida: bloques de GatedDeltaNet (atención lineal con regla delta con compuerta) intercalados con bloques de atención completa con compuerta. En esta variante de 2B hay 18 capas de atención lineal y 6 de atención completa, lo que hace que el estado recurrente por capa sea de tamaño constante y que la memoria no crezca con la longitud de contexto, salvo en las 6 capas de atención que mantienen KV con un presupuesto de 4096 tokens.

Es relevante ahora porque el repositorio incluye tanto la variante solo texto como la variante visión (archivo VL de 3,15 GB), con builds específicos para GPU de Mac, GPU de Android/PC, CPU/iPhone y para el modo multimodal, y con requisitos de versión de LiteRT-LM documentados para evitar salidas corruptas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: GatedDeltaNet (atención lineal, 18 capas) + atención completa con compuerta (6 capas) |
| Parametros totales | no disponible (naming: 2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Presupuesto KV de 4096 tokens en las 6 capas de atención; el estado recurrente es de tamaño constante |
| Tipos de cuantizacion | int8 (todas las variantes); int8 + fp16 en los archivos con sufijo `int8_fp16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (formato LiteRT-LM para inferencia on-device) |

Variantes distribuidas en el repositorio:

| Variante | Archivo | Tamano | Uso previsto |
|---|---|---|---|
| GPU de Mac | `Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm` | 1,93 GB | GPU de Mac con LiteRT-LM 0.20/0.21 |
| GPU de Android o PC | `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` | 2,04 GB | GPU de Android o PC con LiteRT-LM >= 0.20 |
| CPU o iPhone | `Qwen3.5-2B_int8.litertlm` | 2,12 GB | CPU, iPhone o LiteRT-LM 0.15–0.19 |
| Visión | `Qwen3.5-2B-VL_int8.litertlm` | 3,15 GB | Preguntas sobre imágenes |

## Arquitectura y entrenamiento

Qwen3.5 es la arquitectura híbrida de Alibaba que combina bloques de GatedDeltaNet —atención lineal basada en la regla delta con compuerta— con unas pocas capas de atención completa con compuerta. En el modelo de 2B la proporción es de 18 capas lineales frente a 6 de atención completa. Las capas lineales mantienen un estado recurrente y convolucional de tamaño constante por capa en lugar de una caché KV creciente, por lo que el uso de memoria permanece prácticamente plano con la longitud del contexto; solo las 6 capas de atención conservan KV, con un presupuesto de 4096 tokens en esta distribución. El checkpoint original es multimodal y el repositorio conserva ambas mitades: la variante solo texto (torre de visión y cabezas MTP eliminadas según el contrato de carga solo texto de `Qwen3_5ForCausalLM`) y una variante visión.

La conversión se realizó con litert-torch (el antiguo ai-edge-torch) mediante el kernel gated-delta delegable a GPU de rango ≤ 4, el mismo camino que en Qwen3.5-0.8B y Qwen3.5-4B. Los archivos GPU del 15 y 23 de diciembre de 2026 provienen de una exportación del propio grafo Qwen3.5 de litert-torch, y el archivo de Mac se generó desde el segundo de ellos. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO aguas arriba.

## Capacidades

- Generación de texto en local con inferencia on-device mediante LiteRT-LM.
- Razonamiento con modo de pensamiento (thinking), con etiquetas think que el autor menciona como desactivables ("with thinking off").
- Capacidad multimodal de imagen a texto en la variante VL (`Qwen3.5-2B-VL_int8.litertlm`), para responder preguntas sobre imágenes.
- Estado recurrente de tamaño constante: la memoria no crece con el contexto en las 18 capas lineales.
- Delegación de la totalidad de las operaciones al GPU en Android (25703 ops delegadas en el registro de Galaxy S26 con LiteRT 2.2.0).
- Ejecución multiplataforma documentada: Appel Silicon (Mac), Android, Windows con GPU de portátil, Raspberry Pi 5 y CPU en general.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente offline en móvil Android: desplegar `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` con LiteRT-LM >= 0.20 y delegación total al GPU ofrece 17,5 tokens/s de decodificación y 520 ms hasta el primer token en un Galaxy S26; encaja en teléfonos de 8 GB como el Pixel 8a.
- Aplicación de iOS sin red: el archivo `Qwen3.5-2B_int8.litertlm` de 2,12 GB se ejecuta en la CPU del iPhone con LiteRT-LM 0.15–0.19, útil para completado de texto, resumen y reescritura de notas en apps privadas.
- Búsqueda visual en el dispositivo: la variante VL (3,15 GB) permite describir fotos, extraer texto de imágenes y responder preguntas sobre capturas sin enviar contenido sensible a un servidor.
- Automatización en Raspberry Pi 5: con 4 hilos en CPU rinde 4,2 tokens/s de decodificación y 56 tokens/s de prefill con 5,04 s de TTFT, suficiente para automatizaciones muy lentas tipo etiquetado de registros o resumen de logs en equipos embebidos.
- Inferencia en portátil Windows: se ejecutó en un portátil con GeForce RTX 5080 Laptop GPU, útil para prototipos que necesiten latencia baja en producción sin API externa.
- Desarrollo y evaluación de modelos híbridos en local: al consumir ~3 GB de memoria en pico en Mac M4 Max (frente a ~6 GB del archivo anterior), permite iterar sobre GatedDeltaNet y atención con compuerta en un MacBook sin infraestructura.
- Privacidad en salud o finanzas: al ejecutarse íntegramente en el dispositivo, el modelo puede procesar texto sensible en aplicaciones reguladas donde no está permitido enviar datos a terceros.

## Benchmarks y rendimiento

Datos medidos en dispositivo (edge-compat), sobre el archivo VL antes de su recuantización del 2026-10-11 (sha256 `f8821e40…`):

| Dispositivo | Runtime / modo | Decode (tok/s) | Prefill (tok/s) | TTFT |
|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM 0.16.0 · GPU | 17,5 | 450 | 520 ms |
| Galaxy S26 | LiteRT-LM 0.16.0 · CPU | 19,0 | 181 | 1,20 s |
| Raspberry Pi 5 | LiteRT-LM 0.16.1 · CPU, 4 hilos | 4,2 | 56 | 5,04 s |

Comparativa de velocidad entre archivos de GPU de Mac (Apple M5 Max, LiteRT-LM 0.21.0, contexto de 4096 tokens): el archivo de Mac `Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm` escribió respuestas 1,18 veces más rápido que el archivo `Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm` del 23-12-2026. El consumo de memoria pico en Mac M4 Max con el archivo del 23-12-2026 fue de unos 3 GB (proceso completo) frente a unos 6 GB del archivo del 15-12-2026. En Pixel 8a (8 GB) el archivo del 23-12-2026 deja más memoria libre para prompts de 1024 tokens o más que el del 15-12-2026.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los archivos pesan 1,93 GB (Mac GPU), 2,04 GB (GPU Android/PC), 2,12 GB (CPU/iPhone) y 3,15 GB (VL). En Mac M4 Max el pico del proceso fue de unos 3 GB con el archivo de GPU del 23-12-2026; el archivo anterior llegaba a unos 6 GB.
- GPU recomendadas: Mac con Apple Silicon (M4 Max y M5 Max probados), Android con GPU delegable (Galaxy S26 con Snapdragon SM8850 y Pixel 9 Pro con LiteRT-LM 0.21.0 probados; Pixel 8a con el archivo GPU), y Windows con GeForce RTX 5080 Laptop GPU probado.
- Cabe en GPU de consumo: sí; se probó en RTX 5080 Laptop, en GPU de Snapdragon SM8850 y en Apple Silicon sin comprometer el rendimiento observado.
- CPU: Raspberry Pi 5 (4 hilos) y CPU de iPhone; en Android el archivo CPU es el indicado para el archivo `Qwen3.5-2B_int8.litertlm`.
- Opciones de despliegue: runtime LiteRT-LM (obligatorio para formato `.litertlm`); no se mencionan otros motores compatibles (llama.cpp, vLLM, Ollama, TGI) en la información disponible.
- Requisitos de versión: litert-lm >= 0.15 en general; los archivos con sufijo `_v0200` requieren LiteRT-LM >= 0.20.0; los archivos GPU del 15/23-12 devuelven texto corrupto sin error en LiteRT-LM 0.19.2, por lo que no deben usarse con versiones antiguas.
- Latencia y throughput: 520 ms TTFT y 450 tok/s prefill (GPU Galaxy S26); 1,20 s TTFT y 181 tok/s prefill (CPU Galaxy S26); 5,04 s TTFT y 56 tok/s prefill (Raspberry Pi 5).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Detalles | Licencia | Formato/Librería |
|---|---|---|---|---|---|
| Qwen3.5-2B (LiteRT-LM) | 2B | 4096 KV en 6 capas de atención | Híbrido GatedDeltaNet + atención; variante VL | Apache-2.0 | `.litertlm` / litert-lm |
| Qwen3.5-0.8B (litert-community) | 0,8B | no disponible | Mismo camino de conversión y kernel gated-delta | no disponible | `.litertlm` / litert-lm |
| Qwen3.5-4B (litert-community) | 4B | no disponible | Mismo camino de conversión y kernel gated-delta | no disponible | `.litertlm` / litert-lm |
| Qwen/Qwen3.5-2B (Hugging Face) | 2B | no disponible | Modelo base con checkpoint multimodal completo; referencia de calidad | no disponible | safetensors / transformers |

## Limitaciones y advertencias

- La variante de GPU del 15/23-12-2026 devuelve texto corrupto sin error en LiteRT-LM 0.19.2; esta incompatibilidad obliga a fijar la versión del runtime en producción.
- Los archivos de `.litertlm` requieren LiteRT-LM; no son compatibles con otros motores estándar (transformers, vLLM, llama.cpp, Ollama) sin conversión adicional.
- El archivo VL pesa 3,15 GB y sólo los archivos `VL` aceptan imágenes; los otros cuatro son solo texto.
- La variante de Mac rinde mejor solo con LiteRT-LM 0.20 o 0.21; el autor recomienda medir ambos archivos con versiones posteriores de LiteRT-LM.
- El contexto está acotado a 4096 tokens en las 6 capas de atención; las capas lineales mantienen estado constante, pero la ventana efectiva está limitada por aquéllas.
- No hay datos disponibles sobre idiomas soportados, sesgos ni comportamiento lingüístico fuera del inglés.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos subyacentes dependen de las condiciones del repositorio Qwen/Qwen3.5-2B, que no se detallan aquí.
- Riesgo de alucinación típico de modelos de 2B cuantizados a int8: no se han publicado benchmarks de calidad en la información disponible, por lo que no se puede cuantificar su degradación respecto al modelo base.
- Los archivos int8 requieren validación específica por dispositivo (se documentan pruebas en Galaxy S26, Pixel 9 Pro, Pixel 8a, Pixel 11 Pro, Mac M4/M5 Max, RTX 5080 Laptop y Raspberry Pi 5; no se probó ningún teléfono Snapdragon con el archivo GPU del 23-12).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/litert-community/Qwen3.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio hermano 0.8B: https://huggingface.co/litert-community/Qwen3.5-0.8B
- Repositorio hermano 4B: https://huggingface.co/litert-community/Qwen3.5-4B
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Ficha de rendimiento en dispositivo (edge-compat): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen35-2b-vl-int8/CARD.md
- Benchmark de Apple Silicon/Android: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- Archivo de GPU de Mac: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_mac_gpu_v0200.litertlm
- Archivo de GPU de Android/PC: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8_fp16_gpu_composite_v0200.litertlm
- Archivo de CPU/iPhone: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B_int8.litertlm
- Archivo de visión: https://huggingface.co/litert-community/Qwen3.5-2B/blob/main/Qwen3.5-2B-VL_int8.litertlm
