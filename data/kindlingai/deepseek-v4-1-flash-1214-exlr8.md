# kindlingai/deepseek-v4.1-flash-1214-exlr8

## Resumen

DeepSeek-V4.1-Flash-1214 EXLR8 v4 es una cuantizacion multi-anchura del modelo multimodal de mezcla de expertos deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por kindlingai en el formato de trellis EXLR8 v4 con el codebook pmul1x-f16. El modelo base es un transformer MoE de 40 capas con atencion MLA, tablas de memoria condicional Engram, una torre de vision y un drafter MTP de 3 capas; cada capa contiene 384 expertos enrutados (top-6) y un experto compartido.

La relevancia de esta ficha reside en que demuestra una estrategia de cuantizacion extrema: los 15.360 expertos enrutados se almacenan en cuatro anchuras de trellis (K2, K2.5, K3 y K4) y los manifiestos calibrados permiten seleccionar una mezcla por experto en tiempo de carga, reduciendo el peso activo de 263 GiB (K4 uniforme) a 190 GiB con una perdida de KL final de 0,049 frente a 0,040. Requiere soporte de runtime Tessera DS4.1 para decodificar los estados trellis con el codebook pmul1x-f16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepseekV41ForCausalLM, model_type deepseek_v41) con atencion MLA, tablas Engram, torre de vision y drafter MTP de 3 capas |
| Parametros totales | no disponible (el recuento de parametros no esta verificado; el repo ocupa 1003,62 GB) |
| Parametros activos | no disponible (top-6 sobre 384 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXLR8 v4 trellis con codebook pmul1x-f16; anchuras K2, K2.5, K3 y K4 para expertos enrutados; K4 para expertos compartidos; capas densas, vision, MTP y embeddings en precision original; tablas Engram en 8 bits |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (trellis shards con checksums xxhash64 por unidad y alineacion de 64 KiB) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un MoE multimodal de 40 capas con hidden_size 5120 y moe_intermediate_size 2304. Cada capa dispone de 384 expertos enrutados con enrutamiento top-6 y un experto compartido, lo que suma 15.400 ranuras de experto (15.360 enrutadas mas 40 compartidas). La atencion emplea MLA y el modelo incorpora tablas de memoria condicional Engram, una torre de vision con aligner y un drafter MTP de 3 capas para decodificacion especulativa.

La cuantizacion se realizo con Kindling Campfire (ds41-1214-pmul1x) en formato EXLR8 v4. Los pesos no expertos (atencion, routers, normas, mixers mHC y proyecciones Engram) se conservan verbatim en 5,82 GB; los embeddings y LM head sin atar en 2,65 GB; la torre de vision en 0,98 GB; el drafter MTP en 7,96 GB; y las tablas Engram de 8 bits en 203,07 GB con indexado para consulta bajo demanda en NVMe/CPU. Se verificaron las 15.400 ranuras sin defectos NaN/Inf/scale y 3.319.920 mitades con checksum xxhash64 sin discrepancias. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el proceso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y generacion de codigo (capacidades inferidas de la arquitectura MoE del modelo base; sin evaluacion publicada en esta ficha).
- Capacidades multimodales: torre de vision y aligner conservados, por lo que el modelo base puede procesar imagenes.
- Decodificacion especulativa mediante el drafter MTP de 3 capas.
- Memoria condicional mediante tablas Engram de 8 bits con carga bajo demanda.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en produccion con presupuesto de memoria ajustado: el manifiesto cal2x-190g reduce el peso activo a 190 GiB (2,85 BPW medio en expertos) manteniendo un KL final de 0,049, lo que permite servir el modelo en nodos de 8xH100 de 80 GB con tensor parallelism.
- Investigacion en cuantizacion de MoE: el repositorio incluye cuatro anchuras por experto y manifiestos calibrados con metricas KL y top1_agree, lo que permite estudiar el compromiso entre bits por peso y fidelidad al profesor nativo.
- Evaluacion de fidelidad frente al modelo original: los manifiestos reportan KL final, p99, KL en WikiText-103 y tasa de acuerdo top-1, utiles para validar pipelines de cuantizacion antes de pasar a produccion.
- Servicio multimodal en ingles y chino: la torre de vision y el aligner se conservan en precision original, por lo que el modelo mantiene capacidad de vision para tareas de descripcion de imagenes o extraccion de informacion.
- Generacion asistida con decodificacion especulativa: el drafter MTP de 3 capas conservado permite acelerar la generacion autoregresiva en runtimes que lo soporten.
- Inferencia con memoria externa bajo demanda: las tablas Engram de 203 GB se pueden consultar desde NVMe/CPU, lo que facilita desplegar el modelo en entornos con memoria de sistema amplia pero VRAM limitada.
- Conversacion multi-turno en ingles y chino: el pipeline declarado es text-generation conversacional, adecuado para asistentes en esos dos idiomas.
- Analisis de compromiso anchura-calidad: los manifiestos k2 y k2p5 no superan el umbral KL de 0,06 y sirven como referencia de los limites inferiores de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas de fidelidad frente al profesor nativo en conjuntos held-out:

| Manifiesto | Pesos activos | BPW medio expertos | KL final | p99 final | KL WikiText-103 | KL held-out | top1_agree | Estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| k4 | 263,02 GiB | 4,0000 | 0,040251 | 0,617533 | 0,039500 | 0,013277 | 0,9389 | Pasa |
| cal2x | 195,00 GiB | 2,9252 | 0,048334 | 0,688657 | 0,061041 | 0,023891 | 0,9289 | Pasa |
| cal2x-190g | 190,00 GiB | 2,8462 | 0,049109 | 0,684775 | 0,064918 | 0,026510 | 0,9277 | Pasa |
| k3 | 199,73 GiB | 3,0000 | 0,049111 | 0,684563 | 0,060100 | 0,021748 | 0,9289 | Pasa |
| cal2x6000 | 171,00 GiB | 2,5460 | 0,057301 | 0,781420 | 0,084578 | 0,034851 | 0,9206 | Pasa |
| k2p5 | 168,09 GiB | 2,5000 | 0,064943 | 0,871629 | 0,091144 | 0,034525 | 0,9166 | No pasa KL <= 0,06 |
| k2 | 136,45 GiB | 2,0000 | 0,093734 | 1,132205 | 0,154203 | 0,060299 | 0,8959 | No pasa KL <= 0,06 |

Evaluacion sobre 32 x 2048 tokens (65.504 tokens puntuados) en el conjunto final held-out (profesor: NLL 1,623817, PPL 5,0724, top1_acc 0,6702) y en WikiText-103 test (profesor: NLL 1,045033, PPL 2,8435). Umbrales graficados: KL final <= 0,06 y KL WikiText-103 <= 0,10.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el. Como referencia, los pesos activos de los manifiestos van de 136,45 GiB (k2) a 263,02 GiB (k4), a los que hay que sumar KV cache, buffers de runtime y, opcionalmente, las tablas Engram de 203,07 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el volumen de pesos activos, el despliegue requiere tensor parallelism en nodos multi-GPU de alta memoria.
- Cabe en GPU de consumo: no disponible; el tamano de pesos activos mas pequeno (136,45 GiB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: requiere soporte de runtime Tessera DS4.1 (kindlingai/tessera#3498 o release proxima) con decodificacion de estados trellis mediante el codebook pmul1x-f16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria con datos de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Requiere runtime Tessera DS4.1 con soporte especifico para DeepSeek-V4.1-Flash-1214 y decodificacion trellis con el codebook pmul1x-f16 (V2 L20 0x13755EC1/0xF8D9B559); no funcionara en cargadores genericos de safetensors.
- Los manifiestos k2 (KL final 0,093734) y k2p5 (KL final 0,064943) no superan el umbral charted de KL final <= 0,06 y deben tratarse solo como referencias de baja anchura.
- El repositorio completo ocupa 1003,62 GB; descargar un manifiesto uniforme requiere solo sus shards de anchura mas los ficheros no expertos, pero los manifiestos mixtos referencian shards de varias anchuras.
- Las tablas Engram de 203,07 GB se consultan bajo demanda desde NVMe/CPU, lo que anade requisitos de almacenamiento y latencia de acceso.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no disponible; el modelo base es un LLM y la cuantizacion introduce una deriva medible (KL final entre 0,040 y 0,094 segun manifiesto).
- Limitaciones de idioma: solo ingles y chino declarados.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial segun la licencia declarada.
- Caveat para produccion: el recuento de parametros no esta verificado y la cuantizacion es experimental; conviene validar la calidad en el dominio de aplicacion antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/kindlingai/deepseek-v4.1-flash-1214-exlr8
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Formato EXLR8: https://github.com/kindlingai/exlr8/blob/main/FORMAT.md
- Repositorio Tessera (soporte DS4.1): https://github.com/kindlingai/tessera (issue/PR 3498)
