# kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF

## Resumen

MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF es una cuantizacion en formato GGUF del modelo multimodal openbmb/MiniCPM-V-4.7-35B-A3B, publicada por el usuario kingjones777. El modelo base es un transformer MoE (Mixture of Experts) de la familia MiniCPM-V de OpenBMB, con 34.659.889.792 parametros totales y 3.000 millones de parametros activos (denominacion A3B), orientado a tareas de vision-lenguaje y conversacion.

La relevancia de esta publicacion concreta radica en que ofrece builds ROCmFP4 optimizados especificamente para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395) mediante el motor de inferencia Super Roc, con mediciones publicadas de rendimiento en hardware consumer de AMD. Se distribuyen dos variantes principales: LEAN (build A, orientada a velocidad) y LEAN-Q6K-trunk (build C, orientada a calidad), ademas de un drafter DSpark en Q8_0 para decodificacion especulativa.

El modelo esta publicado bajo licencia Apache 2.0 y su repo ocupa 40,6 GB. La cuantizacion permite ejecutar un modelo de 35B parametros MoE en un equipo con 128 GB de memoria unificada, con velocidades de generacion de 60-68 tok/s segun la variante y el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), multimodal vision-lenguaje |
| Parametros totales | 34.659.889.792 (~34,7B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | ROCmFP4 (formato FP4 para ROCm), Q6_K en matrices de atencion y recurrentes (build C), Q8_0 (drafter DSpark) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base openbmb/MiniCPM-V-4.7-35B-A3B es un transformer de tipo Mixture of Experts con 34,7B parametros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. El tag "qwen35moe" presente en el repo sugiere que la arquitectura MoE deriva de la familia Qwen3.5-MoE, aunque no se dispone de detalles confirmados sobre la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO.

La publicacion que nos ocupa no es el modelo original sino una cuantizacion realizada con la herramienta `superroc-quant`, que aplica formatos ROCm-FP4 desarrollados por el equipo ROCmFPX (Carlo Pasquale y colaboradores) sobre el trabajo previo de llama.cpp/ggml. La innovacion tecnica destacable es la adaptacion de cuantizacion FP4 al hardware AMD Strix Halo (gfx1151), con dos estrategias de compromiso calidad/velocidad: la build A (LEAN) prioriza velocidad de decodificacion y la build C (LEAN-Q6K-trunk) aplica Q6_K a las matrices de atencion y recurrentes para mejorar la perplejidad. Ademas se incluye un drafter DSpark en Q8_0 (0,57 GB, 62 tensores) para decodificacion especulativa, aunque el autor advierte que solo funciona en Super Roc y no en el fork publico de ROCmFPX, cuyo loader `draft-dflash` solo construye 58 tensores.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Procesamiento multimodal vision-lenguaje (el modelo base es MiniCPM-V, orientado a imagen y texto).
- Razonamiento con modo "thinking" activable por peticion mediante `chat_template_kwargs.enable_thinking` (etiquetas think).
- Soporte de tool calling / function calling: el autor reporta 7/8 llamadas correctas en modo required y 7/8 en modo auto.
- Generacion de codigo: medido con prompts de codigo, con velocidades de 50,7-68,2 tok/s segun build y motor.
- Capacidades de agente y razonamiento multi-paso, con cache de prompt eficiente (6962 de 6986 tokens cacheados en el segundo turno).
- Capacidades multilingues: no disponible (los idiomas no estan documentados en la informacion proporcionada).

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el modelo cabe en 128 GB de memoria unificada con cuantizacion ROCmFP4 (19,85-20,18 GB de archivo) y ofrece 60-68 tok/s de generacion, adecuado para un asistente personal con contexto de 131K tokens sin depender de la nube.
- Analisis de documentos e imagenes en local: al ser un modelo MiniCPM-V multimodal, puede procesar imagenes y texto combinados en un flujo de trabajo privado, con la ventaja de que los datos no salen del equipo.
- Generacion de codigo asistida en IDE: con 68,2 tok/s en generacion de codigo y soporte de tool calling, puede integrarse en un flujo de autocompletado o chat de codigo local, aunque la velocidad es inferior a la de modelos en GPU dedicada.
- Automatizacion de agentes con tool calling: el modelo reporta 7/8 llamadas a herramientas correctas, lo que permite construir agentes que invocan APIs o funciones en pipelines locales, con la cautela de que la tasa de exito no es del 100%.
- Razonamiento de contexto largo: los 131.072 tokens de contexto permiten resumir o consultar repositorios de documentacion extensos, con cache de prompt que reduce el coste de turnos sucesivos (6962 de 6986 tokens reutilizados en el turno 2).
- Evaluacion comparativa de cuantizaciones: el repo publica datos de perplejidad y velocidad entre builds (A, C y stock Q4_K_M), lo que lo convierte en un caso de uso para investigadores que quieran medir el impacto de ROCmFP4 en calidad y rendimiento.
- Despliegue via Lemonade: el autor documenta integracion con Lemonade (`lemonade pull MiniCPM-V-4.7-35B-A3B-ROCmFP4`), util para entornos de escritorio AMD con gestion de modelos simplificada.

## Benchmarks y rendimiento

El autor publica datos de perplejidad y velocidad en el fork publico de ROCmFPX y en Super Roc, no benchmarks estandar (MMLU, HumanEval, GSM8K).

Perplejidad pareada (`llama-perplexity`, corpus `wiki.test.raw`, n_ctx 512, 320 chunks):

| Build | PPL | Ratio q vs stock | IC 95% | Veredicto |
|---|---|---|---|---|
| Stock Q4_K_M | 6,9139 | 1,0000 | referencia | - |
| Build C (LEAN-Q6K-trunk) | 7,0038 | 1,0130 | [1,0091, 1,0169] | PASA (<1,02) |
| Build A (LEAN) | 7,1329 | 1,0317 | [1,0274, 1,0360] | NO PASA (>1,02) |

Velocidad en el fork publico ROCmFPX (commit b41ce12):

| Leg | Prefill p1k / p4k / p8k (tok/s) | Decode p1k / p4k / p8k (tok/s) | Code mean (tok/s) |
|---|---|---|---|
| Stock Q4_K_M | 1008,2 / 981,5 / 921,2 | 59,0 / 56,7 / 54,7 | 55,4 |
| Build C (SPEC2-C) | 1004,6 / 949,8 / 892,2 | 55,3 / 53,5 / 50,5 | 50,7 |
| Build A (v1-LEAN) | 1061,2 / 996,8 / 933,2 | 60,8 / 58,3 / 55,8 | 55,5 |

Velocidad en Super Roc 0.20.0 (Ryzen AI Max+ 395, 128 GB, contexto 131.072, drafter off):

| Metrica | Valor |
|---|---|
| Tiempo de carga | 13 s |
| Prompt tok/s (p1k) | 1768,3 |
| Prompt tok/s (p8k) | 1842,4 |
| Generacion tok/s (p1k) | 67,93 |
| Generacion tok/s (p8k) | 62,48 |
| Generacion de codigo tok/s | 68,2 (media de 2 prompts) |
| Tool calls (required / auto) | 7/8 / 7/8 |
| Cache de prompt turno 2 | 6962 / 6986 tokens |
| Contexto cargado | 131.072 tokens |

## Requisitos de hardware

- VRAM/memoria: los archivos GGUF ocupan 19,85 GB (build A) y 20,18 GB (build C), mas 0,57 GB del drafter DSpark. Con 128 GB de memoria unificada (Ryzen AI Max+ 395) el modelo carga en 13 s segun el autor.
- GPU recomendadas: el repo esta especificamente construido y medido para AMD Strix Halo (gfx1151, Ryzen AI Max+ 395). No hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU consumer: el modelo esta pensado para APU AMD con memoria unificada de 128 GB; no cabe en GPUs consumer de 24 GB como la RTX 4090 sin cuantizacion adicional no documentada.
- Opciones de despliegue: Super Roc (motor propio del autor, `superroc serve`), fork publico ROCmFPX de llama.cpp, Lemonade (`lemonade pull`). No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: 1768-1842 tok/s de prompt processing y 62-68 tok/s de generacion en Super Roc; 892-1061 tok/s de prefill y 50-61 tok/s de decode en el fork publico ROCmFPX, segun longitud de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-V-4.7-35B-A3B-ROCmFP4 (este) | 34,7B totales / ~3B activos | 131.072 tokens | 62-68 tok/s gen en Strix Halo; PPL 7,00-7,13 | Apache 2.0 | GGUF en HF |
| openbmb/MiniCPM-V-4.7-35B-A3B (base) | 34,7B totales / ~3B activos | no disponible | referencia de perplejidad 6,9139 | Apache 2.0 | pesos originales en HF |
| Stock Q4_K_M (cuantizacion estandar) | 34,7B totales / ~3B activos | no disponible | 54,7-59,0 tok/s decode, 921-1008 tok/s prefill en ROCmFPX | Apache 2.0 | GGUF generico |

La comparativa se limita al modelo base y a la cuantizacion stock Q4_K_M, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La build A (LEAN) no supera el umbral de calidad de 1,02 de ratio de perplejidad frente al stock (q=1,0317), por lo que su uso en tareas sensibles a calidad puede degradar resultados.
- La build C mejora la calidad (q=1,0130) pero es un 3,5-4,9 % mas lenta que A en Super Roc y su code mean cae a 50,7 tok/s frente a 55,4 del stock en el fork publico.
- El drafter DSpark solo funciona en Super Roc: el fork publico ROCmFPX falla con `wrong number of tensors; expected 62, got 58`, y el drafter F16 de openbmb es rechazado de la misma forma.
- La tasa de tool calling es 7/8 (87,5 %), no del 100 %, lo que requiere validacion en produccion.
- El modelo esta optimizado exclusivamente para AMD Strix Halo (gfx1151); no hay datos de rendimiento en NVIDIA ni en otras GPUs.
- Riesgo de alucinacion: no hay datos especificos publicados para esta cuantizacion; el modelo base es un VLM conversacional, con los riesgos habituales de alucinacion visual y textual.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no documentados; no se puede confirmar el rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero las cuantizaciones derivadas deben mantener la atribucion y el aviso de licencia.
- El modelo tiene 34,7B parametros totales: aunque solo ~3B estan activos, la memoria necesaria para cargar los pesos completos (~20 GB en ROCmFP4) limita su despliegue a equipos con al menos 24-32 GB de memoria disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/MiniCPM-V-4.7-35B-A3B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-V-4.7-35B-A3B
- Motor Super Roc: https://github.com/kingjones30/superroc
- Documentacion Lemonade: https://github.com/kingjones30/superroc/blob/main/docs/LEMONADE.md
- ROCmFPX (fork de llama.cpp): https://github.com/charlie12345/ROCmFPX
