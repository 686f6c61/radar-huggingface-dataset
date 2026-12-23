# ahrazzle/silimuse-30b-v2

## Resumen

Silimuse-30B-v2 (publicado como `ahrazzle/silimuse-30b-v2`, y también referido en la model card como Muse-Glimmer-30B-SLQW-v5-8GB-mlabs) es una copia comprimida y solo texto del modelo denso de generación de texto `meta-models/Muse-Glimmer-30B` de Meta, empaquetada por el usuario ahrazzle en un único archivo binario `.slqw v5` de 8,1677 GiB. El objetivo declarado es ejecutar un modelo de clase 30B en una GPU de 8 GiB de VRAM con 31 GiB de RAM del sistema, mediante cuantización agresiva de las proyecciones lineales (2,125 bits por peso en celosía D4) y una capa de salida en E8 a 4,125 bpw.

El modelo conserva la arquitectura del upstream: 52 capas densas con atención de ventana deslizante de 2048 tokens en patrón 3:1 respecto a capas globales, y capas globales sin codificación posicional (NoPE). Se han eliminado 809 tensores de visión y proyector multimodal, por lo que el resultado es estrictamente de texto. El repositorio ocupa 8,8 GB y la licencia heredada es Apache 2.0.

Su relevancia es experimental: propone un formato de compresión propio (`slqw-v5`) y un runtime CUDA específico (`custom-cuda`) para reducir drásticamente los requisitos de memoria. La propia model card advierte de que el ajuste real en 8 GiB de VRAM, la perplejidad, la precisión y la velocidad de decodificación no están verificados, y que la dequantización medida arroja un SQNR mínimo de 9,8396 dB, lo que implica una pérdida de precisión considerable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas, atención de ventana deslizante 2048 con patrón local/global 3:1 y capas globales NoPE |
| Parametros totales | No disponible de forma explícita (modelo base de clase 30B; geometría de cabecera: 52 capas, hidden 6656, vocabulario 202048) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (marcado como no verificado) |
| Tipos de cuantizacion | D4_SHIFT256_H64 (2,125 bpw), E8_H64 (4,125 bpw), MXFP8_G32 (8,25 bpw), FP32_RAW; también referenciado D4_4D4STAR_H64 (1,5625 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Archivo binario `.slqw v5` (8.770.051.200 bytes, 8,1677 GiB), runtime `custom-cuda` |

## Arquitectura y entrenamiento

El modelo deriva de `meta-models/Muse-Glimmer-30B` (commit fijado `1297fd7dfeac4598948a5d15886968435c81c2b7`) y mantiene su arquitectura de transformer denso de 52 capas con dimensión oculta 6656 y vocabulario de 202048 tokens. La atención combina capas locales de ventana deslizante de 2048 tokens con capas globales en proporción 3:1; las capas globales emplean NoPE (sin codificación posicional explícita), de modo que la información de posición emerge del propio patrón de atención. No hay mezcla de expertos: todas las proyecciones lineales son densas.

La aportación de esta versión es el empaquetado y la cuantización, no el entrenamiento. Se empaquetaron 627 tensores y se eliminaron 809 tensores de visión y proyector multimodal. Las proyecciones lineales usan el códec `D4_SHIFT256_H64` a 2,125 bits por peso (bloques de 64 valores con un byte de escala, redondeo a la celosía D4); la LM head usa `E8_H64` a 4,125 bpw; la tabla de embeddings usa `MXFP8_G32` (8 bits con una escala compartida por cada 32 valores) y 209 tensores pequeños o sensibles (como layer norms) se conservan en `FP32_RAW`. El histograma de códecs activos es: 416 tensores D4_SHIFT256_H64, 1 E8_H64, 1 MXFP8_G32 y 209 FP32_RAW. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto autoregresiva a partir de un prompt (pipeline `text-generation`).
- Razonamiento y continuación de texto de propósito general, heredados del modelo base de clase 30B.
- Contexto objetivo de 32768 tokens con KV cache en modo `nvfp4` (no verificado en la evaluación de etapa 2).
- Atención de ventana deslizante que acota el coste de prompts largos en la mayoría de capas.
- Capacidad multimodal: no disponible; los tensores de visión y proyector fueron eliminados, el modelo es solo texto.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento o etiquetas think: no disponible.

## Casos de uso

- Experimentación con cuantización extrema en GPU de gama media: el modelo permite probar un 30B en 8 GiB de VRAM, útil para investigar los límites de la cuantización a ~2 bpw con celosías D4/E8 y medir el impacto en perplejidad y coherencia.
- Investigación sobre formatos de compresión propios: el archivo `.slqw v5` y su runtime `custom-cuda` sirven como banco de pruebas para validar cabeceras, CRC-32, SHA-256 y verificaciones de SQNR en un pipeline reproducible.
- Evaluación de atención con ventana deslizante y NoPE: permite estudiar cómo se comporta un modelo de 52 capas con ventana local de 2048 y capas globales sin codificación posicional en tareas de contexto largo, siempre que se valide primero el contexto real soportado.
- Prototipado de asistentes de texto en entornos con RAM de 31 GiB y GPU de 8 GiB: para demos internas de generación de texto donde no se requiere multimodalidad y se acepta una calidad degradada por la compresión.
- Reproducción de verificaciones de integridad: el repositorio incluye `SHA256SUMS` y recibos de SQNR, por lo que es adecuado para auditar la cadena de custodia entre pesos upstream en safetensors y el archivo cuantizado.
- Benchmarking de latencia y consumo en hardware Ampere de 8 GiB: la model card deja explícitamente pendiente la evaluación de etapa 3 (VRAM real, throughput de decodificación, comportamiento del KV cache), de modo que el modelo puede usarse como sujeto de esas mediciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de calidad son métricas de dequantización:

| Metrica | Valor |
|---|---|
| SQNR minimo (dequantizacion zero-shot) | 9,8396 dB (suelo calibrado >= 8,0 dB) |
| SQNR medio solo cuantizado | 19,8011 dB (suelo calibrado >= 14,00 dB) |
| Tensores no escalares comprobados | 4 (cubren todos los codecs activos) |
| Perplejidad del modelo completo | No disponible (no verificada) |
| Precision end-to-end | No disponible (no verificada) |
| Velocidad de decodificacion | No disponible (no registrada) |
| Potencia media de GPU, energia por token, tokens por julio | No disponible (telemetria NVML ausente) |

## Requisitos de hardware

- VRAM objetivo: 8 GiB de VRAM, según el diseño del archivo (8,1677 GiB en disco).
- RAM del sistema: 31 GiB de host RAM, según la model card.
- GPU recomendadas: hardware Ampere de 8 GiB (la evaluación de etapa 3 está pendiente); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: el objetivo declarado es una GPU de 8 GiB, pero el ajuste real en VRAM no está verificado.
- Opciones de despliegue: requiere un runtime CUDA que entienda el formato `.slqw`, con la librería `custom-cuda` y el repositorio completo junto al binario. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles (no registrados).
- Perfil energético: estado `UNCONTROLLED_LAPTOP_NOT_CLAIMED`; sin lecturas de NVML, no se reclama ninguna cifra de eficiencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Estado de evaluacion |
|---|---|---|---|---|---|
| Silimuse-30B-v2 (este) | Clase 30B, denso 52 capas | 32768 (no verificado) | `.slqw v5`, 2,125 bpw lineales | Apache 2.0 | SQNR de dequantizacion; sin benchmarks de tarea |
| meta-models/Muse-Glimmer-30B (upstream) | Clase 30B, denso 52 capas | No disponible | safetensors (upstream) | Apache 2.0 | Pesos de referencia; incluye vision y proyector |
| Alternativas de la misma categoria (p. ej. cuantizaciones GGUF de 30B en 4 bits) | Clase 30B | Depende del modelo base | GGUF Q4 | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre este empaquetado y otras cuantizaciones del mismo modelo base, ya que no se han publicado métricas de perplejidad ni de precisión.

## Limitaciones y advertencias

- Pérdida de precisión por compresión: el SQNR mínimo medido en dequantización es de 9,8396 dB, muy por debajo de lo habitual en cuantizaciones de 4 bits; la calidad real de generación no está verificada.
- Sin evaluación end-to-end: perplejidad, precisión en tareas, velocidad y comportamiento real en 8 GiB de VRAM quedan pendientes de la etapa 3 de evaluación.
- Contexto no verificado: los 32768 tokens y el modo de KV cache `nvfp4` son objetivos de diseño, no resultados medidos.
- Solo texto: se eliminaron 809 tensores de visión y proyector, por lo que no hay capacidades de imagen, vídeo ni audio.
- Dependencia de runtime propietario: el formato `.slqw` exige un runtime CUDA específico (`custom-cuda`) y mantener el repositorio completo junto al binario; no hay integración documentada con ecosistemas estándar de inferencia.
- Idiomas no documentados: no se especifica qué idiomas soporta el modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; la degradación por cuantización a ~2 bpw puede agravarlo.
- Sesgos: no documentados.
- Licencia: Apache 2.0 heredada del upstream, con textos en `LICENSE` y `NOTICE_UPSTREAM_LICENSE.txt`; el uso comercial está permitido por la licencia, pero la calidad del artefacto cuantizado no está validada para producción.
- Telemetría energética ausente: no hay lecturas de potencia ni de energía por token, y el autor declara explícitamente que no reclama ninguna cifra de eficiencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ahrazzle/silimuse-30b-v2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia del modelo base (commit fijado): https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
- Paper, blog, repositorio de código y demos: no disponibles en la información proporcionada.
