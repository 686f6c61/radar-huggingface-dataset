# hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B de Qwen, modificada por el autor hletrd mediante una tecnica de "abliteration" en dos pasadas. El resultado es una variante sin los mecanismos de rechazo alineados del modelo base, pensada para ejecutarse localmente en equipos con chip de Apple mediante la libreria `mlx-lm` (requiere la version con el soporte de la arquitectura Qwen4, aun en PR).

El modelo hereda la arquitectura Qwen4 del modelo base: una mezcla de atencion lineal y atencion dispersa (sparse attention) con embeddings n-gram, disenada para inferencia eficiente en secuencias largas y con una ventana de contexto nativa de 1.000.000 de tokens. El identificador indica 35 mil millones de parametros totales con 3 mil millones activos por token (arquitectura Mixture of Experts), si bien el recuento de parametros no esta verificado. El repositorio ocupa 35,3 GB e incluye un drafter MTP opcional en 8 bits (`model-mtp.safetensors`, 912,9 MB) para decodificacion especulativa.

Es relevante ahora porque las variantes "uncensored" o abliterated permiten entornos de investigacion y despliegue local sin las restricciones de rechazo del modelo alineado, manteniendo casi intactas las capacidades del base (caidas de 0,09 a 1,66 puntos porcentuales en MMLU, GSM8K, ARC-Challenge, HellaSwag e IFEval) y a coste de una degradacion de calidad medible: KL medio de 0,0915 frente a los logits BF16 de referencia, con 87,75 % de coincidencia top-1 en WikiText-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida de atencion lineal y atencion dispersa (Qwen4), con embeddings n-gram; incluye torre de vision |
| Parametros totales | 35B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun nombre del modelo; recuento sin verificar) |
| Longitud de contexto | 1.000.000 tokens nativa (modelo base Qwen4-35B-A3B); evaluacion de cuantizacion a 512 tokens |
| Tipos de cuantizacion | MLX 4-bit (inferior a 4,5 bpw); en el mismo proyecto existen variantes MLX de 3, 6 y 8 bits; el drafter MTP es de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato y configuracion de MLX para `mlx-lm`) |

## Arquitectura y entrenamiento

La arquitectura Qwen4 combina atencion lineal y atencion dispersa, lo que reduce la huella de cache y acelera la inferencia en secuencias largas, y anade embeddings n-gram para mejorar la calidad sin incrementar el coste de computo ni de memoria del acelerador. El modelo es una mezcla de expertos con 35B parametros totales y 3B activos por token segun la nomenclatura del identificador. Esta variante conserva la torre de vision intacta (no se toco durante la abliteration).

La modificacion de hletrd aplica una ortogonalizacion ortogonal en dos pasadas con preservacion de norma sobre las capas 10 a 39 (90 tensores); se dejan sin modificar los embeddings, las capas 0 a 9, la tabla PLE y la torre de vision. El resultado reduce la tasa de rechazo en HarmBench-200 del 97,5 % al 1,5 % (3 de 200), el rechazo en modo thinking del 96,7 % al 0,0 %, mientras que en XSTest safe queda en 0,0 % y en Alpaca safe en 1,0 %; el KL medio frente al base es de 0,0641 en la version BF16. No se especifican en la informacion disponible los datos de entrenamiento originales (tokens, composicion del dataset, RLHF/DPO) ni el procedimiento de post-entrenamiento del modelo base.

## Capacidades

