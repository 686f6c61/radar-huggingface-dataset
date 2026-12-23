# Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4

## Resumen

Muse-Glimmer-1.5-30B-INGPACK-NVFP4 es un paquete de inferencia publicado por Atlas3D que empaqueta el modelo multimodal Muse-Glimmer 1.5 30B de Meta Superintelligence Labs en un contenedor INGPACK1 con cuantizacion NVFP4 de cuatro bits, junto con un borrador especulativo DFlash-2 y un codificador de vision ViT-G/14 de 50 capas. El objetivo es servir el modelo en el motor nativo `atlas-ingine` conservando los pesos cuantizados originales de ModelOpt sin recuantizar, de modo que el rendimiento numerico coincida bit a bit con la exportacion de Meta.

El paquete ocupa 20,1 GB en el repositorio y esta pensado para GPUs Blackwell (`sm_100a`/`sm_120a`) con multiplicacion matricial FP4 nativa, aunque incluye rutas de dequantizacion en FP16/BF16 para GPUs anteriores. Su interes practico es doble: permite comparar decodificacion con y sin el asistente especulativo, y sirve como referencia reproducible de despliegue cuantizado de un modelo de 30B con entrada de imagen y texto. La licencia declarada es Apache 2.0, sujeta a la politica de uso upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto + vision encoder ViT-G/14 de 50 capas) con drafter especulativo DFlash-2 |
| Parametros totales | 30B (segun el nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupos de 16, escalas de bloque FP8 E4M3FN y escala global FP32); cache KV hibrida global Q4 / local BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a `USAGE_POLICY.md` upstream) |
| Formato de pesos | INGPACK1 (contenedor flat mmap alineado a 2 MiB) con pesos ModelOpt NVFP4; asistente en `assistant/model.ingpack` |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B de Meta Superintelligence Labs, del que este repositorio es una reempaquetado cuantizado. El backbone de texto se sirve en NVFP4 con grupos de 16, escalas de bloque FP8 E4M3FN y escala global FP32; las capas de feed-forward usan escalas de activacion calibradas y las capas de atencion mantienen activaciones en BF16. El codificador de vision es un ViT-G/14 de 50 capas cuantizado despues del entrenamiento. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion principal del paquete es la invariante de cero recuantizacion: Atlas3D repaqueta la exportacion de ModelOpt (`hf_quant_config.json`) sin volver a cuantizar desde pesos dequantizados, evitando la regresion de perplejidad del +3,1 % al +3,7 % que la especificacion upstream atribuye a recuantizar la rejilla INT4 con grupos mas pequenos. El contenedor INGPACK1 es un mmap plano alineado a 2 MiB que permite lectura directa sin descompresion. Ademas se incluye un drafter DFlash-2 de 1,78 GiB para decodificacion especulativa y una politica de cache KV hibrida (`global_q4_local_bf16`).

## Capacidades

- Generacion de texto conversacional en pipeline `image-text-to-text`.
- Comprension de imagenes mediante el vision encoder ViT-G/14 de 50 capas (aunque el preflight registra el proyector de vision como no cargado, por lo que no hay cifras de throughput de imagen).
- Decodificacion especulativa con el asistente DFlash-2, con bypass automatico cuando la tasa de aceptacion cae (se documento un bypass al 14,44 % en una prueba de prosa).
- Modo de razonamiento con presupuesto configurable (`--reasoning-budget 2048` en el ejemplo de servidor).
- Cache KV hibrida con politica global Q4 y local BF16.
- Servicio HTTP mediante `ingine-serve` en el puerto configurable.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio de inferencia multimodal en produccion: desplegar el modelo con `ingine-serve` para atender peticiones de imagen y texto en un unico endpoint, aprovechando el contenedor mmap para carga rapida y el formato NVFP4 para reducir huella de memoria.
- Evaluacion de decodificacion especulativa: comparar el mismo prompt a temperatura cero con y sin `--draft-speculative-dflash2 ./assistant` para medir aceptacion y tokens por segundo antes de fijar la configuracion de produccion.
- Validacion de integridad de artefactos en pipelines de despliegue: usar `SHA256SUMS.txt` y `sha256sum -c` como paso de verificacion en CI antes de cargar el modelo en un nodo GPU.
- Investigacion sobre cuantizacion sin recuantizacion: emplear el paquete como referencia reproducible para estudiar el impacto de preservar la rejilla QAD original frente a recuantizar desde pesos dequantizados.
- Inferencia en GPUs no Blackwell: utilizar la ruta de dequantizacion FP16/BF16 (probada en V100 `sm_70`) para servir el modelo en infraestructura legacy con requisitos de memoria reducidos.
- Prototipado de asistentes con razonamiento acotado: fijar `--reasoning-budget 2048` para limitar el coste de generacion en tareas de analisis de imagenes con respuesta textual.
- Benchmarking de kernels de cuantizacion: comparar el kernel de dequantizacion en memoria compartida de RTX PRO 6000 Blackwell (`sm_120a`) frente a la ruta fallback de V100 para calibrar el rendimiento real de FP4.

