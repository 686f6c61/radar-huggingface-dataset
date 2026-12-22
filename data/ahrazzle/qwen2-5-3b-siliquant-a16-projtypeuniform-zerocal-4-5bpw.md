# ahrazzle/Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw

## Resumen

Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw es un checkpoint cuantizado de Qwen2.5-3B publicado por Moissanite Labs / Foundation-0 (usuario de Hugging Face `ahrazzle`). Se trata de una copia comprimida del modelo base Qwen2.5-3B (2.040.730.470 parametros segun los metadatos del Hub) almacenada a 5,1744 bits por peso de media, con un tamano de repositorio de 2,4 GB frente a los aproximadamente 6 GB del modelo en BF16. La cuantizacion se aplica sobre 252 capas lineales, cada una mapeada a la retícula entera de 16 dimensiones A_16 y codificada con un codigo Extended Hamming [16,11,4].

El modelo destaca por ser estrictamente zero-calibration: no utiliza ningun corpus de calibracion ni pasadas de activacion (0 tokens, 0 pasadas). El enrutado de la cuantizacion se decide por tipo de proyeccion, no por activaciones medidas. Las proyecciones `down_proj` se almacenan por ejes sin rotacion, mientras que `q`, `k`, `v`, `o`, `gate` y `up` reciben una rotacion Block-H4 antes del redondeo. El resultado es un checkpoint de investigacion reproducible, no pensado para servir en produccion, que hereda la licencia Qwen Research Licence del modelo base.

La relevancia practica es doble: por un lado, demuestra que es posible cuantizar a ~4,5 bpw efectivos sin datos de calibracion con una perdida moderada de calidad (PPL de WikiText-2 de 11,268631 frente a 10,970193 en BF16, con 89,3836 % de acuerdo top-1); por otro, reduce el peso en disco a 2,25 GiB, lo que acerca el modelo a GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B) |
| Parametros totales | 2.040.730.470 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Retícula A_16 con Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), cocientes empaquetados `qquot` (2-4 bits), desbordamientos en CSR disperso, escalas por bloque en IEEE-754 exacto; 5,1744 bpw efectivos en 252 capas |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | Qwen Research Licence (heredada de Qwen/Qwen2.5-3B) |
| Formato de pesos | safetensors, con `custom_code` en transformers |
| Tamano del checkpoint | 2,25 GiB (2.417.556.599 bytes) |
| Compresion | 3,0922x sobre pesos cuantizados; 2,5529x total |
| Calibracion | Ninguna: 0 tokens, 0 pasadas de activacion |

## Arquitectura y entrenamiento

El modelo no se ha entrenado desde cero: es una copia cuantizada de Qwen2.5-3B, un transformer decoder-only denso de la familia Qwen2.5. La innovacion reside en el esquema de compresion, no en la arquitectura de red. Cada vector de pesos cuantizado se mapea a la retícula A_16 = 2Z^16 + C_[16,11,4] y se codifica algebraicamente mediante bits sistematicos del codigo Extended Hamming [16,11,4] (`qham11`, 0,6875 bpw), que reconstruyen las 5 coordenadas de paridad {0, 1, 2, 4, 8}. Los cocientes restantes se empaquetan en el minimo numero de bytes (`qquot`, con `k_bits` en {2, 3, 4}) y los desbordamientos se almacenan en tuplas CSR dispersas (`qov_rowptr`, `qov_col`, `qov_val`). Las escalas de bloque se guardan como patrones de bits enteros IEEE-754 (`scales_fp16_bits`, `colscale_fp32_bits`) para evitar truncamientos silenciosos de mantisa al convertir a BF16.

