# dschauhan08/Nanbeige4.3-3B-ACOER-GGUF

## Resumen
Nanbeige4.3-3B-ACOER-GGUF es el repositorio de cuantizaciones GGUF del modelo Nanbeige4.3-3B-ACOER, un ajuste de tipo razonamiento derivado del modelo base oficial Nanbeige/Nanbeige4.3-3B. El responsable de la cuantizacion y del post-entrenamiento es el usuario dschauhan08, que publica 25 variantes GGUF (mas una matriz de calibracion `imatrix`) para ejecutar el modelo en llama.cpp y entornos compatibles.

Se trata de un transformer con pesos atados y profundidad en bucle (looped transformer): 22 bloques fisicos aplicados dos veces por token, lo que da 44 capas logicas. El modelo fue post-entrenado en dos fases: un SFT inicial y una fase de RLVR con DAPO-ACOER (paso 70) ejecutada sobre 2 GPUs Tesla T4, centrada en razonamiento matematico con etiquetas think. Los pesos completos en metadatos suman 4.169.800.704 parametros y el vocabulario verificado tiene 166.144 tokens.

La relevancia practica reside en la metodologia de cuantizacion: al reutilizarse los mismos 22 bloques dos veces por token, el error de cuantizacion se compone entre bucles, por lo que el autor calibra una `imatrix` sobre tres dominios (WikiText-2, MATH-500 y codigo Python/JSON) y publica variantes de precision mixta que protegen tensores sensibles en `q8_0`. El autor reporta reducciones del 47,1 % en la mediana de longitud de las etiquetas think frente al GGUF oficial equivalente, con una precision global estadisticamente empatada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con pesos atados y profundidad en bucle (22 bloques fisicos x 2 bucles = 44 capas logicas) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 25 variantes GGUF: Q8_0, UD-Q6_K_XL, AUTO-6.50bpw, UD-Q4_K_XL, Q4_K_M-imat, IQ4_XS-imat, AUTO-4.50bpw, entre otras; incluye `imatrix.gguf` de 3 dominios |
| Idiomas soportados | ingles (segun `language: en` de la model card); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); los pesos completos del modelo base estan en safetensors BF16 en el repo `dschauhan08/Nanbeige4.3-3B-ACOER` |

## Arquitectura y entrenamiento
El modelo parte de `Nanbeige/Nanbeige4.3-3B`, un transformer con pesos atados entre embedding y cabeza de salida (vocabulario de 166.144 tokens verificado) que reutiliza los mismos 22 bloques fisicos en dos bucles por token (`num_loops = 2`), lo que da 44 capas logicas. Esta recurrencia multiplica la sensibilidad a errores de cuantizacion: cualquier degradacion numerica se aplica dos veces.

El post-entrenamiento se hizo en dos fases. La Fase 1 fue un SFT con `stage1_sft_8k.parquet` (4.102 filas); la Fase 2 aplico RLVR con DAPO-ACOER sobre 6.000 prompts (`stage2_rl_prompts.parquet`), en el paso 70, como LoRA rsLoRA entrenado en 2x Tesla T4. La cuantizacion emplea esquema `v4_vocab166144`, una `imatrix` calibrada con una mezcla equilibrada de WikiText-2 (`Salesforce/wikitext`), MATH-500 y codigo Python/JSON para no distorsionar los pesos de razonamiento matematico con calibracion solo en prosa. Las variantes `UD-*_XL` aplican precision mixta protegiendo en `q8_0` los tensores `token_embd.weight`, `output.weight`, `attn.v.weight`, `ffn_down.weight` y las proyecciones 2D de atencion y FFN en los bloques de entrada y salida (`blk.0`, `blk.1`, `blk.20`, `blk.21`), excluyendo explicitamente las RMSNorm 1D para evitar su corrupcion.

## Capacidades
- Generacion de texto conversacional con modo de razonamiento mediante etiquetas think.
- Razonamiento matematico reforzado por RLVR (AIME 2026, MATH-500 como dominios de evaluacion y calibracion).
- Generacion y concatenacion de codigo, con calibracion especifica en Python/JSON.
- Capacidad de razonamiento multi-paso dentro del bloque think, con longitud de pensamiento modulable.
- Soporte de cuantizacion con llama.cpp y endpoints compatibles en el Hub.
- Multilingue: no disponible en los datos (la model card declara unicamente `en`).
- Vision, audio y tool calling: no se documentan capacidades de este tipo en la informacion disponible.

