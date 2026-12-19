# ahrazzle/SiliSphere

## Resumen

SiliSphere (HoloSphere-V5 15M) es un modelo de lenguaje a nivel de byte desarrollado por ahrazzle (Moissanite Labs / Foundation-0) y publicado bajo licencia Apache 2.0. Se trata de un transformer de 15 millones de parámetros efectivos entrenado desde cero con el objetivo de validar una idea geométrica: sustituir la tabla de embeddings densa en memoria HBM por un vocabulario de 260 vectores unitarios ortonormales generados analíticamente sobre una hiperesfera (SU(2) ≅ S³), con una cabeza de salida factorizada tipo Monarch-3 transmitida por memoria compartida.

El modelo predice el siguiente byte de texto y está orientado a investigación y reproducción de experimentos sobre cuantización en retículos, códigos correctores de errores e integridad de memoria en GPU NVIDIA Ampere (sm_86). Incorpora innovaciones como la cuantización SiliQuant A_16 sobre 54 capas lineales, corrección SECDED Hamming(72, 64) con rollback fail-closed, un watchdog IRIS basado en Murmur3-fmix32 y adaptadores Cayley-Woodbury de rango 4.

Es relevante como banco de pruebas reproducible para técnicas de cuantización geométrica y tolerancia a fallos en inferencia, no como modelo de propósito general. El propio autor advierte de que a este tamaño la calidad del texto generado es limitada y que la release falló dos de sus propias puertas preregistradas (escalado batch-16 de 3,919x frente a ≥4,0x, y sobrecoste del adaptador Woodbury de 3,245 % frente a ≤3,0 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer byte-level sobre hiperesfera SU(2) ≅ S³, con vocabulario ortonormal analítico y cabeza Monarch-3 en memoria compartida |
| Parametros totales | 15.142.912 efectivos (D=512, H=16, L=6, d_ff=800); 1.556.992 según metadatos del Hub |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | SiliQuant A_16 sobre retículo A_16 = 2Z¹⁶ + C_[16,11,4] con rotación Block-H4 Hadamard; 54 capas lineales, 936.960 bloques |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (9.020.624 B / 8,60 MiB); formato propietario .slhs (9.942.656 B / 9,48 MiB) |

## Arquitectura y entrenamiento

SiliSphere es un transformer de 6 capas con dimensión de modelo 512, 16 cabezas de atención y dimensión feed-forward de 800, entrenado desde cero. Su rasgo arquitectónico principal es la eliminación de la tabla de embeddings densa en HBM: los 256 tokens de byte más 4 tokens especiales (BOS=256 hasta UNK=259) se representan como 260 vectores unitarios ortonormales generados analíticamente mediante H_2 × (H_256 × bent4), lo que produce una tabla de entrada de 0 bytes aprendidos. La proyección de salida se implementa con factores Monarch-3 FP16 (16x32 → 16x16 → 16x16) de 33.280 B transmitidos a 22.528 B de memoria compartida.

El entrenamiento se realizó sobre datos no especificados en la información disponible; no se indica el número de tokens ni la composición del dataset, ni si hubo RLHF o DPO. Las innovaciones técnicas destacadas son: cuantización SiliQuant A_16 con rotación Block-H4 Hadamard (elegida sobre Sloane Had.16.3 en un split de calibración separado); corrección de errores Hamming(72, 64) SECDED con rollback fail-closed ante doble bit flip; watchdog IRIS con hash Murmur3-fmix32 sobre el arena de pesos; y adaptadores Cayley-Woodbury de rango 4 aplicados desde una matriz 8x8 de 256 B para actualizar el estado recurrente sin multiplicación matricial completa.

## Capacidades

- Generación de texto a nivel de byte (predicción del siguiente byte), con calidad limitada por el tamaño de 15M parámetros.
- Razonamiento y matemáticas: no disponible como capacidad demostrada.
- Generación de código: no disponible como capacidad demostrada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: cuantización en retículo A_16 con rotación Hadamard, corrección SECDED con rollback, watchdog de integridad IRIS, vocabulario ortonormal sin tabla densa, ruta de referencia en CPU incluida junto a kernels CUDA sm_86.

## Casos de uso

- Reproducción de experimentos de cuantización en retículos: el modelo sirve como banco de pruebas para validar SiliQuant A_16 y la rotación Block-H4 Hadamard en un transformer completo, comparando BPB y PPL frente a HoloSphere-V4 15M.
- Investigación en tolerancia a fallos de memoria: los códigos Hamming(72, 64) SECDED con rollback fail-closed y el watchdog IRIS permiten estudiar el comportamiento de la inferencia ante bit flips inyectados en los pesos.
- Validación de geometría de vocabulario: el diseño de 260 vectores ortonormales sin tabla densa en HBM es útil para medir el ahorro de memoria y el impacto en calidad frente a embeddings aprendidos.
- Benchmarking de kernels CUDA sm_86: el modelo incluye verificadores CPU/SASS y permite medir throughput en RTX 3080 Laptop (8 GiB) a B=1 (3.678,63 tok/s) y B=16 (14.418,36 tok/s).
- Docencia y divulgación: por su tamaño reducido y su ruta de referencia en CPU, es adecuado para explicar cuantización, códigos correctores y arquitecturas de vocabulario alternativas.
- Evaluación de adaptadores Cayley-Woodbury: permite medir el sobrecoste de actualizaciones de rango 4 en el estado recurrente (3,245 % observado frente al objetivo ≤3,0 %).

## Benchmarks y rendimiento

| Metrica | SiliSphere (V5 15M) | HoloSphere-V4 15M |
|---|---|---|
| Bits por byte (BPB) | 2,7350 | 2,7412 |
| Perplejidad (PPL) | 6,658 | 6,686 |
| Throughput B=1 | 3.678,63 tok/s | No disponible |
| Throughput B=16 | 14.418,36 tok/s | No disponible |
| Escalado batch-16 | 3,919x (objetivo ≥4,0x, fallido) | No disponible |
| Sobrecoste adaptador Woodbury | 3,245 % (objetivo ≤3,0 %, fallido) | No disponible |
| Errores de síndrome SiliQuant | 0 sobre 936.960 bloques | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 8,60 MiB en safetensors (9,48 MiB en .slhs); el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA Ampere sm_86 (los números publicados se midieron en una RTX 3080 Laptop con 8 GiB); ruta de referencia en CPU incluida.
- Cabe en GPU consumer: sí, en cualquier GPU con soporte sm_86 o superior; también en CPU mediante la ruta de referencia.
- Opciones de despliegue: PyTorch y safetensors; kernels CUDA propios del repositorio holosphere; verificación CPU/SASS. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 3.678,63 tok/s a B=1 y 14.418,36 tok/s a B=16 en RTX 3080 Laptop (8 GiB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliSphere (HoloSphere-V5 15M) | 15.142.912 efectivos | No disponible | 2,7350 BPB / 6,658 PPL | Apache 2.0 | Hugging Face |
| HoloSphere-V4 15M | 15M (aproximado) | No disponible | 2,7412 BPB / 6,686 PPL | No disponible | Colección del autor |
| Otros modelos byte-level de ~15M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Calidad de generación limitada: a 15M parámetros produce secuencias de bytes cortas y de baja calidad; el autor lo desaconseja explícitamente para producción o conversación.
- Ganancia marginal sobre la versión anterior: solo 0,0062 bits por byte de mejora frente a HoloSphere-V4 15M.
- Puertas preregistradas fallidas: el escalado batch-16 alcanzó 3,919x frente al objetivo ≥4,0x, y el sobrecoste del adaptador Woodbury fue 3,245 % frente al objetivo ≤3,0 %.
- Idioma: solo inglés declarado; no hay soporte multilingüe demostrado.
- Longitud de contexto: no disponible en la información proporcionada.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado; la naturaleza byte-level y el tamaño reducido implican alta probabilidad de texto incoherente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no está diseñado ni validado para producción.
- Dependencia de hardware: los experimentos publicados requieren GPU NVIDIA Ampere sm_86; la ruta CPU existe pero no se reportan métricas de rendimiento en ella.
- Formato propietario .slhs: requiere el código del repositorio holosphere para su verificación y uso.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliSphere
- Colección SiliQuant Flagships: https://huggingface.co/collections/ahrazzle/siliquant-flagships-6b09fd348ec8b911eb469008
- Repositorio GitHub (kernels CUDA, referencia PyTorch, verificadores CPU/SASS): https://github.com/Moissanite-Labs/holosphere
- Licencia: https://huggingface.co/ahrazzle/SiliSphere/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
