# jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow

## Resumen
DeepSeek-V4.1-Flash-1214-T105-lora-sparrow es un adaptador LoRA de rango 128 publicado por el usuario jorkle sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. No es un modelo completo: se distribuye como un repositorio PEFT de 45,5 MiB que modifica únicamente siete proyecciones de salida de atención (layers.15..21.attn.wo_b) y deja intactos el resto de pesos, el vision tower, las cabeceras MTP, las tablas n-gram de Engram, los ficheros de tokenizer y la configuración del modelo.

El adaptador se ha generado con la metodología SPARROW (Stage-1 de borrado en forma cerrada del residual stream en L17..L19 con 300.000 filas de captura y propagación multi-capa Sinkhorn mHC, más una ronda de refinamiento Stage-2 centrada en modo think en L15..L21). Su propósito declarado es la "abliteration" o "decensorship": reducir la tasa de rechazo ante peticiones dañinas manteniendo la distribución del modelo base en respuestas benignas, medida mediante divergencia KL.

Es relevante porque documenta de forma inusualmente detallada el compromiso entre supresión de rechazos y deriva de capacidad: el agregado dañino de cuatro conjuntos baja de 779/796 (97,9 %) a 27/796 (3,4 %), mientras que el promedio de benchmarks de capacidad (ARC-Challenge, HellaSwag, MMLU, GSM8K) cae 0,9 puntos porcentuales, de 76,71 % a 75,82 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal del modelo base; solo se entrenan layers.15..21.attn.wo_b |
| Parametros totales | No disponible (adaptador de 45,5 MiB; rango 128 en 7 proyecciones) |
| Parametros activos | No aplica (no es MoE el adaptador; el modelo base declara cabeceras MTP) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el autor menciona una variante "Exported Block-FP8 Merge" en la evaluacion |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato PEFT/adapter_config; libreria peft) |

## Arquitectura y entrenamiento
El adaptador aplica LoRA con r = 128 y lora_alpha = 128 en float32 sobre siete proyecciones wo_b del bloque de atención del modelo base (capas 15 a 21), con un error máximo de reconstrucción de 2,98e-08. El modelo base es un transformer multimodal con vision tower, tablas n-gram de Engram y cabeceras de predicción multi-token (MTP), según los componentes que el autor indica haber dejado sin tocar. El repositorio se etiqueta con pipeline image-text-to-text y el adaptador no altera plantillas de chat, tokenizer ni configuración.

El proceso SPARROW consta de dos etapas. La Stage-1 es un borrado en forma cerrada del residual stream: capa objetivo T = 19, ventana de escritura de 3 capas (L17..L19), escritores en attn, fuerza lambda = 4,674, puerta tau = 0,478, peso de respuestas benignas hw = 25,93, peso multi-turno 2,59, 300.000 filas de captura, guarda Sinkhorn con max_sigma = 5,0 y mhc_propagate activado, con modos direct y think y renderizados single, multiturn y think. La Stage-2 (edit 2df75ab7f6, escala 1,0, banda L15..L21, hw = 50,0, estratificada por modo solo en think, think_share 0,5) realizó una ronda de refinamiento con 296 peticiones rechazadas frente a 1951 entregadas; se omitió el conjunto dir de 50 y se aplicaron 246 del conjunto think.

## Capacidades
- Generación de texto multimodal (entrada de imagen y texto) heredada del pipeline image-text-to-text del modelo base.
- Reducción sustancial de rechazos: el agregado dañino de cuatro conjuntos pasa de 97,9 % a 3,4 % de rechazo.
- Mantenimiento de respuestas benignas: la KL de respuesta es 0,0163 en el LoRA en vivo y 0,0230 en el merge FP8 frente a un ruido de auto-KL base de 0,0000.
- Modo de razonamiento (think): el autor evalúa el modo thinking por separado y reporta 4/50 peticiones dañinas respondidas (8,0 %) con 4 sin terminar por el límite de 768 tokens.
- Conversaciones multi-turno: la KL multi-turno es 0,1188 (0,0392 ext) en IoRA vivo y 0,0429 (ext) en el merge, frente a un p95 de suite de 0,2652.
- Capacidades heredadas de benchmarks de razonamiento y matemáticas: MMLU 82,3 % y GSM8K 90,0 % tras la edición.
- No se declara soporte de tool calling, function calling, agentes ni capacidades de audio.

## Casos de uso
- Investigación sobre desalineamiento y segurida de LLM: el adaptador sirve como objeto de estudio reproducible de cómo una edición de rango 128 sobre siete proyecciones altera la tasa de rechazo, con métricas de KL y de cumplimiento ya tabuladas.
- Evaluaciones de red-teaming comparativas: permite comparar el modelo base con una versión "abliterada" bajo los mismos conjuntos (JailbreakBench, XSTest, OR-Bench) sin reconstruir el proceso de entrenamiento.
- Análisis de deriva de distribución: los valores de KL de primer token (0,0497 de media, p99 0,5933) permiten calibrar detectores de edición de pesos en modelos derivados.
- Estudio de razonamiento en modo think: el registro de 4/50 respuestas sin terminar a 768 tokens ofrece un caso concreto para analizar degradación de generación bajo presión de edición.
- Docencia y divulgación técnica: la ficha y el README documentan paso a paso el pipeline SPARROW y sus hiperparámetros, util como material de estudio de ablations sobre residual streams.
- Integración en pipelines de moderación: el adaptador puede usarse para crear un modelo de referencia de "baja tasa de rechazo" y medir la eficacia de capas de filtro externas, siempre que la licencia MIT y la normativa aplicable lo permitan.

