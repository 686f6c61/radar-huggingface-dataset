# garfunkul/vintage-ocr-lightonocr3-0.8b

## Resumen
`garfunkul/vintage-ocr-lightonocr3-0.8b` es un bundle de inferencia para OCR de libros antiguos (pre-1930) construido sobre los pesos de `lightonai/LightOnOCR-3-0.8B` (0,8 B de parámetros). Incluye tres directorios: un espejo del modelo verificador base, una cabeza borrador EAGLE-3 entrenada sobre las propias salidas del lector (19.400 páginas, E12) y un borrador por bloques DFlash (E13, medido y no adoptado). El problema que resuelve es el de acelerar la transcripción masiva de libros antiguos con decodificación especulativa sin degradar la fidelidad del texto.

Es relevante porque el autor reporta un rendimiento de 0,0363 s/página con la cabeza EAGLE-3 (k=3) frente a 0,0420 s/página con decodificación plana en RTX PRO 6000 (1,16× de aceleración), y aproximadamente 67.000 páginas/hora por tarjeta en RTX 5090 (0,048–0,054 s/página, 0,019–0,023 USD por 1.000 páginas). La receta de servicio se publica para vLLM 0.35.0 con caché KV en FP8, `TRITON_ATTN` y ventana de 16.384 tokens.

El repositorio tiene 2,5 GB, licencia Apache-2.0 y etiquetas de idioma inglés, alemán, francés y latín. El pipeline no está especificado en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo multimodal de OCR (familia LightOnOCR-3) con decodificación especulativa EAGLE-3; detalles internos de la arquitectura base no disponibles |
| Parámetros totales | 0,8 B (modelo base `LightOnOCR-3-0.8B`) |
| Parámetros activos | no disponible |
| Longitud de contexto | 16.384 tokens (`--max-model-len 16384` en la receta de servicio) |
| Tipos de cuantización | No se publican GGUF ni cuantizaciones de pesos del verificador; la receta usa caché KV en FP8 y estado Mamba en FP16 |
| Idiomas soportados | en, de, fr, la |
| Licencia | apache-2.0 (verificador, cabeza EAGLE-3 y drafter DFlash) |
| Formato de pesos | safetensors (repo de 2,5 GB), cargable con vLLM; cabeza EAGLE-3 en formato speculators |

## Arquitectura y entrenamiento
El componente principal es el modelo verificador `LightOnOCR-3-0.8B` (espejo del original Apache-2.0 de LightOn). Sobre él se añade una cabeza borrador EAGLE-3 entrenada con las salidas greedy del propio lector bajo la receta de producción, sobre 2.800 volúmenes de Internet Archive × 8 hojas a 1.540 px de lado largo (19.400 páginas de libros pre-1930 en E12), con vocabulario de borrador de 32.000 tokens y tasa de aprendizaje 1e-4 mediante `vllm-project/speculators`. La receta de servicio incluye argumentos específicos de un modelo de estado (caché SSM en FP16, sugerente de componentes híbridos tipo Mamba/SSM más atención), pero el detalle arquitectónico interno del base no está disponible en la información suministrada.

La innovación destacable es la decodificación especulativa: con k=3 tokens borrador se aceptan el 84–86 % de los tokens propuestos y se confirman 3,5 tokens por paso. Se probó también un borrador DFlash por bloques (bloque 16, capas auxiliares 4, 8, 12, 16 y 20, 3 épocas, warm-start desde `Moonlight556/Qwen3.5-0.8B-DFlash`) que resultó más lento que la decodificación plana con tamaños de lote de flota (3,3 tokens por paso, 0,79×). El backend de atención `TRITON_ATTN` rindió 1,07–1,12× más rápido que `FLASHINFER` en el paso de verificación de múltiples tokens.

## Capacidades
- OCR de libros antiguos con salida en Markdown, incluyendo matemáticas en `$…$` y tablas HTML.
- Modo transcripción sin prompt de texto: la imagen JPEG de la página (1.540 px de lado largo) se envía como único contenido de un mensaje de usuario.
- Multilingüe en inglés, alemán, francés y latín, orientado a libros anteriores a 1930.
- Despliegue optimizado para rendimiento agregado (lotes de 128–256 secuencias) en lugar de latencia de una sola petición.
- Detector de bucles sobre la salida (ratio de compresión zlib < 0,13) recomendado en la receta.
- Modo de razonamiento desactivado por plantilla (`enable_thinking: false`).
- Una imagen por prompt (`--limit-mm-per-prompt '{"image":1}'`).

## Casos de uso
- Digitalización masiva de fondos antiguos: procesar lotes de cientos de miles de páginas con la cabeza EAGLE-3 para transcribir a Markdown textos históricos con tablas y notación matemática.
- Preservación de literatura científica pre-1930: el modo transcripción sin prompt convierte directamente escaneos en texto con fórmulas LaTeX, útil para archivos de matemáticas antiguas.
- Corpus multilingües de investigación histórica: problemas con textos en alemán, francés, inglés y latín (daguerrotipos, tratados, actas) sin cambiar de modelo.
- Integración en pipelines de descubrimiento automático (web scraping de Internet Archive o Gallica): la receta con 128 hilos y `max_tokens` 2.500 encaja en un pipeline por lotes orientado a throughput.
- Extracción de tablas HTML para análisis estadístico posterior: el modelo emite tablas en HTML que pueden parsearse a DataFrame directamente.
- Servicio de OCR autohospedado con vLLM: un único nodo con RTX 5090 aporta ~67.000 páginas/hora, suficiente para casos de uso institucionales con requisitos de privacidad o coste.
- Benchmarking de fidelidad OCR: el repo publica métricas de gate (distancia de contenido mediana 1,8 % en páginas limpias, 6,5–10,6 % en celdas difíciles) para evaluar mejoras frente a la decodificación plana.

