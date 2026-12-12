# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX

## Resumen

Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX es una cuantizacion mixta en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario Jakevin. Se trata de un modelo de arquitectura MoE (mixture of experts) derivado del modelo base Jakevin/Qwen4-35B-A3B-uncensored-MLX, al que se le ha aplicado una ablacion L20 con alpha=1.5 para reducir los rechazos de seguridad (abliterated/uncensored). El objetivo declarado por el autor es ofrecer una version optimizada en ancho de banda para ejecucion en Apple Silicon mediante la libreria mlx-lm.

La relevancia de esta ficha radica en su receta de cuantizacion mixta denominada Speed-D3, que asigna distintos niveles de bits a diferentes componentes del modelo (expertos enrutados a 4 bits, proyecciones de atencion y lm_head a 6 bits, embeddings y conexiones hiperbolicas a 8 bits) para equilibrar tamano en disco y calidad. El repositorio ocupa 29,6 GB y declara 55.518.002.048 parametros totales en safetensors, aunque el nombre comercial indica 35B-A3B (35 mil millones totales, 3 mil millones activos), una discrepancia que conviene tener en cuenta.

El modelo esta pensado exclusivamente para investigacion (research use only, segun el autor) y solo declara soporte para ingles y chino. Su licencia es Apache-2.0, heredada del modelo Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion QSA y capas Gated DeltaNet; formato MLX |
| Parametros totales | 55.518.002.048 (segun safetensors); nombre comercial 35B-A3B |
| Parametros activos | 3B (segun nomenclatura A3B del autor) |
| Longitud de contexto | no disponible (se menciona verificacion de decodificacion con presupuesto QSA > 2048 tokens) |
| Tipos de cuantizacion | Mixta: expertos enrutados 4-bit (gs64 affine), proyecciones QSA y lm_head 6-bit, embeddings y conexiones hiperbolicas 8-bit, tabla PLE n-gram de 20B a 3-bit, routers/norms/conv1d en BF16/F32 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE con componentes especificos: capas Gated DeltaNet (con proyecciones in_proj_qkv, in_proj_z, in_proj_a/b y out_proj), atencion QSA (q/k/v/o_proj) con un indexador propio, conexiones hiperbolicas (hc_*) y una tabla PLE (probabilistic lookup embedding) n-gram de 20B parametros. La cuantizacion Speed-D3 aplica precision mixta: los expertos enrutados y compartidos van a 4 bits, mientras que las proyecciones de atencion y lm_head suben a 6 bits y los embeddings a 8 bits, con routers y normas en BF16/F32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica transformacion documentada es la ablacion L20 con alpha=1.5 aplicada sobre el modelo base para reducir rechazos de seguridad, con un resultado declarado de 0/32 rechazos en una prueba de 32 prompts con thinking desactivado y decodificacion greedy. No se menciona decodificacion especulativa ni otras innovaciones de inferencia mas alla de la propia receta de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento de multiples pasos (multi-step reasoning) segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona pruebas con thinking desactivado, lo que implica que el modelo base dispone de etiquetas think.
- Capacidades de vision: esta variante concreta es solo texto (text-only, sin torre de vision ni MTP); el autor ofrece variantes VL separadas.
- Capacidades multilingues limitadas a en y zh.
- Comportamiento sin rechazos (uncensored) tras la ablacion.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como responde un MoE abliterated frente a prompts que un modelo alineado rechazaria, comparando contra la referencia Q8_0 del mismo autor.
- Generacion de texto en local sobre Apple Silicon: con 29,6 GB en disco y 30,61 GB de memoria pico MLX, encaja en Macs con 32 GB o mas de memoria unificada, lo que permite prototipado sin GPU dedicada.
- Evaluacion de tecnicas de cuantizacion mixta: la receta Speed-D3 (4/6/8 bits por componente) sirve como caso de estudio para medir el impacto de la precision por capa en perplejidad y KL frente a la referencia.
- Chat conversacional bilingue en/zh: util para prototipos de asistentes en entornos controlados donde el contenido sin filtros sea un requisito de investigacion.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir corpus en ingles y chino para tareas de destilacion o aumento de datos, con la advertencia de revisar el contenido generado.
- Despliegue en pipelines de mlx-lm: integrable en scripts Python que usen la libreria mlx-lm para inferencia por lotes o servicios ligeros en macOS.

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M4 Pro con mlx-lm estandar, sobre WikiText-2 (chunks 0-19, c=512, 5.100 tokens evaluados) frente a la referencia GGUF Q8_0 abliterated (ppl_ref=7,2751):

