# Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4

## Resumen

Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4 es un paquete de inferencia cuantizado a 4 bits del modelo multimodal Muse-Glimmer 1.5 30B, originalmente desarrollado por Meta Superintelligence Labs. El repositorio lo publica Atlas3D como un contenedor INGPACK1 de 2 MiB alineados que preserva bit a bit la rejilla de cuantizacion QAD `fractional_q4` (grupos de 256 pesos, escalas FP16 y offsets fraccionarios) del backbone de texto, junto con el codificador de vision ViT-G/14 de 50 capas y un modelo asistente DFlash-2 para decodificacion especulativa.

El paquete no es un modelo nuevo, sino un empaquetado de inferencia orientado al motor `atlas-ingine`. Su propuesta diferencial es la invariante de cero recuantizacion: evita reconstruir los pesos desde su forma dequantizada, lo que segun la model card evita una regresion de perplejidad del +3,1 % al +3,7 % documentada en la especificacion QAT upstream. El pipeline declarado es `image-text-to-text`, con licencia Apache 2.0 y un tamano de repositorio de 18,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto + vision encoder ViT-G/14 de 50 capas) con drafter especulativo DFlash-2 |
| Parametros totales | 30B (segun el nombre del modelo base); no disponible el desglose exacto |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 QAD `fractional_q4` (group size 256, escalas FP16, offsets fraccionarios, activaciones INT8 dinamicas por token); KV cache hibrido: global Q4 y local BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a `USAGE_POLICY.md` upstream) |
| Formato de pesos | INGPACK1 (contenedor flat mmap alineado a 2 MiB) |

## Arquitectura y entrenamiento

El modelo base es Muse-Glimmer 1.5 30B, un modelo multimodal de Meta Superintelligence Labs con backbone de texto y un codificador de vision ViT-G/14 de 50 capas. Los pesos de texto fueron entrenados con cuantizacion consciente (QAT) en una rejilla `fractional_q4` con grupos de 256 pesos, mientras que el codificador de vision se cuantizo en post-entrenamiento. Atlas3D reempaqueta ambos sin recuantizar, de modo que la rejilla QAD original se conserva bit a bit; segun la model card, recuantizar los pesos de texto a un tamano de grupo menor altera los valores entrenados.

El paquete incluye un asistente DFlash-2 en `assistant/model.ingpack` (1,67 GiB) que propone tokens para decodificacion especulativa, y una politica de KV cache hibrida (`global_q4_local_bf16`). La configuracion de cuantizacion se describe en `qat_quantization_spec.json` y `packed_quant_config.json`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con pipeline `image-text-to-text`.
- Comprension de imagenes mediante el codificador de vision ViT-G/14 de 50 capas.
- Decodificacion especulativa opcional con el drafter DFlash-2, que puede activarse o desactivarse en `ingine-serve`.
- Modo de razonamiento con presupuesto configurable (`--reasoning-budget 2048` en el ejemplo de lanzamiento); la model card menciona etiquetas think.
- Inferencia con KV cache hibrido (global Q4, local BF16) para reducir huella de memoria.
- Capacidades multilingues, de tool calling y de agentes: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en produccion: el paquete se carga con `ingine-serve` sobre un contenedor mmap alineado a 2 MiB, lo que permite arrancar el servidor con un unico fichero de pesos y un KV cache hibrido de ~96,7 MiB medidos en V100.
- Despliegue en GPUs de generacion anterior: con 13.701,9 MiB medidos para el backbone en una V100 (`sm_70`), el modelo cabe en GPUs de 16 GB o superiores con cuantizacion INT4, algo inviable para el modelo base en BF16.
- Evaluacion de decodificacion especulativa: el paquete permite comparar el mismo prompt a temperatura cero con y sin `--draft-speculative-dflash2`, verificando primero la coincidencia de tokens generados y despues los tokens por segundo.
- Reproduccion de resultados de cuantizacion: al preservar la rejilla QAD bit a bit, sirve para validar que una implementacion de inferencia reproduce la perplejidad del modelo upstream sin la regresion del +3,1 % al +3,7 %.
- Integracion en pipelines de vision-lenguaje: el pipeline `image-text-to-text` y el procesador incluido (`processor_config.json`, `chat_template.jinja`) permiten alimentar imagenes y texto en flujos conversacionales.
- Auditoria de artefactos: el repositorio incluye `SHA256SUMS.txt` y `verified_benchmarks.json`, lo que facilita la verificacion de integridad en entornos regulados antes de cargar los pesos.

## Benchmarks y rendimiento

| Prueba | Valor | Contexto |
|---|---|---|
| Tokens/s con DFlash-2 en V100 | 16,63 | `ingpack1_v100_sm70_live_smoke` |
| Tokens/s sin DFlash-2 en V100 | 17,29 | misma prueba |
| Coincidencia a temperatura cero | 96 tokens coincidentes | con y sin asistente |
| Memoria de backbone en V100 | 13.701,9 MiB | medido (`sm_70`) |
| Memoria de KV cache en V100 | 96,7 MiB | medido |
| Estimacion de preflight | 17.057,92 MiB | `preflight_telemetry.json` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos de RTX 4090 mencionados en la model card corresponden a un modelo GGUF separado, no a este paquete.

## Requisitos de hardware

- VRAM medida para el backbone en V100: 13.701,9 MiB; KV cache: 96,7 MiB; preflight estima 17.057,92 MiB en total.
- GPU recomendadas: la model card solo documenta una ejecucion verificada en V100 (`sm_70`). No se especifican minimos de VRAM total, version de SO ni version minima del motor.
- Cabe en GPUs de consumo con 16 GB o mas de VRAM segun las cifras medidas, aunque no hay prueba publicada en RTX 4090 para este paquete.
- Despliegue: exclusivamente mediante `atlas-ingine` (`ingine-serve`) con soporte de INGPACK1 y QAD `fractional_q4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,63 tokens/s con drafter y 17,29 tokens/s sin drafter en V100; el asistente puede ralentizar la decodificacion en ese hardware.
- El proyector de vision aparece como no cargado en el preflight, por lo que las cifras de decodificacion no establecen el throughput de imagenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4 | 30B | no disponible | INT4 QAD `fractional_q4` | Apache 2.0 | Hugging Face, formato INGPACK1 |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | no disponible | INT4 | Apache 2.0 | Hugging Face (upstream) |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible | BF16 (base) | Apache 2.0 | Hugging Face (base) |

La diferencia principal frente al upstream INT4 es el formato y la invariante de cero recuantizacion; no hay datos de rendimiento comparativos entre ambos publicados en la informacion disponible.

## Limitaciones y advertencias

- El asistente DFlash-2 puede reducir la velocidad de decodificacion: 16,63 frente a 17,29 tokens/s en la prueba con V100.
- Las cifras de decodificacion no cubren el throughput de imagenes, ya que el proyector de vision figura como no cargado en el preflight.
- Recuantizar los pesos de texto a un tamano de grupo menor altera los valores entrenados y rompe la invariante de cero recuantizacion.
- El uso esta sujeto a `USAGE_POLICY.md` upstream ademas de la licencia Apache 2.0; conviene revisarlo antes de uso comercial.
- Requiere una build de `atlas-ingine` con soporte de INGPACK1 y QAD `fractional_q4`; no hay compatibilidad documentada con otros motores.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El repositorio tiene 43 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-QAD-INT4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Motor de inferencia: https://github.com/Atlas3DSS/atlas-ingine