## Casos de uso
- Inferencia local en equipos con 4-8 GiB de VRAM o incluso CPU: las variantes `Q4_K_M-imat` (2,52 GiB) e `IQ4_XS-imat` (2,35 GiB) permiten ejecutar un modelo de 4.169 millones de parametros con llama.cpp en portatiles y equipos sin GPU dedicada.
- Servicio de razonamiento matematico en produccion: el post-entrenamiento con DAPO-ACOER y la calibracion en MATH-500 lo orientan a resolver problemas de competicion; el autor reporta 17/20 en GPQA Diamond con la variante `UD-Q6_K_XL` usando un 51,3 % menos de tokens de pensamiento.
- Agente de programacion ligero: la calibracion sobre Python/JSON y las variantes `Q8_0` (4,13 GiB, KLD 0,00357, Top-1 96,67 %) permiten integrarlo en pipelines donde el volumen de codigo generado no justifica un modelo mayor.
- Banca de pruebas de cuantizacion para investigadores: el repositorio incluye `quant_manifest.json` y las 120 preguntas de evaluacion en JSONL, lo que permite reproducir de forma directa la comparativa de KLD y acuerdo Top-1 entre las 25 variantes.
- Despliegue en entornos con endpoints compatibles: el tag `endpoints_compatible` lo hace apto para servirse a traves de la infraestructura de inferencia del Hub.
- Evaluacion de arquitecturas con profundidad en bucle: el modelo sirve de caso de estudio sobre el impacto de la cuantizacion en transformers recurrentes y de la proteccion selectiva de tensores en `q8_0`.
- Distribucion en dispositivos perifericos: la variante `AUTO-4.50bpw` (2,19 GiB) es la recomendada por el autor para entornos con menos de 2,2 GiB de presupuesto de memoria.

## Benchmarks y rendimiento
El autor publica una comparativa emparejada de 120 preguntas (`n=120`) de su variante insignia `UD-Q6_K_XL` frente al GGUF oficial equivalente `Nanbeige4.3-3B-Q6_K_XL-7.25bpw.gguf` (3,52 GiB), ambos con el bucle nativo de 2 iteraciones.

| Metrica | `UD-Q6_K_XL` (ACOER) | Oficial `Q6_K_XL` | Diferencia |
|---|---|---|---|
| Longitud mediana de la etiqueta think | 4.200 tokens | 7.944 tokens | -47,1 % |
| Longitud media de la etiqueta think | 9.194 tokens | 12.477 tokens | -26,3 % |
| Perplejidad WikiText-2 | 27,78 | 31,18 | -3,40 |
| Precision por 1.000 tokens de pensamiento | 6,34 | 5,01 | 1,27x |
| GPQA Diamond | 17/20 | 16/20 | +1 (51,3 % menos tokens de pensamiento) |
| Aciertos globales (120 preguntas) | 70/120 (58,33 %) | 75/120 (62,50 %) | McNemar p = 0,442 (empate estadistico) |

Tabla de calidad de cuantizacion publicada por el autor (KLD respecto a F16 y acuerdo Top-1):

| Variante | Tamano | BPW | KLD medio | Acuerdo Top-1 |
|---|---|---|---|---|
| Q8_0 | 4,13 GiB | 8,50 | 0,00357 | 96,67 % |
| UD-Q6_K_XL | 3,77 GiB | 7,76 | 0,00679 | 95,75 % |
| AUTO-6.50bpw | 3,16 GiB | 6,50 | 0,02504 | 90,52 % |
| UD-Q4_K_XL | 3,18 GiB | 6,54 | 0,02538 | 91,44 % |
| Q4_K_M-imat | 2,52 GiB | 5,19 | 0,05894 | 86,28 % |
| IQ4_XS-imat | 2,35 GiB | 4,84 | 0,06622 | 88,63 % |
| AUTO-4.50bpw | 2,19 GiB | 4,50 | 0,08461 | 85,56 % |

