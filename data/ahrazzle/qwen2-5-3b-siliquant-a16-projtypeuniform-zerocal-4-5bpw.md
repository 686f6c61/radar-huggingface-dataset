# ahrazzle/Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw es una copia cuantizada de Qwen2.5-3B, un modelo de generacion de texto de 3.000 millones de parametros desarrollado originalmente por Alibaba Qwen. La version publicada por ahrazzle (Moissanite Labs / Foundation-0) aplica una cuantizacion de red lattice A_16 con codificacion Extended Hamming [16,11,4] sobre 252 capas lineales, almacenando los pesos a 5,1744 bits por peso de media (etiquetada como 4,5 bpw) frente a los 16 bits del BF16 original.

Su rasgo diferencial es que la cuantizacion es estrictamente zero-calibration: no se usa ningun corpus de calibracion ni pasada de activaciones. El enrutado de la tecnica de empaquetado se decide por tipo de proyeccion (down_proj en eje sin rotar; q, k, v, o, gate y up con rotacion Block-H4). El checkpoint ocupa 2,25 GiB (2.417.556.599 bytes) y se ejecuta con transformers estandar en CPU o CUDA sin compilacion CUDA personalizada ni gathers de permutacion en tiempo de ejecucion.

Es relevante como objeto de investigacion en compresion de LLM: demuestra que se puede comprimir un modelo de 3B a ~5,17 bpw sin datos de calibracion manteniendo un 89,38 % de acuerdo top-1 en WikiText-2 y un 93,69 % en CPython, a costa de una degradacion medible de perplejidad frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-3B), cuantizacion lattice A_16 con Extended Hamming [16,11,4] |
| Parametros totales | 2.040.730.470 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Lattice A_16, 16 dimensiones; qham11 (0,6875 bpw) + qquot (k_bits en {2,3,4}) + CSR de overflow; 5,1744 bpw efectivos sobre 252 capas |
| Idiomas soportados | Ingles (tag `en` en la model card) |
| Licencia | Qwen Research License (heredada del modelo base) |
| Formato de pesos | safetensors (repo de 2,4 GB; checkpoint de 2,25 GiB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only de 3B parametros, y no ha sido reentrenado: es una copia cuantizada post-entrenamiento. La cuantizacion actua sobre 252 capas lineales. Cada vector de 16 pesos se proyecta sobre la red lattice A_16 = 2Z^16 + C_[16,11,4]; de cada grupo se almacenan 11 bits sistematicos mediante el codigo Extended Hamming [16,11,4] (qham11, 0,6875 bpw), que reconstruye las 5 coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes se empaquetan en qquot con k_bits en {2, 3, 4}, los excesos en estructuras CSR (qov_rowptr, qov_col, qov_val) y las escalas de bloque se guardan como patrones de bits IEEE-754 exactos (scales_fp16_bits, colscale_fp32_bits) para evitar truncamiento de mantisa al convertir a BF16. Embeddings, lm_head, pesos de RMSNorm y sesgos permanecen en bfloat16 sin tocar.

La innovacion principal es el enrutado por tipo de proyeccion: down_proj se almacena en eje sin rotacion, porque la mezcla Hadamard amplificaria sus outliers ya de por si fuertes, mientras que q, k, v, o, gate y up reciben la rotacion Block-H4, que mezcla cada grupo de 4 pesos antes del redondeo para repartir un peso grande entre las coordenadas del bloque. El autor reporta que esta configuracion supera a Axis-Only y a E_8 + H_8 sin calibracion: un 11,02 % menos de KL en CPython que A_16 axis (0,034327 frente a 0,038578) y un 6,57 % menos que E_8 + H_8 (0,036741). No se empleo RLHF, DPO ni ningun otro ajuste adicional.

## Capacidades

- Generacion de texto en ingles, heredada de Qwen2.5-3B.
- Razonamiento, codigo y matematicas en la medida en que las conserva el modelo base tras cuantizar (acuerdo top-1 del 93,69 % en CPython).
- Conversacion multi-turno (tag `conversational`).
- Compatible con el pipeline `text-generation` de transformers mediante `from_pretrained`, con `custom_code` para la carga de la cuantizacion.
- Ejecucion en CPU o CUDA sin compilacion CUDA personalizada y sin gathers de permutacion en runtime.
- No se documentan tool calling, function calling, capacidades de agente, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en cuantizacion: comparar el efecto de la cuantizacion lattice A_16 zero-calibration frente a variantes calibradas (QuadLPT, QuadSnake) sobre perplejidad y KL, usando WikiText-2 y CPython como referencias.
- Inferencia en entornos con memoria limitada: el checkpoint de 2,25 GiB cabe en GPUs de consumo (por ejemplo, RTX 4090) y permite servir Qwen2.5-3B con una huella de pesos un 2,55 veces menor que el modelo en BF16.
- Prototipado de pipelines de generacion de texto en ingles en CPU: al no requerir compilacion CUDA ni kernels personalizados, se puede cargar directamente con transformers en equipos sin GPU para pruebas de integracion.
- Generacion de codigo asistida en local: el 93,69 % de acuerdo top-1 en CPython indica que el modelo conserva capacidad util para completar y explicar codigo en un entorno de desarrollo sin conexion.
- Banco de pruebas de kernels PTX en Ampere sm_86: los microkernels companion del repositorio (<= 40 registros, 0 B de spill, 607,9-610,8 Gw/s, 96,0-96,5 % de STREAM Triad a 48,96-66,48 W sobre proyecciones 4096x11008) sirven para validar implementaciones de bajo nivel de la cuantizacion.
- Estudio de formatos de almacenamiento exacto de escalas: el uso de patrones IEEE-754 crudos para escalas de bloque es un caso practico para analizar perdidas de mantisa en conversiones a BF16.

## Benchmarks y rendimiento

| Metrica | SiliQuant 4.5 bpw | BF16 (Qwen2.5-3B) |
|---|---|---|
| WikiText-2 perplexity | 11,268631 | 10,970193 |
| WikiText-2 top-1 agreement | 89,3836 % | referencia |
| CPython perplexity | 3,217156 | 3,111936 |
| CPython top-1 agreement | 93,6888 % | referencia |
| KL CPython (A_16 axis) | 0,034327 | 0,038578 (variante axis-only) |
| KL CPython (E_8 + H_8) | 0,034327 | 0,036741 (variante E_8 + H_8) |

Compresion: 3,0922x sobre pesos cuantizados y 2,5529x total. Rendimiento de los microkernels PTX companion en Ampere sm_86: 607,9-610,8 Gw/s (96,0-96,5 % de STREAM Triad) con 48,96-66,48 W NVML en proyecciones 4096x11008, con <= 40 registros, 0 B de spill y 0 instrucciones LDL/STL.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,25 GiB solo para pesos; con overhead de activaciones y contexto, del orden de 3-4 GiB en BF16 para embeddings y lm_head mas buffers.
- GPU recomendadas: cualquier GPU con >= 4 GiB de VRAM para el checkpoint; el autor reporta microkernels optimizados para Ampere sm_86 (por ejemplo, RTX 3090/3080).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 3080 y tarjetas con >= 4 GiB; tambien en CPU.
- Opciones de despliegue: transformers con `from_pretrained` y `custom_code` (unico metodo documentado); no se documentan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles para el modelo completo; solo se publican cifras de microkernels PTX (607,9-610,8 Gw/s en proyecciones 4096x11008).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bits | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-ZeroCal-4.5bpw | 2,04B | no disponible | safetensors, 5,1744 bpw | Qwen Research | Hugging Face |
| Qwen2.5-3B (BF16) | 3B | no disponible | safetensors, 16 bpw | Qwen Research | Hugging Face |
| Variante A_16 axis-only (misma familia) | 2,04B | no disponible | safetensors, lattice A_16 | Qwen Research | Coleccion SiliQuant |
| Variante E_8 + H_8 (misma familia) | 2,04B | no disponible | safetensors, lattice E_8 + H_8 | Qwen Research | Coleccion SiliQuant |

Frente al modelo base BF16, esta version reduce el tamano de pesos 2,55 veces a cambio de 0,30 puntos de perplejidad en WikiText-2 y 0,11 en CPython. Frente a las variantes axis-only y E_8 + H_8 de la misma coleccion, mejora el KL en CPython un 11,02 % y un 6,57 % respectivamente, sin usar calibracion.

## Limitaciones y advertencias

- La licencia Qwen Research heredada restringe el uso comercial; es necesario revisar los terminos antes de cualquier despliegue en produccion.
- El autor indica explicitamente que el modelo es para evaluacion de investigacion y no para serving en produccion.
- La perplejidad en WikiText-2 empeora de 10,970193 (BF16) a 11,268631, con un 10,6 % de desacuerdo top-1; la degradacion puede ser mayor en tareas sensibles a outliers.
- Al ser zero-calibration, las capas con outliers extremos quedan por detras de variantes calibradas (QuadLPT, QuadSnake) en KL sobre WikiText-2.
- El idioma documentado es unicamente ingles; no hay informacion sobre otros idiomas.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- Requiere `custom_code` en transformers; no hay soporte documentado en motores de inferencia habituales como vLLM, llama.cpp u Ollama.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al tratarse de un modelo de 3B cuantizado, cabe esperar el comportamiento del base.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub: https://github.com/Moissanite-Labs/siliquant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
