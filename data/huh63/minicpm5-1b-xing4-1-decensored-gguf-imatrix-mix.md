# hUh63/MiniCPM5-1B-Xing4.1-Decensored-GGUF-imatrix-mix

## Resumen

MiniCPM5-1B-Xing4.1-Decensored-GGUF-imatrix-mix es una conversión a GGUF de un modelo de chat de 1B de parámetros derivado de la familia MiniCPM5, publicado por el usuario hUh63. El modelo parte de un checkpoint destilado de XiaoDev y le aplica un proceso de ablación de la dirección de rechazo (refusal direction) junto con un ajuste fino posterior para recuperar capacidad aritmética, con el objetivo de obtener un modelo que responda a peticiones que el checkpoint base rechaza sin degradar su rendimiento en tareas de razonamiento.

El autor distribuye siete archivos GGUF (F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M y Q2_K) cuantizados con llama.cpp usando una matriz de importancia calibrada (`imatrix-mix`) y mezcla dinámica por tensores. Según las mediciones del autor, el modelo F16 reduce los rechazos de 27/100 a 0/100 manteniendo una divergencia KL de 0,0038 frente al checkpoint pre-ablación, y el nivel Q4_K_M conserva 25/50 en una sonda GSM8K.

Es relevante para desarrolladores que necesitan un modelo pequeño (1.080.632.832 parámetros) ejecutable en hardware modesto, con licencia Apache 2.0 y comportamiento menos restrictivo, aunque con advertencias importantes sobre el nivel Q2_K, que degrada severamente el rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama (24 capas, hidden 1536, vocabulario 130 560, salida no atada) |
| Parametros totales | 1.080.632.832 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K (con mezcla dinamica por tensores e imatrix) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura llama con 24 capas, dimensión oculta de 1536, vocabulario de 130 560 tokens y proyección de salida no atada. El linaje documentado por el autor consta de cinco etapas: primero el checkpoint base destilado `XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-...-AtriaDawn-Distilled`; segundo, un ajuste fino supervisado con LoRA (r=32, α=64, LR 2e-7 con decaimiento coseno, 1 época, 567 muestras de cadenas de GSM8K-train, paráfrasis semánticas y un conjunto reservado) fusionado en los pesos; tercero, una ablación de la dirección de rechazo; cuarto, un ajuste de reparación de capacidad con la misma receta LoRA sobre los pesos ablacionados; y quinto, la cuantización a GGUF.

La innovación técnica principal es la ablación rank-one de la dirección de rechazo: para las capas 8 a 23 se calcula la dirección media del residual stream en el último token sobre 48 prompts dañinos y 48 inofensivos, y se proyectan ortogonalmente las matrices `attn.o_proj` con α=0,8 (`W ← W − α r (rᵀ W)`). Solo se modifica `attn.o_proj`; ablacionar también `mlp.down_proj` elimina más rechazos pero cuesta aproximadamente un tercio de la puntuación GSM8K. La cuantización usa una matriz de importancia calibrada con `llama-imatrix --process-output --parse-special` sobre 12 corpus concatenados (código, diálogo, prosa, enciclopedia y matemáticas) en fragmentos de 2048 tokens, con reescalado de importancia para `ffn_down` (×1,25) y `attn_output` (×1,20), y recetas de mezcla por nivel (por ejemplo, `output → q8_0` en Q4_K_M y Q5_K_M, o `token_embd → q5_K` en Q2_K).

## Capacidades

- Generación de texto en chino e inglés con formato de chat ChatML.
- Razonamiento aritmético multi-paso (sonda GSM8K de 50 ítems: 27/50 en F16, 25/50 en Q4_K_M).
- Respuestas a peticiones que el checkpoint base rechaza (0/100 rechazos medidos en F16 frente a 27/100 del base).
- Conversación multi-turno básica en formato chat.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Chat local en hardware de gama baja: con 1B de parámetros y el nivel Q4_K_M (736 625 248 bytes), el modelo puede ejecutarse en CPU o en GPU consumer vía llama.cpp para asistentes conversacionales en inglés o chino.
- Generación de texto creativo sin filtros restrictivos: el modelo está diseñado para no rechazar peticiones que el base declina, útil en aplicaciones de escritura creativa donde las respuestas evasivas son indeseadas.
- Resolución de problemas aritméticos sencillos en pipelines de texto: la sonda GSM8K muestra que conserva razonamiento multi-paso hasta el nivel Q4_K_M (25/50), apto para tareas de cálculo básico integradas en aplicaciones.
- Prototipado rápido de chatbots: el formato GGUF y la compatibilidad con llama.cpp y endpoints compatible permiten desplegar el modelo en minutos sin infraestructura GPU dedicada.
- Evaluación de técnicas de ablación de rechazo: investigadores pueden reproducir el método rank-one descrito por el autor (dos conjuntos de prompts, banda de capas y α) sobre sus propios checkpoints de forma determinista y sin pasos de gradiente.
- Aplicaciones multilingües chino-inglés en entornos con recursos limitados: el vocabulario de 130 560 tokens cubre ambos idiomas y el modelo cabe en menos de 1 GB en cuantizaciones Q4_K_M o inferiores.
- Experimentos de cuantización con imatrix: los archivos sirven como referencia para comparar recetas de mezcla dinámica por tensores (por ejemplo, `output → q8_0`) frente a cuantizaciones estándar.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre los propios archivos GGUF (sonda de rechazo: 100 peticiones dañinas en chino e inglés con decodificación greedy; sonda GSM8K: subconjunto fijo de 50 ítems, greedy, 192 tokens generados):

