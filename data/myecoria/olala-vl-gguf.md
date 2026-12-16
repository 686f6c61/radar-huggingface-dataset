# MyEcoria/olala-VL-GGUF

## Resumen

MyEcoria/olala-VL-GGUF es la colección de cuantizaciones GGUF calibradas con imatrix y cuantización dinámica de tensor protegido (UD-*) del modelo multimodal MyEcoria/olala-VL, un fine-tuning de visión y lenguaje construido sobre OVHaiLLM/Olala-v1.0-mini-7A1B y el codificador visual google/siglip2-so400m-patch16-naflex. El modelo base combina una arquitectura híbrida Mamba-3 MIMO con atención diferencial TPA, un MoE de 256 expertos con activación ReLU² y 36 bloques VisionFFN, con aproximadamente 6.775 millones de parámetros totales y alrededor de 1.000 millones activos.

El repositorio ofrece 23 cuantizaciones desde 1 bit hasta BF16, además de los ficheros mmproj para la torre de visión, un parche para un fork de llama.cpp que habilita la inferencia multimodal y benchmarks completos de precisión, perplejidad y visión. Su relevancia radica en que permite ejecutar un VLM MoE de ~7B en hardware de consumo (desde ~3.8 GiB de RAM para la variante utilizable más pequeña) con una calidad cercana a BF16 a partir de 4 bits.

