# ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF

## Resumen

Qwen4-27B-A3B-Coder-GGUF es un repositorio de cuantizaciones GGUF de un modelo derivado de Qwen4-35B-A3B, publicado por el usuario ManniX-ITA. El modelo base (ManniX-ITA/Qwen4-27B-A3B-Coder) es una versión podada del Qwen4-35B-A3B original en la que se han eliminado 64 de los 256 expertos enrutados de cada capa (quedan 192), seleccionados para preservar capacidades de uso de herramientas y programación. Esta ficha describe las cuantizaciones GGUF, no el modelo BF16 original.

El modelo emplea una arquitectura MoE (mixture of experts) con atención y un mezclador de espacio de estados (state-space mixer), además de una tabla de embeddings n-gram de gran tamaño (20,48B parámetros en filas de 128) y un bloque de borrador MTP. El repositorio ofrece cuatro cuantizaciones con matriz de importancia (imatrix) de llama.cpp, con tamaños que van de 20,64 GB (2-bit) a 27,24 GB (4-bit), más dos proyectores de visión (mmproj). La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

Su relevancia actual radica en que permite ejecutar un modelo MoE de ~27B parámetros efectivos (48,12B pesos totales) en hardware de consumo con calidad cercana al BF16 en tareas de código: en HumanEval+, la cuantización IQ2_M obtiene 93,29 frente a 91,46 del BF16, y la IQ4_XS iguala el 91,46 del BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención, state-space mixer, tabla de embeddings n-gram y bloque MTP (borrador) |
| Parametros totales | 48.116.926.336 (48,12B) |
| Parametros activos | 8 de 192 expertos enrutados por token (más expertos compartidos); parámetros activos exactos no disponibles |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS, IQ2_M, IQ3_M, IQ4_XS (matriz de importancia); proyectores mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors/BF16 en el modelo base) |

Tamaños de los archivos GGUF:

| Archivo | Clase | Tamaño | Bits por peso | Expertos enrutados |
|---|---|---:|---:|---|
| Qwen4-27B-A3B-Coder-IQ2_XXS.gguf | 2-bit | 20,64 GB | 3,43 | iq2_xxs + q2_k |
| Qwen4-27B-A3B-Coder-IQ2_M.gguf | 2-bit | 22,19 GB | 3,69 | iq2_s + iq3_s |
| Qwen4-27B-A3B-Coder-IQ3_M.gguf | 3-bit | 24,92 GB | 4,14 | iq3_s + q4_k |
| Qwen4-27B-A3B-Coder-IQ4_XS.gguf | 4-bit | 27,24 GB | 4,53 | iq4_xs |

## Arquitectura y entrenamiento

El modelo es un transformer con mezcla de expertos (MoE) que incorpora además un mezclador de espacio de estados (state-space mixer) y proyecciones de mezcla de flujo (hc_*). Los 256 expertos enrutados originales se reducen a 192 por capa mediante poda de expertos; solo 8 de los 192 se activan por token. Incluye una tabla de embeddings n-gram de 20,48B parámetros en filas de 128 y un bloque de borrador MTP (multi-token prediction) para decodificación especulativa.

En las cuantizaciones, la tabla n-gram se mantiene en 4-bit (IQ4_NL/Q4_0) en todos los archivos (11,5 GB fijos) porque las filas de 128 no son múltiplos de 256 que exigen los tipos K e IQ de llama.cpp. Las proyecciones hc_* son Q8_0 en todos los archivos y el bloque MTP es Q4_K. Los tensores que se ejecutan en cada token (atención q6_k, state-space mixer q6_k, expertos compartidos q8_0, proyecciones de lookup n-gram q6_k y token embedding q6_k) se mantienen en 6 u 8 bits; solo los expertos enrutados adoptan el tipo de la clase. La cabeza de salida sigue la regla de llama-quantize (q5_k para IQ2_XXS e IQ2_M, q6_k para IQ3_M e IQ4_XS).

La matriz de importancia se generó con el corpus AtomicChat/calib-corpora (632 entradas, 9.415 chunks) y se publica en imatrix.gguf e imatrix.dat. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Generación de código en múltiples lenguajes: HumanEval+ y MultiPL-E cubren Rust, Java y JavaScript.
- Razonamiento con modo thinking (la evaluación de HumanEval+ usa presupuesto de razonamiento de 12.288 tokens).
- Uso de herramientas y function calling orientado a agentes (tag agentic-coding).
- Razonamiento multi-paso para tareas agénticas de programación.
- Capacidades de visión mediante los proyectores mmproj (entrada de imagen; el tower de visión es el original sin podar).
- Multilingüe limitado a inglés y chino según los metadatos.
- Decodificación especulativa mediante bloque MTP.
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Autocompletado y generación de código en IDE: con 20,64-27,24 GB de pesos, el modelo puede ejecutarse localmente con llama.cpp u Ollama y servir peticiones de completion con calidad cercana al BF16 (HumanEval+ 88-93).
- Agentes de programación multi-paso: el tag agentic-coding y el soporte de tool calling permiten integrar el modelo en bucles de agente que editan repositorios, ejecutan tests y corrigen errores.
- Revisión y traducción de código entre lenguajes: MultiPL-E con 76,67-88,33 de media en Rust, Java y JavaScript lo hace adecuado para tareas de portabilidad entre lenguajes.
- Asistencia en terminal o CLI: la cuantización IQ2_XXS (20,64 GB) cabe en GPUs de 24 GB y permite un asistente de código local sin conexión.
- Análisis de capturas o diagramas junto a código: los proyectores mmproj (614-903 MB) permiten pasar imágenes al modelo para describir interfaces, diagramas de arquitectura o errores en pantalla.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye imatrix y scripts de evaluación (omk_eval) que permiten reproducir las pruebas de calidad por cuantización.
- Despliegue en servidores con llama-server --jinja: el modelo es compatible con endpoints y puede servirse con una sola GPU para equipos pequeños.

