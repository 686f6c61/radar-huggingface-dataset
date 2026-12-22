# ahrazzle/Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw

## Resumen

Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw es una copia cuantizada del modelo Qwen2.5-0.5B de Alibaba, publicada por el usuario ahrazzle bajo la iniciativa Moissanite Labs / Foundation-0. No es un modelo nuevo: es un checkpoint comprimido del modelo base de 0,5 mil millones de parametros, con arquitectura Qwen2 (transformer decoder-only con embeddings atados), orientado a generacion de texto en ingles.

La relevancia de esta ficha no esta en el modelo base, sino en la tecnica de cuantizacion propuesta: un esquema de reticulado A_16 con codificacion de correccion de errores Extended Hamming [16,11,4], rotacion Hadamard por bloques de 4 pesos (Block-H4) y reordenacion de columnas QuadLPT. El resultado es un checkpoint de 484 MiB que almacena 168 capas lineales a una tasa efectiva de 5,2523 bits por peso, frente a los 16 bits de BF16, con una perdida de calidad medida en WikiText-2 de 18,312281 de perplejidad frente a 17,950473 del modelo original.

El modelo se distribuye en formato safetensors con codigo personalizado (`custom_code`) para transformers, licencia Apache 2.0 heredada del base, y esta pensado para evaluacion en investigacion y para inferencia cuantizada en CPU o CUDA mediante `from_pretrained`, sin necesidad de compilar kernels CUDA propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, `qwen2`, con `tie_word_embeddings=True`) |
| Parametros totales | 360.454.824 (metadatos del Hub); 357.826.560 pesos en las 168 capas lineales cuantizadas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Reticulado A_16 con codigo Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw para las 5 coordenadas de paridad), cocientes empaquetados al minimo de bytes (`qquot`, `k_bits in {2,3,4}`), escalas exactas en patrones de bits IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`), lista dispersa CSR de desbordamientos (`qov_rowptr`, `qov_col`, `qov_val`); embeddings, `lm_head`, RMSNorm y sesgos permanecen en bfloat16 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen2.5-0.5B) |
| Formato de pesos | safetensors, formato `A16-HF-v1`, libreria transformers con `custom_code` |

Datos adicionales del checkpoint: tamano 484,0 MiB (507.502.032 bytes), tamano del repositorio 0,5 GB, compresion 3,0463x sobre los pesos cuantizados y 1,9468x total respecto a BF16, grupo de cuantizacion `g=128`, objetivo 4,5 bpw, bitwidth efectivo 5,2523 bpw.

## Arquitectura y entrenamiento

No hay entrenamiento nuevo: el checkpoint parte de Qwen/Qwen2.5-0.5B y aplica unicamente un proceso de cuantizacion post-entrenamiento (PTQ). La calibracion empleo 6.144 tokens disjuntos de validacion de WikiText-2.

La innovacion tecnica reside en el pipeline de cuantizacion. Cada vector de pesos cuantizado y pertenece al reticulado A_16 = 2Z^16 + C_[16,11,4], de modo que cada grupo de 16 pesos se codifica algebraicamente con 11 bits sistematicos mediante el codigo Extended Hamming [16,11,4] y las 5 coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen a partir de ellos. Antes del redondeo, cada bloque de 4 pesos se mezcla con una transformada de Hadamard de 4 puntos (Block-H4), de forma que un peso anomalo se reparte entre las cuatro coordenadas en lugar de concentrarse en una sola. La permutacion de columnas QuadLPT reordena las columnas para que las mas pesadas caigan en subbloques distintos, evitando su acumulacion. Las escalas de bloque y de columna se almacenan como patrones de bits IEEE-754 crudos, de modo que su conversion a BF16 no trunca la mantisa, y los valores fuera del rango comun se guardan en una lista dispersa CSR en lugar de ensanchar todas las entradas.

El autor reporta 0 errores de sindrome en 22.364.160 bloques A_16, lo que respalda la verificacion SECDED del formato. Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, no rutas de ejecucion optimizadas.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada integramente de Qwen2.5-0.5B.
- Conversacion multi-turno (tag `conversational` en el Hub).
- Razonamiento basico y respuesta a instrucciones, en la medida en que lo permite un modelo de 0,5B parametros.
- Generacion de codigo a nivel de autocompletado y fragmentos cortos; el autor mide calidad especifica sobre CPython.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documenta modo de pensamiento ni etiquetas think, ni capacidades de vision o audio.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como banco de pruebas reproducible para comparar esquemas de reticulado, rotacion Hadamard y permutacion de columnas frente a BF16 y frente a metodos como global sort o Block-H2, usando las metricas de perplejidad y acuerdo top-1 ya publicadas.
- Inferencia en CPU sin GPU: con 484 MiB de checkpoint y kernels de referencia AVX-512, el modelo puede ejecutarse en portatiles o servidores sin acelerador para tareas de generacion de texto de baja latencia y prototipado.
- Autocompletado de codigo en entornos locales: la retencion de calidad en CPython (PPL 4,972443 frente a 4,860631 en BF16, 92,7838% de acuerdo top-1) lo hace adecuado para asistentes de autocompletado embebidos donde el espacio en disco y la memoria son criticos.
- Clasificacion y etiquetado de texto ligero: al caber en menos de 0,5 GB, puede desplegarse como microservicio para tareas de extraccion de entidades o filtrado de contenido en ingles.
- Investigacion sobre codificacion con correccion de errores en pesos: el formato A_16 con Extended Hamming [16,11,4] y verificacion SECDED permite estudiar la robustez de pesos cuantizados frente a corrupcion de bits, un caso de interes en almacenamiento y transmision de checkpoints.
- Educacion y demostraciones: el tamano reducido y la ausencia de compilacion CUDA permiten mostrar en aula o en notebooks el funcionamiento interno de una cuantizacion por reticulado con rotacion y permutacion.
- Generacion de texto en dispositivos de borde: el checkpoint de 484 MiB encaja en memoria de dispositivos con 1-2 GB de RAM, habilitando asistentes textuales offline en ingles.

## Benchmarks y rendimiento

| Metrica | Este modelo (A16-BlockH4-QuadLPT) | Qwen2.5-0.5B BF16 | Diferencia |
|---|---|---|---|
| WikiText-2 PPL | 18,312281 | 17,950473 | +0,361808 |
| WikiText-2 KL | 0,025955 | referencia | - |
| WikiText-2 acuerdo top-1 | 91,0470% | 100% | -8,9530 pp |
| CPython PPL | 4,972443 | 4,860631 | +0,111812 |
| CPython KL | 0,023575 | referencia | - |
| CPython acuerdo top-1 | 92,7838% | 100% | -7,2162 pp |
| Errores de sindrome SECDED | 0 sobre 22.364.160 bloques | no aplica | - |

Comparativas de ablacion publicadas por el autor en WikiText-2 KL: global sort 0,032504 (-20,15% de KL frente a este metodo), Block-H4 sin permutar 0,029413 (-11,76%), Block-H2 (-3,76%).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB para los pesos en el formato cuantizado, mas la memoria de activaciones y la cache KV, que dependen de la longitud de contexto (no disponible). En la practica, menos de 1 GB en regimen de contexto corto.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque estas ultimas estan sobredimensionadas para un modelo de 0,5B.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, y tambien en CPU.
- Opciones de despliegue: transformers con `from_pretrained` (requiere `custom_code` del repositorio); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el formato A16-HF-v1 es propietario y no es GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Los kernels PTX y AVX-512 incluidos son implementaciones de referencia, por lo que no deben tomarse como cifras de rendimiento optimizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw | 360,45 M | no disponible | safetensors A16-HF-v1, 5,2523 bpw efectivos | Apache 2.0 | Hugging Face, 754 descargas |
| Qwen/Qwen2.5-0.5B (base, BF16) | 494 M aprox. | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face, oficial |
| Qwen2.5-0.5B-A16-BlockH4-QuadLPT-4.5bpw-mlabs | no disponible | no disponible | safetensors, variante previa del mismo esquema | Apache 2.0 | Hugging Face (enlace en la model card) |
| Global sort (ablacion del autor) | 360,45 M | no disponible | mismo formato, sin permutacion QuadLPT | Apache 2.0 | solo resultados publicados (KL 0,032504) |

No se dispone de datos de modelos comparables de terceros (por ejemplo, variantes GGUF Q4_K_M de Qwen2.5-0.5B) en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de calidad medible: 91,0470% de acuerdo top-1 en WikiText-2 y 92,7838% en CPython respecto a BF16; no es una copia sin perdidas.
- Modelo de 0,5B parametros: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones muy limitados en comparacion con modelos de mayor tamano; riesgo alto de alucinacion en preguntas factuales.
- Solo ingles: la model card declara `language: en`; el rendimiento en castellano no esta evaluado y previsiblemente sera deficiente.
- Longitud de contexto no documentada en la informacion disponible; no debe asumirse la ventana nativa de Qwen2.5 sin verificarla.
- Formato propietario A16-HF-v1 con `custom_code`: requiere confiar en el codigo remoto del repositorio (`trust_remote_code`) y no es compatible con ecosistemas de inferencia estandar como llama.cpp, Ollama o vLLM.
- Los kernels PTX y AVX-512 son implementaciones de referencia, no optimizadas; el rendimiento en produccion no esta garantizado.
- El autor declara explicitamente que el modelo es para evaluacion en investigacion y no un servicio de produccion, y que no aporta capacidades nuevas respecto al base.
- Licencia Apache 2.0 heredada: permite uso comercial, pero las condiciones del modelo base Qwen2.5-0.5B deben respetarse igualmente.
- Calibracion limitada a 6.144 tokens de WikiText-2: el comportamiento fuera de ese dominio (codigo, conversacion, otros idiomas) puede degradarse mas de lo medido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-Siliquant-A16-BlockH4-QuadLPT-4.5bpw
- Variante mlabs: https://huggingface.co/ahrazzle/Qwen2.5-0.5B-A16-BlockH4-QuadLPT-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio de codigo de cuantizacion: https://github.com/Moissanite-Labs/quant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B/blob/main/LICENSE