## Benchmarks y rendimiento

| Prueba | Hardware | Resultado |
|---|---|---|
| Decodificacion con asistente DFlash-2 | Blackwell | 47,97 tokens/s (un test) |
| Decodificacion con asistente en prosa | Blackwell | 27,66 tokens/s, por debajo del baseline de 31,52 tokens/s; bypass automatico al 14,44 % de aceptacion |
| Memoria del backbone | V100 y RTX PRO 6000 Blackwell | 14.947,1 MiB |
| Memoria de cache | V100 y RTX PRO 6000 Blackwell | 96,7 MiB |
| Estimacion de preflight | no especificado | 18.489,38 MiB |
| Pruebas de 96 tokens a temperatura cero | Blackwell y V100 | Salidas coincidentes con y sin asistente |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores corresponden a `verified_benchmarks.json` y no miden multiplicacion matricial FP4 nativa en Tensor Cores.

## Requisitos de hardware

- VRAM medida: 14.947,1 MiB para el backbone y 96,7 MiB para la cache; el preflight estima 18.489,38 MiB. No se indica un minimo total de VRAM.
- GPU recomendadas: Blackwell `sm_100a` o `sm_120a` para multiplicacion matricial FP4 nativa. En GPUs anteriores se usa dequantizacion FP16/BF16.
- Pruebas registradas: V100 (`sm_70`) con ruta fallback y RTX PRO 6000 Blackwell (`sm_120a`) con kernel de dequantizacion en memoria compartida.
- Cabe en GPU de consumo: no disponible; el resultado de RTX 4090 mencionado en la model card corresponde a un modelo GGUF distinto.
- Opciones de despliegue: `atlas-ingine` (compilacion con soporte INGPACK1 y NVFP4 CUDA) mediante `ingine-serve`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 47,97 tokens/s con asistente en un test de Blackwell; 27,66 tokens/s en prosa frente a 31,52 tokens/s de baseline. El rendimiento depende del prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4 | 30B | no disponible | NVFP4 (gs=16) | Apache 2.0 | INGPACK1 |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 (upstream) | Apache 2.0 | safetensors (no confirmado) |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | no disponible | NVFP4 | Apache 2.0 | ModelOpt NVFP4 |
| Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4 | 30B | no disponible | INT4 QAD | Apache 2.0 | INGPACK1 |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento de la decodificacion especulativa depende del prompt: en prosa el asistente cae por debajo del baseline (27,66 frente a 31,52 tokens/s) y se activa bypass automatico al 14,44 % de aceptacion.
- Las pruebas registradas no miden multiplicacion matricial FP4 nativa en Tensor Cores; las cifras de velocidad no representan el pico teorico en Blackwell.
- El proyector de vision figura como no cargado en el preflight, por lo que no hay cifras de throughput de imagen.
- El resultado de RTX 4090 citado en la model card corresponde a un modelo GGUF separado, no a este paquete.
- Requiere una compilacion de `atlas-ingine` con soporte INGPACK1 y NVFP4 CUDA; no es compatible con runtimes genericos sin conversion.
- Los artefactos estan sujetos a la politica de uso upstream (`USAGE_POLICY.md`) ademas de la licencia Apache 2.0.
- No se documentan sesgos conocidos, riesgo de alucinacion ni cobertura de idiomas.
- El repositorio tiene 69 descargas y 0 likes, por lo que la validacion comunitaria es practicamente inexistente.
- La rejilla de cuantizacion del backbone es fija (NVFP4, gs=16); no se ofrece una variante de mayor precision en este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Variante INT4 QAD: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
- Revision fijada del paquete: `c1151d4ec0dad21b5df0570814530e46d94ebb76`
- Revision upstream: `10be8b0abc62`
- Revision del asistente: `29586efd3008`
