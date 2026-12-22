# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw es una copia cuantizada del modelo Qwen2.5-3B (3.000 millones de parametros, arquitectura transformer `qwen2`) publicada por ahrazzle bajo el sello Moissanite Labs / Foundation-0. No es un modelo nuevo: es un checkpoint comprimido a una media de 5,2388 bits por peso (frente a 16 bits en BF16) mediante una tecnica propia denominada Siliquant, que combina codificacion sobre la red lattice A_16, un codigo corrector de errores Extended Hamming [16,11,4], rotacion Hadamard por bloques de 4 pesos (Block-H4) y un reordenamiento de columnas QuadLPT con ponderacion fraccionaria en ley de potencias (p=0.375).

El interes practico esta en el compromiso calidad/espacio: el checkpoint ocupa 2,27 GiB (2.439.973.575 bytes), lo que supone una compresion total de 2,5294x respecto a BF16, manteniendo una perplejidad en WikiText-2 de 11,131778 frente a 10,970193 del modelo BF16 original, con un 91,8542 % de acuerdo top-1. La calibracion se realizo con 6.144 tokens disjuntos de validacion de WikiText-2, y el autor declara cero errores de sindrome en 173.408.256 bloques A_16.

Es relevante ahora porque propone un formato de cuantizacion alternativo a GGUF/AWQ/GPTQ, con empaquetado bit-exacto y escalas almacenadas como patrones IEEE-754 sin perdida, orientado a investigacion y evaluacion, no a serving en produccion. Hereda la licencia Qwen Research del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen2` (modelo base Qwen/Qwen2.5-3B, `tie_word_embeddings=True`) |
| Parametros totales | 2.050.963.558 (metadatos del Hub); base nominal 3B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B) |
| Tipos de cuantizacion | Siliquant A16-HF-v1: lattice A_16 con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes `qquot` de 2/3/4 bits, overflow CSR disperso, escalas `scales_fp16_bits` y `colscale_fp32_bits` en IEEE-754 exacto; media de 5,2388 bpw sobre 252 capas lineales |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | Qwen Research License (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors con `custom_code` (transformers), formato `A16-HF-v1` |
| Tamano del checkpoint | 2,27 GiB (2.439.973.575 bytes); repo 2,4 GB |
| Compresion | 3,0541x sobre pesos cuantizados; 2,5294x total frente a BF16 |
| Calibracion | 6.144 tokens de validacion de WikiText-2 (disjuntos) |
| Embeddings y cabezas | Embeddings, `lm_head`, pesos RMSNorm y sesgos permanecen en `bfloat16` sin tocar |

## Arquitectura y entrenamiento

El checkpoint no entrena un modelo desde cero: cuantiza post-entrenamiento los 252 modulos lineales de Qwen2.5-3B. Cada vector de 16 pesos se proyecta sobre la lattice A_16 = 2Z^16 + C_[16,11,4] y se codifica algebraicamente con 11 bits sistematicos de Extended Hamming [16,11,4], de modo que las 5 coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen en lugar de almacenarse. Los cocientes se empaquetan en el minimo numero de bytes (`qquot`, con k_bits en {2, 3, 4}) y los desbordamientos se guardan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`).

La innovacion principal es el preacondicionamiento antes del redondeo: rotacion Hadamard Block-H4 sobre cada grupo de 4 pesos para repartir un peso grande entre varias coordenadas, y reordenamiento de columnas QuadLPT con ponderacion en ley de potencias p=0,375 (entre magnitud bruta p=1 y raiz cuadrada p=0,5) junto con reescalado de columnas (`use_colscale=True`, g=128) para repartir la sensibilidad de los subbloques. Las escalas de bloque y de columna se almacenan como patrones de bits IEEE-754 enteros para evitar truncamientos silenciosos de mantisa al convertir a BF16. El autor reporta 0 errores de sindrome en 173.408.256 bloques, lo que valida el contenedor como sin perdida.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-3B (el modelo base soporta conversacion multi-turno, razonamiento, codigo y matematicas; la model card de esta cuantizacion no documenta capacidades adicionales).
- Razonamiento y generacion de codigo: el autor reporta la mejor calidad de codigo de su familia, con KL de CPython de 0,018248 y perplejidad 3,162256 frente a 3,111936 en BF16.
- Inferencia cuantizada con `from_pretrained` estandar de Hugging Face transformers, en CPU o CUDA, sin compilacion CUDA personalizada.
- Kernels de referencia incluidos en PTX y AVX-512 (el autor los describe como implementaciones de referencia, no optimizadas para produccion).
- Soporte de tool calling / function calling y agentes: no documentado en la informacion disponible para esta cuantizacion; se asume el del modelo base Qwen2.5-3B.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del modelo.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para comparar Block-H4, QuadLPT con p=0,375 y codificacion lattice A_16 frente a BF16, con metricas publicadas de perplejidad y acuerdo top-1.
- Inferencia en CPU sin GPU: al ejecutarse con `from_pretrained` y kernels AVX-512 de referencia, permite desplegar un modelo de 3B en equipos sin acelerador grafico con un checkpoint de 2,27 GiB.
- Prototipado de pipelines de generacion de codigo en local: la calidad de CPython reportada (95,1810 % de acuerdo top-1) lo hace adecuado para asistentes de autocompletado en entornos de desarrollo sin acceso a la nube.
- Investigacion academica sobre codigos correctores de errores aplicados a pesos: el contenedor SECDED con 0 errores de sindrome en 173 millones de bloques permite estudiar verificacion de integridad de checkpoints.
- Experimentos de memoria y ancho de banda: con 5,2388 bpw efectivos y 2,5294x de compresion total, es util para medir el impacto de la reduccion de huella en latencia y throughput frente a BF16.
- Docencia y formacion: la model card documenta de forma explicita cada etapa (lattice, Hamming, Hadamard, QuadLPT, escalas exactas), lo que lo convierte en material didactico para explicar cuantizacion post-entrenamiento.
- Banco de pruebas de conversores de formato: util para validar herramientas de conversion entre `A16-HF-v1` y otros formatos de despliegue.

