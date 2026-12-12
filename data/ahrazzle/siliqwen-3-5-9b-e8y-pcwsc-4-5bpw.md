# ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw

## Resumen

SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw es una versión cuantizada a 4 bits del modelo Qwen/Qwen3.5-9B, publicada por ahrazzle (Moissanite Labs / Foundation-0). El modelo base es un transformer híbrido que combina 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa (32 capas en total). La cuantización se aplica exclusivamente a las 200 proyecciones lineales del transformer (6.912.212.992 pesos), dejando embeddings, lm_head, RMSNorm, parámetros 1D de convolución/gate y sesgos en BF16.

El interés técnico de esta ficha reside en el formato de cuantización propietario SQ4_E8Y, basado en el retículo de Gosset E8, que empaqueta 256 pesos en 144 bytes (4,5 bits por peso de payload, 4,5025 bpw efectivos con escalas inversas por canal). El checkpoint completo ocupa 7,43 GiB frente a los 16,68 GiB en BF16, lo que supone una compresión de 2,25x en el modelo completo y 3,55x en las capas lineales cuantizadas.

La relevancia actual del modelo está en que demuestra que una cuantización de 4 bits con técnicas de damping Wishart ridge, error feedback por superbloque y guardas AWQ de error realizado puede mantener la calidad en un transformer híbrido de atención lineal, un caso que el autor identifica como problemático para los métodos convencionales de GPTQ y AWQ. No obstante, se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin benchmarks publicados más allá de los reportados por el propio autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas de atención lineal Gated DeltaNet + 8 capas de atención completa (32 capas) |
| Parámetros totales | 5.930.791.424 (según safetensors); el autor reporta 6.912.212.992 pesos en capas lineales cuantizadas y 3,80 GiB en componentes BF16 no tocados |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | SQ4_E8Y (retículo Gosset E8, 4,5 bpw de payload, 4,5025 bpw efectivos); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | Safetensors (2 shards, 7.973.535.744 bytes / 7,43 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura híbrida de 32 capas que alterna 24 capas de atención lineal Gated DeltaNet con 8 capas de atención completa. Esta combinación busca reducir el coste computacional de la atención en contextos largos manteniendo la capacidad de recuperación de información de la atención completa. La cuantización se aplica a 200 proyecciones lineales bidimensionales, que suman 6.912.212.992 pesos, organizados en 864.026.624 bloques E8 sin violaciones de paridad.

El proceso de cuantización parte de tensores maestros en FP32 y aplica tres técnicas principales. Primero, un precondicionamiento no conmutativo (W D_a) H_8 con damping Wishart ridge (a_col = 0,015, a_hess = 0,15) sobre matrices de Gram de calibración recogidas en 96 x 512 = 49.152 tokens de wikitext-2 de entrenamiento, estrictamente disjuntos de los splits de evaluación. Segundo, un error feedback por superbloque de 256 mediante Cholesky con complemento de Schur en orden diagonal-Hessiano descendente (act_order), restaurando después el orden canónico de columnas sin metadatos de permutación. Tercero, una guarda AWQ de error realizado que evalúa el MSE de salida real en el orden exacto (W D_a) H_8 sobre exponentes continuos α ∈ {0, 0.125, 0.25, 0.375, 0.5} y rejillas diádicas de potencias de dos; 147 capas seleccionaron α = 0,5, 51 capas α = 0,375 y 2 capas α diádico 0,25. Las 41 capas con rango efectivo de Gram bajo (eff_rank < 32, mínimo 1,60 en proyecciones de salida de atención lineal tempranas) se protegen con una ruta de retículo estática en lugar de error feedback secuencial.

El formato SQ4_E8Y empaqueta cada grupo de ocho pesos en el coset de suma par 2E_8, con una estructura de 144 bytes por 256 pesos que replica byte a byte el esquema block_q4_K (4 B de super-escala FP32, 8 B de sub-escalas, 4 B de máscara de coset y 128 B de nibbles empaquetados). El autor reporta una verificación independiente en C11 AVX2 sobre CPU cloud que registra una reducción del 56,98% en latencia de decodificación en matrices densas de 4096x4096 (381,17 vs 886,12 us) y una reducción del 35,01% en error relativo OOD frente a Q4_K, con cero discrepancias ULP entre escalar y SIMD.

## Capacidades

- Generación de texto conversacional en inglés, con pipeline text-generation y compatibilidad con endpoints.
- Razonamiento y respuesta a preguntas de dominio STEM: el autor reporta 72,50% (87/120) en MMLU STEM.
- Recuperación de información en contexto largo: 100% (9/9) en Needle-in-a-Haystack según el autor.
- Capacidades heredadas del modelo base Qwen3.5-9B, incluyendo atención lineal para contextos extensos, aunque no se detallan en la información disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo language.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware con VRAM limitada: el checkpoint de 7,43 GiB permite ejecutar un modelo de ~6.000 millones de parámetros en GPUs de consumo con 12-16 GB de VRAM, algo inviable con los 16,68 GiB en BF16.
- Evaluación de técnicas de cuantización: el formato SQ4_E8Y y las técnicas de damping Wishart ridge, act_order y guarda AWQ son reproducibles y comparables con GPTQ, AWQ y RTN, lo que lo convierte en un artefacto útil para investigación en compresión de modelos.
- Inferencia de bajo coste en CPU con AVX2: el autor reporta mejoras de latencia del 56,98% frente a Q4_K en matrices densas, lo que lo hace adecuado para despliegues en CPU cloud sin GPU.
- Procesamiento de documentos largos en inglés: la combinación de atención lineal Gated DeltaNet y atención completa, junto con el rendimiento reportado en Needle-in-a-Haystack, lo hace apto para tareas de recuperación en contextos extensos.
- Respuesta a preguntas técnicas y STEM: el 72,50% en MMLU STEM lo sitúa como candidato para asistentes de dominio técnico en inglés.
- Base para fine-tuning ligero: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para ajuste fino en tareas específicas con requisitos de memoria reducidos.
- Prototipado de pipelines de generación de texto con transformers: la librería transformers y el pipeline text-generation permiten integración directa en flujos existentes.

## Benchmarks y rendimiento

Los datos provienen exclusivamente del autor del modelo, evaluados en una NVIDIA H200 (141 GB) con splits disjuntos de held-out.

| Benchmark | SiliQwen-3.5-9B-E8Y | BF16 (referencia) | GPTQ sin damping | RTN 4-bit |
|---|---|---|---|---|
| WikiText-2 PPL (in-domain) | 8,6010 | 8,5426 | No disponible | No disponible |
| C4 PPL (OOD) | 13,4363 | 13,2793 | No disponible | No disponible |
| Needle-in-a-Haystack | 100,0% (9/9) | No disponible | No disponible | No disponible |
| MMLU STEM | 72,50% (87/120) | 70,83% | No disponible | No disponible |

El autor afirma que la degradación OOD se reduce un 57,7% frente a GPTQ sin damping y un 76,6% frente a RTN, pero no se aportan los valores absolutos de esos brazos en la información disponible. No se han publicado resultados de benchmarks adicionales (MMLU completo, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 7,43 GiB en disco; en VRAM se requiere espacio adicional para activaciones y caché KV, por lo que se estiman 10-14 GB para contexto moderado (no confirmado en la información disponible).
- GPU recomendadas: NVIDIA H200 (usada por el autor para evaluación); A100 y H100 son compatibles por VRAM; RTX 4090 (24 GB) y RTX 3090 (24 GB) deberían acomodar el modelo con margen.
- GPU de consumo: cabe en GPUs con 12 GB o más de VRAM en la mayoría de configuraciones, aunque el contexto largo puede requerir más memoria.
- Opciones de despliegue: transformers (librería declarada); el formato SQ4_E8Y es propietario y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el autor reporta 381,17 us frente a 886,12 us en decodificación de matrices densas 4096x4096 con AVX2 en CPU, una mejora del 56,98%; no se aportan cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw | 5.930.791.424 (6.912.212.992 en capas lineales) | No disponible | SQ4_E8Y 4,5 bpw | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | ~9B (no confirmado) | No disponible | BF16 | Apache 2.0 | Hugging Face |
| GPTQ 4-bit de Qwen3.5-9B | ~9B | No disponible | GPTQ 4-bit | Apache 2.0 | No disponible en la información |
| AWQ 4-bit de Qwen3.5-9B | ~9B | No disponible | AWQ 4-bit | Apache 2.0 | No disponible en la información |

La comparativa se limita al modelo base y a las referencias de cuantización mencionadas por el autor (GPTQ sin damping y AWQ sin guarda), para las que no se aportan cifras absolutas de rendimiento en la información disponible. No se dispone de datos de otros modelos de la misma categoría (por ejemplo, Llama 3.1 8B o Mistral 7B cuantizados) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza calidad en otros idiomas.
- Los benchmarks son autoinformados por el autor y no han sido verificados de forma independiente; no hay resultados de MMLU completo, HumanEval ni GSM8K.
- El formato SQ4_E8Y es propietario y no se indica compatibilidad con runtimes de inferencia estándar como vLLM, llama.cpp u Ollama, lo que puede limitar su despliegue en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje de ~6.000 millones de parámetros; no se aportan datos específicos de mitigación.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Qwen3.5-9B y conviene verificar los términos del modelo base.
- El checkpoint tiene 0 descargas y 0 likes, sin validación comunitaria; se trata de un artefacto de investigación reciente (creado el 12 de diciembre de 2026).
- La diferencia de parámetros entre safetensors (5.930.791.424) y el recuento del autor (6.912.212.992 pesos cuantizados) no se explica en la información disponible y conviene tratarla con cautela.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliQwen-3.5-9B-E8Y-PCWSC-4.5bpw
- Colección del autor: https://huggingface.co/collections/ahrazzle/best-in-class-custom-stack-6b09fd348ec8b911eb469008
- Repositorio SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Repositorio PC-WSC: https://github.com/Moissanite-Labs/pc-wsc
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
