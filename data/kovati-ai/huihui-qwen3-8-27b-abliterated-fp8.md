# kovati-ai/Huihui-Qwen3.8-27B-abliterated-FP8

## Resumen

Huihui-Qwen3.8-27B-abliterated-FP8 es una cuantizacion block-wise en FP8 (e4m3) del modelo abliterado (sin rechazos) huihui-ai/Huihui-Qwen3.8-27B-abliterated, que a su vez deriva de Qwen/Qwen3.8-27B. La conversion la firma Kovati (kovati-ai), no huihui-ai, y mantiene exactamente el mismo formato de cuantizacion, el mismo `quantization_config` y el mismo conjunto de capas sin cuantizar que el checkpoint oficial Qwen3.8-27B-FP8, de modo que carga en cualquier entorno donde lo haga este ultimo.

El objetivo de esta ficha es doble: reducir el peso del modelo de 52 GB (BF16) a 30,9 GB (FP8) y permitir su despliegue en GPUs Ampere (RTX 30xx, A-series) mediante la ruta Marlin FP8 de vLLM, que no dispone de FP8 nativo (compute capability inferior a 8.9). Incorpora arquitectura hibrida con capas de atencion lineal Gated DeltaNet y una torre de vision, con 27.781.427.952 parametros totales y contexto de hasta 131.072 tokens en la configuracion probada.

Es relevante ahora porque demuestra como cuantizar en FP8 modelos con proyecciones de atencion lineal de dimension reducida sin romper el requisito de anchura multiple de 64 del kernel Marlin, un problema que afecta a cualquier intento de usar `--quantization fp8` sobre esta familia. Ademas, al ser un modelo abliterado, elimina el comportamiento de rechazo del modelo base, lo que lo hace util para investigacion sobre alineacion y para aplicaciones donde el filtrado se gestiona en la capa de aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con atencion lineal Gated DeltaNet y atencion completa; incluye torre de vision y capa MTP (multi-token prediction) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (configuracion probada con TP=2 y `--max-model-len 131072`) |
| Tipos de cuantizacion | FP8 e4m3 block-wise (bloques de peso 128x128, escalas de activacion dinamicas); pesos BF16 en capas seleccionadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato `quant_method: fp8` compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura hibrida que combina capas de atencion lineal Gated DeltaNet (`linear_attn.in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_a`, `in_proj_b`, `conv1d`, `A_log`, `dt_bias`) con capas de atencion completa, repartidas en 64 capas de decoder mas una capa MTP. Incluye una torre de vision que habilita la entrada de imagen y texto, coherente con el pipeline `image-text-to-text`.

Sobre el entrenamiento original no se aportan datos en la informacion disponible: no se especifican tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La innovacion tecnica documentada en esta ficha es la cuantizacion: se cuantizan en FP8 407 tensores (`q/k/v/o_proj`, `linear_attn.in_proj_qkv`, `in_proj_z`, `out_proj`, `mlp.gate/up/down_proj` en las 64 capas y la capa MTP), mientras se mantienen en BF16 `linear_attn.in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`, todas las normas, `embed_tokens`, `lm_head`, el `fc` del MTP y la torre de vision completa. Las escalas son `weight_scale_inv` en BF16 por bloque, con `W ≈ q × scale` y `scale = block_absmax / 448`. No se uso calibracion: solo redondeo de pesos, con escalas de activacion dinamicas en tiempo de ejecucion. El peor error relativo de peso es 0,0265 en `layers.31.mlp.down_proj`.

La decision de mantener `in_proj_a/b` en BF16 responde a una restriccion del kernel Marlin: cada capa cuantizada debe tener un slice por GPU multiplo de 64 en anchura, y estas proyecciones (48 filas, fusionadas a 96) generan 48, 24 o 96 segun el reparto, lo que provoca fallo de carga en cualquier layout de tensor o pipeline parallelism. El script de conversion `convert-fp8-block.py` se incluye en el repositorio y funciona solo en CPU, sin datos de calibracion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y modo de pensamiento (el ejemplo de vLLM usa `--reasoning-parser qwen3`).
- Generacion de codigo, con soporte de tool calling y parser `qwen3_coder`.
- Entrada de imagen y texto (pipeline `image-text-to-text`), aunque el ejemplo de despliegue recomienda `--language-model-only` para ahorrar memoria.
- Tool calling y function calling mediante `--enable-auto-tool-choice`.
- Capacidades de agente y razonamiento multi-paso, heredadas del modelo base.
- Modelo abliterado: responde a solicitudes que el modelo original rechazaria.
- Capacidades multilingues: no disponible en detalle.

## Casos de uso

