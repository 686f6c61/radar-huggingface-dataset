# FardoX/Qwen3.8-27B-rapido-GGUF

## Resumen

Qwen3.8-27B-rapido-GGUF es una cuantización extrema de 1,99 bits por peso del modelo Qwen/Qwen3.8-27B, publicada por el usuario FardoX bajo licencia Apache-2.0. El objetivo es reducir un modelo de aproximadamente 54 GB en bf16 hasta 6,8 GB, manteniendo cerca del 98% del rendimiento original en tareas de razonamiento matemático (GSM8K 0,870 frente a 0,889; MATH-500 0,674 frente a 0,694). Es una derivación no oficial, pensada para inferencia en GPU con llama.cpp y un parche específico que introduce un nuevo tipo de peso denominado ECTV.

El interés de esta ficha radica en que demuestra hasta dónde se puede comprimir un transformer de 27.320 millones de parámetros sin colapso funcional, empleando rotación block-Hadamard, GPTQ vectorial sobre la rejilla IQ2_XXS y destilación de solo escala sobre texto autogenerado. El resultado cabe en GPUs de consumo de 12-16 GB y, con contexto corto, en 8 GB, lo que abre la puerta a ejecutar un modelo de escala 27B en hardware que normalmente no lo soportaría. No se dispone de información sobre arquitectura interna, idiomas o datos de entrenamiento del modelo base en la documentación proporcionada.

La ficha se basa exclusivamente en los datos de la model card y de Hugging Face; cualquier especificación no documentada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la del modelo base Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 1,99 bits/peso (fichero principal, tipo ECTV); 2,05 bits/peso en la variante CPU; 2,08 bits/peso en el fichero compatible con llama.cpp estándar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj F16 para el proyector de visión |
| Tamano del repositorio | 28,7 GB |
| Tamano del modelo cuantizado | 6,8 GB (fichero principal de 1,99 bits) |
| Modelo base | Qwen/Qwen3.8-27B |
| Descargas | 1.222 |
| Fecha de creacion | 2026-11-20 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.8-27B, un transformer de 27.320 millones de parámetros del que no se detallan en la información disponible ni el número de capas, ni la dimensión oculta, ni la composición del dataset de entrenamiento original. La contribución técnica de esta publicación es el proceso de cuantización: rotación block-Hadamard aplicada a los pesos, GPTQ vectorial sobre la rejilla IQ2_XXS y una fase posterior de destilación de solo escala sobre texto autogenerado, manteniendo el mismo número de bits. El resultado se empaqueta en un nuevo tipo de peso llamado ECTV, implementado tanto para CPU como para CUDA mediante un parche sobre llama.cpp.

El proceso de compresión reduce el modelo unas 8 veces (de 54 GB a 6,8 GB) preservando aproximadamente el 98% del rendimiento en GSM8K y el 97,1% en MATH-500, según la evaluación del autor con el mismo harness de llama.cpp y el original en bf16. No se documentan fases de RLHF, DPO ni detalles del corpus de preentrenamiento. La variante CPU del mismo autor emplea 2,05 bits/peso y kernels específicos para CPU que generan más rápido en un procesador de 4 núcleos.

## Capacidades

- Generación de texto conversacional, según la etiqueta "conversational" del repositorio.
- Razonamiento matemático: GSM8K 0,870 y MATH-500 0,674 con el harness de llama.cpp.
- Soporte de visión a través del proyector mmproj F16 incluido, aunque el autor indica que el proyector de visión no fue probado.
- Compatibilidad con endpoints (etiqueta "endpoints_compatible"), lo que sugiere integración con servidores compatibles con la API de llama.cpp.
- Inferencia en GPU mediante llama-server con aceleración CUDA y en CPU sin CUDA.
- No se documentan tool calling, function calling, modo thinking, capacidades de audio ni soporte multilingüe explícito.

## Casos de uso

- Despliegue de un modelo de 27B en GPU de consumo: con 6,8 GB de pesos, cabe en tarjetas de 12-16 GB y, con contexto corto, en 8 GB, lo que permite ejecutar un modelo de escala 27B en un PC con RTX 3060 de 12 GB o similar.
- Razonamiento matemático en local: los resultados de GSM8K (0,870) y MATH-500 (0,674) lo hacen adecuado para asistentes de resolución de problemas y verificación de cálculos en entornos sin conexión.
- Prototipado e investigación sobre cuantización extrema: sirve como referencia reproducible del método ECTV (block-Hadamard + GPTQ vectorial + destilación de escala) para estudiar la degradación por bits.
- Servicio conversacional autoalojado: la etiqueta "conversational" y la compatibilidad con llama-server permiten montar un endpoint HTTP local para chat multi-turno sin depender de la nube.
- Evaluación comparativa de cuantizaciones: útil para medir la relación entre bits/peso y calidad frente a Q4_0 en el mismo hardware, dado que el autor reporta 44,9 tok/s de generación en A40 (1,34× Q4_0).
- Experimentación multimodal ligera: el mmproj F16 incluido permite probar entrada de imágenes, aunque el autor advierte que no validó el proyector de visión.
- Docencia y demostraciones: el tamaño reducido facilita desplegar un modelo grande en aulas o laboratorios con hardware limitado.

