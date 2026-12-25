# mikan-919/galois-04

## Resumen

Galois-04 (`base-200m`) es un modelo de lenguaje experimental de 207,91 millones de parámetros totales (113,54 millones activos) desarrollado por `mikan-919`, orientado a generación de texto en japonés e inglés. Su rasgo más distintivo es que funciona sin tokenizador: procesa UTF-8 crudo mediante una jerarquía de dos etapas (`ICENet`) que comprime bytes en palabras y frases, evitando problemas de vocabulario cerrado y de fragmentación multilingüe.

La arquitectura combina un tronco recurrente de 6 bloques con detalles poco convencionales: rotaciones cuaterniónicas (`GOPA` sobre `Spin(4)`), un estado asociativo de memoria fija de 128 KiB por bloque (`Whiteboard S`) sin caché KV global, y una capa `MES-MoE` con un experto compartido y enrutado Top-2 sobre 6. Además incorpora memoria plástica de 512 ranuras (`ZBT`) y un bucle adaptativo de razonamiento (`ARL`) con profundidad mínima de 2 iteraciones.

Es relevante ahora por dos motivos: propone una ruta alternativa a la arquitectura transformer clásica con coste de memoria constante respecto a la longitud de secuencia, y porque todo el entrenamiento (4,84 GB de datos, destilación desde `Qwen4-35B-A3B` y DPO) se ha ejecutado en una única GPU de consumo de 16 GB (RTX 5060 Ti) con un motor propio en Rust y CUDA. Publica cifras de BPB y una licencia Apache-2.0 permisiva, pero carece de benchmarks estándar comparables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida recurrente con entrada sin tokenizador: 2 etapas `ICENet` (byte → palabra → frase) + tronco recurrente de 6 bloques (`GOPA` Spin(4) + `Whiteboard S` de estado fijo + `MES-MoE` Top-2/6 + `ZBT` de 512 ranuras + bucle `ARL`) + salida `De-ICE` piramidal con micro-refinado causal `T=2` |
| Parámetros totales | 208.532.498 (207,91 M; metadatos del Hub) |
| Parámetros activos | 113,54 M (1 experto compartido + 2 de 6 enrutados por capa) |
| Longitud de contexto | No disponible de forma explícita; el estado `Whiteboard S` es de tamaño fijo (768 KiB en total) y no crece con la secuencia. Presupuesto de entrenamiento en `~4,0 B/palabra` y `~12,4 B/frase` |
| Tipos de cuantización | No disponible (pesos publicados en BF16; entrenamiento en BF16 con maestro/acumulador FP32 y `allow_fp8 = false`) |
| Idiomas soportados | Japonés (`ja`) e inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamaño del repositorio: 3,3 GB) |

## Arquitectura y entrenamiento

El modelo sustituye el tokenizador por dos codificadores locales causales (`conv5` + SwiGLU): `ICE 1` convierte bytes UTF-8 crudos (`d1 = 192`) en unidades de palabra de unos 4,0 bytes (`d2 = 384`, 2 capas), y `ICE 2` agrupa palabras en frases de unos 12,4 bytes (`d3 = 1024`, 2 capas). Los límites se controlan con puertas seguras por puntos de código RFC-3629 y un sesgo auxiliar (`toll_bias`) que regula la tasa de frases (unas 3,1 palabras por frase) sin pérdida auxiliar. La salida invierte la jerarquía: `De-ICE` expande las frases confirmadas en 1 a 5 palabras y luego en 1 a 8 bytes por palabra, aplicando después 2 pasos de micro-refinado causal con kernel de 17 sobre pesos de 960 KiB residentes en caché L2, y un sampler con DFA de UTF-8.

El tronco tiene 6 bloques recurrentes (16 cabezas × 64 de dimensión) con un estado asociativo de pesos rápidos (`Whiteboard S`) de 128 KiB por bloque en BF16, actualizado mediante resolución triangular inferior por bloques (`WY`, `W = 32`) y rotaciones cuaterniónicas `GOPA` sobre esfera S³ con `k_hyp = 4`. Cada bloque añade un `MES-MoE` (SwiGLU con `inter = 1280`), enrutador con enfriamiento histórico (`gamma = 0,35`) y `dynamic_bias` sin pérdida auxiliar. El bucle `ARL` impone un mínimo de 2 iteraciones (2 a 3 en entrenamiento, 2 a 6 en evaluación) con compuerta residual continua y compresión física de filas en GPU. El optimizador es `RC-Muon` en configuraciones multi-tasa de datos a 8,00 B/parámetro, con maestro FP32 (4 B), momento BF16 (2 B) y vista BF16 (2 B), lo que supone 1,55 GiB de estado frente a 3,10 GiB de AdamW.