La licencia Apache 2.0 y la disponibilidad de cuantizaciones verificadas con métricas abiertas lo convierten en una opción práctica para despliegues en local, aunque la compatibilidad con herramientas estándar está limitada: requiere el fork específico de llama.cpp para funcionar con visión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 MIMO + atención diferencial TPA + MoE (256 expertos, ReLU²) + 36 bloques VisionFFN + SigLIP2-NaFlex |
| Parámetros totales | 6.775.272.608 (~7B) |
| Parámetros activos | ~1B (MoE, según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 23 variantes: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-Q4_K_S, UD-IQ4_NL, UD-Q4_K_M, UD-Q5_K_S, UD-Q6_K_XL, entre otras; mmproj en Q8_0 |
| Idiomas soportados | Inglés (en), francés (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (imatrix + cuantización dinámica UD-*), con mmproj separado para visión |

## Arquitectura y entrenamiento

El modelo base olala-VL es un fine-tuning multimodal de OVHaiLLM/Olala-v1.0-mini-7A1B que incorpora el codificador visual SigLIP2-so400m-patch16-naflex. La arquitectura del LLM es híbrida: combina capas Mamba-3 MIMO (state space models con múltiples entradas/salidas) con atención diferencial TPA (Tensor Product Attention), y sustituye las capas FFN densas por un MoE de 256 expertos con activación ReLU². Sobre esta base se añaden 36 bloques VisionFFN que integran las representaciones visuales del codificador SigLIP2 en el flujo del modelo de lenguaje. El resultado es un modelo de ~6.775 millones de parámetros totales con ~1.000 millones activos por token, lo que explica su velocidad en CPU.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La cuantización sí está documentada en profundidad: todas las variantes GGUF se generaron con imatrix (matriz de importancia) y cuantización dinámica de tensor protegido, con un hallazgo técnico relevante: los tensores ffn_up_exps de 384 columnas del MoE sufren una transición de fase brusca si se cuantizan a Q2_0, lo que colapsa la sintaxis de canales Harmony y degrada la precisión a 0%. A partir de UD-Q2_K_XL o UD-IQ3_XXS, esos tensores se mantienen en IQ4_NL o superior y la calidad vuelve a la paridad con BF16.

## Capacidades

- Generación de texto y razonamiento en inglés y francés.
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante la torre SigLIP2-NaFlex.
- Razonamiento matemático (evaluado con GSM8K) y conocimiento general (ARC-Challenge).
- Conteo y reconocimiento de objetos en imágenes (CountBenchQA, POPE).
- Capacidad de conversación multi-turno (tag conversational).
- Soporte de cuantización dinámica que preserva el rendimiento del MoE en rangos de 3 a 6 bits.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Asistente visual en local para hardware de consumo: con la variante UD-IQ4_NL (4.33 GiB) se puede ejecutar en un equipo con 8 GB de RAM y gestionar consultas sobre imágenes en tiempo real a ~25 tok/s en CPU.
- Descripción y etiquetado automático de imágenes en inglés y francés: el modelo puede generar descripciones y metadatos para catálogos de productos o archivos fotográficos aprovechando la torre SigLIP2.
- Verificación visual de inventario o control de calidad: usando las capacidades de conteo (CountBenchQA 55-60%) y reconocimiento de objetos (POPE F1 ~87%) para comprobar presencia y número de elementos en fotografías.
- Investigación en cuantización de MoE: el repositorio incluye 23 variantes con métricas de perplejidad y precisión, lo que permite estudiar el impacto de la cuantización en arquitecturas híbridas Mamba+MoE.
- Despliegue en entornos con restricciones de memoria: la variante UD-IQ3_XXS (3.83 GiB) mantiene 65% de precisión global y 83.9% de F1 en POPE, adecuada para dispositivos edge con 6 GB de RAM.
- Educación y prototipado de VLM: al ser Apache 2.0 y ejecutable en CPU, sirve para experimentar con modelos multimodales sin GPU dedicada.
- Integración en pipelines de análisis documental con imágenes: el modelo puede procesar capturas o escaneos y responder preguntas sobre su contenido en inglés o francés.

## Benchmarks y rendimiento

Los benchmarks se ejecutaron con el fork de llama.cpp con visión habilitada, modo Direct greedy (temp=0), 10 hilos en AMD Ryzen 5 5600, con mmproj-Q8_0 y --image-max-tokens 144. La perplejidad se midió sobre WikiText-2 (test, 12×512 = 6.144 tokens); ARC-Challenge con n=50, GSM8K con n=25, POPE F1 con n=30 y CountBenchQA con n=20.

| Precisión | Variante | Tamaño | WikiText-2 PPL | ARC-C | GSM8K | POPE F1 | Count | Overall | CPU tok/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1-bit | UD-IQ1_S | 2.72 GiB | 283.79 | 0.0% | 0.0% | 0.0% | 0.0% | 0.0% | — |
| 2-bit | UD-IQ2_M | 3.06 GiB | 59.90 | 2.0% | 0.0% | 0.0% | 0.0% | 0.5% | 25.9 |
| 2-bit | UD-Q2_K_XL | 4.34 GiB | 16.88 | 66.0% | 44.0% | 86.7% | 55.0% | 62.9% | 21.6 |
| 3-bit | UD-IQ3_XXS | 3.83 GiB | 16.96 | 68.0% | 48.0% | 83.9% | 60.0% | 65.0% | 24.4 |
| 3-bit | UD-IQ3_S | 3.96 GiB | 16.39 | 64.0% | 60.0% | 89.7% | 60.0% | 68.4% | 23.6 |
| 3-bit | UD-Q3_K_XL | 4.65 GiB | 15.77 | 64.0% | 52.0% | 86.7% | 60.0% | 65.7% | 21.7 |
| 4-bit | UD-IQ4_XS | 4.25 GiB | 15.20 | 64.0% | 60.0% | 86.7% | 55.0% | 66.4% | 25.4 |
| 4-bit | UD-Q4_K_S | 4.35 GiB | 15.12 | 66.0% | 68.0% | 82.8% | 55.0% | 67.9% | 25.1 |
| 4-bit | UD-IQ4_NL | 4.33 GiB | 15.14 | — | — | — | — | 69.4% | 25.0 |
| 4-bit | UD-Q4_K_M | 4.62 GiB | 15.00 | — | — | — | — | 66.4% | 25.2 |
| 5-bit | UD-Q5_K_S | 4.96 GiB | 14.82 | — | — | — | — | 66.8% | 24.0 |
| 6-bit | UD-Q6_K_XL | 6.39 GiB | 14.73 | — | — | — | — | 67.3% | 20.9 |

Dato relevante: las variantes de 1 y 2 bits por debajo de 3.1 GiB colapsan (PPL entre 59.9 y 283.8, precisión 0-0.5%), por lo que el autor recomienda usar UD-IQ3_XXS (3.83 GiB) o superior para inferencia real.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: entre ~3.8 GiB (UD-IQ3_XXS) y ~6.4 GiB (UD-Q6_K_XL) para el modelo de lenguaje, más el mmproj Q8_0 para visión.
- GPU recomendadas: no se especifican en la información disponible; los benchmarks se ejecutaron en CPU (AMD Ryzen 5 5600, 10 hilos).
- Cabe en GPU de consumo: sí, las variantes de 3 a 4 bits (3.8-4.6 GiB) caben en GPUs con 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 2070) y en equipos con 8 GB de RAM en CPU.
- Opciones de despliegue: llama.cpp (fork OVHai-LLM/llama.cpp con el parche olala-vl-llama-cpp.patch), llama-server con --mmproj mmproj-Q8_0.gguf. No compatible con upstream llama.cpp, Ollama ni LM Studio según la model card.
- Latencia y throughput: ~25 tok/s en CPU Ryzen 5 5600 para las variantes de 3-4 bits (UD-IQ4_NL 25.0 tok/s, UD-Q4_K_M 25.2 tok/s, UD-IQ3_S 23.6 tok/s); ~21 tok/s para 6 bits (UD-Q6_K_XL 20.9 tok/s).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, modelos VLM de tamaño similar (~7B totales) con licencia Apache 2.0 incluyen Qwen2-VL-7B o InternVL2-8B, pero no se han proporcionado sus resultados en el mismo conjunto de benchmarks para comparar directamente.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MyEcoria/olala-VL-GGUF | 6.78B totales / ~1B activos | no disponible | Apache 2.0 | GGUF (23 cuantizaciones) |
| Qwen2-VL-7B | ~8B | no disponible en esta ficha | Apache 2.0 | no evaluado aquí |
| InternVL2-8B | ~8B | no disponible en esta ficha | MIT | no evaluado aquí |

## Limitaciones y advertencias

- Las cuantizaciones de 1 y 2 bits por debajo de 3.1 GiB (UD-IQ1_S a UD-IQ2_M) colapsan completamente: PPL entre 59.9 y 283.8 y precisión global de 0-0.5%. No deben usarse para inferencia real.
- Compatibilidad restringida: requiere el fork OVHai-LLM/llama.cpp con el parche olala-vl-llama-cpp.patch para visión; no funciona con llama.cpp upstream, Ollama ni LM Studio.
- Idiomas limitados a inglés y francés; no se documenta soporte de español ni otros idiomas.
- Longitud de contexto no disponible en la información proporcionada.
- Riesgo de alucinación no cuantificado en la model card; los benchmarks de POPE (F1 ~83-90%) indican cierta fiabilidad en reconocimiento de objetos, pero no hay evaluación de alucinación en texto libre.
- El modelo base olala-VL es un fine-tuning multimodal de un modelo de ~7B; no se documentan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos de sesgo.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork no oficial de llama.cpp puede suponer un riesgo de mantenimiento en producción.
- El repositorio ocupa 123.7 GB por incluir 23 cuantizaciones; descargar solo la variante deseada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base: https://huggingface.co/MyEcoria/olala-VL
- Modelo LLM base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Parche llama.cpp: olala-vl-llama-cpp.patch (incluido en el repositorio)
- Benchmarks JSON: gguf_23quants_bench.json (incluido en el repositorio)
