# LinaTea/Ling-3.0-Tiny-INT4-QAT

## Resumen

Ling-3.0-Tiny-INT4-QAT es una version cuantizada en INT4 con entrenamiento consciente de cuantizacion (QAT) del modelo base inclusionAI/Ling-3.0-tiny, publicada por el usuario LinaTea. El modelo original emplea la arquitectura BailingMoE3 (identificador `bailing_hybrid`), con 24 capas que combinan 18 capas KDA (atencion lineal recurrente) y 6 capas MLA (Multi-head Latent Attention), y un total de 7.900 millones de parametros de los cuales aproximadamente 1.300 millones estan activos en cada paso, al tratarse de un modelo de mezcla de expertos (MoE).

El problema que resuelve esta version es reducir la huella de memoria y el coste de inferencia del modelo base mediante pesos INT4 empaquetados con escalas FP16 (formato W4A16) y cuantizacion Q4_0 en la cache KV de las capas MLA. El repositorio almacena unicamente los pesos cuantizados empaquetados y las escalas; no existe una copia completa BF16/FP16 de esos pesos en el checkpoint, lo que obliga a usar el cargador personalizado `load_int4.py`.

Es relevante ahora por su ventana de contexto de 131.072 tokens, su licencia MIT y por documentar de forma detallada el proceso de cuantizacion y validacion, aunque conviene advertir que el proceso QAT fue de escala reducida (32 pasos, 128 tokens de secuencia, corpus de codigo Python), por lo que los resultados deben interpretarse como una prueba de concepto y no como una recuperacion de calidad a nivel de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BailingMoE3 (`bailing_hybrid`): 24 capas = 18 KDA + 6 MLA, MoE |
| Parametros totales | 7,9 mil millones (7.9B) |
| Parametros activos | Aproximadamente 1,3 mil millones (~1.3B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | INT4 con signo empaquetado (grupo 32) + escalas FP16 (W4A16); Q4_0 en cache KV de capas MLA; activaciones en FP16 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados (`model_int4.safetensors`, ~4,8 GiB) con `.qweight` uint8 y `.weight_scale` FP16; tensores no cuantizados (embeddings, `lm_head`, normas, router MoE, conv/A_log/dt_bias de KDA, normas MLA) en FP16 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BailingMoE3 del modelo base inclusionAI/Ling-3.0-tiny, que combina capas de atencion lineal recurrente (KDA) con capas de Multi-head Latent Attention (MLA) y un componente de mezcla de expertos. Esta version cuantizada no reentrena el modelo desde cero: parte del checkpoint base y aplica cuantizacion consciente de cuantizacion (QAT) sobre las 9.066 capas lineales (todas excepto `lm_head`), envolviendolas con una pasada de cuantizacion falsa con INT4 con signo, grupo 32, escala FP16 y estimador de gradiente recto (STE), mientras los pesos maestros se mantienen en FP16 durante el entrenamiento. Adicionalmente, se parchea la ruta de atencion eager de las capas MLA para aplicar cuantizacion falsa tipo Q4_0 a las matrices K y V; las capas KDA usan estado recurrente y no se tratan como cache KV.

El proceso de entrenamiento fue deliberadamente reducido: 32 pasos, longitud de secuencia 128, tamano de lote 1, optimizador Adafactor con `lr=1e-5`, checkpointing de gradientes, precision FP16 y una unica GPU RTX 6000D de 85 GiB, con un tiempo total de aproximadamente 212 segundos para los 32 pasos. El corpus de QAT consistio en 64 fragmentos de entrenamiento y 12 fragmentos de evaluacion retenida (128 tokens cada uno) extraidos de archivos fuente de Python del entorno conda local. El autor lo describe explicitamente como una ejecucion de QAT de escala reducida y especifica de dominio, no como una recuperacion amplia de instrucciones o calidad.

## Capacidades

- Generacion de texto conversacional en ingles y chino, con plantilla de chat proporcionada (`chat_template.jinja`).
- Razonamiento con ventana de contexto larga de hasta 131.072 tokens.
- Procesamiento de codigo, segun se desprende del corpus de QAT y del modelo base.
- Soporte de arquitectura MoE con aproximadamente 1,3B parametros activos, lo que reduce el coste computacional por token.
- Inferencia en precision mixta W4A16 con cache KV cuantizada en Q4_0 para las capas MLA.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Despliegue con memoria restringida: el checkpoint empaquetado ocupa aproximadamente 4,8 GiB para el modelo base de 7,9B parametros, lo que permite servir el modelo en GPU de consumo como una RTX 4090 (24 GiB) con margen para cache KV, frente a una version FP16 del mismo tamano que requeriria del orden de 16 GiB solo en pesos.
- Generacion de codigo asistida: dado que el corpus de QAT provino de fuentes Python, el modelo puede usarse como asistente de autocompletado o explicacion de codigo en entornos de desarrollo, aunque con validacion cuidadosa por la limitacion del proceso de cuantizacion.
- Resumen y analisis de documentos largos: la ventana de 131.072 tokens permite procesar contratos, informes o repositorios extensos en una sola llamada, sin troceado agresivo.
- Chat conversacional multilingue en ingles y chino: el modelo mantiene plantilla de chat y soporta conversaciones multi-turno con contexto extendido.
- Prototipado e investigacion sobre cuantizacion: el repositorio incluye `quant_config.json`, el cargador `load_int4.py` y los informes de validacion (`validation_report.json`, `wikitext2_*_report.json`, `run_test_report.json`), lo que lo convierte en referencia reproducible para estudiar QAT sobre arquitecturas hibridas MoE.
- Evaluacion comparativa de perdida de cuantizacion: los datos de WikiText-2 (validation y test) permiten medir el impacto de combinar W4A16 con Q4_0 KV frente al modelo base en FP16.
- Despliegue en entornos sin GPU de gama alta: el formato W4A16 con escalas FP16 reduce el requisito de VRAM, si bien el cargador personalizado impone usar `transformers` con codigo remoto en lugar de librerias como vLLM sin adaptaciones.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las perdidas de modelado de lenguaje (cross-entropy) y perplejidad (PPL) sobre fragmentos de WikiText-2 y sobre fragmentos de Python, comparadas con el modelo base en FP16. No se incluyen resultados de MMLU, HumanEval, GSM8K ni otros conjuntos estandar.

Fragmentos retenidos de Python (12 fragmentos de 128 tokens, 1.536 tokens totales):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2,0258 | 7,582 | — |
| W4A16 PTQ | 2,0838 | 8,035 | +0,0580 |
| W4A16 PTQ + Q4_0 KV | 2,0741 | 7,957 | +0,0483 |
| W4A16 QAT + Q4_0 KV (evaluacion QAT en proceso) | 2,0757 | 7,970 | +0,0499 |
| W4A16 QAT + Q4_0 KV (checkpoint empaquetado recargado con `load_int4.py`, atencion eager) | 2,0422 | 7,708 | +0,0164 |

WikiText-2, split de validacion (`wiki.valid.raw`, 16.384 tokens en 32 fragmentos de 512 tokens):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2,5393 | 12,671 | — |
| W4A16 QAT empaquetado, KV FP16 | 2,5072 | 12,271 | -0,0321 loss / -3,16 % PPL |
| W4A16 QAT empaquetado, KV Q4_0 | 2,5061 | 12,257 | -0,0332 loss / -3,27 % PPL |

WikiText-2, split de test (`wiki.test.raw`, 16.384 tokens en 32 fragmentos de 512 tokens, puntuacion final):

| Configuracion | Loss | PPL | Delta vs FP16 base |
|---|---:|---:|---:|
| FP16 base | 2,7002 | 14,883 | — |
| W4A16 QAT empaquetado, KV FP16 | 2,7107 | 15,040 | +0,0105 loss / +1,05 % PPL |
| W4A16 QAT empaquetado, KV Q4_0 | 2,7199 | 15,179 | +0,0197 loss / +1,99 % PPL |

El autor advierte de que la evaluacion sobre Python tiene solo 1.536 tokens, por que las diferencias pequenas estan dentro del ruido, y de que las cifras de WikiText-2 son perdidas de modelado de lenguaje sin procesar, no los resultados oficiales de benchmarks del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,8 GiB solo para los pesos empaquetados (`model_int4.safetensors`), mas cache KV y activaciones. Con cache KV Q4_0 y contexto largo, el consumo puede crecer de forma significativa respecto al uso con contexto corto.
- GPU recomendadas: el autor realizo el QAT en una RTX 6000D de 85 GiB. Para inferencia, cualquier GPU con mas de 8 GiB puede cargar los pesos, aunque para contexto de 131.072 tokens se recomienda una A100 (40/80 GiB), H100 (80 GiB) o GPU con memoria amplia.
- Cabe en GPU de consumo: si, por ejemplo en una RTX 4090 (24 GiB), RTX 3090 (24 GiB) o tarjetas similares, con limitaciones en la longitud de contexto maxima alcanzable.
- Opciones de despliegue: el autor proporciona un cargador propio (`load_int4.py`) basado en `AutoModelForCausalLM.from_config` y codigo remoto (`modeling_bailing_moe_v3.py`), por lo que el uso estandar es mediante `transformers` con codigo personalizado. No hay formatos GGUF, llama.cpp, Ollama ni vLLM documentados en la informacion.
- Latencia y throughput: el repositorio incluye `run_test_report.json` con una prueba de humo de carga, generacion y throughput, pero en la informacion disponible no se detallan valores numericos concretos de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion disponible | Licencia | Nivel de evaluacion |
|---|---|---|---|---|---|
| Ling-3.0-Tiny-INT4-QAT (esta ficha) | 7,9B totales / ~1,3B activos | 131.072 | INT4 W4A16 + Q4_0 KV (checkpoint propio) | MIT | Perdidas de WikiText-2 y fragmentos Python |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B totales / ~1,3B activos | 131.072 | No especificada en esta informacion | No disponible en esta informacion | Resultados oficiales referenciados en `comparison_table.md`, no reproducidos aqui |
| Alternativas de la misma categoria (MoE de ~7-8B totales con INT4) | No disponible | No disponible | No disponible | No disponible | No disponible |

Dado que la informacion proporcionada no incluye datos de mercado de otros modelos comparables, no se ofrece una comparativa numerica con terceros.

## Limitaciones y advertencias

- El proceso QAT fue de escala reducida (32 pasos, 128 tokens de secuencia, corpus de Python) y especifico de dominio; no garantiza recuperar calidad amplia en ingles, chino, instrucciones o tareas de razonamiento.
- El checkpoint no incluye copia completa BF16/FP16 de los pesos cuantizados: es obligatorio usar `load_int4.py` o reproducir el desempaquetado documentado; cargadores genericos o herramientas como llama.cpp, vLLM u Ollama sin adaptaciones no funcionaran directamente.
- Las diferencias entre la evaluacion QAT en proceso y la del checkpoint recargado estan dentro del ruido de una prueba de 1.536 tokens; los resultados de WikiText-2 tambien son de tamano reducido (16.384 tokens) y ruidosos.
- Las cifras de WikiText-2 son perdidas de modelado de lenguaje, no benchmarks oficiales del modelo base; no deben citarse como MMLU/HumanEval/GSM8K.
- Idiomas soportados limitados a ingles y chino, segun metadatos.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito, por lo que no deben asumirse sin verificar.
- Riesgo de alucinacion y sesgo no evaluado en la informacion disponible; cualquier uso en produccion debe incorporar validacion y pruebas propias.
- Licencia MIT permisiva para uso comercial, pero el modelo base inclusionAI/Ling-3.0-tiny tiene su propia licencia no especificada en esta informacion; conviene revisarla antes de desplegar en produccion.
- Contexto nominal de 131.072 tokens: no se documenta evaluacion de calidad con ventanas largas ni el consumo de memoria con cache KV Q4_0 a esa longitud, por lo que el uso a contexto maximo es incierto y debe medirse empiricamente.
- El repositorio fue renombrado desde `LinaTea/Ling-3.0-Tiny-INT4-FP16`, lo que puede afectar a enlaces o referencias antiguas.

## Enlaces

- Hugging Face: https://huggingface.co/LinaTea/Ling-3.0-Tiny-INT4-QAT
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
