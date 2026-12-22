# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw

## Resumen
Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw es una copia cuantizada del modelo Qwen2.5-3B de Alibaba, publicada por el usuario ahrazzle bajo la marca Moissanite Labs / Foundation-0. Aplica una cuantizacion de red entera sobre retícula A_16 con codificacion Extended Hamming [16,11,4], rotacion Hadamard por bloques de 4 pesos (Block-H4) y equilibrado de columnas QuadLPT con ponderacion por raiz cuadrada, alcanzando 5,2377 bits por peso de media sobre 252 capas lineales. El checkpoint ocupa 2,27 GiB (2.439.562.756 bytes) frente a los aproximadamente 6,2 GB del modelo base en BF16, con una compresion total de 2,5298x.

El modelo conserva la arquitectura Qwen2 (transformer denso con embeddings atados) y el tokenizador del original, y esta pensado para evaluacion en investigacion y para inferencia cuantizada con `transformers` en CPU o CUDA, sin compilacion de kernels CUDA personalizados. La calibracion se realizo con 6.144 tokens disjuntos de validacion de WikiText-2. La perdida de calidad es acotada: perplejidad de 11,187559 frente a 10,970193 en BF16 sobre WikiText-2 (92,1722 % de coincidencia top-1) y 3,171149 frente a 3,111936 sobre CPython (95,1076 % top-1).

Su relevancia actual reside en que demuestra un esquema de cuantizacion de 4,5 bpw con verificacion algebraica de errores (SECDED) y sin errores de sindrome en 173.408.256 bloques, una alternativa poco comun a formatos como GPTQ, AWQ o bitsandbytes, aunque hereda la licencia Qwen Research y no esta destinado a servir en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer denso, `tie_word_embeddings=True`), con capas lineales cuantizadas en reticula A_16 |
| Parametros totales | 2.050.689.684 segun metadatos del Hub (el modelo base Qwen2.5-3B declara ~3B; la cifra del Hub refleja pesos cuantizados) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B) |
| Tipos de cuantizacion | A16-HF-v1: reticula A_16 con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes `qquot` de 2, 3 o 4 bits, overflow CSR disperso, escalas en bits IEEE-754 exactos; objetivo 4,5 bpw, efectivo 5,2377 bpw; grupo `g=128`; embeddings, `lm_head`, RMSNorm y sesgos en bfloat16 |
| Idiomas soportados | ingles (`en` en la model card) |
| Licencia | Qwen Research License (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors con `custom_code` (libreria `transformers`) |

## Arquitectura y entrenamiento
El modelo no se entrena desde cero: es una cuantizacion post-entrenamiento de Qwen/Qwen2.5-3B. La arquitectura subyacente es un transformer denso Qwen2 con embeddings atados a la cabeza de salida. Sobre 252 capas lineales (2.774.532.096 pesos cuantizados) se aplica el formato A16-HF-v1: cada vector de 16 pesos se aproxima a un punto de la reticula A_16 = 2Z^16 + C_[16,11,4], donde solo se almacenan 11 bits sistematicos por grupo y las 5 coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen mediante el codigo Extended Hamming [16,11,4] (qham11, 0,6875 bpw). Los cocientes se empaquetan en el minimo numero de bytes (`qquot`, con `k_bits` en {2, 3, 4}) y los valores fuera de rango se guardan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`).

Las innovaciones destacadas por el autor son tres. Primero, la rotacion Block-H4: cada grupo de 4 pesos se mezcla con una transformada de Hadamard antes del redondeo, de modo que un peso grande se reparte entre las cuatro coordenadas en lugar de concentrarse en una. Segundo, el equilibrado de columnas QuadLPT con ponderacion por raiz cuadrada (`load_power=0.5`): las columnas se reordenan para que las mas pesadas caigan en sub-bloques distintos, aplanando el ranking de magnitud para que una columna extrema no domine la asignacion; esto exige gathers de indices en tiempo de ejecucion salvo que se usen kernels fusionados. Tercero, el almacenamiento exacto de escalas como patrones de bits IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`), que evita la truncacion silenciosa de la mantisa al convertir a BF16. La calibracion empleo 6.144 tokens disjuntos de validacion de WikiText-2. No se detalla en la informacion disponible si el modelo base recibio RLHF o DPO, ni la composicion del dataset de entrenamiento original de Qwen2.5-3B.

