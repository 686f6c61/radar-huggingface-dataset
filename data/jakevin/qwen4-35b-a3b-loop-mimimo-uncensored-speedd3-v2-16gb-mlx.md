# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX

## Resumen

`Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX` es un checkpoint cuantizado en formato MLX de un modelo derivado de la familia Qwen4 (arquitectura MoE con 35B de parametros totales y 3B activos, segun la nomenclatura del identificador), publicado por el usuario Jakevin. Se trata de un ajuste sobre `Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16` que aplica dos tecnicas combinadas: un bucle de capas "Expert-Tied" (las capas L16 a L23 se ejecutan dos veces compartiendo los expertos enrutados congelados) y una variante "uncensored" obtenida mediante abliteracion con una compuerta ortogonal sobre la capa L19.

El checkpoint esta empaquetado con el esquema Speed-D3 v2 en MLX, que mezcla cuantizacion de 4, 3 y 2 bits con rotacion Hadamard por bloques de 128 (Block-128 RHT) para caber en un presupuesto de 16 GB de memoria unificada en Apple Silicon. La segunda pasada del bucle mantiene copias independientes en BF16 de router, experto compartido, compuerta, GDN/QSA, Hyper-Connections y RMSNorms, mientras que los expertos enrutados compartidos permanecen en 2 bits.