El enrutado por tipo de proyeccion (`ProjTypeUniform`) asigna A_16 por ejes a `down_proj`, evitando que la mezcla Hadamard amplifique sus valores atipicos ya de por si severos, y aplica una rotacion Block-H4 a las proyecciones `q`, `k`, `v`, `o`, `gate` y `up`. La rotacion mezcla cada grupo de 4 pesos con una pequena transformada de Hadamard antes del redondeo, repartiendo un peso grande entre las coordenadas del bloque. No se usa ningun corpus de calibracion (`use_colscale=False`), lo que elimina la dependencia de un dataset pero deja el modelo por detras de variantes calibradas como QuadLPT y QuadSnake en KL sobre WikiText-2 en capas con valores atipicos extremos. El autor afirma que el esquema supera a `A_16` axis-only (-11,02 % de KL en CPython) y a `E_8 + H_8` (-6,57 %) sin calibracion.

## Capacidades

- Generacion de texto en ingles con el conocimiento y las capacidades heredadas de Qwen2.5-3B.
- Razonamiento y resolucion de problemas de complejidad media, limitados por el tamano de 3B parametros del modelo base.
- Generacion de codigo, con calidad medida en CPython (PPL 3,217156 frente a 3,111936 en BF16, 93,6888 % de acuerdo top-1).
- Inferencia en CPU o CUDA con `from_pretrained` estandar, sin compilacion CUDA personalizada.
- Cero permutaciones en tiempo de ejecucion (`0 permutation gathers`), lo que simplifica el kernel de inferencia.
- Capacidades de tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada para este checkpoint.

## Casos de uso

- Evaluacion de investigacion en cuantizacion: el checkpoint sirve para reproducir los resultados del paper tecnico de Moissanite Labs y comparar esquemas de retícula (A_16 con Extended Hamming frente a E_8 + H_8 o cuantizacion axis-only) sin necesidad de un corpus de calibracion.
- Inferencia en equipos con VRAM limitada: con 2,25 GiB de pesos, el modelo cabe en GPUs de consumo de 6-8 GB y permite ejecutar un modelo de 3B en portatiles o estaciones con GPU integrada.
- Prototipado de pipelines de generacion de texto en ingles: util para validar prompts, plantillas y flujos conversacionales antes de desplegar la version BF16 o un modelo mayor.
- Generacion asistida de codigo en entornos de desarrollo locales: la calidad en CPython (93,6888 % de acuerdo top-1) lo hace viable para autocompletado y generacion de fragmentos en estaciones sin GPU dedicada.
- Docencia y formacion en tecnicas de cuantizacion: el formato bit-packed con codigo corrector de errores y escalas IEEE-754 exactas es un caso de estudio concreto para explicar retículas, rotaciones Hadamard y empaquetado de pesos.
- Benchmarking de kernels PTX: el autor publica microkernels PTX para Ampere `sm_86` (<= 40 registros, 0 B de spill, 0 LDL/STL) que alcanzan 607,9-610,8 Gw/s (96,0-96,5 % de STREAM Triad) a 48,96-66,48 W NVML en proyecciones 4096x11008, utiles para medir rendimiento de kernels de cuantizacion.

## Benchmarks y rendimiento

