# ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw es una copia cuantizada del modelo Qwen2.5-3B (3.000 millones de parametros nominales, arquitectura `qwen2` de tipo transformer decoder-only con `tie_word_embeddings=True`), publicada por el usuario ahrazzle (Moissanite Labs / Foundation-0). No es un modelo nuevo: es un checkpoint comprimido del base model de Alibaba Qwen, almacenado a una media efectiva de 5,2377 bits por peso (bpw) en lugar de 16, mediante una tecnica propietaria denominada SiliQuant (`siliquant-hf-v1`).

El interes de esta ficha no reside en la capacidad del modelo base, ampliamente conocida, sino en la tecnica de compresion: cuantizacion de 252 capas lineales sobre la red reticular entera A_16 con codigo corrector de errores Extended Hamming [16,11,4], rotacion Hadamard por bloques de 4 pesos (`Block-H4`) y reordenacion de columnas QuadLPT con ponderacion por raiz cuadrada (`load_power=0.5`). El resultado es un checkpoint de 2,27 GiB que mantiene una perplejidad en WikiText-2 de 11,1876 frente a 10,9702 del modelo en BF16 (92,17 % de acuerdo top-1), con calibracion sobre 6.144 tokens de validacion de WikiText-2.

Su relevancia actual es doble: por un lado, demuestra que es posible comprimir un modelo de 3B a ~5,2 bpw con perdida medible y acotada; por otro, introduce un formato de contenedor con verificacion de sindromes sin errores (0 errores en 173.408.256 bloques), lo que resulta relevante para pipelines de despliegue en entornos con memoria limitada. El autor lo restringe explicitamente a evaluacion en investigacion y a inferencia cuantizada via `transformers`, no a serving en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only `qwen2` (`tie_word_embeddings=True`), base Qwen/Qwen2.5-3B |
| Parametros totales | 2.050.689.684 (metadatos del Hub; modelo base etiquetado como 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | SiliQuant `siliquant-hf-v1`: red A_16 + Extended Hamming [16,11,4], Block-H4 Hadamard, QuadLPT sqrt; objetivo 4,5 bpw, efectivo 5,2377 bpw; embeddings, `lm_head`, RMSNorm y biases en bfloat16 |
| Idiomas soportados | Ingles (`language: en`) |
| Licencia | `qwen-research` (heredada de Qwen/Qwen2.5-3B, etiqueta `license: other`) |
| Formato de pesos | `safetensors` con `custom_code`; contenedor `siliquant-hf-v1` (qham11, qquot, qov_rowptr/qov_col/qov_val, scales_fp16_bits, colscale_fp32_bits) |

Datos adicionales del checkpoint: tamano del repo 2,4 GB; checkpoint 2,27 GiB (2.439.562.756 bytes); compresion 3,0548x sobre pesos cuantizados y 2,5298x total; grupo `g=128`; `use_colscale=True`; calibracion con 6.144 tokens disjuntos de validacion de WikiText-2; 658 descargas y 0 likes en el Hub.

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-3B, un transformer decoder-only de la familia Qwen2 con embeddings atados (`tie_word_embeddings=True`). Sobre ese checkpoint no se ha reentrenado nada: la publicacion es una cuantizacion post-entrenamiento (PTQ) de 252 capas lineales. Cada vector de 16 pesos cuantizados se codifica algebraicamente en la red A_16 = 2Z^16 + C_[16,11,4]: se almacenan 11 bits sistematicos por grupo mediante Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw) y las 5 coordenadas de paridad {0, 1, 2, 4, 8} se reconstruyen a partir del codigo. Los cocientes se empaquetan en `qquot` con `k_bits in {2, 3, 4}` y los desbordamientos se guardan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`).

Las innovaciones tecnicas declaradas por el autor son cuatro. Primero, la rotacion `Block-H4`: cada grupo de 4 pesos se mezcla con una Hadamard pequena antes del redondeo, de modo que un peso grande se reparte entre el bloque en lugar de concentrarse en una coordenada. Segundo, el equilibrado de columnas QuadLPT con ponderacion por raiz cuadrada (`load_power=0.5`), que aplana el ranking de magnitudes para que una columna extrema no domine la asignacion y los outliers se repartan entre los carriles Hadamard de 4 elementos. Tercero, el almacenamiento exacto de escalas como patrones de bits IEEE-754 en bruto (`scales_fp16_bits`, `colscale_fp32_bits`), evitando la truncacion silenciosa de la mantisa al convertir a BF16. Cuarto, el empaquetado SECDED sin errores: el autor reporta 0 errores de sindrome en 173.408.256 bloques. No se documenta en la informacion disponible ningun uso de RLHF, DPO ni datos de entrenamiento adicionales; la unica calibracion mencionada son los 6.144 tokens de WikiText-2.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-3B.
- Razonamiento, codigo y matematicas en la medida en que los soporta el modelo base (no se publican evaluaciones especificas de estas capacidades en la informacion disponible).
- Conversacional multi-turno (tag `conversational` en el Hub).
- Inferencia en CPU o CUDA con `from_pretrained` estandar, sin compilacion CUDA personalizada.
- Kernels PTX y AVX-512 incluidos como implementaciones de referencia.
- No se documenta soporte de tool calling, function calling, modo thinking, vision ni audio en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el metadato `language: en`.

## Casos de uso

- Evaluacion de investigacion en cuantizacion: el checkpoint sirve para reproducir y auditar el formato `siliquant-hf-v1`, comparando perplejidad y acuerdo top-1 frente al base en BF16 sobre WikiText-2 y CPython. Es el uso declarado por el autor.
- Despliegue en entornos con memoria muy limitada: con 2,27 GiB de checkpoint, cabe en GPU consumer de gama media y en CPU, permitiendo ejecutar un modelo de 3B donde un BF16 de ~6 GB no cabria.
- Prototipado de pipelines de generacion de texto en ingles: su integracion con `transformers` mediante `from_pretrained` permite sustituir el modelo base en scripts existentes sin reescribir el codigo de carga.
- Verificacion de integridad de artefactos en distribucion: el contenedor con comprobacion de sindromes Extended Hamming permite detectar corrupcion en la transferencia o el almacenamiento de pesos, algo util en espejos y CDN de modelos.
- Investigacion sobre rotaciones Hadamard y equilibrado de cargas por columnas: el checkpoint es un caso empirico concreto para medir el efecto de `Block-H4` y QuadLPT sqrt frente a variantes como `Block-H2` o el ordenamiento global.
- Benchmarking de kernels de referencia: los kernels PTX y AVX-512 incluidos permiten comparar implementaciones de decodificacion de la red A_16 con y sin fusion de los gathers de QuadLPT.
- Docencia y experimentacion sobre codigos correctores aplicados a pesos de redes neuronales: el formato expone de forma explicita la separacion entre bits sistematicos, bits de paridad y desbordamientos CSR.

## Benchmarks y rendimiento

| Metrica | SiliQuant 4.5 bpw | Qwen2.5-3B BF16 | Diferencia |
|---|---|---|---|
| Perplejidad WikiText-2 | 11,187559 | 10,970193 | +0,217366 |
| Acuerdo top-1 WikiText-2 | 92,1722 % | referencia | -7,8278 pp |
| Perplejidad CPython (held-out) | 3,171149 | 3,111936 | +0,059213 |
| Acuerdo top-1 CPython | 95,1076 % | referencia | -4,8924 pp |
| KL CPython | 0,019520 | referencia | -15,04 % frente a Block-H2 |
| KL CPython frente a ordenamiento global | 0,019520 | 0,021765 | -10,32 % |
| Errores de sindrome | 0 en 173.408.256 bloques | no aplica | no aplica |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 2,27 GiB (2.439.562.756 bytes); sumando activaciones y cache KV para contexto moderado, el consumo realista se situa en torno a 3-4 GB en GPU, aunque la informacion disponible no ofrece una medicion de pico de memoria.
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU con >= 4 GB de VRAM deberia poder cargarlo; el autor indica ejecucion en CPU o CUDA.
- Cabe en GPU consumer: si, por el tamano del checkpoint (2,27 GiB), en tarjetas de 4 GB o superiores; no se detalla compatibilidad con modelos concretos como RTX 4090.
- Opciones de despliegue: `transformers` con `from_pretrained` y `custom_code` (unico metodo documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el autor advierte explicitamente que no es para serving en produccion.
- Latencia y throughput: no disponibles. El autor senala que los kernels PTX y AVX-512 son implementaciones de referencia y que las permutaciones QuadLPT requieren gathers de indice en tiempo de ejecucion salvo que se usen kernels fusionados, lo que penaliza el rendimiento frente a una inferencia BF16 optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw | 2.050.689.684 (metadatos) | no disponible | 11,187559 | qwen-research | Hugging Face, 658 descargas |
| Qwen/Qwen2.5-3B (BF16, base) | 3B nominales | no disponible | 10,970193 | qwen-research | Hugging Face |
| Variante Block-H2 del mismo autor | no disponible | no disponible | no disponible | qwen-research | Coleccion SiliQuant en Hugging Face |

La comparativa se limita al modelo base y a las variantes de la propia coleccion SiliQuant, ya que la informacion proporcionada no incluye otros modelos cuantizados comparables (por ejemplo, de la familia GPTQ, AWQ o GGUF) con datos de perplejidad medidos en las mismas condiciones. El checkpoint cuantizado ocupa 2,27 GiB frente a los aproximadamente 6 GB de un BF16 de 3B, a cambio de una perdida de 0,217 en perplejidad WikiText-2 y de un 7,83 % menos de acuerdo top-1.

## Limitaciones y advertencias

- Licencia `qwen-research` heredada: restringe el uso comercial. Cualquier despliegue en produccion requiere revisar los terminos del modelo base Qwen2.5-3B antes de usarlo.
- El autor declara explicitamente que el modelo es para evaluacion en investigacion y no para serving en produccion.
- Perdida de calidad medible: +0,217 de perplejidad en WikiText-2 y 92,17 % de acuerdo top-1 frente a BF16; en CPython la degradacion es menor (95,11 % top-1), pero existe.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; al ser una cuantizacion de un modelo de 3B, el riesgo es el propio del base y puede incrementarse por el error de cuantizacion.
- Cobertura idiomatica limitada al ingles segun los metadatos; no hay datos sobre rendimiento en castellano.
- Longitud de contexto no disponible en la informacion proporcionada.
- Dependencia de `custom_code` y de kernels de referencia (PTX, AVX-512): el rendimiento puede ser pobre sin kernels fusionados, y las permutaciones QuadLPT exigen gathers en tiempo de ejecucion.
- Formato propietario `siliquant-hf-v1`: no es compatible con ecosistemas de inferencia habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- Riesgo de truncacion de escalas evitado por diseno (patrones IEEE-754 en bruto), pero cualquier reempaquetado o conversion externa del checkpoint podria romper esa garantia.
- El checkpoint tiene 0 likes y 658 descargas: es un artefacto de investigacion con poca validacion comunitaria independiente.
- Los datos de calibracion son solo 6.144 tokens de WikiText-2; no hay evidencia de generalizacion a dominios muy alejados del corpus de calibracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-BlockH4-QuadLPT-Sqrt-4.5bpw
- Coleccion SiliQuant: https://huggingface.co/collections/ahrazzle/siliquant-stratified-lattice-quantized-llms-6b060e6988afd65942cd7768
- Repositorio GitHub (formato, empaquetado y herramientas de verificacion): https://github.com/Moissanite-Labs/siliquant
- Modelo base Qwen/Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
