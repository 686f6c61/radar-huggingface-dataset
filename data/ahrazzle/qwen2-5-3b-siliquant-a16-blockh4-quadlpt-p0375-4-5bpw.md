# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw es un checkpoint cuantizado de Qwen2.5-3B publicado por Moissanite Labs / Foundation-0 (usuario `ahrazzle`). No es un modelo entrenado desde cero, sino una copia comprimida del modelo base de 3B parámetros de Qwen, almacenada a 5,2388 bits por peso de media en lugar de 16 bits (formato `siliquant-hf-v1`). El objetivo es reducir el coste de memoria y almacenamiento manteniendo la fidelidad del modelo original, con un enfoque de cuantización basado en redes de retículos A_16, códigos correctores de errores Extended Hamming [16,11,4] y rotaciones Hadamard por bloques de 4 pesos.

La innovación principal reside en la combinación de tres técnicas: codificación en el retículo A_16 con 11 bits por grupo de 16 pesos (las 5 coordenadas de paridad se reconstruyen con el código Extended Hamming), rotación Block-H4 para repartir los valores atípicos dentro de cada bloque, y un balanceo de columnas QuadLPT con ponderación de ley de potencias fraccional (p=0,375) que distribuye las columnas más sensibles entre sub-bloques. El checkpoint ocupa 2,27 GiB (2.439.973.575 bytes), lo que supone una compresión total de 2,5294x frente a BF16.