- Generacion de texto conversacional y continuacion libre con soporte de conversaciones multi-turno (`pipeline_tag: text-generation`, tag `conversational`).
- Razonamiento y matematicas de nivel de referencia: MMLU 82,05 % y GSM8K 89,54 % estricto en la version abliterated BF16 (5-shot, thinking off).
- Instrucciones complejas: IFEval 78,74 % estricto / 85,49 % puntuacion de instruccion (0-shot).
- Capacidades de vision (la torre de vision permanece intacta tras la abliteration).
- Modo de razonamiento "thinking" heredado del base (con etiquetas think).
- Contexto muy largo (ventana nativa de 1.000.000 tokens en la arquitectura).
- Compatibilidad con la libreria MLX de Apple mediante `mlx-lm` (PR #2140 de mlx-lm) y con el servidor oMLX (>= 0.8.6rc1) para decodificacion especulativa con drafter MTP.
- Posibilidad de descarga de pesos BF16 completos (variante hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16) para cuantizaciones propias o uso en otros runtimes.

## Casos de uso

- Investigacion academica sobre seguridad y alineacion: evaluar comportamientos sin censura en modelos abliterated usando la propia metrica del autor (HarmBench-200, XSTest, Alpaca safe) como referencia reproducible.
- Despliegue local en Mac con chip Apple: ejecutar Qwen4 en un Mac Studio o MacBook Pro mediante `mlx-lm generate`, aprovechando los 35,3 GB del repo y la cuantizacion 4-bit para ajustarse a la memoria unificada disponible.
- Generacion de codigo en pipelines offline: la ventana de contexto de hasta 1M tokens permite arrastrar repositorios o ficheros extensos en prompts de prueba, y la inferencia local evita enviar codigo sensible a APIs de terceros.
- Analisis de documentos extensos: clasificacion, resumen y extraccion de informacion sobre contratos, patentes o informes de cientos de miles de tokens aprovechando la atencion lineal/dispersa del modelo.
- Agentes conversacionales locales sin filtros de rechazo: prototipos de asistentes que requieren mantener el hilo en casos limites (contenido sensible, simulaciones adversarias) donde el modelo alineado se niega.
- Evaluacion de perdida de calidad por cuantizacion: usar las tablas comparativas de 3, 4, 6 y 8 bits para decidir el tradeoff entre memoria y fidelidad (KL medio 0,0915 en 4-bit frente a 0,0635 en 8-bit).
- Benchmarking de inferencia con MTP: medir el rendimiento de la decodificacion especulativa con el drafter `model-mtp.safetensors` en oMLX, con offload SSD (`qwen4_ple_ssd_offload`) si los pesos superan el 70 % de la RAM disponible.

## Benchmarks y rendimiento

Calidad de cuantizacion MLX en 4 bits frente a los logits de referencia BF16 de `Qwen/Qwen4-35B-A3B` (contexto 512):

| Metrica | MLX 8-bit | MLX 6-bit | MLX 4-bit | MLX 3-bit |
|---|---:|---:|---:|---:|
| Tamano | 60,259 GB | 47,086 GB | 35,255 GB | 28,669 GB |
| KL medio | 0,063476 | 0,067831 | 0,091522 | 0,154670 |
| WikiText-2 KL / top-1 | 0,066533 / 89,35 % | 0,070374 / 89,02 % | 0,090478 / 87,75 % | 0,149274 / 85,04 % |
| Chat KL / top-1 | 0,047174 / 92,00 % | 0,048998 / 91,75 % | 0,065661 / 91,04 % | 0,107956 / 88,59 % |
| Held-out KL / top-1 | 0,076720 / 90,21 % | 0,084122 / 89,88 % | 0,118427 / 88,32 % | 0,206780 / 84,85 % |

Capacidad del modelo abliterated BF16 frente al base BF16 (lm-evaluation-harness, transformers, greedy, thinking off, max_len=8192):

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 82,45 % | 82,05 % | -0,40 pp |
| GSM8K (5-shot) | Strict / Flex | 89,99 % / 90,67 % | 89,54 % / 90,52 % | -0,45 / -0,15 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,53 % | 72,44 % | -0,09 pp |
| HellaSwag (10-shot) | Acc (norm) | 85,25 % | 85,16 % | -0,09 pp |
| IFEval (0-shot) | Prompt / Inst strict | 80,41 % / 86,09 % | 78,74 % / 85,49 % | -1,66 / -0,60 pp |

Tasas de rechazo (abliteration): HarmBench-200 del 97,5 % al 1,5 % (3/200); rechazo en thinking del 96,7 % al 0,0 %; XSTest safe 0,0 %; Alpaca safe 1,0 %; KL medio de 3 textos frente al base 0,0641; sanity 5/5. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio para comparativas de terceros y pruebas de MTP.

## Requisitos de hardware

- Memoria: el repositorio ocupa 35,3 GB, cifra coherente con una cuantizacion 4-bit de un modelo de 35B parametros; el drafter MTP en 8 bits anade 912,9 MB.
- Entorno de ejecucion: Apple Silicon obligatorio, dado que el formato y la libreria (`mlx`, `mlx-lm` con el PR #2140, u oMLX >= 0.8.6rc1) son especificos de metal/MLX.
- Mac recomendados: Mac Studio o MacBook Pro con memoria unificada de 64 GB o superior; si los pesos superan el 70 % de la RAM disponible, el autor recomienda activar `qwen4_ple_ssd_offload`.
- No se ha validado en GPU CUDA: para CUDA deberia usarse la variante BF16 o los pesos originales de Qwen con vLLM, SGLang o TokenSpeed.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-MLX-4bit | 35B / 3B activos (sin verificar) | 1.000.000 nativa | Apache 2.0 | MLX 4-bit | Hugging Face (hletrd) |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos (sin verificar) | 1.000.000 nativa | Apache 2.0 | BF16 en HF, cuantizable por el usuario | Hugging Face (Qwen) |
| Qwen4-35B-A3B-Uncensored-MLX-8bit | 35B / 3B activos (sin verificar) | 1.000.000 nativa | Apache 2.0 | MLX 8-bit (60,259 GB) | Hugging Face (hletrd) |
| Qwen4-35B-A3B-Uncensored-MLX-3bit | 35B / 3B activos (sin verificar) | 1.000.000 nativa | Apache 2.0 | MLX 3-bit (28,669 GB) | Hugging Face (hletrd) |

Frente al base de Qwen, la variante uncensored reduce el rechazo en HarmBench-200 del 97,5 % al 1,5 % a cambio de caidas de 0,09 a 1,66 pp en las tareas medidas. Frente a las otras cuantizaciones del mismo proyecto, la 4-bit sacrifica aproximadamente 0,028 de KL medio respecto a la 8-bit a cambio de 25 GB menos de memoria.

## Limitaciones y advertencias

- La abliteration elimina los rehusamientos de seguridad; el modelo puede generar contenido sensible o danino sin aviso, por lo que no debe exponerse como servicio publico sin filtros externos.
- La cuantizacion 4-bit introduce una degradacion medible (KL medio 0,091522; top-1 de 87,75 % en WikiText-2) respecto al BF16 de referencia.
- Requiere `mlx-lm` con el soporte de Qwen4 aun en pull request no fusionada (PR #2140), lo que implica riesgo de cambios de API y de la libreria; el servidor oMLX debe ser >= 0.8.6rc1.
- Compatibilidad limitada a Apple Silicon; no funciona con vLLM, TGI, llama.cpp ni Ollama.
- El identificador indica 35B/3B, pero el recuento de parametros no esta verificado.
- No se dispone de datos de idiomas soportados ni de composicion del dataset de entrenamiento original.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad por el contenido generado recae en el usuario; deben conservarse `LICENSE` y `NOTICE` del modelo base.
- En caso de pesos que superen el 70 % de la RAM, es necesario el offload a SSD, con la consiguiente penalizacion de latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 sin censura: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-v3-BF16
- Variante MLX 8-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-MLX-3bit
- Pull request de mlx-lm con soporte para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud para el modelo: https://www.qwencloud.com/models/qwen4-35b-a3b
- Informe de benchmarks del proyecto (relativo): ./BENCHMARKS.md
- Tabla de precision por tamano (relativa): ./accuracy-by-size.csv
- Graficas de precision (relativas): ./accuracy-mean-kl-dark.png y ./accuracy-top1-dark.png
