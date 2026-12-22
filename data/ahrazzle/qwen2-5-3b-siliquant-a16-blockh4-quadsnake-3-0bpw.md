# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw es una versión fuertemente comprimida del modelo Qwen2.5-3B (3.000 millones de parámetros, arquitectura transformer Qwen2) publicada por el usuario ahrazzle bajo el sello Moissanite Labs / Foundation-0. El checkpoint reduce los pesos del modelo base de unos 6 GB en BF16 a 1,84 GiB (1.979.680.423 bytes) mediante una receta de cuantización propia denominada Siliquant, con un objetivo de 3,0 bits por peso y un ancho de banda efectivo de 3,9116 bpw.

La técnica combina una retícula entera de 16 dimensiones (A_16), una rotación de Hadamard sobre cada bloque de 4 pesos (Block-H4), un ordenamiento serpentino de columnas (QuadSnake) y un código corrector de errores Extended Hamming [16,11,4] que almacena 11 bits por grupo de 16 pesos y reconstruye las 5 coordenadas de paridad. El resultado es un modelo de generación de texto en inglés, orientado a evaluación e investigación, que se carga con `transformers` estándar sin compilación CUDA personalizada.

Su relevancia radica en que demuestra que es posible bajar de 2 GB de checkpoint en un modelo de 3B con una degradación medible y documentada (perplejidad WikiText-2 de 12,14 frente a 10,97 en BF16, con 81,48 % de acuerdo top-1), lo que lo convierte en un caso de estudio útil sobre cuantización extrema y sobre el compromiso entre tamaño y fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`, `tie_word_embeddings=True`), base Qwen/Qwen2.5-3B |
| Parámetros totales | 1.628.452.742 (metadatos del Hub); modelo base de 3B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Siliquant A16-HF-v1: retícula A_16, Extended Hamming [16,11,4] (qham11, 0,6875 bpw), cuocientes empaquetados a 2/3/4 bits, escalas en bits IEEE-754 exactos; 248 capas a k_bits=3 y 4 capas a k_bits=2, grupo g=128 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Qwen Research License (heredada del modelo base), etiquetada como `other` |
| Formato de pesos | safetensors con código personalizado (`custom_code`), carga vía `transformers` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer Qwen2 de Qwen2.5-3B, con embeddings, `lm_head`, pesos de RMSNorm y sesgos mantenidos en `bfloat16` sin tocar. Solo las capas lineales se cuantizan. La receta `b30_hA16_BlockH4_quad_snake_real` aplica, sobre cada vector de pesos, una rotación de Hadamard en bloques de 4 pesos para repartir la energía de un peso grande entre varias coordenadas antes del redondeo; a continuación, cada grupo de 16 pesos se ajusta a la retícula A_16 y se codifica con el código Extended Hamming [16,11,4], almacenando únicamente 11 bits por grupo y reconstruyendo las 5 coordenadas de paridad. El ordenamiento QuadSnake asigna columnas a subbloques de forma serpentina (ida y vuelta) para que columnas adyacentes de alta magnitud no caigan en el mismo subbloque.

La calibración se realizó con 6.144 tokens de validación de WikiText-2. La asignación de bits es compacta: 248 capas usan cuocientes de 3 bits y 4 capas usan 2 bits, con grupo g=128. Las escalas de bloque y de columna se guardan como patrones de bits IEEE-754 en bruto (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16. El autor reporta 0 errores de síndrome en 173.408.256 bloques, lo que valida la integridad del código corrector. No se documenta en la información disponible ningún proceso de RLHF, DPO ni datos de entrenamiento adicionales: el modelo es una recompresión del checkpoint base.

## Capacidades

- Generación de texto en inglés, conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento de largo alcance y preservación exacta de sintaxis, aunque el propio autor advierte que son las capacidades que más divergen a 3,0 bpw.
- Generación de código: la evaluación en CPython reporta PPL de 3,593180 frente a 3,111936 en BF16, con 86,4726 % de acuerdo top-1.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; el autor señala que el razonamiento de horizonte largo diverge más que en la variante de 4,5 bpw.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.
- Inferencia en CPU o CUDA con `from_pretrained` estándar, sin compilación CUDA personalizada; incluye kernels PTX y AVX-512 de referencia.

## Casos de uso

- Evaluación de investigación sobre cuantización extrema: el modelo sirve para medir el impacto de esquemas de retícula y códigos correctores en la fidelidad de un 3B, comparando PPL y acuerdo top-1 frente a BF16 y a otras recetas como Block-H2 o el ordenamiento global.
- Experimentación con modelos de menos de 2 GB en entornos con memoria limitada: permite cargar un 3B en máquinas con poca RAM o VRAM para prototipos de generación de texto en inglés, aceptando la pérdida de calidad documentada.
- Generación de código en entornos de pruebas: con PPL de 3,59 en CPython y 86,47 % de acuerdo top-1, es adecuado para autocompletado o generación de fragmentos en pipelines de desarrollo no críticos, no para producción con requisitos estrictos de sintaxis.
- Validación de formatos de cuantización y herramientas de empaquetado: el repositorio Moissanite-Labs/quant incluye utilidades de verificación; este checkpoint sirve como caso de prueba real con 173 millones de bloques y cero errores de síndrome.
- Docencia y demostraciones sobre trade-offs de compresión: ilustra de forma cuantificada cómo 4,09x de compresión en pesos se traduce en un aumento de PPL de 10,97 a 12,14 y una caída de acuerdo top-1 al 81,48 %.
- Benchmarking de kernels de referencia PTX y AVX-512: los kernels incluidos permiten comparar implementaciones de decodificación de retícula en CPU y GPU sin necesidad de compilar código CUDA propio.
- Investigación comparativa de ordenamientos de columnas: el ordenamiento QuadSnake permite estudiar el efecto del balanceo serpentino frente al ordenamiento global, con una mejora reportada de -14,38 % en KL.

## Benchmarks y rendimiento

| Métrica | Este modelo (3,0 bpw) | Qwen2.5-3B BF16 | Block-H2 (3,0 bpw) | Ordenamiento global |
|---|---|---|---|---|
| WikiText-2 PPL | 12,140713 | 10,970193 | No disponible | No disponible |
| WikiText-2 acuerdo top-1 | 81,4824 % | 100 % (referencia) | No disponible | No disponible |
| WikiText-2 KL | 0,168874 | 0 (referencia) | 0,190650 (-11,42 %) | 0,197239 (-14,38 %) |
| CPython PPL | 3,593180 | 3,111936 | No disponible | No disponible |
| CPython acuerdo top-1 | 86,4726 % | 100 % (referencia) | No disponible | No disponible |
| Errores de síndrome | 0 en 173.408.256 bloques | No aplica | No disponible | No disponible |
| Compresión de pesos | 4,0904x (3,1175x total) | 1x | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,84 GiB (1.979.680.423 bytes); con activaciones y caché KV para un contexto moderado, se estima un uso de entre 2,5 y 3,5 GB en GPU, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible en la información proporcionada; el modelo se ejecuta en CPU o CUDA con `from_pretrained` estándar.
- Cabe en GPU de consumo: sí, por tamaño de pesos cabe en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060); no se confirma compatibilidad específica en la documentación.
- Opciones de despliegue: `transformers` con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El autor indica explícitamente que no está pensado para serving en producción.
- Latencia y throughput estimados: no disponibles. Se incluyen kernels PTX y AVX-512 de referencia, pero sin cifras de rendimiento publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (WikiText-2 PPL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw | 1.628.452.742 (pesos cuantizados) | No disponible | 12,140713 (81,48 % top-1) | Qwen Research License | Hugging Face, 769 descargas |
| Qwen/Qwen2.5-3B (BF16) | 3B | No disponible en esta ficha | 10,970193 | Qwen Research License | Hugging Face |
| Variante Block-H2 a 3,0 bpw | No disponible | No disponible | KL 0,190650 (peor que este modelo) | Qwen Research License | Referenciada en la model card |
| Variante con ordenamiento global a 3,0 bpw | No disponible | No disponible | KL 0,197239 (peor que este modelo) | Qwen Research License | Referenciada en la model card |

No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen2.5-3B, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: el autor advierte que el razonamiento de horizonte largo y la preservación exacta de sintaxis divergen más que en la variante de 4,5 bpw, lo que aumenta el riesgo de errores en tareas complejas.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la información disponible.
- Restricciones de licencia: Qwen Research License heredada; el autor indica que es para evaluación e investigación, no para serving en producción. Es necesario revisar los términos de la licencia para cualquier uso comercial.
- Caveat para producción: el propio autor declara que el modelo no es apto para producción; los kernels PTX y AVX-512 son implementaciones de referencia, no optimizadas.
- Calidad degradada: la perplejidad WikiText-2 sube de 10,97 a 12,14 y el acuerdo top-1 cae al 81,48 %, con una compresión de 4,09x en pesos; la pérdida es medible y debe tenerse en cuenta en cualquier aplicación.
- Dependencia de código personalizado: requiere `custom_code` y `trust_remote_code` en `transformers`, lo que implica ejecutar código del autor.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K, por lo que no se puede evaluar el rendimiento en tareas específicas más allá de PPL y acuerdo top-1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadSnake-3.0bpw
- Variante relacionada: https://huggingface.co/ahrazzle/Qwen2.5-3B-A16-BlockH4-QuadSnake-3.0bpw-mlabs
- Colección "Best-in-class standard stack": https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio GitHub de Moissanite Labs: https://github.com/Moissanite-Labs/quant
- Modelo base Qwen/Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