## Benchmarks y rendimiento

Medidos con llama.cpp b12386 (commit c6c0ec6d5), llama-server --jinja, una GPU, decodificación greedy, mediante omk_eval. HumanEval+: 164 problemas, thinking activado (presupuesto 12.288 tokens), pass@1. MultiPL-E: primeros 100 problemas de Rust, Java y JavaScript (300), thinking desactivado, respuestas de hasta 1.024 tokens, pass@1; la puntuación es la media de los tres lenguajes.

| Archivo | Tamaño | HumanEval+ | MultiPL-E | Rust | Java | JavaScript |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-27B-A3B-Coder-BF16.gguf | BF16 | 91,46 | 86,33 | 80 | 90 | 89 |
| Qwen4-27B-A3B-Coder-IQ2_XXS.gguf | 20,64 GB | 88,41 | 76,67 | 72 | 74 | 84 |
| Qwen4-27B-A3B-Coder-IQ2_M.gguf | 22,19 GB | 93,29 | 84,67 | 78 | 86 | 90 |
| Qwen4-27B-A3B-Coder-IQ3_M.gguf | 24,92 GB | 90,24 | 88,33 | 80 | 91 | 94 |
| Qwen4-27B-A3B-Coder-IQ4_XS.gguf | 27,24 GB | 91,46 | 87,67 | 81 | 91 | 91 |

Nota del autor: una ejecución por archivo; un problema equivale a 0,61 puntos de HumanEval+ y 0,33 de MultiPL-E, por lo que diferencias de pocos problemas no son una diferencia de calidad medida a estos tamaños de muestra. También se realizaron pruebas de sanity check (PASS 3/3) y termination probe (5/5) en los cuatro archivos.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 20,64 GB (IQ2_XXS) y 27,24 GB (IQ4_XS) solo para los pesos; hay que añadir el contexto KV y, si se usa visión, 614-903 MB del proyector mmproj.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB) para IQ2_XXS e IQ2_M; IQ3_M e IQ4_XS requieren GPUs de 32 GB o más (A6000, A100, H100) o descarga parcial a CPU.
- Cabe en GPU de consumo: sí, con IQ2_XXS (20,64 GB) e IQ2_M (22,19 GB) en RTX 4090 de 24 GB; IQ3_M (24,92 GB) e IQ4_XS (27,24 GB) no caben completos en 24 GB.
- Opciones de despliegue: llama.cpp (llama-server --jinja, llama-quantize), Ollama (tags vision- y lvision- en mannix/qwen4-27b-a3b-coder), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Comparación estructural con la variante BF16 del mismo modelo:

| Modelo | Parámetros totales | Contexto | HumanEval+ | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-27B-A3B-Coder (BF16) | 48,12B | no disponible | 91,46 | Apache 2.0 | Hugging Face |
| Qwen4-27B-A3B-Coder-GGUF IQ2_XXS | 48,12B | no disponible | 88,41 | Apache 2.0 | Hugging Face |
| Qwen4-27B-A3B-Coder-GGUF IQ2_M | 48,12B | no disponible | 93,29 | Apache 2.0 | Hugging Face |
| Qwen4-27B-A3B-Coder-GGUF IQ3_M | 48,12B | no disponible | 90,24 | Apache 2.0 | Hugging Face |
| Qwen4-27B-A3B-Coder-GGUF IQ4_XS | 48,12B | no disponible | 91,46 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con otros modelos de la misma categoría (mismo tamaño o misma tarea) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información proporcionada; los benchmarks solo cubren código.
- Idiomas: solo inglés y chino; no hay soporte declarado de español.
- Longitud de contexto: no disponible; la evaluación de HumanEval+ usa un presupuesto de razonamiento de 12.288 tokens, pero no se especifica la ventana máxima.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso de cambios; el modelo base está podado respecto a Qwen4-35B-A3B, por lo que la licencia del original debe verificarse si se redistribuye.
- La cuantización IQ2_XXS muestra una caída notable en MultiPL-E (76,67 frente a 86,33 del BF16), especialmente en Rust (72) y Java (74); para tareas de código en esos lenguajes es preferible IQ2_M o superior.
- Los resultados son de una sola ejecución por archivo; las diferencias de pocos problemas no son estadísticamente significativas.
- La tabla n-gram de 11,5 GB es fija en todos los archivos, lo que limita cuánto se puede reducir el tamaño total.
- El bloque MTP se cuantiza a Q4_K sin datos de calibración (no se ejecuta durante la calibración de la imatrix).
- El modelo fue reconstruido el 2026-12-17 con una nueva selección de expertos; los archivos anteriores se reemplazaron bajo los mismos nombres y permanecen en el historial del repositorio.
- El repositorio ocupa 97,0 GB en total; hay que descargar solo el archivo deseado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder-GGUF
- Modelo base BF16: https://huggingface.co/ManniX-ITA/Qwen4-27B-A3B-Coder
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Corpus de calibración: https://huggingface.co/datasets/AtomicChat/calib-corpora
- Herramienta de evaluación omk_eval: https://github.com/mann1x/omnimergekit/tree/main/eval
- Ollama: https://ollama.com/mannix/qwen4-27b-a3b-coder