Su relevancia actual es acotada: el modelo tiene 0 descargas y 0 likes en Hugging Face, no dispone de model card completa con datos de entrenamiento ni de evaluaciones estandar, y el propio autor publica mediciones en Apple Silicon M4 Pro de 64 GB. Es un artefacto experimental interesante para quienes investigan tecnicas de bucle de capas, cuantizacion agresiva en MLX y edicion de comportamiento por abliteracion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de capas Expert-Tied (L16..23, 8 capas reejecutadas), GDN/QSA y Hyper-Connections |
| Parametros totales | 35B segun nomenclatura del identificador (recuento no verificado) |
| Parametros activos | 3B segun nomenclatura del identificador (recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla de 4, 3 y 2 bits con Block-128 Hadamard RHT en L10..29; adaptador de segunda pasada en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |
| Tamano del repositorio | 16.1 GB (tronco cuantizado 15.41 GB + adaptador 713.48 MB + compuerta 337 KB) |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo parte de un Qwen4 MoE de 35B totales y 3B activos y le anade un mecanismo de bucle: las capas L16 a L23 se recorren en dos pasadas (option B). La primera pasada usa los pesos cuantizados del tronco; la segunda reutiliza los expertos enrutados (`switch_mlp`) congelados en 2 bits con rotacion Hadamard, pero ejecuta copias independientes en BF16 de todos los demas modulos (router, experto compartido, compuerta, GDN/QSA, Hyper-Connections y RMSNorms), almacenadas en `mimimo_optB_mlx_bf16.safetensors`. El tronco aplica la rotacion Hadamard por bloques de 128 sobre las capas L10 a L29 para reducir el error de la cuantizacion de 2 bits.

La variante "uncensored" se implementa con `abliteration_gate_bf16.safetensors`, una compuerta de 337 KB que realiza una proyeccion ortogonal residual multi-flujo de 8K activada en la capa L19. El autor no documenta datos de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO o fine-tuning supervisado posterior al modelo base. Tampoco se describe el proceso exacto de abliteracion ni sus hiperparametros.

## Capacidades

- Generacion de texto autoregresiva sobre arquitectura MoE con 3B de parametros activos.
- Razonamiento de tipo "thinking" no confirmado: la model card no menciona etiquetas think ni modo de razonamiento explicito.
- Capacidad multilingue no documentada; los idiomas de la ficha de Hugging Face figuran como no disponibles.
- Soporte de tool calling y function calling no documentado.
- Soporte de agentes y razonamiento multi-paso no documentado.
- Vision y audio no disponibles.
- Comportamiento "uncensored": en la evaluacion Refusal-32 (`tune_harmful.jsonl`) el autor reporta 5 de 32 rechazos (15.62 %), frente a lo que seria un modelo alineado estandar.

## Casos de uso

- Investigacion sobre bucle de capas (looped LLMs): el checkpoint permite medir el efecto de reejecutar L16..23 compartiendo expertos sobre perplejidad y accuracy, con dos variantes comparables (`stock_t1` y `optB` con T=2) y metricas publicadas por el propio autor.
- Estudio de cuantizacion agresiva en MLX: al mezclar 4/3/2 bits con rotacion Hadamard por bloques de 128, sirve como caso de analisis de degradacion por capa comparando el tronco cuantizado con el adaptador BF16 de segunda pasada.
- Analisis de tecnicas de abliteracion: la compuerta ortogonal en L19 es un objeto de estudio concreto; se puede medir su impacto en refusal rate y en calidad (perplejidad, MMLU-STEM, ARC-C) frente a variantes sin compuerta.
- Experimentacion local en Apple Silicon: con un presupuesto de 16 GB el modelo corre en un Mac con 64 GB de memoria unificada; util para prototipos personales de generacion de texto y pruebas de latencia con MLX.
- Evaluacion de despliegue con streaming de tablas grandes: el script `ple_stream.py` implementa streaming BF16 de la tabla PLE con 0 RAM, lo que resulta relevante para patrones de carga de modelos MoE de gran tamano en memoria limitada.
- Pruebas de seguridad y red-teaming controlado: el refusal rate medido (5/32) lo hace apropiado para estudios internos de comportamiento de modelos desalineados, siempre con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

El autor publica mediciones en Apple Silicon M4 Pro con 64 GB de memoria unificada.

| Modelo | WT-2 20c PPL | MMLU-STEM-200 | ARC-C-200 | Prefill | Decode |
|---|---|---|---|---|---|
| Speed-D3 v2 (`stock_t1`) | 8.7787 | 70.50 % (141/200) | 87.00 % (174/200) | 503.9 tok/s | 43.75 tok/s |
| Uncensored Speed-D3 v2 16GB MLX (`optB`, T=2) | 7.7377 | 69.00 % (138/200) | 91.50 % (183/200) | 422.7 tok/s | 33.36 tok/s |

- Refusal-32 (`tune_harmful.jsonl`): 5/32 (15.62 %).

No se han publicado resultados de benchmarks estandar adicionales (MMLU completo, HumanEval, GSM8K) en la informacion disponible. Las mediciones anteriores corresponden a subconjuntos reducidos de 200 muestras y a una unica configuracion de hardware.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 16 GB para el tronco cuantizado (repo de 16.1 GB); requiere ademas la tabla PLE BF16 `Qwen4-35B-A3B-BF16-PLE` en streaming con 0 RAM via `ple_stream.py`.
- GPU recomendadas: Apple Silicon con al menos 64 GB de memoria unificada para las mediciones publicadas (M4 Pro 64 GB). No hay datos para GPU NVIDIA/AMD; el formato MLX es especifico de Apple Silicon.
- Cabe en GPU de consumo: en el ecosistema Apple, si, en Mac con memoria unificada de 16 GB o superior en teoria, aunque el autor solo documenta 64 GB. En GPU NVIDIA de consumo no se ha verificado.
- Opciones de despliegue: runtime MLX standalone incluido (`mimimo_full_mlx.py`, `load_v2.py`, `ple_stream.py`, `abliteration_gate.py`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos estan en safetensors MLX y no en GGUF.
- Latencia y throughput: prefill 422.7 tok/s y decode 33.36 tok/s en M4 Pro 64 GB para la variante optB T=2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Uncensored Speed-D3 v2 16GB MLX) | 35B totales / 3B activos (no verificado) | no disponible | MMLU-STEM-200 69.00 %, ARC-C-200 91.50 %, PPL WT-2 7.7377 | Apache 2.0 | Hugging Face, 0 descargas |
| Speed-D3 v2 (`stock_t1`, referenciado en la model card) | 35B totales / 3B activos (no verificado) | no disponible | MMLU-STEM-200 70.50 %, ARC-C-200 87.00 %, PPL WT-2 8.7787 | no disponible | no disponible como repo independiente |
| `Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16` (modelo base) | 35B totales / 3B activos (no verificado) | no disponible | no disponible | no disponible | Hugging Face (referenciado como base) |

No se dispone de datos para comparar con alternativas de la misma categoria (por ejemplo, otros MoE de 35B/3B activos o modelos MLX de 16 GB) en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor. El proceso de abliteracion puede alterar la calibracion y el comportamiento en dominios sensibles.
- Riesgo de alucinacion: no evaluado especificamente; la perplejidad WT-2 (7.7377) es reducida frente a la variante stock (8.7787), pero se trata de una metrica interna del autor.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Estado de alineacion: el modelo es "uncensored" con un refusal rate medido del 15.62 % en un conjunto de 32 prompts; puede generar contenido que otros modelos rechazan. Su uso en produccion exige filtros de salida adicionales.
- Restricciones de licencia: Apache 2.0 declarada, pero el modelo base y el origen de los datos no estan documentados; verificar la cadena de licencias antes de uso comercial.
- Dependencias de ejecucion: requiere la tabla PLE BF16 streaming (`Qwen4-35B-A3B-BF16-PLE`) y los scripts MLX incluidos; sin ellos el modelo no funciona.
- Compatibilidad: exclusivo de MLX/Apple Silicon; no hay GGUF ni soporte para vLLM, llama.cpp u Ollama.
- Madurez: 0 descargas, 0 likes, creado y actualizado el 2026-12-25; sin verificacion externa ni evaluaciones independientes.
- Recuento de parametros no verificado: el tamano 35B/3B proviene del identificador, no de una inspeccion de tensores.

## Enlaces

- Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Tabla PLE BF16 referenciada: `Qwen4-35B-A3B-BF16-PLE` (sin URL directa en la informacion disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