| Metrica | Siliquant 4.5bpw | BF16 (Qwen2.5-3B) |
|---|---|---|
| WikiText-2 perplexity | 11,268631 | 10,970193 |
| WikiText-2 acuerdo top-1 | 89,3836 % | referencia |
| CPython perplexity | 3,217156 | 3,111936 |
| CPython acuerdo top-1 | 93,6888 % | referencia |
| KL CPython vs `A_16` axis-only | 0,034327 (-11,02 %) | no aplica |
| KL CPython vs `E_8 + H_8` | 0,036741 (-6,57 %) | no aplica |
| Rendimiento de microkernel PTX (Ampere sm_86) | 607,9-610,8 Gw/s (96,0-96,5 % STREAM Triad) | no disponible |
| Consumo NVML en proyecciones 4096x11008 | 48,96-66,48 W | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son las reportadas por el autor en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en cuantizacion 4,5 bpw, incluyendo pesos (2,25 GiB), cache KV y overhead de runtime; el modelo BF16 equivalente requeriria en torno a 6-7 GB.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precision cuantizada; el autor ha optimizado y medido microkernels PTX para Ampere `sm_86` (por ejemplo, RTX 30xx).
- Cabe en GPU de consumo: si, en tarjetas de 6-8 GB o superiores (RTX 3060, RTX 4060, RTX 4070, etc.). Tambien funciona en CPU.
- Opciones de despliegue: Hugging Face transformers con `from_pretrained` y `trust_remote_code=True` (requiere `custom_code`), en CPU o CUDA sin compilacion CUDA personalizada. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato bit-packed propio probablemente no sea compatible con esos motores sin adaptacion.
- Latencia y throughput: no disponibles para el modelo completo; solo se reportan cifras de microkernel PTX (607,9-610,8 Gw/s en proyecciones 4096x11008 sobre Ampere `sm_86`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw | 2,04B | no disponible | A_16 + Extended Hamming, 5,1744 bpw, 2,25 GiB | Qwen Research Licence | Hugging Face (`ahrazzle`) |
| Qwen/Qwen2.5-3B (BF16) | 3,09B (nominal) | no disponible en la informacion | BF16, ~6 GB | Qwen Research Licence | Hugging Face (`Qwen`) |
| Variantes calibradas QuadLPT / QuadSnake de Qwen2.5-3B | no disponible | no disponible | Cuantizacion calibrada | Qwen Research Licence (heredada) | Mencionadas por el autor, sin enlace directo |

El autor indica que las variantes calibradas QuadLPT y QuadSnake superan a este checkpoint en KL sobre WikiText-2 en capas con valores atipicos extremos, a cambio de requerir un corpus de calibracion. No se dispone de datos comparativos con otras familias de modelos de 3B (Llama 3.2 3B, Gemma 2 2B, Phi-3 mini) en la informacion proporcionada.

## Limitaciones y advertencias

- Es una iteracion de investigacion: el propio autor la describe como "research iteration" preservada para reproducibilidad, no destinada a servir en produccion.
- Perdida de calidad medible: la perplexity en WikiText-2 sube de 10,970193 (BF16) a 11,268631, con un 89,3836 % de acuerdo top-1; en CPython la PPL pasa de 3,111936 a 3,217156.
- Sin calibracion: al no usar corpus de calibracion, las capas con valores atipicos extremos quedan por detras de variantes calibradas en KL sobre WikiText-2.
- Idioma: la model card declara unicamente ingles (`en`); no hay datos de rendimiento en castellano ni en otros idiomas.
- Licencia: Qwen Research Licence heredada del modelo base; conviene revisar sus restricciones antes de cualquier uso comercial.
- Compatibilidad: el formato bit-packed y el `custom_code` implican que la carga requiere `trust_remote_code=True` en transformers y que los motores de inferencia habituales (vLLM, llama.cpp, Ollama, TGI) no estan soportados de forma nativa segun la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factualidad o alucinacion para este checkpoint; debe asumirse el comportamiento del modelo base Qwen2.5-3B, con el deterioro adicional propio de la cuantizacion.
- Longitud de contexto: no disponible en la informacion proporcionada; no debe asumirse la ventana del modelo base sin verificarla.
- Sin datos de sesgo: no se han publicado analisis de sesgos para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-Siliquant-A16-ProjTypeUniform-ZeroCal-4.5bpw
- Variante relacionada en Hugging Face: https://huggingface.co/ahrazzle/Qwen2.5-3B-A16-ProjTypeUniform-ZeroCal-4.5bpw-mlabs
- Coleccion del autor: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Repositorio de codigo (formato de cuantizacion, empaquetado y verificacion): https://github.com/Moissanite-Labs/quant
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Licencia Qwen Research: https://huggingface.co/Qwen/Qwen2.5-3B/blob/main/LICENSE