## Benchmarks y rendimiento

| Benchmark | Este modelo (1,99 bits) | Original bf16 | Retencion | N |
|---|---|---|---|---|
| GSM8K | 0,870 | 0,889 | 97,9% | 1319 |
| MATH-500 | 0,674 | 0,694 | 97,1% | 500 |

Rendimiento de inferencia reportado por el autor:

| Hardware | Metrica | Valor | Comparacion con Q4_0 |
|---|---|---|---|
| NVIDIA A40, batch 1 | Generacion | 44,9 tok/s | 1,34× |
| NVIDIA A40, batch 1 | Prompt | 1322 tok/s | 0,86× |
| CPU AVX2 | Prompt | no disponible (cifra relativa) | ~1,2× |
| CPU AVX2 | Generacion | no disponible (cifra relativa) | ~0,8-0,9× |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 6,8 GB para los pesos en el fichero principal de 1,99 bits; aproximadamente 8 GB con contexto corto; 12-16 GB recomendados para contexto más amplio.
- GPU recomendadas: NVIDIA A40 (medición del autor), A100 y H100 para mayor throughput; RTX 4090, RTX 3090 y RTX 3060 de 12 GB para uso en consumo.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB con holgura y en 8 GB con contexto corto.
- Opciones de despliegue: llama.cpp con el parche ectv-cuda-mmq-cpu3-llamacpp.patch y compilación con `-DGGML_CUDA=ON` para GPU; el fichero de 2,08 bits funciona con llama.cpp estándar b12490 o superior. No se documenta soporte para vLLM, TGI ni Ollama.
- Requisitos de compilación: git, cmake, compilador de C++ y, para GPU, el toolkit de CUDA.
- Latencia y throughput: 44,9 tok/s de generación y 1322 tok/s de prompt en A40 con batch 1; en CPU AVX2 la generación es 0,8-0,9× la de Q4_0.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/peso | Tamano | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-rapido (este) | 27,3B | 1,99 | 6,8 GB | 0,870 | Apache-2.0 | GGUF en HF, requiere parche |
| Qwen3.8-27B-rapido (2,08 bits) | 27,3B | 2,08 | no disponible | no disponible | Apache-2.0 | GGUF en HF, llama.cpp estándar |
| Qwen3.8-27B-Sasori-2bit-CPU | 27,3B | 2,05 | no disponible | 0,876 | Apache-2.0 | GGUF en HF, kernels CPU |
| Qwen/Qwen3.8-27B (original) | 27,3B | 16 (bf16) | ~54 GB | 0,889 | Apache-2.0 | safetensors en HF |

No se dispone de datos de otras cuantizaciones (por ejemplo Q4_0 o Q2_K de terceros) más allá de las referencias relativas de velocidad y calidad que el autor incluye frente a Q4_0.

## Limitaciones y advertencias

- Es una derivación no oficial: el autor lo declara explícitamente y no cuenta con el respaldo del equipo de Qwen.
- La cuantización a 1,99 bits introduce degradación medible: se pierde aproximadamente el 2,1% en GSM8K y el 2,9% en MATH-500 respecto al original en bf16.
- El fichero principal requiere aplicar un parche a llama.cpp en un commit concreto (ad9d9e8f50e6ff9a6bfbbdd3aef6d74a8428cf4e) y compilar desde fuente; no funciona con binarios estándar sin el tipo de peso ECTV.
- El proyector de visión no fue probado, por lo que las capacidades multimodales no están validadas.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinación ni evaluación de seguridad.
- No se dispone de información sobre la longitud de contexto efectiva tras la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay datos específicos para esta cuantización.
- La licencia Apache-2.0 permite uso comercial, pero al ser una derivación no oficial conviene verificar la licencia y condiciones del modelo base Qwen/Qwen3.8-27B antes de producción.
- El rendimiento en CPU es inferior al de Q4_0 en generación (0,8-0,9×), por lo que en entornos sin GPU puede ser preferible la variante CPU del mismo autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FardoX/Qwen3.8-27B-rapido-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante CPU del mismo autor: https://huggingface.co/FardoX/Qwen3.8-27B-Sasori-2bit-CPU-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Parche ECTV (referenciado en la model card como ectv-cuda-mmq-cpu3-llamacpp.patch, sin URL directa en la información disponible)