## Benchmarks y rendimiento

| Metrica | Este modelo (4,5 bpw) | Qwen2.5-3B BF16 | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 | 11,131778 | 10,970193 | +1,47 % |
| Acuerdo top-1 WikiText-2 | 91,8542 % | 100 % (referencia) | -8,1458 pp |
| Perplejidad CPython | 3,162256 | 3,111936 | +1,62 % |
| Acuerdo top-1 CPython | 95,1810 % | 100 % (referencia) | -4,8190 pp |
| KL divergencia CPython | 0,018248 | 0 (referencia) | mejor de la familia |
| Errores de sindrome | 0 en 173.408.256 bloques | no aplica | - |

Comparaciones internas de la familia reportadas por el autor: KL de CPython de 0,018248 frente a 0,022975 de Block-H2 (-20,58 %) y 0,019520 de Sqrt con p=0,50 (-6,51 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 2,27 GiB; con embeddings, `lm_head` y RMSNorm en BF16 y la cache KV, la huella practica ronda los 3-4 GiB en BF16 para el resto de componentes.
- GPU recomendadas: cualquier GPU con 4-8 GiB de VRAM es suficiente por tamano; el autor menciona ejecucion en CPU o CUDA sin compilacion CUDA personalizada.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060 12 GB, RTX 4060 8 GB o superiores; tambien en CPU con AVX-512.
- Opciones de despliegue: Hugging Face transformers con `custom_code`; los kernels PTX y AVX-512 incluidos son implementaciones de referencia. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que las permutaciones QuadLPT requieren gathers de indices en tiempo de ejecucion salvo que se usen kernels fusionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bpw | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw | 2.050.963.558 | No disponible | A16-HF-v1, 5,2388 bpw | Qwen Research | PPL WikiText-2 11,131778 |
| Qwen/Qwen2.5-3B (BF16) | 3B nominales | No disponible | BF16, 16 bpw | Qwen Research | Referencia, PPL WikiText-2 10,970193 |
| Variante Block-H2 de la misma familia | No disponible | No disponible | A16-HF-v1 | Qwen Research | KL CPython 0,022975 |
| Variante Sqrt (p=0,50) de la misma familia | No disponible | No disponible | A16-HF-v1 | Qwen Research | KL CPython 0,019520 |

No se dispone de datos de otras alternativas de cuantizacion (GGUF Q4_K_M, AWQ, GPTQ) para este modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica explicitamente que el modelo es para evaluacion en investigacion e inferencia cuantizada con transformers, no para serving en produccion.
- Licencia Qwen Research heredada: restricciones para uso comercial; es necesario revisar los terminos del modelo base.
- Idioma limitado al ingles segun la etiqueta del modelo; no se garantiza calidad multilingue.
- Riesgo de alucinacion inherente a un modelo de 3B y agravado por la cuantizacion (8,1458 pp menos de acuerdo top-1 en WikiText-2).
- Las permutaciones QuadLPT necesitan gathers de indices en tiempo de ejecucion, lo que anade coste si no se fusionan los kernels.
- Los kernels PTX y AVX-512 se describen como implementaciones de referencia, sin optimizacion para produccion.
- Requiere `trust_remote_code` / `custom_code` en transformers; no hay soporte documentado en motores de inferencia habituales.
- Las escalas se guardan en IEEE-754 exacto, pero embeddings, `lm_head`, RMSNorm y sesgos siguen en BF16, por lo que la precision no es uniforme en todo el grafo.
- No hay datos publicados de benchmarks estandar de tareas (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento fuera de perplejidad y KL.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-p0375-4.5bpw
- Repositorio de codigo y formato: https://github.com/Moissanite-Labs/quant
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Variante relacionada: https://huggingface.co/ahrazzle/Qwen2.5-3B-A16-BlockH4-QuadLPT-p0375-4.5bpw-mlabs
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
