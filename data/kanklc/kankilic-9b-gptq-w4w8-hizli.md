# kanklc/KanKilic-9B-GPTQ-w4w8-hizli

## Resumen

KanKilic-9B-GPTQ-w4w8-hizli es una version cuantizada con GPTQ del modelo Bilge-9B-base, desarrollado por TUBITAK BILGEM (Turquia). La cuantizacion es mixta 4/8 bits mediante compressed-tensors con tamano de grupo 128, dejando `lm_head` en fp16, y reduce el peso de aproximadamente 18,1 GB en fp16 a 7,22 GB. El objetivo declarado por el autor es permitir la ejecucion del modelo en una unica GPU T4 de 16 GB y multiplicar por dos la velocidad de inferencia.

El modelo base es un transformer de 9.000 millones de parametros entrenado principalmente en turco, con licencia Bilge Community 1.0 (Apache 2.0 con condiciones adicionales). Esta ficha describe la variante cuantizada, que no ha sido publicada ni respaldada oficialmente por TUBITAK BILGEM; se trata de un derivado no oficial creado por el usuario kanklc.

La relevancia actual radica en que demuestra una cuantizacion selectiva por capas (W8 en atencion y ultimas capas, W4 en el resto) que mantiene la calidad dentro de un margen de -0,39 puntos de media en cuatro benchmarks en turco, con intervalos de confianza que incluyen el cero, mientras habilita despliegue en hardware de consumo y duplica el throughput medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 9B (segun nombre del modelo; no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso fija `max_model_len=2048` |
| Tipos de cuantizacion | GPTQ mixta W4/W8 con compressed-tensors, grupo 128, `lm_head` en fp16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Apache 2.0 + condiciones adicionales) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo decoder-only de la familia Qwen3, segun las etiquetas del repositorio. El modelo base Bilge-9B-base fue entrenado por TUBITAK BILGEM sobre datos en turco; no se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta variante es la cuantizacion selectiva por capas: se aplica W8 a las proyecciones q, k y v y a las `down_proj` de las ultimas 12 capas, mientras que W4 se aplica a `o_proj`, `gate_proj`, `up_proj` y a las `down_proj` de las primeras 24 capas. El `lm_head` permanece en fp16. La calibracion se realizo con 384 muestras de BILGEM-AI/BILGE-Wiki-Tr-Plus (percentil de calidad >= 50, licencia CC-BY-4.0) y 128 muestras de BILGEM-AI/BILGE-Synthetic-Math (Apache-2.0). Ademas, el autor anade el campo `rope_theta` corregido a 1.000.000 en `config.json`, ya que la configuracion original se leia erroneamente como 10000 en vLLM 0.18.1 con transformers 4.57.6.

## Capacidades

- Generacion de texto en turco, con calidad cercana al modelo fp16 original en tareas de razonamiento y matematicas elementales.
- Razonamiento y respuesta a preguntas de opcion multiple (evaluado en ARC-Challenge-TR, PIQA-TR, HellaSwag-TR).
- Resolucion de problemas matematicos basicos (evaluado en GSM8K-TR 5-shot).
- Modelo base: no dispone de ajuste para chat ni de formato conversacional integrado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco segun la model card.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el modelo cabe en una unica T4 de 16 GB con 7,22 GB de pesos, lo que permite ejecutar inferencia de un modelo de 9B en hardware de gama media sin necesidad de tensor parallelism.
- Servicio de generacion de texto en turco en produccion: con vLLM 0.18.1 y un solo T4 se obtienen 32,3 tokens/s en batch 1 y 219,3 tokens/s en batch 8, suficiente para atender peticiones concurrentes de usuarios turcoparlantes.
- Razonamiento y respuesta a preguntas en turco: el modelo mantiene calidad casi identica al fp16 en ARC-Challenge-TR (-0,34), PIQA-TR (-0,11) y HellaSwag-TR (+0,19), por lo que es adecuado para tareas de QA y clasificacion en ese idioma.
- Generacion de contenido educativo en turco: el modelo base puede usarse para completar textos y generar material didactico, aunque requiere prompts cuidadosamente disenados al no estar ajustado para chat.
- Investigacion sobre cuantizacion: este modelo sirve como caso de estudio de cuantizacion mixta W4/W8 con compressed-tensors, incluyendo la metodologia de evaluacion con intervalos de confianza bootstrap y la medicion de delta NLL en Wikipedia.
- Despliegue multi-GPU con tensor parallelism: con tp=2 se alcanzan 59,4 tokens/s en batch 1 y 386,5 tokens/s en batch 8; con dos copias del modelo en B8 se llega a 444,3 tokens/s, lo que permite escalar horizontalmente en entornos con varias T4.
- Evaluacion comparativa de calidad de cuantizacion: el autor documenta el impacto de la cuantizacion en cuatro benchmarks, util para equipos que necesiten decidir el nivel de compresion aceptable en produccion.

## Benchmarks y rendimiento

