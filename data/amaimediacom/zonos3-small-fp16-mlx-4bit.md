# AMAImediacom/ZONOS3-Small-FP16-MLX-4bit

## Resumen

ZONOS3-Small-FP16-MLX-4bit es una cuantizacion en 4 bits afines (group_size=64) del modelo Zyphra/ZONOS3-Small, publicada por AMAImediacom para la libreria MLX. El modelo base es un sistema text-to-speech y any-to-any con arquitectura `Zonos3SmallForConditionalGeneration` (model_type `zonos3_small`), 48 capas, 256 expertos con 8 activos por token, 2560 dimensiones ocultas y un total de aproximadamente 61B parametros con 3.9B activos. Soporta 128 idiomas y genera audio mediante 10 codebooks.

La cuantizacion reduce el peso de los tensores con `ndim >= 2`, `shape[-1] % 64 == 0` y `size >= 1024` a valores de 4 bits empaquetados en U32 con escalas y sesgos en F16, manteniendo el resto en FP16. El repositorio se estructura en 6 ficheros de componentes cuantizados y 7 shards de expertos, todos estrictamente por debajo de 5 GB para facilitar la descarga y carga en entornos con memoria limitada. La licencia es Apache-2.0, heredada del modelo original.

Es relevante porque permite ejecutar un modelo de sintesis de voz multilingue de gran escala (61B totales, 3.9B activos) en hardware Apple Silicon mediante MLX, con una huella de memoria reducida respecto a los pesos FP16 originales. El autor advierte que la inferencia no se ejecuto durante la publicacion y que los cargadores MLX/zonos3 deben soportar el esquema de cuantizacion affine 4-bit group64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zonos3SmallForConditionalGeneration (transformer MoE, 48 capas, 2560 hidden) |
| Parametros totales | Aproximadamente 61B (10.036.752.640 segun metadatos del Hub; el model card indica ~61B totales) |
| Parametros activos | Aproximadamente 3.9B (8 de 256 expertos por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group_size=64, bits=4, mode="affine"; tensores restantes en F16 |
| Idiomas soportados | 128 idiomas (multilingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (U32 para k empaquetado, F16 para scales/biases y tensores no cuantizados); indice en model.safetensors.index.json |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 48 capas, 256 expertos y 8 expertos activos por token, con dimension oculta de 2560. La clase es `Zonos3SmallForConditionalGeneration` y el model_type `zonos3_small`. El modelo realiza tareas de text-to-speech y any-to-any, generando audio a traves de 10 codebooks. Incluye componentes separados para encoder de codec, decoder de codec, wave encoder, refcomp y teacher, ademas de los shards de expertos (`l1.w13/l1.w2` hasta `l47.w13/l47.w2`).

La cuantizacion se aplica exclusivamente a tensores con `ndim >= 2`, `shape[-1] % 64 == 0` y `size >= 1024`, usando `mlx.core.quantize(w, bits=4, group_size=64, mode="affine")` sobre el valor FP16. Los valores BF16 originales que exceden el maximo de FP16 (65504) se saturan a +/-65504 antes de la cuantizacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue en 128 idiomas.
- Generacion any-to-any con 10 codebooks de audio.
- Componentes de codificacion y decodificacion de audio (codec_encoder, codec_decoder, wave_encoder).
- Soporte de referencias de voz mediante el componente refcomp.
- Compatibilidad con la libreria MLX para ejecucion en Apple Silicon.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision en la informacion disponible.

## Casos de uso

- Doblaje multilingue automatizado: el modelo forma parte de la plataforma NOESIS Professional Multilingual Dubbing Automation Platform y puede generar voz en 128 idiomas para doblaje de contenido audiovisual.
- Sintesis de voz en dispositivos Apple Silicon: la cuantizacion 4-bit MLX permite ejecutar un modelo de 61B totales con 3.9B activos en hardware con memoria unificada limitada.
- Generacion de audiolibros y narracion: el componente de 10 codebooks y el soporte de referencias de voz permiten producir narraciones con timbre controlado.
- Clonacion o adaptacion de voz con referencia: el componente refcomp permite condicionar la salida a una referencia de voz concreta.
- Integracion en pipelines de produccion de audio: los componentes separados (encoder/decoder de codec, wave encoder) permiten encadenar codificacion, generacion y decodificacion en flujos personalizados.
- Investigacion en modelos MoE de audio: la disponibilidad de pesos cuantizados en shards de menos de 5 GB facilita la experimentacion y el analisis de la arquitectura MoE de 256 expertos.
- Prototipado de asistentes de voz multilingues: la ventana de 128 idiomas permite construir interfaces de voz sin modelos separados por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio completo ocupa 36.0 GB; cada fichero safetensors es estrictamente inferior a 5 GB, lo que permite cargas parciales o por componentes.
- GPU recomendadas: no disponibles en la informacion. El formato MLX esta orientado a Apple Silicon (memoria unificada).
- Cabe en consumer GPU: no disponible; el autor menciona que su hardware local es una RTX 3060 Laptop de 6 GB, pero no confirma que este modelo cuantizado se ejecute en ella.
- Opciones de despliegue: libreria MLX (`mlx.core.quantize` / `mx.dequantize`); cargadores zonos3 que soporten el esquema affine 4-bit group64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la inferencia no se ejecuto durante la publicacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ZONOS3-Small-FP16-MLX-4bit (esta ficha) | ~61B totales / 3.9B activos | No disponible | 128 | Apache-2.0 | safetensors MLX 4-bit |
| Zyphra/ZONOS3-Small (original) | ~61B totales / 3.9B activos | No disponible | 128 | Apache-2.0 | safetensors FP16/BF16 |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- La inferencia no se ejecuto durante la publicacion; no hay validacion de calidad de audio generado.
- Los cargadores MLX/zonos3 deben comprender el esquema affine 4-bit group64 con triples `k`/`k.scales`/`k.biases` y leer los ficheros de componentes y shards de expertos listados.
- No se descargo el conjunto completo de archivos upstream (144 ficheros, incluidos gguf/nvfp4/q8 y los 95 `model-*.safetensors` originales); esta publicacion se construye desde los pesos locales verificados en el layout `zonos3-1`.
- Los valores BF16 que exceden 65504 se saturan a +/-65504, lo que introduce un error acotado en esos tensores.
- El model card del autor incluye un banner de donaciones y solicitud de financiacion para cuantizaciones; no es una limitacion tecnica pero conviene tenerlo en cuenta al evaluar la procedencia.
- No se documentan sesgos conocidos, riesgo de alucinacion ni restricciones comerciales especificas mas alla de la licencia Apache-2.0.
- La longitud de contexto no esta disponible, lo que limita la planificacion de casos de uso con entradas largas.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImediacom/ZONOS3-Small-FP16-MLX-4bit
- Organizacion: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/AMAImediacom
- Boosty: https://boosty.to/amaimediacom
- DonateX: https://donatex.gg/widgets/donation-goal/89bc59e8-b69c-467a-9aa0-5e1c3f8842d6
- DonationAlerts: https://www.donationalerts.com/r/djbionicl