El entrenamiento se reparte en tres fases documentadas: preentrenamiento en una mezcla descontaminada de 16 GB de UTF-8 abierto en inglés, japonés y código, con 63.940 pasos y BPB de entrenamiento de 1,41443; enfriamiento WSD de 10.000 pasos adicionales (paso 63.941 a 73.940) que alcanza 1,29932 de BPB en validación; y SFT con máscara de respuesta durante 600 pasos (`B = 16`, `lr = 3,0e-4`) sobre `llm-jp/magpie-sft-v1.0` (Apache-2.0, 1.949 ejemplos de entrenamiento y 220 de validación), logrando 0,96143 de BPB de validación en respuestas. La model card menciona también destilación de conocimiento por prefijo-trie de logits de bytes desde `Qwen4-35B-A3B` y una fase de DPO, aunque los enlaces y cifras detalladas de ambas no figuran en el extracto disponible.

## Capacidades

- Generación de texto autoregresiva en japonés e inglés sobre UTF-8 crudo, sin vocabulario cerrado ni tokens `<unk>`.
- Procesamiento sin tokenizador, lo que permite manejar texto mixto, código, símbolos y caracteres no vistos sin fragmentación.
- Memoria de contexto de coste constante (0 B de caché KV global), útil para secuencias largas con huella de memoria fija.
- Enrutado condicional (`MES-MoE` Top-2/6) con un experto compartido, pensado para eficiencia computacional.
- Bucle de razonamiento adaptativo (`ARL`) con profundidad variable entre 2 y 6 iteraciones en evaluación.
- Memoria plástica de 512 ranuras (`ZBT`) restringida al complemento ortogonal de una base gramatical protegida de rango 96.
- Compatibilidad con el motor propietario `galois 04` (CLI `v0.4.0`, Rust y CUDA propios).
- Línea de trabajo especializada en IME japonés kana-kanji con memoria O(1) (`Galois-03a` / proyecto `Halfcut`).
- Soporte de tool calling, function calling y razonamiento multi-paso en agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Autocompletado y corrección de texto japonés sin tokenizador: al operar sobre UTF-8 crudo y con una línea de trabajo dedicada a IME (kana-kanji), el modelo puede integrarse en teclados o editores para sugerencias que no se rompen ante caracteres raros, mezcla de alfabetos o entrada incompleta.
- Generación de texto multilingüe ja-en sobre mezcla de idiomas: la ausencia de vocabulario evita sesgos de segmentación en textos donde japonés e inglés aparecen intercalados, algo habitual en documentación técnica y chats.
- Inferencia en hardware de consumo: los 207,91 M de parámetros totales y 113,54 M activos, junto con la ausencia de caché KV global, permiten ejecución local en GPU de 16 GB o incluso menor, útil para prototipos y entornos sin infraestructura cloud.
- Despliegue como base para ajuste fino (SFT/DPO): las fases documentadas de SFT y DPO sobre datasets abiertos como `llm-jp/magpie-sft-v1.0` indican que el modelo está pensado como punto de partida para especializaciones en dominios japoneses.
- Experimentación en arquitecturas alternativas al transformer: el `Whiteboard S` de estado fijo y el bucle `ARL` con profundidad adaptativa son adecuados para investigadores que midan escalado, latencia frente a longitud de secuencia y coste de memoria.
- Razónamiento de múltiples pasos con presupuesto controlado: el `ARL` entre 2 y 6 iteraciones permite variar el esfuerzo de cómputo por consulta sin cambiar el tamaño del modelo, útil en entornos con restricciones de latencia.
- Procesamiento de código y texto estructurado sin vocabulario específico: al no depender de tokens dedicados, el modelo puede ingerir sintaxis, identificadores y símbolos poco frecuentes sin fragmentación, aunque la calidad en esta tarea no está medida en la información disponible.
- Compresión de contexto en aplicaciones de streaming: el estado de 768 KiB totales frente a cálculos de caché KV tradicionales resulta atractivo para procesar flujos continuos en dispositivos con memoria limitada.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son métricas de bits por byte (BPB) del entrenamiento y la validación, no benchmarks estándar:

| Fase | Pasos / presupuesto | Métrica mantenida | Notas |
|---|---|---|---|
| Preentrenamiento (Stage-1a) | 63.940 pasos (4,19 GB UTF-8 abierto) | 1,41443 BPB de entrenamiento (`ARL = 2,223`) | Mezcla descontaminada de 16 GB EN/JA/código |
| Enfriamiento WSD (Stage-1b) | +10.000 pasos (hasta el paso 73.940; mejor en 73.800; 4,84 GB vistos) | 1,29932 BPB de validación retenida (1,17732 de entrenamiento, `ARL = 2,229`) | Decaimiento coseno WSD sobre UTF-8 con licencia abierta |
| SFT con máscara de respuesta (Stage-2) | 600 pasos (`B = 16`, `lr = 3,0e-4`) | 0,96143 BPB de validación en respuestas (paso 0: 1,09059) | `llm-jp/magpie-sft-v1.0` (1.949 tren / 220 validación); mejora el 0,96499 de `Galois-02` |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni similares en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 207,91 M de parámetros totales en safetensors, repositorio de 3,3 GB (los pesos publicados van en BF16, con estado de optimizador adicional no incluido en la inferencia).
- VRAM estimada para inferencia: con pesos BF16, en el orden de 0,4 GB de pesos más activaciones mínimas; la memoria de contexto no crece con la longitud de secuencia al no existir caché KV global.
- GPU recomendadas: cualquier GPU con soporte BF16; el entrenamiento completo se realizó en una única RTX 5060 Ti de 16 GB, lo que da una referencia práctica para replicar el pipeline.
- Cabe en GPU de consumo: sí, y con margen amplio sobre tarjetas de 8 GB o inferiores, siempre que el kernel personalizado sea compatible.
- Opciones de despliegue: el motor propio `galois 04` (CLI Rust/CUDA, `galois v0.4.0`) es la vía documentada. No consta soporte oficial de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. La arquitectura promete coste constante en memoria frente a la longitud de secuencia, pero no se publican medidas.
- Nota de infraestructura: el entrenamiento usa BF16 con maestro y acumulador FP32 y `allow_fp8 = false`; el estado de modelo y optimizador se reporta en 1,55 GiB frente a 3,10 GiB de AdamW.

## Comparativa con modelos similares

No hay modelos comparables con datos suficientes en la información disponible. Las únicas referencias internas son otros miembros de la misma línea, sin especificaciones publicadas de sus pares:

| Modelo | Parámetros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Galois-04 (`base-200m`) | 207,91 M (113,54 M activos) | Estado fijo de 768 KiB; longitud máxima no disponible | BPB de validación 1,29932 (preentrenamiento) y 0,96143 (SFT) | Apache-2.0 | Hugging Face (`mikan-919/galois-04`) |
| Galois-02 | No disponible | No disponible | BPB de validación SFT 0,96499 | No disponible | Hugging Face (`mikan-919/galois-02`) |
| Galois-01 / Galois-00 | No disponible | No disponible | No disponible | No disponible | Hugging Face (`mikan-919/galois-01`, `mikan-919/galois-00`) |
| Galois-03a (`Halfcut`) | No disponible | No disponible | No disponible | No disponible | Motor IME en `github.com/mikan-919/halfcut` |

## Limitaciones y advertencias

- Modelo experimental, pequeño (207,91 M de parámetros totales) y con solo dos idiomas declarados (`ja`, `en`); el rendimiento fuera de ese par no está evaluado.
- No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K u otros), por lo que las cifras de BPB no permiten comparar directamente la calidad con modelos de referencia.
- Riesgo de alucinación esperable en un modelo de este tamaño y con preentrenamiento de solo 4,84 GB de datos vistos; no se documentan tasas de error medidas.
- La model card menciona destilación de conocimiento desde `Qwen4-35B-A3B` y una fase de DPO cuyas cifras y artefactos no están detallados en la información disponible; conviene verificarlas antes de asumir su reproducibilidad.
- La arquitectura requiere kernels CUDA personalizados (`galois 04`, `kernels/04/`); sin ellos no hay soporte estándar en los motores de inferencia habituales, lo que limita el despliegue en producción.
- Sesgos conocidos: no documentados explícitamente, pero el corpus de entrenamiento es una mezcla de datos abiertos en inglés, japonés y código, con el sesgo de dominio que eso implica.
- Licencia Apache-2.0: permite uso comercial y derivados con atribución y aviso de cambios; no obstante, el desarrollo depende de proyectos externos (por ejemplo, `llm-jp/magpie-sft-v1.0` bajo su propia licencia) y de software propio, cuyos términos de uso deben revisarse.
- Los pesos no incluyen cuantizaciones precalculadas: no hay GGUF, `int8` ni variantes publicadas, de modo que la inferencia en entornos sin CUDA/GPU compatibles con el motor propio no está documentada.
- El bucle `ARL` con profundidad variable entre 2 y 6 añade una variable de rendimiento no medida en latencia, y la longitud máxima de contexto soportada no aparece especificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikan-919/galois-04
- Repositorio de código y motor: https://github.com/mikan-919/galois
- Generación anterior Galois-00: https://huggingface.co/mikan-919/galois-00
- Generación anterior Galois-01: https://huggingface.co/mikan-919/galois-01
- Generación anterior Galois-02: https://huggingface.co/mikan-919/galois-02
- Rama IME japonés Halfcut (Galois-03a): https://github.com/mikan-919/halfcut
- Artículo técnico sobre `RC-Muon` (Paper IV, Zenodo): https://doi.org/10.5281/zenodo.25423793
- Dataset SFT utilizado (`llm-jp/magpie-sft-v1.0`): https://huggingface.co/datasets/llm-jp/magpie-sft-v1.0
