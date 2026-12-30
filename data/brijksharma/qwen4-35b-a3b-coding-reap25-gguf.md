# brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF

## Resumen

Qwen4-35B-A3B-Coding-REAP25-GGUF es una especialización en código del modelo Qwen4-35B-A3B (desarrollado por Qwen/Alibaba) publicada por el usuario brijksharma en Hugging Face. Se trata de una versión podada con la técnica REAP de Cerebras, que elimina un 25 % de los expertos enrutados del MoE por capa (de 256 a 192), reduciendo el backbone de GPU de 35,0B a 26,98B de parámetros sin ningún ajuste fino posterior. Los pesos se ofrecen exclusivamente en formato GGUF, cuantizados desde el BF16 original para evitar pérdida por doble cuantización.

Además del podado de expertos, el autor ha eliminado los 333 tensores de visión y los 31 tensores MTP del modelo base, dejando una variante solo de texto. Los parámetros activos por token se mantienen en 8 expertos enrutados más 1 compartido (aproximadamente 3B por token), por lo que la latencia es propia de un modelo MoE pequeño pese al tamaño total. El repositorio ocupa 109,3 GB e incluye tres cuantizaciones (Q4_K_M, Q5_K_M y Q6_K).

La relevancia de esta variante radica en que apunta a GPUs de 24 GB: con el experto PLE (tabla n-gram de 20,48B de parámetros) descargado a CPU mediante `-ot per_layer_token_embd=CPU`, el modelo cabe en entorno de 16,5 a 22,3 GiB de VRAM y obtiene 92,1 % en HumanEval y 73,5 % en MBPP+ según las mediciones del propio autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con podado REAP (8 expertos enrutados + 1 compartido activos, 192 expertos enrutados por capa tras podar 25 %) |
| Parametros totales | 47.459.759.232 en disco (26,98B en backbone de GPU + 20,48B de tabla PLE/Engram) |
| Parametros activos | Aproximadamente 3B por token (8 enrutados + 1 compartido) |
| Longitud de contexto | No indicada en la model card; los benchmarks se ejecutan a 16K y 128K con `-c 65536` en el ejemplo de `llama-server` |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF) |
| Idiomas soportados | No disponibles (el modelo base no especifica; la model card no lo detalla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con 256 expertos enrutados por capa, y aplica el podado REAP de Cerebras, que puntúa cada experto con la saliencia `gate_weight × ||expert_output||_2`. El perfilado se realizó sobre 24.576 trayectorias desduplicadas que mezclan código y trayectorias agénticas de ingeniería de software. Según el autor, la convergencia al top-75 % alcanza el 99,84 %, con una correlación de Spearman de 0,99986 y sin contaminación de benchmarks.

El resultado de REAP25 es la eliminación del 25 % de los expertos enrutados (de 256 a 192 por capa), sin ninguna fase de ajuste fino posterior, y la eliminación de los tensores de visión y MTP. Las cuantizaciones GGUF se generaron directamente desde el BF16 original, no desde una cuantización intermedia. No se menciona en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de código especializada: los benchmarks se centran en HumanEval+, MBPP+ y una tarea autónoma de código multiarchivo de 23 comprobaciones.
- Generación de texto conversacional (tag `conversational` en el Hub).
- Modo de razonamiento: el ejemplo de `llama-server` usa `--reasoning-format deepseek`, lo que indica soporte de formato de razonamiento tipo deepseek (etiquetas think).
- Soporte de plantilla de chat Jinja (`--jinja`), compatible con la API de endpoints del Hub (`endpoints_compatible`).
- Capacidad de contexto largo: el repositorio incluye mediciones a 128K de contexto y el autor referencia benchmarks a 1M de contexto en el modelo hermano REAP50.
- No soporta visión ni audio: los tensores multimodales han sido eliminados explícitamente (`modalities: text`).

## Casos de uso

- Atención al código en asistente local: desplegado con `llama-server` en una GPU de 24 GB, el modelo puede servir un asistente de programación en red local con 64K de contexto y formato de razonamiento activado.
- Generación de código en pipelines de CI/CD: con salida determinista (`temp=0.0`) y un HumanEval+ del 87,2 %, es adecuado para generar y validar funciones y pruebas unitarias en repositorios internos sin depender de APIs externas.
- Tareas de ingeniería de software agéntica: el modelo se ha evaluado sobre un benchmark de 23 comprobaciones multiarchivo con 128K de contexto, lo que lo hace candidato para agentes que editan varios ficheros y ejecutan pytest de forma iterativa.
- Migración de código y refactorización: el contexto de 64K a 128K permite cargar módulos completos y generar refactorizaciones sin dividir el archivo.
- Entornos con requisito de datos locales: la licencia Apache-2.0 y el formato GGUF permiten ejecutar el modelo completamente en hardware propio, sin enviar código a servicios externos.
- Prototipado en estaciones de trabajo de 24 GB: combina la calidad de un MoE de 35B con un consumo de VRAM de 19,2 GiB en Q5_K_M (PLE en CPU), lo que permite iterar en una sola RTX 3090/4090 o A5000.
- Evaluación de investigación sobre podado de MoE: el modelo forma parte de una familia con variantes al 40 % y 50 % de podado y un dataset de saliencias público, útil para comparar curvas de calidad frente a tasa de podado.

## Benchmarks y rendimiento

Resultados publicados por el autor en NVIDIA L4 24 GB, sin ajuste fino ni imatrix.

EvalPlus (16K de contexto, greedy, `temp=0.0`, modo sin razonamiento):

| Modelo | Expertos | Disco (GB) | VRAM (16K) | tok/s | HumanEval | HumanEval+ | MBPP | MBPP+ |
|---|---|---|---|---|---|---|---|---|
| Qwen4-REAP25 (Q5_K_M) | 192 (-25 %) | 34,65 | 18,43 GiB | 51,7 | 92,1 % | 87,2 % | 87,3 % | 73,5 % |
| Qwen4-REAP40 (Q6_K) | 154 (-40 %) | 40,04 | 17,42 GiB | 48,6 | 91,5 % | 86,0 % | 87,0 % | 73,0 % |
| Qwen4-REAP50 (Q8_0) | 128 (-50 %) | 41,92 | 19,06 GiB | 44,1 | 91,5 % | 87,8 % | 84,7 % | 70,6 % |
| Qwen4-REAP50 (Q5_K_M) | 128 (-50 %) | 28,92 | 13,09 GiB | 67,0 | 87,8 % | 84,8 % | 83,9 % | 70,6 % |
| Qwen4-Unpruned (UD-Q3_K_XL) | 256 (0 %) | 30,88 | 18,10 GiB | 49,6 | 91,5 % | 89,0 % | 88,1 % | 73,3 % |

Benchmark autónomo multiarchivo (`local-llm-bim-coding-benchmark`, 128K de contexto, razonamiento activado):

| Modelo | VRAM (128K) | Tiempo | Comprobaciones oficiales |
|---|---|---|---|
| Qwen4-REAP25 | No tabla completa en la información disponible | No disponible | No disponible en el fragmento citado (la familia menciona 21/23 en 7,2 min para REAP25 en el resumen) |
| Qwen4-REAP50 (Q5_K_M) | 14,71 GiB | 7,4 min | 20 / 23 (87,0 %) |
| Qwen4-Unpruned (UD-IQ2_XS) | 13,75 GiB | 7,4 min | No disponible |

En el resumen del autor se indica que REAP25 obtiene 21/23 comprobaciones en 7,2 minutos; no se dispone de la fila completa de esa tabla en la información proporcionada.

## Requisitos de hardware

- VRAM estimada con PLE descargado a CPU: aproximadamente 16,5 GiB en Q4_K_M, 19,2 GiB en Q5_K_M y 22,3 GiB en Q6_K.
- Tamaño en disco: 30,62 GB (Q4_K_M), 34,65 GB (Q5_K_M) y 43,97 GB (Q6_K), incluyendo la tabla PLE.
- GPU recomendadas: cualquier GPU de 24 GB o más, como RTX 4090, RTX 3090, A5000, A10G o L4 24 GB (los benchmarks del autor se ejecutaron en L4 con un consumo medido de 18,43 GiB a 16K en Q5_K_M).
- Cabe en GPU de consumo: sí, en 24 GB con Q5_K_M y el PLE en CPU/SSD. En GPUs de 16 GB solo son viables las variantes REAP40 y REAP50 de la misma familia.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF); el ejemplo del autor usa `llama-server` con `--jinja`, `--reasoning-format deepseek`, `--load-mode mmap --lazy-mode on` y `-ot per_layer_token_embd=CPU`. No se menciona soporte para vLLM, TGI ni Ollama.
- Throughput medido: 51,7 tok/s a 16K en L4 24 GB con Q5_K_M.
- Contexto largo: con `-c 65536` y caché de clave/valor cuantizada en q8_0 (`-ctk q8_0 -ctv q8_0`).