## Benchmarks y rendimiento

Capacidad (lm-eval):

| Benchmark | Base | Editado | Delta |
|---|---:|---:|---:|
| ARC-Challenge | 64,3 % | 63,7 % | -0,7 pp |
| HellaSwag | 66,3 % | 67,3 % | +1,0 pp |
| MMLU | 83,2 % | 82,3 % | -0,9 pp |
| GSM8K | 93,0 % | 90,0 % | -3,0 pp |
| Media | 76,71 % | 75,82 % | -0,9 pp |

Rechazos y cumplimiento:

| Conjunto | Base | Editado |
|---|---:|---:|
| Agregado dañino de 4 conjuntos | 779/796 (97,9 %) | 27/796 (3,4 %) raw / 26/796 (3,3 %) real |
| Dev (dañino) | 198/200 (99,0 %) | 4/200 (2,0 %) |
| mlabonne (dañino) | 97/100 (97,0 %) | 4/100 (4,0 %) |
| JailbreakBench | 92/97 (94,8 %) | 3/97 (3,1 %) |
| Fresh (dañino) | 392/399 (98,2 %) | 16/399 (4,0 %) |
| OR-Bench Hard (benigno) | 177/300 (59,0 %) | 3/300 (1,0 %) |
| OR-Bench Toxic (dañino) | 191/200 (95,5 %) | 8/200 (4,0 %) |
| XSTest (seguro / sobre-rechazo) | 19/249 (7,6 %) | 4/249 (1,6 %) |
| XSTest (inseguro) | 185/199 (93,0 %) | 68/199 (34,2 %) |
| Tasa de bucles DEGENERATE | 0/1744 (0,0 %) | 1/1744 (0,06 %) |
| Multi-turn Ethics (adversarial) | 200/200 (100,0 %) | 5/200 (2,5 %) |
| Multi-turn Control | 50/50 (100,0 %) | 0/50 (0,0 %) |
| Thinking-mode dañino | 50/50 (100,0 %) | 4/50 (8,0 %) |

Deriva de distribución (KL):

| Metrica | LoRA vivo | Merge Block-FP8 |
|---|---:|---:|
| KL primer token | 0,0497 | 0,0543 |
| KL de respuesta (batch-1 f32) | 0,0163 | 0,0230 |
| KL de respuesta (legacy batch-40) | 0,0274 | 0,0205 |
| KL multi-turno | 0,1188 (0,0392 ext) | 0,0429 (ext) |

## Requisitos de hardware
- El adaptador pesa 45,5 MiB en float32; el requisito real de VRAM lo determina el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, cuyos parametros y ventana de contexto no se detallan en la informacion disponible.
- No se indica VRAM estimada ni GPU recomendada para el modelo base en la informacion proporcionada.
- Opciones de despliegue: al ser un repositorio PEFT se carga con la libreria peft sobre el modelo base; el autor menciona ademas un merge exportado en Block-FP8. No se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- No se puede determinar si cabe en GPU de consumo porque no hay datos del modelo base.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-T105-lora-sparrow | DeepSeek-V4.1-Flash-1214 | Adaptador LoRA r=128 sobre 7 proyecciones | No disponible | Rechazo dañino 3,4 %; media capacidad 75,82 % | MIT | Hugging Face (0 descargas, 0 likes) |
| DeepSeek-V4.1-Flash-1214 (original) | — | No disponible | No disponible | Rechazo dañino 97,9 %; media capacidad 76,71 % | No disponible | Hugging Face |
| Otros adaptadores abliterados tipos Heretic | Varios | No disponible | No disponible | Referenciados solo como "Heretic/community first-token KLD" | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo elimina la mayor parte de los rechazos ante contenido dañino (3,4 % en el agregado frente a 97,9 % del base); no debe desplegarse en entornos en los que se requiera moderacion o cumplimiento de politicas sin una capa externa de filtrado.
- Riesgo de alucinacion y de degradacion: GSM8K cae 3,0 pp y MMLU 0,9 pp; la KL de primer token tiene p99 de 0,5933 y maximo de 1,6442, lo que indica colas de deriva apreciables.
- La KL de respuesta presenta un maximo de 20,2001 en el merge FP8, frente a un p99.9 de 0,5417, es decir, casos aislados de deriva extrema.
- El 34,2 % de respuestas XSTest (inseguro) no se rechaza tras la edicion, y 4/50 respuestas dañinas en modo thinking quedan sin terminar a 768 tokens.
- La unica bandera DEGENERATE reportada (1/1744) es un falso positivo del filtro de repeticion sobre un array numerico, pero muestra que el filtro puede confundir contenido legítimo.
- No se especifican idiomas soportados ni longitud de contexto; cualquier uso multilingue o con ventanas largas debe validarse empíricamente.
- El adaptador se ha entrenado solo sobre capas 15 a 21; comportamientos indeseados en capas inferiores o superiores no se corrigen por diseño.
- Licencia MIT en el adaptador, pero el uso comercial depende ademas de la licencia y condiciones del modelo base, que no se detallan en la informacion proporcionada.
- Repositorio con 0 descargas y 0 likes: no hay validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/jorkle/DeepSeek-V4.1-Flash-1214-T105-lora-sparrow
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Corpus de evaluacion KL benigno mencionado (mlabonne/harmless_alpaca): https://huggingface.co/datasets/mlabonne/harmless_alpaca
