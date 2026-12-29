# karwin7664/VX-Qwen3-32B-VTQ

## Resumen
VX-Qwen3-32B-VTQ es una conversión cuantizada en formato GGUF del modelo Qwen3-32B (arquitectura densa de Qwen), publicada por el usuario karwin7664 bajo el ecosistema "VoltaXceed-Dense". No es un modelo entrenado desde cero, sino una redistribución de pesos cuantizados mediante la herramienta VTQ (calibration-free VTQ 1.0, GGUF v3) y empaquetada para motores de inferencia CUDA propios del autor (CUDAXceed y sus forks por arquitectura de GPU). El repositorio incluye además un drafter de decodificación especulativa (DFlash, 5 capas, bloque 16) y un modelo acompañante Qwen3-0.6B, también cuantizados.

Su relevancia es práctica: ofrece pesos de un modelo de 32B en variantes de 12,46 GiB (VTQ_T3/T3P5/T4 mixto) y 15,74 GiB (VTQ_T4 uniforme, ~4,13 bpw), pensadas para caber íntegramente en VRAM en una única GPU V100 de 16 GB o 32 GB, o en una RTX 3090 de 24 GB. El autor publica métricas medidas en hardware real con decodificación especulativa, con incrementos de throughput muy notables respecto a la generación autoregresiva pura.

Es importante señalar que el modelo depende de un toolchain de terceros poco convencional (motores CUDAXceed/VoltaXceed), no de vLLM, llama.cpp ni Ollama, y que la información pública del repositorio no documenta la longitud de contexto, los idiomas oficiales ni evaluaciones de calidad estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3-32B) |
| Parámetros totales | 32B (según modelo base; recuento de parámetros de la conversión sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | VTQ_T3 (FFN), VTQ_T3P5 (atención), VTQ_T4 (cabeza); VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) |
| Idiomas soportados | No disponibles oficialmente; el autor menciona generación coherente verificada en inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (cuantización vectorial/lattice VTQ 1.0, sin calibración) |

Artefactos incluidos:

| Fichero | Formato / precisión | Tamaño | GPU recomendada |
|---|---|---|---|
| `qwen3_32b_vtq_t3.gguf` | VTQ_T3 FFN + VTQ_T3P5 Atención + VTQ_T4 Cabeza | 12,46 GiB | 1× V100 16 GB en VRAM completa + DFlash/Companion |
| `qwen3_32b_vtq_t4.gguf` | VTQ_T4 uniforme (~4,13 bpw, SQNR 22,3 dB) | 15,74 GiB | 1× V100 32 GB / RTX 3090 24 GB en VRAM completa + DFlash |
| `qwen3_32b_dflash_vtq_t4.gguf` | DFlash 5L B=16, VTQ_T4 | 1,23 GiB | Drafter de decodificación especulativa incluido |
| `qwen3_0.6b_vtq_t4.gguf` | Qwen3-0.6B Companion AR, VTQ_T4 | 299 MiB | Drafter companion ultraligero |

## Arquitectura y entrenamiento
La arquitectura subyacente es Qwen3-32B en configuración densa, sin mezcla de expertos. La conversión no modifica el entrenamiento original: se limita a cuantizar los pesos con VTQ 1.0, un cuantizador vectorial/lattice para GGUF v3 que, según el autor, funciona sin fase de calibración. Las variantes aplican precisiones distintas por bloque: VTQ_T3 en las capas FFN, VTQ_T3P5 en la atención y VTQ_T4 en la cabeza de salida (en la variante `t3`) o VTQ_T4 uniforme con ~4,13 bits por peso y una relación señal-ruido de cuantización (SQNR) declarada de 22,3 dB (en la variante `t4`).

El repositorio incorpora soporte explícito de decodificación especulativa mediante un drafter DFlash de 5 capas con bloque de 16 tokens (`qwen3-32b-dflash-en-zh` de AICP-Labs) y un modelo acompañante Qwen3-0.6B. El autor afirma verificación end-to-end en GPU física, con generación coherente en inglés y coreano y verificación especulativa "lossless", respaldada por sumas de comprobación en `SHA256SUMS.txt`. No se documenta nada sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, ya que estos pertenecen al modelo base y no se detallan en la información disponible.

