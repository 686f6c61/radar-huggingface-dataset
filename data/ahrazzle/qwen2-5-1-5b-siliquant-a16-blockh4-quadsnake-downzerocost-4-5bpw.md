# ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw

## Resumen

Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw es una copia cuantizada del modelo Qwen2.5-1.5B de Alibaba, publicada por el usuario ahrazzle (Moissanite Labs / Foundation-0) bajo el formato propio `siliquant-hf-v1`. El checkpoint comprime los pesos lineales del modelo base a una media efectiva de 5,1900 bits por peso (objetivo nominal 4,5 bpw) mediante cuantización en la retícula entera A_16 con código de corrección de errores Extended Hamming [16,11,4], una rotación Hadamard por bloques de 4 pesos y un reordenamiento serpentino de columnas (QuadSnake). El resultado ocupa 1,23 GiB (1.317.189.257 bytes), con una compresión de 3,08x sobre los pesos cuantizados y 2,34x sobre el total.

El modelo está pensado para evaluación en investigación y para inferencia cuantizada a través de Hugging Face `transformers`, no para servicio en producción. Se ejecuta en CPU o CUDA con `from_pretrained` estándar, sin compilación CUDA personalizada; los kernels PTX y AVX-512 incluidos son implementaciones de referencia. La calibración se realizó con 6.144 tokens disjuntos de validación de WikiText-2.