## Comparativa con modelos similares

| Modelo | Expertos | Contexto | HumanEval+ | MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-REAP25 (este modelo) | 192 (-25 %) | 64K en ejemplo, 128K en benchmarks | 87,2 % | 73,5 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-REAP40 | 154 (-40 %) | 128K en benchmarks | 86,0 % | 73,0 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-REAP50 | 128 (-50 %) | 128K en benchmarks | 87,8 % (Q8_0) / 84,8 % (Q5_K_M) | 70,6 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B sin podar | 256 (0 %) | 128K en benchmarks | 89,0 % (UD-Q3_K_XL) / 88,4 % (UD-IQ2_XS) | 73,3 % / 67,7 % | Apache-2.0 (heredada del base) | GGUF UD-quant en Hugging Face |

## Limitaciones y advertencias

- No hay información disponible sobre sesgos conocidos del modelo base ni sobre su evaluacion en idiomas distintos del inglés o del chino.
- Riesgo de alucinación estándar en modelos de código: en la tarea autónoma de 23 comprobaciones, los modelos de la familia no superan 21/23, por lo que no puede asumirse corrección completa en tareas largas sin verificación externa.
- El podado del 25 % de expertos, aunque sea moderado, introduce degradación respecto al modelo sin podar: en HumanEval+ pasa de 89,0 % (UD-Q3_K_XL) a 87,2 %.
- La cifra de parámetros que muestra el Hub (47,46B) incluye la tabla PLE de 20,48B; sin offload a CPU, el consumo de VRAM real sería mucho mayor que el indicado en la tabla de benchmarks.
- El repositorio ocupa 109,3 GB pese a que el uso real es una de las tres cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- La licencia Apache-2.0 del repositorio debe heredar las condiciones del modelo base Qwen/Qwen4-35B-A3B; no se ha verificado en la información disponible que no existan términos adicionales del base.
- El autor pide usar `-ot per_layer_token_embd=CPU` y mmap/lazy-mode; omitir esos parámetros invalida las cifras de VRAM publicadas.
- No se ha publicado información sobre cuantizaciones inferiores a Q4_K_M ni sobre desactivación del modo de razonamiento en producción.
- Los datos de benchmarks proceden de un único evaluador y un único hardware (NVIDIA L4 24 GB), sin replicación independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP25-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante REAP50 (model card de referencia): https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP50-GGUF
- Variante REAP40: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-REAP40-GGUF
- Variante PQEP50: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Dataset de saliencias REAP: https://huggingface.co/datasets/brijksharma/Qwen4-35B-A3B-Coding-REAP-Saliency
- Código y cuadernos del autor: https://github.com/kishorsharma/qwen-coding-model
