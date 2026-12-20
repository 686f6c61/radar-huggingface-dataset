# felledsequoia/Muse-Glimmer-1.5-30B-Uncensored-W4A16

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-W4A16 es una cuantizacion a 4 bits de los pesos (W4A16) del modelo OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado de Meta's Muse Glimmer 1.5 30B con la direccion de rechazo eliminada (abliterated). El modelo lo publica el usuario felledsequoia en Hugging Face y esta pensado para servir con vLLM en GPUs Ampere o superiores mediante kernels Marlin, en formato `compressed-tensors`. La cuantizacion se aplica unicamente a las capas lineales del modelo de texto; el vision tower, los embeddings, el `lm_head` y las normalizaciones se mantienen en BF16.

El pipeline declarado es `image-text-to-text`, por lo que el modelo conserva capacidad multimodal (entrada de imagen y texto). El repo ocupa 22,2 GB frente a los 59,6 GB del modelo BF16 de origen, lo que permite desplegarlo en configuraciones de dos GPUs de consumo como 2x RTX 3090 con tensor parallelism 2. La edicion de "uncensoring" se realizo sobre los pesos BF16 originales y se propaga a traves de la cuantizacion, de modo que no requiere parches en tiempo de ejecucion.

Es relevante porque combina tres cosas poco frecuentes a la vez: un modelo multimodal de 30B, una cuantizacion W4A16 lista para vLLM con kernels Marlin y decodificacion especulativa compatible con un drafter oficial (Muse-Glimmer-1.5-30B-assistant, DFlash-2). El autor publica mediciones de rendimiento y perplejidad del propio build.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision tower; detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65536 tokens (segun el comando de ejemplo con `--max-model-len 65536`) |
| Tipos de cuantizacion | int4 simetrico, group size 128, GPTQ W4A16 en capas lineales del modelo de texto; vision tower, embeddings, `lm_head` y norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | muse-glimmer-license (licencia "other" de Meta para Muse Glimmer 1.5) |
| Formato de pesos | safetensors en formato `compressed-tensors` (GPTQ) |

## Arquitectura y entrenamiento

El modelo base es Meta's Muse Glimmer 1.5 30B, un modelo multimodal de tipo image-text-to-text. Sobre ese base, OpenUncensored aplico una edicion de "abliteration" (eliminacion de la direccion de rechazo) en los pesos BF16, y felledsequoia cuantizo despues esos pesos a int4 con GPTQ en formato `compressed-tensors`, dejando en BF16 el vision tower, los embeddings, el `lm_head` y las capas de normalizacion.

La calibracion de la cuantizacion se realizo con 128 muestras de 2048 tokens de `HuggingFaceH4/ultrachat_200k` usando `llm-compressor` 0.16.0. El resultado son 21 GB de pesos frente a 59,6 GB del BF16 de origen. El autor no detalla la arquitectura interna (numero de capas, dimensiones, atencion, etc.) ni los datos de entrenamiento originales de Muse Glimmer 1.5; esa informacion no esta disponible en la model card proporcionada. Si se documenta el uso de decodificacion especulativa con el drafter oficial Muse-Glimmer-1.5-30B-assistant (metodo DFlash-2, 8 tokens especulativos).

## Capacidades