## Benchmarks y rendimiento

| Decoder | Slots | RTX PRO 6000 (s/pág.) | × plain | Tokens confirmados/paso |
|---|---:|---:|---:|---:|
| Plano, receta E9 (estado FP16, KV FP8) | 256 | 0,0420 | 1,0 | 1 |
| Cabeza EAGLE-3, k=3 | 128 | 0,0363 | 1,16 | 3,5 (84–86 % aceptados) |
| EAGLE-3, k=3, TRITON_ATTN vs FLASHINFER (E14, otra máquina) | 128 | 0,0427 vs 0,0457 | 1,07–1,12× | mismos tokens por paso |
| Drafter DFlash, 7 borradores | 256 | 0,0535 | 0,79 | 3,3 |

Otros datos reportados: en RTX 5090, decodificación plana a 0,048–0,054 s/página (≈67.000 páginas/hora, 0,019–0,023 USD por 1.000 páginas); fidelidad de texto con la cabeza EAGLE-3: el 1,1 % de las páginas difieren de la decodificación plana en más de 0,10. En calidad del lector, la distancia mediana de contenido al oro de frontera es del 1,8 % en páginas limpias y del 6,5–10,6 % en las celdas difíciles (REVIEW_GOLD, REVIEW2_HARD), donde se reenvía a Chandra 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- GPU recomendadas: RTX 5090 y RTX PRO 6000, con vLLM 0.35.0.
- Memoria: `--gpu-memory-utilization 0.90` con `--max-num-seqs 128`, `--max-num-batched-tokens 32768`, `--kv-cache-dtype fp8` y `--mm-processor-cache-gb 0`. No se publica VRAM exacta medida.
- Cabe en GPUs de consumo (RTX 5090 ha sido validada en E15 y en la receta).
- Despliegue: vLLM con `--trust-remote-code`, `--attention-backend TRITON_ATTN`, `--mamba-ssm-cache-dtype float16` y configuración especulativa `eagle3`. No hay pesos GGUF publicados ni instrucciones para llama.cpp u Ollama.
- Throughput: 0,0363 s/página en RTX PRO 6000 con EAGLE-3 (1,16× sobre plano); 0,048–0,054 s/página con decodificación plana en RTX 5090. El objetivo es el rendimiento agregado, no la latencia por petición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `garfunkul/vintage-ocr-lightonocr3-0.8b` (este) | 0,8 B (+ cabeza EAGLE-3) | 16.384 | Apache-2.0 | Repo HF (privado según la model card) | Decodificación especulativa medida; idiomas en/de/fr/la |
| `lightonai/LightOnOCR-3-0.8B` (base) | 0,8 B | no disponible en esta ficha | Apache-2.0 | Repo público de LightOn | Sin cabeza EAGLE-3 ni receta especulativa |
| Chandra 2 | no disponible | no disponible | no disponible | uso como fallback en el flujo del autor | Se usa en celdas difíciles (6,5–10,6 % de distancia al oro) |
| Modelos OCR generales de 0,8–1 B | no disponible | no disponible | variada | no disponible | No se aportan mediciones comparativas |

## Limitaciones y advertencias
- La model card indica que el repositorio es privado, aunque los metadatos de Hugging Face lo muestran accesible; conviene verificar permisos antes de integrarlo en producción.
- La ventana de contexto es de 16.384 tokens; páginas muy densas con tablas grandes pueden requerir `max_tokens` 2.500 y un detector de bucles para evitar degeneraciones.
- Se recomienda el detector de bucle (ratio zlib < 0,13): hay riesgo real de repetición en salidas largas.
- Los idiomas soportados se limitan a en, de, fr y la; el rendimiento en español u otras lenguas no está medido.
- El entrenamiento de la cabeza EAGLE-3 usa las propias salidas del lector: la aceleración hereda y posiblemente amplifica los sesgos y errores del modelo base.
- En celdas difíciles la distancia al oro sube al 6,5–10,6 %, por lo que conviene reenviar esas páginas a un modelo mayor (Chandra 2 en el flujo del autor).
- El borrador DFlash incluido es más lento que la decodificación plana en lotes de flota y no debe activarse en producción.
- No se publican datos de VRAM exacta, latencia por petición ni benchmarks estándar.
- Riesgo de alucinación en OCR sobre tipografías dañadas, papel envejecido o sellos; el autor reporta 1,1 % de páginas con divergencia >0,10 respecto a la decodificación plana.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/garfunkul/vintage-ocr-lightonocr3-0.8b
- Modelo base: https://huggingface.co/lightonai/LightOnOCR-3-0.8B
- Trainer de la cabeza especulativa: https://github.com/vllm-project/speculators
- Warm-start del drafter DFlash: https://huggingface.co/Moonlight556/Qwen3.5-0.8B-DFlash
- Informe de resultados citado (`writeup/paper/results/ocr_profile/README.md`, §E9/§E12/§E13): no disponible en la información suministrada.
