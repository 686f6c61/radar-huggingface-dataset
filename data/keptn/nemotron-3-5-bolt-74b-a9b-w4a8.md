# keptn/nemotron-3.5-bolt-74b-a9b-w4a8

## Resumen

Nemotron 3.5 Bolt 74B-A9B W4A8 es una cuantizacion del modelo multimodal NVIDIA Nemotron 3.5 Bolt 74B-A9B (arquitectura MoE con 74.000 millones de parametros totales y 9.000 millones activos), empaquetada como un unico fichero de 43,10 GiB para el motor de inferencia radiance sobre GPUs AMD RDNA4. La publica el usuario keptn, no NVIDIA, y combina expertos en 4 bits con el resto de capas lineales en entero de 8 bits, ademas del drafter LiLiCorr de NVIDIA para decodificacion especulativa y la torre de vision RADIO.

El modelo resuelve el problema de ejecutar un MoE multimodal de gran tamano en hardware consumer y profesional AMD (una o dos tarjetas de 32 GB, probado en Radeon AI PRO R9700), algo que hasta ahora requeria pilas CUDA o configuraciones de mayor VRAM. Con 262.144 tokens de contexto, soporte de imagen y texto, y un coste de calidad medido muy bajo frente al original en bf16 (KL medio de 0,00399 sobre MT-Bench), se posiciona como una opcion practica para despliegues ROCm/RDNA4.

Es relevante ahora porque el ecosistema AMD empieza a tener motores de inferencia maduros (radiance 2.2.0) y porque el formato W4A8 con decodificacion especulativa permite velocidades de decodificacion de 71,4 tokens/s en una tarjeta y 211,4 tokens/s en dos, cifras competitivas para un modelo de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + vision), post-entrenado desde Nemotron 3.5 Super VL 120B-A12B |
| Parametros totales | 74B |
| Parametros activos | 9B (A9B) |
| Longitud de contexto | 262.144 tokens (hasta 65.536 recomendado para velocidad) |
| Tipos de cuantizacion | W4A8: expertos 4 bits (escala por cada 64 pesos), resto de capas lineales int8 (escala por cada 128 pesos) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | `.rad` (formato propietario de radiance), fichero unico de 43,10 GiB |
| Vision | Torre RADIO (image-text-to-text) |
| Decodificacion especulativa | Drafter LiLiCorr de NVIDIA, 7 tokens de borrador |
| Motor de inferencia | radiance 2.2.0 o superior (ROCm, AMD RDNA4) |
| Tamano del repo | 92,4 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 74.000 millones de parametros totales y 9.000 millones activos por token, post-entrenado por NVIDIA a partir de Nemotron 3.5 Super VL 120B-A12B. Incorpora una torre de vision RADIO que permite entrada de imagen y texto, y un drafter LiLiCorr entrenado sobre bloques de 8 tokens para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF/DPO en la informacion proporcionada.

La cuantizacion W4A8 aplica 4 bits a los expertos con una escala por cada 64 pesos (redondeo al mas cercano) y entero de 8 bits al resto de capas lineales con una escala por cada 128 pesos. La version 1.1 (2026-11-16) sustituye el FP8 por bloque de la version 1.0 por int8, ya que radiance 2 no soporta FP8 por bloque; los expertos se mantienen identicos. El fichero se distribuye como un unico `.rad` de 43,10 GiB pensado para el motor radiance sobre ROCm y GPUs RDNA4.

## Capacidades

- Generacion de texto y razonamiento general con modo "thinking" opcional (desactivado por defecto, activable por peticion mediante `enable_thinking`).
- Comprension de imagenes: pipeline image-text-to-text con torre de vision RADIO.
- Decodificacion especulativa integrada con el drafter LiLiCorr (7 tokens de borrador, tasa de aceptacion del 20 al 75 % segun el tipo de texto).
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Soporte de plantilla de chat y sampling configurable (temperatura 1.0, top_p 0.95 recomendados por NVIDIA).
- Audio y video: la model card indica que no se han medido; no se confirma soporte.
- Tool calling / function calling y capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener conversaciones multi-turno con historial largo y documentos de referencia adjuntos, sin truncar el contexto.
- Analisis de documentos con imagenes: al aceptar entrada image-text-to-text, puede procesar facturas, capturas o formularios escaneados junto con instrucciones textuales en un mismo prompt.
- Asistente de codigo en estaciones de trabajo AMD: el modelo se ejecuta en una Radeon AI PRO R9700 de 32 GB, lo que permite integrarlo en entornos de desarrollo con GPU AMD sin depender de CUDA.
- Procesamiento por lotes de alto rendimiento: en dos tarjetas alcanza 368 tokens/s con 4 streams, adecuado para tareas de resumen o extraccion de informacion a gran escala.
- Razonamiento multi-paso con modo thinking: activando `enable_thinking` por peticion se obtienen cadenas de razonamiento para tareas de analisis complejo, manteniendo el modo rapido para consultas simples.
- Despliegue en infraestructura ROCm existente: el formato `.rad` y el contenedor `stilldeadcode/radiance:2.2.0` simplifican el despliegue en clusters con GPUs AMD RDNA4.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL frente al bf16 original, util para decidir entre esta variante W4A8 y alternativas como iq8r o iq2.

## Benchmarks y rendimiento

Calidad frente al original bf16 en las 80 preguntas de MT-Bench (ambos turnos), medida con `--kld-ref` sobre 41.586 tokens de respuesta, version 1.1 en dos tarjetas con KV en bf16:

| Metrica | Este fichero (W4A8) | Version 1.0 | iq8r | iq2-nvidia |
|---|---|---|---|---|
| KL medio | 0,00399 | 0,00503 | 0,00122 | 0,0416 |
| KL percentil 99 | 0,0479 | 0,0602 | 0,0163 | 0,468 |
| Token top identico | 98,1 % | 97,9 % | 99,0 % | 94,2 % |
| Ratio de perplejidad | x1,000 | x1,000 | x1,000 | x1,017 |

Velocidad en Radeon AI PRO R9700 a 300 W, radiance 2.1.0 con PR #389, KV en bf16, 7 tokens de borrador, thinking desactivado, BetterBench 0.6.1, temperatura 0,7 (mediana de tokens por segundo):

| Metrica | 1 tarjeta | 2 tarjetas |
|---|---|---|
| Decodificacion, un stream | 71,4 | 211,4 |
| Prefill a 24k tokens | 2.158 | 5.485 |
| 4 streams, total | 60 | 368 |

Memoria de contexto (KV en bf16, `max-model-len: 262144`, tokens totales compartidos entre secuencias):

| Configuracion | 2 secuencias | 4 secuencias | 8 secuencias |
|---|---|---|---|
| 1 tarjeta | 524.288 | 730.112 | 661.776 |
| 2 tarjetas | 462.848 | 376.320 | no cabe |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 43,10 GiB; con una tarjeta de 32 GB parte de los expertos se alojan en memoria host (`placement: expert_tiered`, `host-pool-mib: 40960`, es decir, 40 GiB de RAM libre).
- GPU probada: Radeon AI PRO R9700 (32 GB, RDNA4) a 300 W; configuracion de una o dos tarjetas.
- Cuatro tarjetas: no medidas.
- Cabe en GPU consumer AMD RDNA4 de 32 GB; no hay datos para GPUs consumer de 16 GB o menos.
- Despliegue: exclusivamente mediante el motor radiance 2.2.0 o superior (imagen Docker `stilldeadcode/radiance:2.2.0`), sobre ROCm. No hay soporte de vLLM, llama.cpp, Ollama ni TGI para el formato `.rad`.
- Throughput: 71,4 tokens/s en un stream con una tarjeta y 211,4 con dos; prefill de 2.158 y 5.485 tokens/s a 24k tokens respectivamente.
- Latencia: no se publican cifras de latencia por peticion; la decodificacion especulativa con 7 tokens de borrador acelera la generacion con una tasa de aceptacion del 20 al 75 %.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| keptn/nemotron-3.5-bolt-74b-a9b-w4a8 | 74B totales, 9B activos | 262.144 | `.rad` W4A8 | AMD RDNA4, radiance | openmdw-1.1 |
| keptn/nemotron-3.5-bolt-74b-a9b-iq8r | 74B totales, 9B activos | no disponible | iq8r | no disponible | openmdw-1.1 |
| keptn/nemotron-3.5-bolt-74b-iq2-nvidia | 74B totales, 9B activos | no disponible | iq2 | no disponible | openmdw-1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16 | 74B totales, 9B activos | no disponible | bf16 | CUDA / multiplataforma | openmdw-1.1 |

Frente a iq8r, esta variante W4A8 tiene mayor error de cuantizacion (KL medio 0,00399 frente a 0,00122) pero menor tamano de fichero y mayor velocidad potencial; frente a iq2-nvidia, la calidad es claramente superior (KL medio 0,00399 frente a 0,0416) a costa de mas memoria. El original en bf16 exige mucha mas VRAM y no esta pensado para RDNA4 con radiance.

## Limitaciones y advertencias

- Las mediciones de velocidad, calidad y memoria se realizaron con radiance 2.1.0 y el PR #389, no con la version 2.2.0 final; en 2.2.0 solo se ha probado en dos tarjetas (arranque, respuesta y lectura de imagen).
- Las cuatro tarjetas no se han medido.
- El drafter acepta entre el 20 y el 75 % de sus tokens de borrador segun el tipo de texto: prosa la tasa mas baja y JSON la mas alta.
- Con una tarjeta se necesitan 40 GiB de memoria host libre para los expertos, lo que condiciona el despliegue.
- La velocidad se midio con `max-model-len: 65536` y la memoria con 262.144; no se pueden asumir ambas cifras simultaneamente sin ajustar la configuracion.
- Con dos tarjetas, 8 secuencias no caben junto a los expertos.
- Imagenes, audio y video no se han medido; el soporte de audio y video no esta confirmado.
- La licencia openmdw-1.1 esta etiquetada como "other" en Hugging Face; conviene revisar el fichero LICENSE antes de uso comercial.
- No hay datos publicados sobre sesgos, riesgo de alucinacion ni cobertura idiomatica.
- El formato `.rad` solo es compatible con radiance; radiance 1.17.0 y anteriores requieren la version 1.0 del fichero (revision `v1.0`).
- El modelo es una cuantizacion no oficial de un tercero (keptn), no una publicacion de NVIDIA; la calidad y el soporte dependen del autor de la conversion.

## Enlaces

- Hugging Face: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-w4a8
- Modelo base bf16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-74B-A9B-BF16
- Variante iq8r: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-a9b-iq8r
- Variante iq2-nvidia: https://huggingface.co/keptn/nemotron-3.5-bolt-74b-iq2-nvidia
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guia Docker de radiance: https://codeberg.org/StillDeadcode/radiance/src/branch/main/docs/DOCKER.md#run-it
- PR #389 de radiance: https://codeberg.org/StillDeadcode/radiance/pulls/389
