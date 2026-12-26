# adityaogresto/Muse-Glimmer-1.5-30B-Hybrid

## Resumen

Muse-Glimmer-1.5-30B-Hybrid es una cuantizacion hibrida en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B, publicada por el usuario adityaogresto y derivada de meta-models/Muse-Glimmer-1.5-30B-GGUF. El modelo base es un transformer denso de 52 capas con atencion de ventana deslizante (SWA-2048) combinada con RoPE en una proporcion 3:1 respecto a capas globales NoPE, y declara hasta 1M de tokens de contexto nativo. El checkpoint empaqueta 27.854.794.240 parametros (unos 27,85B) y generacion de texto a partir de imagenes o video (pipeline image-text-to-text).

La aportacion de esta variante es la cuantizacion hibrida calibrada con imatrix (200 chunks, 417 entradas), que reduce el peso del archivo principal a 12,44 GB, aproximadamente un 21% menos que el GGUF oficial INT4-Q4_K de 15,69 GB, conservando embeddings, lm_head y capas de atencion sensibles en Q4_K y Q5_K. Se distribuye junto a un proyector de vision/video en Q8_0 de 2,12 GB.

Es relevante para desarrolladores que quieran ejecutar un modelo multimodal de ~28B en hardware de consumo, en particular Apple Silicon con memoria unificada: el autor reporta 34,4 tok/s medios de decodificacion en un MacBook Pro M4 Pro de 24 GB con el motor Synapse, y 5,34 tok/s con llama.cpp estandar. El repo tiene 0 descargas y 0 likes en el momento de la consulta, y la ficha no documenta idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (texto + vision/video); 52 capas; atencion hibrida 3:1 SWA-2048 con RoPE y capas globales NoPE |
| Parametros totales | 27.854.794.240 (~27,85B) segun metadatos del Hub |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1M nativo segun la model card del autor; el ejemplo de llama-server usa -c 65536 |
| Tipos de cuantizacion | Hibrida: IQ3_S (57,8%), Q4_K (26,1%), IQ3_XXS (9,3%), IQ2_S (5,5%), Q5_K (1,3%), F32 (0,0%); calibrada con imatrix; el proyector de vision va en Q8_0 con BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (731 tensores en el archivo principal; 810 en el mmproj) |

## Arquitectura y entrenamiento

El modelo base, Muse Glimmer 1.5 30B de meta-models, es un transformer denso de 52 capas. Segun la model card, alterna atencion de ventana deslizante de 2048 tokens con RoPE y capas globales sin RoPE (NoPE) en una proporcion 3:1, con los 52 estados de KV caracteristicos de la familia. Incluye un codificador/proyector de vision que permite entrada image-text-to-text, y se distribuye con un drafter DFlash2 opcional para decodificacion especulativa en el repositorio del modelo base.

Esta variante no reentrena el modelo: aplica una cuantizacion de precision mixta calibrada con matriz de importancia (imatrix, 200 chunks y 417 entradas) sobre el GGUF base. Las capas FFN mayoritarias se llevan a IQ3_S e IQ3_XXS e IQ2_S en las capas "frias", mientras que embeddings, lm_head y las atenciones mas sensibles se mantienen en Q4_K y Q5_K. El proyector de vision se repaqueta en Q8_0. No se documentan datos de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto con modo razonamiento configurable (la model card usa niveles de esfuerzo `medium` y `xhigh`, con tope de razonamiento de 4096 tokens).
- Entrada multimodal image-text-to-text: imagenes y video mediante el proyector mmproj.
- Razonamiento matematico y logico: la suite del autor incluye problemas de tren/ciclista, logica de 5 asientos, cajas de fruta y el teorema chino de los restos.
- Generacion de codigo y debugging: `longest_subarray_sum_k` supera 8/8 pruebas unitarias.
- Tool calling y uso agentico multiturno: la suite agentica reporta 17/17 con 0 errores de herramienta en tareas como bugfix_invoice y feature_rate_limiter.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo conversacional, con etiquetas de chat soportadas por llama.cpp y Synapse.

## Casos de uso

- Atencion al cliente automatizada con documentos e imagenes: el modelo puede mantener conversaciones multiturno con imagenes adjuntas (facturas, capturas, formularios) gracias al proyector de vision y a una ventana de contexto configurable (64K en el ejemplo de llama-server).
- Agentes de programacion en local: la cuantizacion cabe en 24 GB de memoria unificada y el modelo resuelve tareas de refactorizacion y bugfix con tool use; el autor reporta 17/17 en su suite agentica, lo que lo hace adecuado para entornos sin cloud.
- Asistente de escritorio en Apple Silicon: con Synapse y Metal se obtienen 34,4 tok/s medios en M4 Pro, suficiente para autocompletado y chat interactivo en local.
- Analisis de imagenes y video en pipelines de investigacion: el mmproj de 2,12 GB permite conectar el modelo a flujos de image-text-to-text sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el repo documenta el peso exacto de cada tipo de quant (IQ3_S 7,181 GB, Q4_K 3,246 GB, IQ3_XXS 1,153 GB, IQ2_S 0,681 GB y Q5_K 0,159 GB), lo que sirve para medir impacto de precision en calidad.
- Despliegue offline en entornos aislados: los GGUF se ejecutan con llama-server o llama-completion sin acceso a red, con licencia Apache-2.0 heredada.
- Prototipos de razonamiento con tope de tokens: el modelo funciona detras de Synapse con Directed/DFlash2 (draft especulativo) para tareas de razonamiento y codigo en una sola pasada.