## Capacidades
- Generación de texto autoregresiva en inglés y coreano verificado por el autor; otros idiomas no documentados.
- Decodificación especulativa integrada con drafter DFlash de 5 capas y bloque de 16, con verificación declarada sin pérdida.
- Compatibilidad con el ecosistema de motores CUDAXceed, con builds específicos para Volta (sm_70), Turing (sm_75), Ampere (sm_80/86), Ada (sm_89), Hopper (sm_90a) y Blackwell (sm_100a/103a/120a/121a).
- Ejecución en VRAM completa en GPUs de 16 GB o más gracias a las variantes VTQ_T3 y VTQ_T4.
- Capacidades heredadas de Qwen3-32B (razonamiento, código, matemáticas, etiquetas think, tool calling) no están documentadas ni verificadas en el repositorio; deben confirmarse en el modelo base.

## Casos de uso
- Inferencia en GPUs Volta: la variante T3 (12,46 GiB) permite cargar un modelo de 32B completo en una V100 de 16 GB, un escenario imposible con cuantizaciones GGUF convencionales a 4 bits, lo que facilita reutilizar hardware de centros de datos legados.
- Despliegue en una sola RTX 3090: la variante T4 (15,74 GiB) cabe en 24 GB de VRAM junto con el drafter DFlash (1,23 GiB) y deja margen para contexto, apta para prototipado local y entornos de investigación sin clúster.
- Aceleración de generación con decodificación especulativa: en un V100 32 GB con VTQ_T4, el autor reporta 221,80 tok/s con DFlash frente a 32,48 tok/s en modo autoregresivo puro (temperatura 0,0), una mejora de ~6,8× en conjuntos de prompts estructurados en inglés. Adecuado para aplicaciones interactivas con restricción de latencia.
- Verificación de integridad en pipelines reproducibles: el repositorio incluye `SHA256SUMS.txt` con sumas de comprobación verificadas en hardware real, útil para auditorías de artefactos antes de desplegar en producción.
- Investigación en cuantización: el cuantizador VTQ 1.0 sin calibración y las métricas SQNR declaradas pueden servir para comparar técnicas de compresión vectorial/lattice frente a cuantización por bloques o estrategias basadas en calibración.
- Experimentación con drafters ligeros: el acompañante Qwen3-0.6B (299 MiB) permite estudiar configuraciones companion drafter + modelo principal en entornos con VRAM muy limitada.

## Benchmarks y rendimiento
El repositorio incluye mediciones del autor en hardware físico con el conjunto `sparkDash` (inglés y coreano), best-of-3:

| Configuración | Conjunto de prompts | Temperatura | Throughput (tok/s) | Notas |
|---|---|---:|---:|---|
| V100 32GB · VTQ_T4 (AR puro) | sparkDash EN Code | 0,0 | 32,48 | Línea base, E[τ]=1,00 |
| V100 32GB · VTQ_T4 + DFlash | sparkDash EN Structured (1→200) | 0,0 | 221,80 | E[τ]=11,59, lossless |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las cifras anteriores son de rendimiento en tokens por segundo medidas por el autor, no de calidad del modelo; además, la información proporcionada se corta a mitad de otra fila de la tabla, por lo que podrían existir métricas adicionales en la model card completa.

## Requisitos de hardware
- VRAM estimada: 12,46 GiB (variante T3) o 15,74 GiB (variante T4) para los pesos; añadir el drafter DFlash (1,23 GiB) o el acompañante 0.6B (299 MiB) y el margen para la caché KV, cuyo tamaño no está documentado.
- GPUs recomendadas por el autor: V100 16 GB (variante T3, VRAM completa + DFlash), V100 32 GB (variante T4 + DFlash), RTX 3090 24 GB (variante T4 + DFlash).
- Cabe en GPU consumer: sí, en RTX 3090 (24 GB); el resto de consumer GPUs no se menciona explícitamente.
- Motores de despliegue: solo se listan CUDAXceed y sus forks por arquitectura (VoltaXceed-Dense, TuringXceed-Dense, AmpereXceed-Dense, AdaXceed-Dense, HopperXceed-Dense, BlackwellXceed-Dense). No hay constancia de soporte en vLLM, llama.cpp, Ollama o TGI pese al formato GGUF.
- Latencia y throughput: 32,48 tok/s en V100 32 GB con VTQ_T4 en autoregresivo y 221,80 tok/s con DFlash sobre el conjunto estructurado citado; no se publican cifras para otras GPUs ni otras combinaciones.