| Metrica | Valor |
|---|---|
| Tamano en disco | 29,610 GB (29.609.639.624 bytes) |
| Bytes activos por token | 2.555,7 MB |
| Memoria pico MLX | 30,61 GB |
| Tiempo de primera carga | 8,46 s |
| Perplejidad (PPL) | 7,5229 |
| KL medio vs referencia | 0,101258 |
| Coincidencia top-1 | 86,39% |
| Prefill (512 tokens) | 656,11 tok/s |
| Decodificacion (128 tokens) | 43,75 tok/s |
| Prueba de contexto largo | Superada (decodificacion QSA > 2048 verificada) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 30,61 GB de memoria pico MLX y 29,6 GB en disco; requiere un Mac con al menos 32 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de gama alta (M4 Pro medido por el autor); no aplica a GPU NVIDIA/AMD porque el formato es MLX.
- Cabe en GPU consumer: no en el sentido tradicional; en Apple Silicon, si en equipos con 32 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm (libreria declarada); el autor ofrece variantes GGUF para llama.cpp y variantes v2 con runner propio run_speed_d3_v2.py.
- Latencia y throughput medidos: 656,11 tok/s en prefill y 43,75 tok/s en decodificacion sobre M4 Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Throughput | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (Speed-D3 Balanced MLX) | 55,5B totales / 3B activos | no disponible | 7,5229 | 43,75 tok/s decode | Apache-2.0 | MLX safetensors |
| Qwen4-35B-A3B-uncensored-SpeedD3-GGUF | mismo base | no disponible | 7,79 | 55,6 tok/s | Apache-2.0 | GGUF |
| Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX | mismo base | no disponible | 7,58 | 50,0 tok/s | Apache-2.0 | MLX |
| Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX | mismo base + vision | no disponible | 7,79 | 47,0 tok/s | Apache-2.0 | MLX |

## Limitaciones y advertencias

- Modelo abliterated/uncensored: la ablacion L20 alpha=1.5 elimina rechazos de seguridad, lo que implica riesgo de generar contenido danino; el autor lo restringe a uso de investigacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; la perplejidad de 7,52 no garantiza correccion factual.
- Cobertura idiomatica limitada: solo en y zh; el rendimiento en castellano no esta evaluado.
- Discrepancia de parametros: el nombre comercial indica 35B-A3B pero safetensors declara 55,5B totales; conviene verificar la configuracion antes de planificar recursos.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA/AMD; para otros entornos hay que usar las variantes GGUF del mismo autor.
- Sin torre de vision ni MTP en esta variante: el autor remite a variantes VL o v2 para esas capacidades.
- Licencia Apache-2.0 permite uso comercial, pero el caracter uncensored puede incumplir politicas de plataformas o legislacion segun jurisdiccion.
- Datos de rendimiento proceden de una unica maquina (M4 Pro) y un unico conjunto de evaluacion (WikiText-2); no hay validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-MLX
- Modelo base: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-MLX
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante VL: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Variante GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante GGUF v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- Variante GGUF v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- Variante GGUF 12 GB: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- Variante MLX v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- Variante MLX VL Fast uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX VL Balanced original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX VL Fast original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Referencia GGUF Q8_0: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Coleccion de la familia: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