| Test | Original fp16 | Este modelo | Diferencia |
|---|---|---|---|
| ARC-Challenge-TR | 46,42 | 46,08 | -0,34 |
| PIQA-TR | 73,01 | 72,90 | -0,11 |
| HellaSwag-TR | 66,73 | 66,92 | +0,19 |
| GSM8K-TR (5-shot) | 59,14 | 57,85 | -1,29 |

Diferencia media: -0,39 puntos. Intervalos de confianza al 95% con tres semillas de bootstrap: [-0,99; +0,24], [-1,01; +0,21] y [-0,98; +0,21]; los tres incluyen el cero. En Wikipedia, delta NLL de +0,0104 y coincidencia top-1 del 93,94%.

Rendimiento medido con vLLM 0.18.1 en Kaggle T4 (8 prompts cortos x 256 tokens):

| Modelo | Tamano | tp=1 B1 / B8 (tok/s) | tp=2 B1 / B8 (tok/s) | Dos copias B8 (tok/s) |
|---|---|---|---|---|
| Original fp16 | ~18,1 GB | no cabe | 23,5 / 179,1 | no disponible |
| Este modelo | 7,22 GB | 32,3 / 219,3 | 59,4 / 386,5 | 444,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: 7,22 GB de pesos; con overhead de vLLM y KV cache para `max_model_len=2048`, cabe holgadamente en una T4 de 16 GB.
- GPU recomendadas: T4 (16 GB) como objetivo principal; tambien cabe en RTX 4090, A100, H100 y cualquier GPU con al menos 16 GB de VRAM.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y en GPUs de 16 GB como T4 o RTX 4060 Ti de 16 GB.
- Opciones de despliegue: vLLM 0.18.1 (unica opcion probada por el autor); no se ha probado la carga con Hugging Face transformers. El modelo esta etiquetado como compatible con text-generation-inference y endpoints.
- Latencia y throughput estimados: 32,3 tok/s en B1 y 219,3 tok/s en B8 con tp=1 en T4; 59,4 tok/s en B1 y 386,5 tok/s en B8 con tp=2; 444,3 tok/s con dos copias en B8.
- Nota de tokenizer: con transformers 4.57.6 puede fallar la carga del tokenizer; el autor indica descargar `tokenizer.json` y `tokenizer_config.json`, cambiar `tokenizer_class` a `"PreTrainedTokenizerFast"` y pasar la ruta local a `LLM(..., tokenizer=...)`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KanKilic-9B-GPTQ-w4w8-hizli | 9B | no disponible | ARC-TR 46,08; PIQA-TR 72,90; HellaSwag-TR 66,92; GSM8K-TR 57,85 | bilge-community-1.0 | Hugging Face (repo kanklc) |
| Bilge-9B-base (fp16) | 9B | no disponible | ARC-TR 46,42; PIQA-TR 73,01; HellaSwag-TR 66,73; GSM8K-TR 59,14 | bilge-community-1.0 | Hugging Face (BILGEM-AI) |
| Otros modelos de 9B en turco | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un derivado no oficial: TUBITAK BILGEM no ha publicado, aprobado ni respaldado esta version cuantizada.
- Modelo base sin ajuste para chat: no esta optimizado para conversacion multi-turno ni para seguir instrucciones; requiere prompts de completado.
- Los benchmarks solo cubren turco y tareas de opcion multiple y matematicas; no hay evaluacion humana ni con LLM.
- El rendimiento solo se ha medido con vLLM 0.18.1 en Kaggle T4 con 8 prompts cortos x 256 tokens; no se han medido tiempo de prefill, mas de 8 peticiones concurrentes ni contexto largo.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; al ser un modelo base de 9B, es esperable en tareas abiertas.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitacion de idioma: la model card declara solo turco (tr); el rendimiento en castellano no esta evaluado.
- Restricciones de licencia: Bilge Community 1.0 (Apache 2.0 + condiciones adicionales); las condiciones de uso aceptable se aplican tambien a este derivado. Ver https://bilge.gov.tr/license.
- vLLM aplica por defecto `repetition_penalty: 1.1` desde `generation_config.json`, lo que degrada el rendimiento en matematicas few-shot a 0/100; en la evaluacion se desactivo, por lo que el usuario debe configurar su propia muestreo.
- La configuracion original de Bilge lee `rope_theta` como 10000 en lugar de 1.000.000 con vLLM 0.18.1 + transformers 4.57.6; este repositorio corrige el valor en `config.json`, pero conviene verificar en otros entornos.
- Posible fallo de carga del tokenizer con transformers 4.57.6; requiere el parche descrito en la seccion de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/kanklc/KanKilic-9B-GPTQ-w4w8-hizli
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Dataset de calibracion (Wikipedia): https://huggingface.co/BILGEM-AI/BILGE-Wiki-Tr-Plus
- Dataset de calibracion (matematicas): https://huggingface.co/BILGEM-AI/BILGE-Synthetic-Math