## Benchmarks y rendimiento

La model card no reporta MMU, HumanEval, GSM8K ni otros benchmarks estandar. Solo publica mediciones internas del autor (MacBook Pro M4 Pro, 24 GB, --language-only, temperature=0):

### Velocidad

| Motor / Carga | Decodificacion media | Rango / notas |
|---|---|---|
| Synapse (rama muse-glimmer-1.5, KV int8, 18000M) | 34,4 tok/s | 31,4–39,2 tok/s en 5 prompts de razonamiento/codigo; 28,0 tok/s a 4096 tokens de profundidad |
| Synapse, uso agentico multiturno (medium) | 24,3 tok/s | Media efectiva sobre 3 tareas y 22 turnos |
| llama.cpp stock 1.2.0 (build 13368) | 5,34 tok/s | 731 tensores verificados; llama-completion -ngl 99 -c 512 --temp 0 |

### Calidad (verificada en Synapse)

| Suite | Puntuacion | Notas |
|---|---|---|
| Matemáticas, logica y codigo (6 prompts, xhigh, tope 4096) | 5/6 | Supero 5 problemas, incluido longest_subarray_sum_k con 8/8 tests; el problema de bug hunt agoto el tope de 4096 tokens |
| Programacion agentica multiarchivo y tool use (3 tareas, medium) | 17/17 | 3/3 resueltas, 0 errores de herramienta: bugfix_invoice 6/6, feature_rate_limiter 6/6, refactor_date_report 5/5 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: alrededor de 15,2 GB recomendados en total (12,44 GB del GGUF principal + 2,12 GB del proyector de vision). Sin el proyector, ~13 GB.
- Caben en GPU de consumo con 16 GB o mas: RTX 4080/4090, RTX 3090/A5000 y similares. En Apple Silicon, un MacBook Pro M4 Pro de 24 GB es suficiente segun las mediciones del autor.
- En GPU profesional: cabe holgadamente en A10, L4, A100 y H100, pero la velocidad real dependeria del backend (llama.cpp con CUDA o Metal; Synapse solo reporta mediciones en Apple Silicon).
- Opciones de despliegue: llama.cpp (build >= 13368), llama-server con mmproj y -ngl 99, y Synapse (rama muse-glimmer-1.5) con soporte de DFlash2 para draft especulativo. No se documentan vLLM, TGI ni Ollama.
- Rendimiento: 34,4 tok/s medios en M4 Pro con Synapse; 5,34 tok/s con llama-completion stock, es decir, 6,4x mas lento en ese mismo hardware; 28,0 tok/s a 4096 tokens de profundidad segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Hybrid (este) | ~27,85B (denso) | Hasta 1M nativo | 34,4 tok/s en M4 Pro con Synapse; 5/6 y 17/17 en suites propias | Apache-2.0 | GGUF en Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-GGUF (modelo base) | ~30B declarados | Hasta 1M | No disponible | Apache-2.0 | GGUF oficial INT4-Q4_K de 15,69 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada es frente al GGUF oficial del modelo base: el archivo principal pasa de 15,69 GB a 12,43 GB (~21% menor), con tensores criticos conservados en Q4_K/Q5_K. No se han encontrado en la informacion proporcionada otros modelos de la misma categoria para comparar.

## Limitaciones y advertencias

- La cuantizacion hibrida lleva el grueso de las FFN a IQ3_S e IQ3_XXS e IQ2_S en capas "frias"; el impacto de calidad de esas capas no se informa y el autor solo reporta 6 prompts de evaluacion.
- En la suite de matemáticas/logica y codigo, 1 de 6 prompts agoto el tope de razonamiento de 4096 tokens, señal de que las tareas de razonamiento largo pueden truncarse con configuraciones reducidas.
- Todos los datos de rendimiento proceden de un unico MacBook Pro M4 Pro de 24 GB, sin pruebas en GPU CUDA ni en profundidades de contexto grandes en motores estandar.
- El contexto de hasta 1M tokens es una declaracion del modelo base; la cuantizacion puede alterar el comportamiento a profundidades largas, y solo se midio a 4096 tokens.
- Los idiomas soportados no se documentan; no se puede asumir calidad en castellano ni en otros idiomas.
- No hay datos sobre sesgos, alucinacion ni comportamiento en produccion.
- El repositorio tiene 0 descargas y 0 likes; su madurez como artefacto publico es muy baja.
- Requiere llama.cpp >= 13368 o el fork Synapse; las versiones antiguas de llama.cpp pueden fallar al cargar los 731 tensores.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; permite uso comercial con las obligaciones de la licencia, pero no se ha realizado revision legal independiente.

## Enlaces

- Hugging Face: https://huggingface.co/adityaogresto/Muse-Glimmer-1.5-30B-Hybrid
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Motor Synapse: https://github.com/adityasinghborana/synapse
- Repositorio del fork Splash: https://github.com/incoai/splash
- Motor llama.cpp: no disponible en la busqueda web proporcionada