Es relevante porque demuestra una alternativa de cuantización de 4,5 bpw con verificación de errores sin pérdidas (0 errores de síndrome en 173.408.256 bloques) y un rendimiento medido en perplejidad de WikiText-2 (11,131778 frente a 10,970193 en BF16, con 91,8542 % de acuerdo top-1) y en calidad de código CPython (3,162256 frente a 3,111936 en BF16, 95,1810 % top-1). Está orientado a evaluación en investigación, no a serving en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`, `tie_word_embeddings=True`), pesos cuantizados en retículo A_16 con Extended Hamming [16,11,4] |
| Parametros totales | 2.050.963.558 (metadatos del Hub); modelo base de 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | A_16 lattice con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados por bytes mínimos (`qquot`, k_bits en {2,3,4}), overflow CSR disperso, escalas exactas IEEE-754; 5,2388 bpw efectivos sobre 252 capas lineales |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License (heredada del modelo base) |
| Formato de pesos | safetensors, formato `siliquant-hf-v1`, con código personalizado (`custom_code`) |
| Tamano del checkpoint | 2,27 GiB (2.439.973.575 bytes); repo de 2,4 GB |
| Capas cuantizadas | 252 capas lineales; embeddings, `lm_head`, RMSNorm y biases en bfloat16 sin tocar |
| Calibracion | 6.144 tokens de validación de WikiText-2 disjuntos |
| Compresion | 3,0541x sobre pesos cuantizados; 2,5294x total frente a BF16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only de la familia Qwen2 con `tie_word_embeddings=True`. Sobre esa base, el proceso de cuantización transforma cada vector de pesos en un punto del retículo A_16 = 2Z^16 + C_[16,11,4]. Cada grupo de 16 pesos se codifica con 11 bits sistemáticos del código Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), que permiten reconstruir las 5 coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en bytes mínimos (`qquot`, con k_bits en {2,3,4}) y los desbordamientos se almacenan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque y de columna se guardan como patrones de bits enteros IEEE-754 exactos (`scales_fp16_bits`, `colscale_fp32_bits`), de modo que una conversión a BF16 no trunca silenciosamente la mantisa.

Antes del redondeo, cada grupo de 4 pesos se mezcla con una rotación Hadamard (Block-H4) para repartir un peso grande entre las coordenadas del bloque en lugar de concentrarlo en una sola. El balanceo de columnas QuadLPT reordena las columnas para que las más pesadas caigan en sub-bloques distintos, usando una ponderación de ley de potencias fraccional p=0,375 (entre la magnitud bruta p=1 y la raíz cuadrada p=0,5) y reescalado de columnas (`use_colscale=True`, g=128). La calibración empleó 6.144 tokens de validación de WikiText-2 disjuntos. No se realizó entrenamiento adicional ni ajuste con RLHF/DPO: es una transformación puramente post-entrenamiento del checkpoint base.

## Capacidades

- Generación de texto en inglés, heredada de Qwen2.5-3B.
- Razonamiento y matemáticas básicas propias del modelo base de 3B (no se aportan benchmarks específicos en la información disponible).
- Generación de código, con calidad medida en CPython: PPL 3,162256 frente a 3,111936 en BF16 y 95,1810 % de acuerdo top-1.
- Conversación multi-turno (tag `conversational` en el Hub).
- Inferencia cuantizada mediante `from_pretrained` de Hugging Face transformers, en CPU o CUDA, sin compilación CUDA personalizada obligatoria.
- Kernels PTX y AVX-512 incluidos como implementaciones de referencia.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información proporcionada.

## Casos de uso

- Evaluación de investigación en cuantización: el checkpoint sirve para reproducir y comparar métricas de perplejidad y KL frente a BF16 y frente a otras variantes de la familia SiliQuant (Block-H2, Sqrt p=0,50), gracias a los datos de calibración y verificación publicados.
- Inferencia en equipos con poca memoria: al ocupar 2,27 GiB, permite cargar un modelo de 3B en GPU de consumo o en CPU, con la advertencia de que el autor lo destina a evaluación, no a serving en producción.
- Validación de formatos de cuantización: los 173.408.256 bloques A_16 con 0 errores de síndrome permiten usar el checkpoint como caso de prueba para verificar herramientas de empaquetado y desempaquetado del formato `siliquant-hf-v1`.
- Generación de código en entornos de prueba: la métrica CPython (PPL 3,162256, 95,1810 % top-1) lo hace adecuado para experimentos de autocompletado o generación de fragmentos Python en pipelines de evaluación, no para producción.
- Estudio de compromisos precisión/compresión: la comparación de 5,2388 bpw efectivos frente a 16 bits con una caída de perplejidad de 11,131778 vs 10,970193 en WikiText-2 sirve para analizar curvas de degradación.
- Prototipado de chat en inglés: el tag `conversational` y la licencia de investigación permiten experimentar con conversaciones multi-turno en entornos académicos o de I+D.

## Benchmarks y rendimiento

| Metrica | SiliQuant 4.5 bpw | BF16 (base) | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 11,131778 | 10,970193 | +1,47 % |
| WikiText-2 acuerdo top-1 | 91,8542 % | 100 % (referencia) | -8,1458 pp |
| CPython PPL | 3,162256 | 3,111936 | +1,62 % |
| CPython acuerdo top-1 | 95,1810 % | 100 % (referencia) | -4,8190 pp |
| CPython KL | 0,018248 | 0 (referencia) | -20,58 % frente a Block-H2 (0,022975); -6,51 % frente a Sqrt p=0,50 (0,019520) |
| Errores de síndrome | 0 en 173.408.256 bloques | No aplica | Verificación SECDED sin errores |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,3-2,5 GiB para los pesos cuantizados en el checkpoint de 2,27 GiB, más overhead de activaciones y caché KV (no cuantificados en la información disponible).
- GPU recomendadas: no se especifican en la información proporcionada; por tamaño, cabe en GPU de consumo con 4 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (no confirmado por el autor).
- Opciones de despliegue: Hugging Face transformers con `from_pretrained` (CPU o CUDA); kernels PTX y AVX-512 de referencia incluidos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte de que las permutaciones QuadLPT requieren gathers de índices en tiempo de ejecución salvo que se usen kernels de permutación fusionados, lo que afecta al rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw | 2.050.963.558 | No disponible | Qwen Research License | safetensors `siliquant-hf-v1` | 5,2388 bpw efectivos, 2,27 GiB, PPL WikiText-2 11,131778 |
| Qwen2.5-3B (base, BF16) | 3B (familia) | No disponible | Qwen Research License | safetensors | Referencia sin cuantizar, PPL WikiText-2 10,970193 |
| Variante SiliQuant Block-H2 | No disponible | No disponible | Qwen Research License | `siliquant-hf-v1` | KL CPython 0,022975 (peor que la variante QuadLPT) |
| Variante SiliQuant Sqrt p=0,50 | No disponible | No disponible | Qwen Research License | `siliquant-hf-v1` | KL CPython 0,019520 (peor que la variante QuadLPT) |

No se dispone de datos de otras familias de cuantización (GPTQ, AWQ, GGUF) en la información proporcionada.

## Limitaciones y advertencias

- Licencia Qwen Research License heredada: restringe el uso comercial; revisar los términos antes de cualquier despliegue productivo.
- El autor indica explícitamente que el modelo es para evaluación en investigación y no para serving en producción.
- Solo soporta inglés (`en`); no se documentan otros idiomas.
- Riesgo de alucinación inherente al modelo base Qwen2.5-3B, no mitigado por la cuantización.
- Degradación medible frente a BF16: +1,47 % de perplejidad en WikiText-2 y -8,1458 puntos de acuerdo top-1; en CPython +1,62 % de PPL y -4,8190 puntos de top-1.
- Las permutaciones QuadLPT requieren gathers de índices en tiempo de ejecución si no se usan kernels fusionados, lo que puede penalizar latencia.
- Los kernels PTX y AVX-512 son implementaciones de referencia, no optimizadas para producción.
- Requiere código personalizado (`custom_code`) y la librería `transformers`; no hay soporte documentado para otros runtimes.
- Las escalas se almacenan como bits IEEE-754 exactos; convertir a BF16 puede truncar la mantisa si no se maneja con cuidado.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar con otros modelos de 3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub (Moissanite-Labs/siliquant): https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