- Investigacion sobre alineacion y rechazos: el modelo permite estudiar el comportamiento del modelo base sin la capa de refusal, comparando respuestas con la version original y midiendo el efecto de la abliteracion en distintas categorias de prompt.
- Despliegue en infraestructura Ampere existente: con 30,9 GB en FP8 y la ruta Marlin de vLLM, se puede servir en 2x RTX A5500 de 24 GB con NVLink, aprovechando hardware que no soporta FP8 nativo y que de otro modo requeriria BF16 (52 GB).
- Atencion al cliente con contexto largo: los 131.072 tokens de contexto permiten mantener historiales extensos y documentacion de producto en la misma ventana, con KV cache de 184k tokens en la configuracion TP=2 documentada.
- Generacion de codigo en pipelines: el soporte de tool calling con parser `qwen3_coder` y el modo de razonamiento permiten integrarlo en flujos de CI/CD o asistentes de IDE que invocan herramientas externas.
- Procesamiento de documentos con imagen: al conservar la torre de vision en BF16, puede extraer informacion de capturas, formularios o diagramas, omitiendo `--language-model-only` cuando se requiera entrada visual.
- Evaluacion de cuantizacion: sirve como referencia para medir la degradacion de calidad de FP8 block-wise frente a BF16 en un modelo hibrido con atencion lineal, dado que el autor documenta el error de peso pero no ejecuto benchmarks.
- Despliegue dual en un mismo nodo: segun el autor, puede convivir con el checkpoint Coder390 FP8, un modelo por par NVLink, lo que facilita entornos con dos especializaciones (chat general y codigo) en el mismo servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ninguna suite de benchmarks sobre este checkpoint y que la calidad es la del modelo fuente menos el redondeo FP8.

Los unicos datos de rendimiento documentados son de despliegue:

| Metrica | Valor |
|---|---|
| Layout probado | 4x RTX A5500 24 GB (Ampere, SM 8.6, pares NVLink), vLLM 0.23.0, driver 595 |
| Kernel seleccionado | `MarlinFP8ScaledMMLinearKernel` (weight-only FP8) |
| Pesos por GPU (TP=2) | 14,3 GiB |
| KV cache | 184k tokens |
| Contexto maximo | 131.072 tokens |
| Decodificacion, 1 peticion | ~41 tok/s |

## Requisitos de hardware

- VRAM estimada: 30,9 GB de pesos en FP8; con TP=2 el autor reporta 14,3 GiB de pesos por GPU y 184k tokens de KV cache con `--gpu-memory-utilization 0.92`.
- GPUs recomendadas: 2x RTX A5500 24 GB con NVLink es la configuracion validada; tambien cabe en GPUs con FP8 nativo (H100, H200, L40S, Ada Lovelace) donde vLLM usara kernels FP8 nativos.
- Consumer GPU: si, en RTX 30xx y A-series mediante Marlin FP8; en RTX 40xx y superiores con FP8 nativo. En una sola GPU de 24 GB no caben los pesos completos (30,9 GB), por lo que se requiere al menos 2 GPUs o cuantizacion adicional.
- Opciones de despliegue: vLLM (ruta validada; no pasar `--quantization`, se lee de `config.json`); llama.cpp, Ollama y TGI no estan documentados para este checkpoint FP8.
- Latencia y throughput: ~41 tok/s en decodificacion con una peticion sobre el layout TP=2 descrito; no se aportan datos de throughput agregado ni de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| kovati-ai/Huihui-Qwen3.8-27B-abliterated-FP8 | 27,78 B | 131.072 | FP8 e4m3 block-wise | Apache-2.0 | Este checkpoint; abliterado; sin benchmarks |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated | 27,78 B | no disponible | BF16 (52 GB) | Apache-2.0 | Modelo fuente; abliteracion solo en capas 18-51; MTP y vision sin modificar |
| Qwen/Qwen3.8-27B-FP8 | 27,78 B | no disponible | FP8 e4m3 block-wise | Apache-2.0 | Checkpoint oficial de referencia; con rechazos; mismo formato y capas sin cuantizar |
| Qwen/Qwen3.8-27B | 27,78 B | no disponible | BF16 | Apache-2.0 | Modelo base original, con comportamiento de rechazo intacto |

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo se ha eliminado, por lo que cumplira solicitudes que el modelo original declinaria. La responsabilidad de uso y del filtrado en la aplicacion recae en el desplegador.
- La abliteracion solo afecta a las capas 18 a 51; las 15 primeras capas, el MTP y la parte visual no se modificaron, lo que puede producir un comportamiento de rechazo residual o inconsistente.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks; la calidad es la del modelo fuente menos el error de redondeo FP8 (peor tensor con error relativo 0,0265).
- Sin calibracion: las escalas de activacion son dinamicas en tiempo de ejecucion, lo que puede introducir variabilidad segun la carga.
- Limitaciones de idioma: no se documentan los idiomas soportados.
- La cuantizacion la realizo Kovati, no huihui-ai; los problemas del convertidor FP8 deben reportarse en el repositorio de Kovati, no en el upstream.
- En GPUs sin FP8 nativo se depende del kernel Marlin; no se garantiza el mismo rendimiento en otros layouts de paralelismo distintos de TP=2.
- El ejemplo de despliegue usa `--language-model-only`, que desactiva la torre de vision; para entrada de imagen hay que omitir esa opcion y contar con memoria adicional.
- Licencia Apache-2.0, que permite uso comercial, pero las advertencias de uso del modelo original siguen aplicandose sin cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kovati-ai/Huihui-Qwen3.8-27B-abliterated-FP8
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Revision concreta del modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated/commit/739e3c5b89849f6c238ce1e5b70008612ae42cdd
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint oficial FP8 de referencia: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
- Checkpoint hermano Coder390: https://huggingface.co/kovati-ai/Huihui-Qwen3.8-27B-Coder390-EfficientThink-abliterated-FP8
- Repositorio de abliteracion: https://github.com/Sumandora/remove-refusals-with-transformers
- Perfil del autor de la cuantizacion: https://huggingface.co/kovati-ai
- Perfil de huihui-ai: https://huggingface.co/huihui-ai
