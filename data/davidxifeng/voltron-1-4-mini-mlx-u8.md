# davidxifeng/voltron-1.4-mini-mlx-u8

## Resumen

Voltron-1.4 Mini · Q8 for Kikyo es una conversion cuantizada a 8 bits del modelo Akahsizrr/voltron-1.4-mini, realizada por davidxifeng para su ejecucion en Apple Silicon mediante el runtime Kikyo. El modelo base es un transformer de aproximadamente 2.053 millones de parametros derivado de LiquidAI/LFM3-1.7B, orientado a generacion de texto y conversacion. Esta version concreta aplica cuantizacion affine de grupo 64 en formato `mlx_u8` sobre 144 matrices lineales 2D, reduciendo el archivo de pesos del backbone de 3,71 GiB a 1,97 GiB (-46,9%) y la memoria GPU residente de 3.897 MB a 2.118 MB (-45,7%).

La relevancia de esta ficha radica en que demuestra una via practica para ejecutar modelos de ~2B parametros en hardware Apple con un impacto minimo en calidad: la perplejidad medida sobre un corpus de evaluacion multilingue, codigo, matematicas y ciencia apenas varia (-0,012 de delta PPL) mientras la velocidad de decodificacion aumenta entre un 70% y un 79%. No obstante, el formato de pesos es especifico de Kikyo, por lo que no es directamente compatible con Transformers estandar ni con vLLM; para esos entornos debe usarse el checkpoint original en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de LiquidAI/LFM3-1.7B), con modulos TransmuteLM M8.5 |
| Parametros totales | 2.053.139.200 (~2,05B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine group-64 (`mlx_u8`) para 144 matrices 2D; 143 tensores restantes en BF16 |
| Idiomas soportados | no disponible (el corpus de evaluacion incluye contenido multilingue) |
| Licencia | LFM Open License v1.0 (lfm1.0, "other") |
| Formato de pesos | safetensors (layout especifico de Kikyo, `format=kikyo-voltron-1.4-q8`) |

## Arquitectura y entrenamiento

El modelo base Voltron-1.4 Mini, de Akahsizrr, deriva de LiquidAI/LFM3-1.7B y se distribuye como transformer de ~2,05B parametros. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta release es el esquema de cuantizacion: Kikyo `quantize-voltron --m85` cuantiza 144 matrices lineales 2D (incluyendo `model.embed_tokens` y `lm_head`) a `mlx_u8` affine de grupo 64 con escalas y sesgos BF16 en orden de filas, mientras que los 143 tensores restantes (normas, `gate_proj` de atencion y pesos de convolucion corta) conservan precision BF16. Los 11 ficheros de assets de memoria TransmuteLM M8.5 bajo `transmute_m85/` se mantienen byte a byte sin perdida y respaldados por `mmap` del sistema operativo, sin VRAM GPU adicional para las tablas dispersas. La configuracion, tokenizer, ajustes de generacion y plantilla de chat coinciden con la revision fuente.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento, codigo, matematicas y ciencia: el corpus de evaluacion del autor cubre estas areas y los prompts de codigo, matematicas y fisica produjeron salidas greedy identicas token a token respecto a BF16.
- Soporte multilingue: el corpus de evaluacion incluye contenido multilingue, aunque no se especifica la lista de idiomas.
- Compatibilidad con API HTTP estilo OpenAI y Anthropic mediante `kikyo serve`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse con `kikyo chat` en un Mac con GPU de 10 nucleos y ~2 GB de VRAM, gestionando conversaciones multi-turno sin depender de la nube.
- Generacion de codigo en estaciones de trabajo Apple: con salidas greedy identicas a BF16 en prompts de codigo, es adecuado para autocompletado y generacion de funciones (por ejemplo, comprobacion de primalidad) en entornos de desarrollo locales.
- Servidor local compatible con OpenAI/Anthropic: mediante `kikyo serve` se expone una API HTTP que permite integrar el modelo en herramientas existentes que ya hablan esos protocolos.
- Evaluacion y prototipado de cuantizacion: el esquema `mlx_u8` y las metricas de PPL, KL y coincidencia top-1/top-5 lo convierten en un caso de estudio para medir el impacto de la cuantizacion de 8 bits en modelos de ~2B.
- Razonamiento matematico y cientifico en local: los prompts de matematicas y fisica mantienen fidelidad respecto al modelo BF16, util para asistencia en calculos y explicaciones tecnicas sin conexion.
- Pipelines de inferencia de bajo consumo en Mac: con 2.118 MB de VRAM y 41,36 tok/s de decodificacion en M3, es viable para tareas batch de generacion de texto en equipos con memoria unificada limitada.

## Benchmarks y rendimiento

Evaluacion local en Apple M3 (GPU de 10 nucleos, 100 GB/s) con `voltron-quant-eval` sobre 719 tokens de un corpus multilingue/codigo/matematicas/ciencia, vocabulario completo de 128.000 tokens y M8.5 activado:

| Esquema | VRAM (MB) | PPL | ΔPPL | Mean KL | P99 KL | Top-1 | Top-5 | Logit Cos | Prefill | Decode |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 + BF16 KV (Ref) | 3897,4 | 7,475 | 0,000 | 0,00000 | 0,00000 | 100,00% | 100,00% | 1,000000 | 862,3 tok/s | 23,30 tok/s |
| BF16 + Q8 KV | 3897,4 | 7,482 | +0,007 | 0,00083 | 0,00557 | 99,30% | 100,00% | 0,999882 | 837,5 tok/s | 23,39 tok/s |
| Este Q8 (`mlx_u8` + Q8 KV) | 2118,1 | 7,463 | -0,012 | 0,00132 | 0,00784 | 99,30% | 100,00% | 0,999764 | 907,9 tok/s | 41,36 tok/s |

Resultados end-to-end con `kikyo run --temperature 0 --max-tokens 128` en Apple M3: salidas greedy identicas 128/128 tokens a BF16 en prompts de codigo, matematicas y fisica; velocidad de decodificacion de 37,6–42,8 tok/s (frente a 22,2–23,9 tok/s en BF16, +70%–79%); prefill con prompts cortos de 481–493 tok/s.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.118,1 MB con cuantizacion Q8 y KV Q8 (frente a 3.897,4 MB en BF16).
- GPU recomendadas: Apple Silicon; las mediciones se realizaron en Apple M3 con GPU de 10 nucleos y 100 GB/s de ancho de banda.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente (~2 GB para el modelo y KV en Q8).
- Opciones de despliegue: Kikyo (runtime nativo, con `kikyo chat`, `kikyo run` y `kikyo serve` para API HTTP compatible con OpenAI/Anthropic). No es compatible con vLLM ni Transformers estandar en este formato; para esos entornos debe usarse el checkpoint original en BF16.
- Latencia y throughput estimados: decodificacion de 41,36 tok/s y prefill de 907,9 tok/s en M3 con Q8; en BF16, 23,30 tok/s de decodificacion y 862,3 tok/s de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voltron-1.4 Mini Q8 (este) | ~2,05B | no disponible | PPL 7,463; 41,36 tok/s decode en M3 | LFM Open License v1.0 | Hugging Face, runtime Kikyo en Apple Silicon |
| Akahsizrr/voltron-1.4-mini (BF16) | ~2,05B | no disponible | PPL 7,475; 23,30 tok/s decode en M3 | LFM Open License v1.0 | Hugging Face, Transformers/vLLM |
| LiquidAI/LFM3-1.7B | ~1,7B | no disponible | no disponible | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- El layout de pesos cuantizados es especifico de Kikyo; no puede cargarse directamente en Transformers estandar ni en vLLM. Para esos entornos debe usarse el checkpoint original en BF16.
- La model card marca `inference: false` en los metadatos, aunque documenta comandos de inferencia con Kikyo; conviene verificar la compatibilidad con la version de Kikyo que se utilice.
- La licencia LFM Open License v1.0 impone condiciones para uso comercial; debe revisarse la Seccion 5 antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, longitud de contexto maxima ni lista de idiomas soportados.
- Los benchmarks publicados se limitan a 719 tokens de un corpus propio y a un unico dispositivo (Apple M3); no hay resultados en MMLU, HumanEval, GSM8K ni comparativas con modelos de terceros.
- El modelo no documenta soporte de tool calling, agentes, vision ni audio, lo que limita su uso en flujos que requieran esas capacidades.
- La cuantizacion introduce una ligera degradacion en coincidencia top-1 (99,30% frente a 100,00% en BF16) y en similitud de logits (0,999764), aunque la perplejidad no empeora.

## Enlaces

- Hugging Face: https://huggingface.co/davidxifeng/voltron-1.4-mini-mlx-u8
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.4-mini
- Revision fuente citada: https://huggingface.co/Akahsizrr/voltron-1.4-mini/tree/6482c5a2dd90afd8170c7e946882a620f79fbded
- Runtime Kikyo: https://github.com/davidxifeng/kikyo
- Modelo upstream LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