## Comparativa con modelos similares

| Aspecto | VX-Qwen3-32B-VTQ | Qwen/Qwen3-32B (original) | Qwen3-32B GGUF estándar (típico 4-bit) |
|---|---|---|---|
| Parámetros | 32B (denso) | 32B (denso) | 32B (denso) |
| Contexto | No disponible | No disponible en esta ficha | No disponible en esta ficha |
| Cuantización | VTQ_T3 / VTQ_T4 (~4,13 bpw) | BF16/FP16 | Q4_K_M y similares |
| Tamaño de pesos | 12,46–15,74 GiB | ~64 GB en BF16 | ~19–20 GiB típicos |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Motores compatibles | CUDAXceed y forks por arquitectura | Múltiples (vLLM, TGI, etc.) | llama.cpp, Ollama, vLLM, etc. |
| Rendimiento medido | 32,48 tok/s AR; 221,80 tok/s + DFlash en V100 32 GB | No disponible | No disponible |

El principal diferencial frente al original y a las cuantizaciones GGUF convencionales es el menor tamaño de pesos, que permite ajustar el modelo en 16 GB de VRAM, a cambio de depender de un toolchain propio y sin evaluaciones públicas de calidad.

## Limitaciones y advertencias
- Dependencia del toolchain: los pesos están pensados para CUDAXceed y sus forks, no para motores estándar; la compatibilidad con llama.cpp, vLLM u Ollama no está documentada. El proyecto depende de un único mantenedor y de un repositorio con actividad reciente, por lo que el riesgo de mantenimiento es elevado.
- Sin evaluaciones de calidad: no hay resultados de MMLU, HumanEval, GSM8K ni similares; las únicas métricas publicadas son de throughput. El SQNR de 22,3 dB de VTQ_T4 cuantifica la fidelidad frente a los pesos originales, no el rendimiento en tareas.
- Contexto e idiomas no documentados: no se confirma la ventana de contexto real ni el soporte multilingüe más allá del inglés y coreano verificados por el autor; un uso en español requiere validación propia.
- Recuento de parámetros sin verificar y tamaño del repositorio de 31,9 GB, que excede la suma de los ficheros listados (podría haber artefactos adicionales no descritos).
- Riesgo de alucinación y sesgos: heredados del Qwen3-32B base, sin documentación específica del empaquetado.
- Licencia Apache 2.0 permisiva para uso comercial, pero sin garantías del autor sobre el empaquetado; conviene verificar las sumas de comprobación antes de desplegar.
- El conjunto de benchmarks `sparkDash` es propio del autor y no está normalizado frente a suites estándar, por lo que las cifras no son directamente comparables con mediciones de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-Qwen3-32B-VTQ
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Drafter DFlash: https://huggingface.co/AICP-Labs/qwen3-32b-dflash-en-zh
- Modelo acompañante: https://huggingface.co/Qwen/Qwen3-0.6B
- Hub CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- VoltaXceed-Dense: https://github.com/wjsghk7664/VoltaXceed-Dense
- Herramienta de cuantización VTQ: https://github.com/wjsghk7664/VTQ
- Simulador y setup de GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del autor: https://github.com/sponsors/wjsghk7664
- Otros forks por arquitectura: https://github.com/wjsghk7664/TuringXceed-Dense, https://github.com/wjsghk7664/AmpereXceed-Dense, https://github.com/wjsghk7664/AdaXceed-Dense, https://github.com/wjsghk7664/HopperXceed-Dense, https://github.com/wjsghk7664/BlackwellXceed-Dense