## Capacidades
- Generacion de texto en ingles, heredada del modelo base Qwen2.5-3B.
- Razonamiento, codigo y matematicas en la medida en que las soporta el modelo base, con degradacion medida del 7,8 % en coincidencia top-1 sobre WikiText-2 y del 4,9 % sobre CPython.
- Inferencia cuantizada mediante `from_pretrained` en CPU o CUDA, sin compilacion de kernels CUDA adicionales; incluye kernels de referencia en PTX y AVX-512.
- Verificacion algebraica de integridad: el esquema SECDED permite detectar errores de sindrome en los bloques empaquetados (0 errores en 173.408.256 bloques).
- Capacidades de tool calling, function calling, agentes, vision o audio: no disponibles en la informacion proporcionada; deben asumirse las del modelo base, sin garantia tras la cuantizacion.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso
- Evaluacion de investigacion en cuantizacion: el checkpoint sirve para reproducir y comparar el esquema A16-HF-v1 frente a Block-H2 y a ordenacion global, con metricas de KL, perplejidad y coincidencia top-1 sobre WikiText-2 y CPython.
- Inferencia en equipos sin GPU dedicada: al ocupar 2,27 GiB y ejecutarse en CPU con `transformers`, permite generar texto con un modelo de 3B en portatiles o servidores sin acelerador.
- Prototipado de pipelines de generacion de codigo: la calidad medida sobre CPython (PPL 3,171149 frente a 3,111936 en BF16) lo hace util para experimentos de autocompletado o generacion de scripts en entornos de desarrollo locales.
- Despliegue en memoria limitada: con 2,27 GiB de checkpoint cabe junto a otros servicios en GPUs de 8 GB, aunque el autor desaconseja su uso en serving de produccion.
- Estudio de formatos de cuantizacion con correccion de errores: los datos de sindrome y el contenedor A16-HF-v1 permiten analizar la robustez de esquemas con codigos Hamming aplicados a pesos de LLM.
- Validacion de kernels de referencia: los kernels PTX y AVX-512 incluidos sirven para probar implementaciones de gathers fusionados para las permutaciones QuadLPT.
- Docencia y experimentacion con modelos pequenos en ingles: permite ilustrar el impacto de la cuantizacion en perplejidad y coincidencia top-1 con un modelo de 3B manejable.

## Benchmarks y rendimiento

| Metrica | Este modelo (4,5 bpw) | Qwen2.5-3B BF16 | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 | 11,187559 | 10,970193 | +0,217366 |
| Coincidencia top-1 WikiText-2 | 92,1722 % | 100 % (referencia) | -7,8278 pp |
| Perplejidad CPython | 3,171149 | 3,111936 | +0,059213 |
| Coincidencia top-1 CPython | 95,1076 % | 100 % (referencia) | -4,8924 pp |
| KL CPython (Block-H4) | 0,019520 | no disponible | -15,04 % frente a Block-H2 |
| KL CPython (ordenacion global) | 0,021765 | no disponible | -10,32 % frente a Block-H4 |
| Errores de sindrome | 0 en 173.408.256 bloques | no aplica | no aplica |
| Compresion de pesos cuantizados | 3,0548x | 1x | no aplica |
| Compresion total | 2,5298x | 1x | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 2,3 GiB solo para pesos en el checkpoint; con cache KV y activaciones, entre 3 y 4 GiB para contextos moderados (estimacion propia a partir del tamano del checkpoint, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor indica ejecucion en CPU o CUDA sin compilacion de kernels personalizados. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas (por ejemplo, GTX 1650 de 4 GB, RTX 3050, RTX 4060 y superiores), segun la estimacion anterior.
- Opciones de despliegue: `transformers` con `from_pretrained` y `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato A16-HF-v1 no es compatible con ellos segun la informacion disponible.
- Latencia y throughput: no disponibles. El autor advierte que las permutaciones QuadLPT requieren gathers de indices en tiempo de ejecucion salvo que se usen kernels fusionados, lo que penaliza la velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw | ~2,05B en metadatos Hub (base 3B) | no disponible | PPL WikiText-2 11,1876; PPL CPython 3,1711 | Qwen Research License | Hugging Face, `transformers` con `custom_code` |
| Qwen/Qwen2.5-3B (BF16) | ~3B | no disponible en esta ficha | PPL WikiText-2 10,9702; PPL CPython 3,1119 | Qwen Research License | Hugging Face, `transformers` |
| Variante Block-H2 del mismo esquema | no disponible | no disponible | KL CPython 0,019520 frente a 0,019520? (Block-H4 mejora 15,04 %) | Qwen Research License | Coleccion del autor en Hugging Face |
| Ordenacion global del mismo esquema | no disponible | no disponible | KL CPython 0,021765 | Qwen Research License | Coleccion del autor en Hugging Face |

No se dispone de datos de otros modelos cuantizados comparables (GPTQ, AWQ, bitsandbytes) en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen2.5-3B.
- Riesgo de alucinacion: no evaluado tras la cuantizacion; la perdida de coincidencia top-1 (7,8 % en WikiText-2, 4,9 % en CPython) sugiere mayor probabilidad de desviaciones en la generacion.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no se especifica en la ficha y debe consultarse en el modelo base.
- Restricciones de licencia: Qwen Research License, que restringe el uso comercial; no es apta para productos en produccion sin revisar los terminos del modelo base.
- El autor indica explicitamente que el modelo es para evaluacion en investigacion y no para serving en produccion.
- Las permutaciones QuadLPT exigen gathers de indices en tiempo de ejecucion, lo que reduce el rendimiento salvo con kernels fusionados.
- Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no optimizadas.
- El formato A16-HF-v1 requiere `custom_code` y no es portable a motores de inferencia estandar como llama.cpp, vLLM u Ollama.
- Las cifras de parametros del Hub (2.050.689.684) no coinciden con los 2.774.532.096 pesos cuantizados declarados en la model card; conviene verificar el conteo real antes de planificar recursos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw
- Variante mlabs: https://huggingface.co/ahrazzle/Qwen2.5-3B-A16-BlockH4-QuadLPT-Sqrt-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio de cuantizacion: https://github.com/Moissanite-Labs/quant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