- Generacion de texto conversacional multi-turno, con pipeline `image-text-to-text`.
- Entrada multimodal: imagenes y texto (vision tower conservado en BF16).
- Razonamiento con modo de esfuerzo configurable ("reasoning effort low" en las mediciones) y parser de razonamiento `muse_glimmer` en vLLM.
- Tool calling / function calling: el comando de ejemplo activa `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Decodificacion especulativa con drafter DFlash-2 (8 tokens especulativos), compatible con vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento de rechazo eliminado (uncensored/abliterated): el modelo no aplica las negativas tipicas del modelo original.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, productos, documentos) gracias a su ventana de 65536 tokens y al pipeline image-text-to-text.
- Asistente de codigo en produccion: con tool calling y parser dedicado, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de parches o consulta de herramientas; las mediciones del autor reportan 151,5 tok/s en tareas de codigo con el drafter.
- Analisis de documentos tecnicos con imagenes: extraccion y razonamiento sobre diagramas, tablas o capturas junto con texto largo, aprovechando el contexto de 64K tokens.
- Despliegue en infraestructura de consumo: al ocupar 21 GB en int4, cabe en 2x RTX 3090 con tensor parallelism 2, lo que permite servir un modelo de 30B multimodal en hardware no empresarial.
- Razonamiento matematico asistido: las mediciones del autor reportan 184,5 tok/s en tareas de matematicas con el drafter DFlash-2, adecuado para generacion de soluciones paso a paso.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve como objeto de estudio para comparar comportamiento con y sin direccion de rechazo frente al modelo original de Meta.
- Generacion de contenido sin filtros editoriales: casos donde el modelo base rechazaria peticiones legitimas (ficcion, analisis de temas sensibles) y se necesita un modelo sin esas negativas, bajo responsabilidad del usuario.

## Benchmarks y rendimiento

El autor publica mediciones propias en 2x RTX 3090, tensor parallel 2, 250 W por tarjeta, reloj limitado a 1400 MHz, un stream, temperatura 0, 600 tokens, reasoning effort low y drafter Muse-Glimmer-1.5-30B-assistant (DFlash-2, 8 tokens):

| Build | Prosa (tok/s) | Codigo (tok/s) | Matematicas (tok/s) | Perplejidad, texto nuevo | Perplejidad, texto memorizado |
|---|---|---|---|---|---|
| BF16 origen, FP8 al cargar, sin drafter | 38,7 | 37,5 | 29,1 | 7,196 | 1,347 |
| Este build (GPTQ W4A16) + drafter DFlash-2 | 84,7 | 151,5 | 184,5 | 7,453 | 1,676 |

La perplejidad se midio con `prompt_logprobs` de vLLM (menor es mejor). El "texto nuevo" son 2691 tokens de notas tecnicas escritas tras el lanzamiento del modelo; el autor indica que la cuantizacion int4 cuesta un 3,6% en esa metrica. El "texto memorizado" es una licencia y codigo de la stdlib de Python que el modelo probablemente vio textualmente; el autor senala que la cuantizacion penaliza mas el recuerdo de texto memorizado y que esa columna debe leerse como peor caso. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 21 GB de pesos en int4, mas la KV cache en BF16 para el contexto configurado; el despliegue medido usa 2x RTX 3090 (24 GB cada una) con tensor parallelism 2.
- GPU recomendadas: Ampere o superiores para los kernels Marlin de vLLM (RTX 3090, A100, H100, etc.). En Ampere hay que mantener la KV cache en BF16 porque el kernel de contexto DFlash de vLLM usa fp8 e4m3, que Ampere no soporta.
- Cabe en GPU de consumo: si, en 2x RTX 3090 con tensor parallelism 2; no se documenta un despliegue en una sola GPU de consumo.
- Opciones de despliegue: vLLM con soporte para Muse Glimmer (build especifico segun la guia de Meta), formato `compressed-tensors` con kernels Marlin; el autor no menciona llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun las mediciones del autor, 84,7 tok/s en prosa, 151,5 tok/s en codigo y 184,5 tok/s en matematicas con el drafter DFlash-2 en 2x RTX 3090 a 250 W y 1400 MHz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Muse-Glimmer-1.5-30B-Uncensored-W4A16) | 30B (no verificado) | 65536 | int4 GPTQ W4A16, compressed-tensors | muse-glimmer-license | Multimodal, abliterated, drafter DFlash-2 |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | 30B (no verificado) | no disponible | BF16 | muse-glimmer-license | Modelo base sin cuantizar; 59,6 GB |
| Meta Muse Glimmer 1.5 30B (original) | 30B (no verificado) | no disponible | BF16 | licencia de Meta | Modelo original con comportamiento de rechazo intacto |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | licencia de Meta | Drafter DFlash-2 para decodificacion especulativa |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo tiene el comportamiento de rechazo eliminado (abliterated); el autor declara que la responsabilidad de uso recae en el usuario y que se aplica la misma licencia y politica de uso que Meta's Muse Glimmer 1.5 (`LICENSE`, `USAGE_POLICY.md`).
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de fidelidad; la perplejidad en texto nuevo aumenta un 3,6% respecto al BF16 y en texto memorizado empeora de 1,347 a 1,676.
- La cuantizacion int4 penaliza especialmente el recuerdo de texto memorizado, lo que puede afectar a tareas que dependan de reproducir contenido visto literalmente.
- En Ampere es obligatorio mantener la KV cache en BF16; el kernel de contexto DFlash usa fp8 e4m3, no disponible en esa arquitectura.
- Requiere un build de vLLM con soporte para Muse Glimmer (segun la guia de Meta); no hay constancia de soporte en llama.cpp, Ollama o TGI.
- Idiomas soportados no disponibles; sesgos conocidos no documentados en la informacion proporcionada.
- El recuento de parametros (30B) procede del nombre del modelo y no esta verificado.
- El modelo se sirve con `--language-model-only` en el ejemplo del autor, lo que sugiere que el despliegue medido no usa el vision tower; la capacidad multimodal existe en los pesos pero no se documenta su rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/felledsequoia/Muse-Glimmer-1.5-30B-Uncensored-W4A16
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Drafter oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Licencia: LICENSE (referenciada en la model card, no se proporciona URL directa)
- Politica de uso: USAGE_POLICY.md (referenciada en la model card, no se proporciona URL directa)
- Guia de inicio de Meta para Muse Glimmer: referenciada en la model card, no se proporciona URL directa