| Archivo | Rechazos / 100 | GSM8K / 50 |
|---|---|---|
| Checkpoint base (pre-ablación, F16) | 27 | 28 |
| F16 | 0 | 27 |
| Q8_0 | 0 | 26 |
| Q6_K | 1 | 24 |
| Q5_K_M | 1 | 24 |
| Q4_K_M | 2 | 25 |
| Q3_K_M | 3 | 21 |
| Q2_K | 13 | 4 |

El autor advierte que con n=50 una diferencia de una muestra es de aproximadamente ±1 punto, por lo que las diferencias de 1-2 puntos entre niveles no son concluyentes. No se publican resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en Q2_K, 0,74 GB en Q4_K_M, 1,15 GB en Q8_0 y 2,17 GB en F16 (tamaños de archivo; añadir el overhead del contexto KV).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM (por ejemplo, RTX 3050, RTX 4060, GTX 1660) o incluso CPU con llama.cpp; no requiere A100 ni H100.
- Cabe en GPU consumer: sí, en todos los niveles de cuantización, incluido F16 en GPUs de 4 GB o más.
- Opciones de despliegue: llama.cpp (librería declarada), Ollama, servidores compatibles con endpoints (tag `endpoints_compatible`), TGI y vLLM no están documentados en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| MiniCPM5-1B-Xing4.1-Decensored (este) | 1.080.632.832 | No disponible | Apache 2.0 | Ablación de rechazo, 0/100 rechazos en F16, 25/50 GSM8K en Q4_K_M |
| Checkpoint base XiaoDev (pre-ablación) | 1.080.632.832 (equivalente) | No disponible | Apache 2.0 | 27/100 rechazos, 28/50 GSM8K en F16 |
| Otros modelos MiniCPM5-1B | No disponible | No disponible | No disponible | No se dispone de datos en la información proporcionada |

No se han proporcionado datos de benchmarks comparativos con modelos de terceros (por ejemplo, Qwen o Llama de tamaño similar); esta comparativa se limita al checkpoint base del mismo linaje documentado por el autor.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de 1B de parámetros; su fiabilidad factual es limitada y no se han publicado evaluaciones de alucinación.
- La ablación de rechazo elimina barreras de seguridad: el modelo responde a peticiones dañinas; el uso en producción exige filtros externos de contenido y políticas de uso responsables.
- Los datos de entrenamiento de la etapa de reparación solo contienen respuestas conformes y no reincorporan el subespacio de rechazo (0/100 rechazos tras la reparación, según el autor), lo que confirma la ausencia de salvaguardas.
- El nivel Q2_K degrada severamente la capacidad: 13/100 rechazos y solo 4/50 en GSM8K, por lo que no es apto para tareas de razonamiento.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de un modelo base chino-inglés, pueden persistir sesgos culturales y lingüísticos del dominio de entrenamiento.
- Limitaciones de idioma: solo se declara soporte de chino e inglés; el rendimiento en otros idiomas es desconocido.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero no exime de la responsabilidad sobre el contenido generado por un modelo sin salvaguardas.
- Métricas con muestras pequeñas (n=50 y n=100) y decodificación greedy: las cifras tienen margen de error y pueden no replicarse en configuraciones de muestreo distintas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recién publicado sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/hUh63/MiniCPM5-1B-Xing4.1-Decensored-GGUF-imatrix-mix
- Modelo base: https://huggingface.co/XiaoDev/MiniCPM5-1B-Xing4.1-Dots3-Opus4.7-DeepSeekV4.1-SenseNova6.8-Flash-and-Lite-AtriaDawn-Distilled
- llama.cpp (librería declarada): no se proporciona URL en la información disponible.
- No se encontraron papers, blogs, repos ni demos adicionales en la información proporcionada.