La relevancia de esta ficha radica en que documenta una técnica de cuantización poco convencional (codificación en retícula con código corrector de errores y plegado offline de permutaciones) aplicada a un modelo pequeño y muy extendido, con métricas de calidad explícitas frente al modelo base en BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`qwen2`, `tie_word_embeddings=True`); pesos lineales cuantizados en retícula A_16 |
| Parámetros totales | 1.050.735.530 (metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | `siliquant-hf-v1`: retícula A_16 con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cuocientes empaquetados (`qquot`, `k_bits=4`), desbordamientos CSR dispersos, escalas en bits IEEE-754 exactos; media efectiva 5,1900 bpw sobre 196 capas lineales; embeddings, `lm_head`, RMSNorm y sesgos en `bfloat16` |
| Idiomas soportados | Inglés (`en` en la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-1.5B) |
| Formato de pesos | `safetensors` con código personalizado (`custom_code`, `trust_remote_code` necesario) |

## Arquitectura y entrenamiento

El modelo base es Qwen2.5-1.5B, un transformer denso de 1.050 millones de parámetros con embeddings atados (`tie_word_embeddings=True`). Sobre esa arquitectura, el proceso de cuantización actúa sobre 196 capas lineales: cada vector de pesos se aproxima a un punto de la retícula entera A_16 = 2Z^16 + C_[16,11,4], donde las 5 coordenadas de paridad se reconstruyen mediante el código Extended Hamming [16,11,4] a partir de 11 bits sistemáticos por grupo de 16 pesos. Antes del redondeo, cada bloque de 4 pesos se mezcla con una transformada Hadamard (Block-H4) para repartir la magnitud de un peso grande entre varias coordenadas. Las columnas se asignan a subbloques en orden serpentino (QuadSnake) para que columnas adyacentes de gran magnitud no caigan en el mismo subbloque.

La innovación principal es el plegado offline de `down_proj`: la permutación de filas que `down_proj` requeriría en tiempo de inferencia se incorpora algebraicamente en las filas de salida de `gate_proj` y `up_proj` durante la construcción del checkpoint, de modo que las 196 capas se cargan con `perm_in=None` y el sobrecoste de gather en ejecución es del 0,00 %. Las escalas de bloque y de columna se almacenan como patrones de bits IEEE-754 sin procesar (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16. El empaquetado de 81.887.232 bloques A_16 se verificó sin errores de síndrome (SECDED). La calibración empleó 6.144 tokens de validación de WikiText-2. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto en inglés, heredada íntegramente del modelo base Qwen2.5-1.5B.
- Razonamiento básico, código y matemáticas elementales en la medida en que las soporta un modelo de 1.500 millones de parámetros.
- Conversación multi-turno (etiqueta `conversational` en el Hub).
- No se documentan capacidades adicionales a las del modelo base: la model card indica explícitamente que el modelo "no tiene habilidades más allá de su modelo base".
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Evaluación de técnicas de cuantización en investigación: el modelo sirve como banco de pruebas reproducible para comparar el formato `siliquant-hf-v1` (retícula A_16, Hamming extendido, Block-H4, QuadSnake) frente a otras recetas de cuantización sobre el mismo modelo base, con métricas de perplejidad y acuerdo top-1 ya publicadas.
- Inferencia en entornos con memoria muy limitada: con 1,23 GiB de checkpoint y ejecución en CPU o CUDA mediante `from_pretrained`, es adecuado para prototipos en máquinas sin GPU dedicada o con VRAM reducida.
- Generación de texto en inglés para pruebas de integración de pipelines de `transformers`: permite validar el flujo de carga con `custom_code` y `trust_remote_code` antes de desplegar modelos mayores.
- Estudio de compresión y empaquetado de pesos: los datos de compresión (3,0829x en pesos cuantizados, 2,3439x total) y el empaquetado sin errores de síndrome lo convierten en una referencia para investigar codificación en retícula con códigos correctores de errores.
- Validación de kernels de referencia: los kernels PTX y AVX-512 incluidos permiten comprobar la corrección de implementaciones de decodificación de la retícula A_16 y del código Hamming antes de portarlas a producción.
- Docencia y demostraciones sobre cuantización de LLM: la model card describe cada componente con analogías y métricas concretas, lo que facilita explicar conceptos como bits por peso, rotaciones Hadamard o plegado de permutaciones en un modelo de tamaño manejable.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información proporcionada son métricas de calidad de la cuantización frente al modelo base en BF16:

| Métrica | Siliquant 4.5 bpw | Qwen2.5-1.5B BF16 | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 | 12,804216 | 12,617995 | +0,186221 |
| Acuerdo top-1 WikiText-2 | 92,4902 % | — | — |
| KL WikiText-2 | 0,022783 | — | — |
| Perplejidad CPython | 3,802756 | 3,739529 | +0,063227 |
| Acuerdo top-1 CPython | 94,7896 % | — | — |
| KL CPython | 0,015399 | — | — |

La model card indica que el KL de 0,022783 en WikiText-2 supera en un 2,14 % al de la variante Block-H2 (0,023281). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 1,23 GiB (1.317.189.257 bytes); con activaciones y caché KV para un modelo de 1.500 millones de parámetros, la inferencia en BF16 para las capas no cuantizadas requiere del orden de 3-4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no se especifican; el modelo se ejecuta en CPU o CUDA con `from_pretrained` estándar. Cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente, aunque es una estimación no confirmada por el autor.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas tipo RTX 3060, RTX 4060 o superiores, dado el tamaño del checkpoint; no hay datos oficiales de compatibilidad.
- Opciones de despliegue: Hugging Face `transformers` con `trust_remote_code=True` (código personalizado incluido en el repositorio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. Los kernels PTX y AVX-512 incluidos son implementaciones de referencia.
- Latencia y throughput: no disponibles. El sobrecoste de gather en tiempo de ejecución es del 0,00 % según el autor (`perm_in=None` en las 196 capas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw | 1.050.735.530 | No disponible | PPL WikiText-2 12,804216; 92,4902 % top-1 vs BF16 | Apache 2.0 | Hugging Face, 687 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B (BF16) | 1.540 millones (aproximado, no confirmado en la información) | No disponible | PPL WikiText-2 12,617995 (referencia) | Apache 2.0 | Hugging Face, modelo base oficial |
| Variante Block-H2 del mismo autor | No disponible | No disponible | KL WikiText-2 0,023281 (2,14 % peor que esta versión) | Apache 2.0 | Colección SiliQuant en Hugging Face |

No se dispone de datos de otros modelos comparables de cuantización del mismo tamaño en la información proporcionada.

## Limitaciones y advertencias

- El modelo está destinado a evaluación en investigación y a inferencia cuantizada con `transformers`, no a servicio en producción, según la propia model card.
- La cuantización introduce una degradación medible: la perplejidad en WikiText-2 sube de 12,617995 a 12,804216 y el acuerdo top-1 con BF16 es del 92,4902 %, lo que implica que aproximadamente un 7,5 % de las predicciones top-1 cambian respecto al modelo base.
- El modelo solo declara soporte de inglés (`en`); no se documentan otros idiomas.
- No se documenta la longitud de contexto soportada en la información disponible.
- Requiere `trust_remote_code=True` para cargar el código personalizado del formato `siliquant-hf-v1`; esto implica ejecutar código del repositorio y debe revisarse antes de usarlo.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas para producción.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada; al ser una copia de Qwen2.5-1.5B, hereda los sesgos y riesgos de alucinación del modelo base, que tampoco se detallan.
- La licencia Apache 2.0 se hereda del modelo base; no se indican restricciones adicionales para uso comercial, aunque el autor desaconseja el uso en producción.
- El modelo tiene 0 likes y 687 descargas en el Hub, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-1.5B-Siliquant-A16-BlockH4-QuadSnake-DownZeroCost-4.5bpw
- Colección SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub de SiliQuant: https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen2.5-1.5B: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