No se han publicado resultados de benchmarks de referencia externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: entre 1,43 GiB (variante `PTQ1_0`, no utilizable) y 4,13 GiB (`Q8_0`); rango recomendado de 2,19 GiB (`AUTO-4.50bpw`) a 3,77 GiB (`UD-Q6_K_XL`), mas el margen de la ventana de contexto en KV cache.
- GPU recomendadas: el autor menciona 2x Tesla T4 para el entrenamiento; para inferencia no se especifican modelos, pero el tamano permite ejecucion en GPU consumer de 8 GiB o superior (RTX 3060 Ti, 4060 Ti, 4070) y en T4/A10/L4 de servidor.
- Cabe en GPU consumer: si, en cualquier GPU con 6-8 GiB o mas para las variantes de 2,2-3,2 GiB; las variantes Q8_0 y UD-Q6_K_XL encajan en 8 GiB con contexto moderado.
- Opciones de despliegue: llama.cpp y derivados compatibles con GGUF; los tags indican compatibilidad con endpoints del Hub. No se mencionan vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles numericamente; el autor reporta la reduccion de tokens de pensamiento como proxy de menor coste de generacion, con 1,27x de precision por cada 1.000 tokens de pensamiento frente al GGUF oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fichero / cuantizacion | Rendimiento documentado | Licencia |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-ACOER `UD-Q6_K_XL` | 4.169.800.704 | no disponible | 3,77 GiB, 7,76 BPW | 70/120 (58,33 %), PPL WikiText-2 27,78, GPQA Diamond 17/20 | Apache 2.0 |
| Nanbeige4.3-3B GGUF oficial (`Q6_K_XL-7.25bpw`) | mismo modelo base | no disponible | 3,52 GiB, 7,25 BPW | 75/120 (62,50 %), PPL WikiText-2 31,18, GPQA Diamond 16/20 | Apache 2.0 (licencia del modelo base) |
| `dschauhan08/Nanbeige4.3-3B-ACOER` (BF16) | 4.169.800.704 | no disponible | safetensors BF16, paso 70 | evaluacion en AIME 2026 disponible en el repositorio de trazas | Apache 2.0 |

No se dispone de datos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modo de razonamiento con etiquetas think amplia la longitud generada, lo que incrementa coste y superficie de error.
- Sesgos conocidos: no disponibles; el repositorio solo declara ingles como idioma, por lo que el rendimiento en otros idiomas no esta verificado.
- Limitaciones de contexto: no se documenta la longitud de contexto del modelo; la memoria KV y el rendimiento en prompts largos no son datos disponibles.
- Advertencia de cuantizacion: al ser un looped transformer con dos pasadas por token, las cuantizaciones naive degradan mas. El autor desaconseja explicitamente `TQ2_0` (1,54 GiB) y `PTQ1_0` (1,43 GiB), que colapsan (PPL ~1e9, Top-1 0 %); `AUTO-2.75bpw` tambien se degrada (PPL 47,97, Top-1 55,75 %).
- Licencia Apache 2.0, que permite uso comercial; debe verificarse la licencia y tarjeta del modelo base `Nanbeige/Nanbeige4.3-3B` antes de produccion, ya que el post-entrenamiento y la cuantizacion heredan sus condiciones.
- El post-entrenamiento se realizo en 2x Tesla T4, con 4.102 filas de SFT y 6.000 prompts de RL, un volumen modesto: la mejora reportada no ha sido contrastada de forma independiente.
- Las diferencias frente al GGUF oficial son estadisticamente no significativas en la evaluacion global de 120 preguntas (p = 0,442); la ventaja es en eficiencia de tokens de pensamiento, no en precision bruta.
- El repositorio ocupa 93,9 GB por la suma de 25 cuantizaciones; no es necesario descargar el conjunto completo.
- El tag `imatrix` y las variantes `UD` dependen del esquema `v4_vocab166144`: no mezclar ficheros de distintas variantes en un mismo despliegue.

## Enlaces
- GGUF (este repositorio): https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER-GGUF
- Pesos fusionados BF16 y codigo de modelado: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-ACOER
- Checkpoints LoRA y logs de entrenamiento: https://huggingface.co/dschauhan08/Nanbeige4.3-3B-Compressed-ACOER-LoRA
- Dataset de entrenamiento (`nanbeige4.3-3b-frontier-curated-8k`): https://huggingface.co/datasets/dschauhan08/nanbeige4.3-3b-frontier-curated-8k
- Trazas de evaluacion FP16 (AIME 2026, etapa 70): https://huggingface.co/datasets/dschauhan08/nanbeige4.3-3b-acoer-eval-results
- Modelo base oficial: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF oficial emparejado (`maternion/Nanbeige4.3-3B-GGUF`): https://huggingface.co/maternion/Nanbeige4.3-3B-GGUF
- WikiText-2 (dataset de calibracion): https://huggingface.co/datasets/Salesforce/wikitext
