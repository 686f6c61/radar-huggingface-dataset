# Freigus/BerryLM-OS-18B-A3B-exl3-custom

## Resumen

BerryLM-OS-18B-A3B-exl3-custom es una coleccion de cuantizaciones EXL3 (formato nativo de ExLlamaV3) del modelo base rwb-ai/BerryLM-OS, un transformer hibrido con arquitectura MoE de aproximadamente 18,3 mil millones de parametros totales y unos 3,2 mil millones activos por token. Lo publica el usuario Freigus en Hugging Face y su proposito es ofrecer versiones comprimidas del modelo original para servirlo con ExLlamaV3 en GPUs de consumo y de gama profesional, reduciendo el peso en disco desde el tamano original hasta 4,60 GB en la variante de 1,70 bpw.

El modelo base combina atencion lineal KDA (Kernelized Delta Attention) con atencion completa en una proporcion 3:1, ademas de Gated Block AttnRes, y soporta modo de razonamiento con etiquetas think. Esta orientado a generacion de texto en ruso e ingles, con soporte de tool calling en formato XML compatible con Qwen3-Coder. Su relevancia actual radica en que permite ejecutar un MoE hibrido de 18B en hardware modesto gracias a las cuantizaciones de 4,32 bpw y 1,70 bpw, aunque requiere un fork especifico de ExLlamaV3 porque la version upstream v1.7.2 no incluye soporte nativo para BerryLMForCausalLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con atencion lineal KDA y atencion completa (3:1) y Gated Block AttnRes |
| Parametros totales | ~18,3 mil millones |
| Parametros activos | ~3,2 mil millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (mul1 codebook, out_scales=auto, per-expert routing-affinity Hessians, -hq promotion); ramas de 6,90 bpw, 6,70 bpw, 4,32 bpw y 1,70 bpw |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido que alterna capas de atencion lineal KDA con capas de atencion completa en una proporcion 3:1, e incorpora Gated Block AttnRes (attention residual con compuerta). La componente MoE tiene aproximadamente 18,3B de parametros totales con unos 3,2B activos por token. La arquitectura KDA emplea GQA con `in_proj_z` de rango completo, lo que exige soporte especifico en el runtime de inferencia.

Las cuantizaciones EXL3 se generaron con ExLlamaV3 usando codebook `mul1`, `out_scales=auto`, Hessians de afinidad de routing por experto (`--moe_affinity_eps 0.01`) y promocion `-hq` para atencion, atencion lineal KDA y expertos compartidos. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Tampoco se documenta si el modelo base emplea decodificacion especulativa u otras tecnicas de aceleracion.

## Capacidades

- Generacion de texto en ruso e ingles.
- Razonamiento en modo thinking, activado por defecto mediante etiquetas think; se puede desactivar por peticion con `enable_thinking: false`.
- Tool calling / function calling en formato XML compatible con `tool_format: qwen3_coder` (`<tool_call><function=...><parameter=...>`).
- Soporte para agentes y razonamiento multi-paso derivado del modo thinking y del tool calling.
- Capacidades multilingues limitadas a ruso e ingles.
- No se documentan capacidades de vision, audio ni otras modalidades.

## Casos de uso

- Atencion al cliente en ruso e ingles: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, estado de cuentas) gracias al soporte de function calling en formato XML.
- Asistentes de codigo con agentes: integrable en pipelines que requieran invocar herramientas externas mediante `tool_format: qwen3_coder`, con modo thinking para tareas de planificacion.
- Despliegue en GPU de consumo: la rama de 4,32 bpw (9,94 GB) o la de 1,70 bpw (4,60 GB) permiten servir el modelo en GPUs de 12-24 GB con ExLlamaV3 y TabbyAPI.
- Razonamiento offline en estaciones de trabajo: la rama de 6,90 bpw (15,28 GB) conserva mayor fidelidad para tareas de analisis y generacion de codigo en entornos sin conexion.
- Traduccion y generacion bilingue ru-en: el modelo cubre ambos idiomas de forma nativa, adecuado para contenidos tecnicos y documentacion.
- Evaluacion de modelos MoE hibridos: util como referencia para investigadores que comparan atencion lineal KDA frente a atencion completa en tareas de generacion.
- Servicio con TabbyAPI: probado con el commit 5a9afb1 de TabbyAPI, lo que facilita su integracion en stacks de inferencia existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun rama: 15,28 GB (6,90 bpw), 14,86 GB (6,70 bpw), 9,94 GB (4,32 bpw) y 4,60 GB (1,70 bpw), excluyendo overhead de contexto y KV cache.
- GPU recomendadas: A100, H100 o RTX 4090 para las ramas de mayor bpw; RTX 3090/4080 para 4,32 bpw; GPUs de 8 GB o menos para 1,70 bpw.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) para todas las ramas; en RTX 3080/4070 (10-12 GB) para 4,32 bpw y 1,70 bpw.
- Opciones de despliegue: ExLlamaV3 (fork custom con soporte BerryLMForCausalLM), TabbyAPI (commit 5a9afb1). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BerryLM-OS-18B-A3B-exl3-custom | ~18,3B totales / ~3,2B activos | no disponible | Apache 2.0 | Hugging Face (EXL3) |
| rwb-ai/BerryLM-OS (base) | ~18,3B totales / ~3,2B activos | no disponible | no disponible en la informacion | Hugging Face |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada no incluye datos de rendimiento ni de contexto que permitan una comparativa cuantitativa con modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- Requiere un fork especifico de ExLlamaV3 (`github.com/AndrewRocky/exllamav3`, rama `master`/`berrylm`); la version upstream v1.7.2 no soporta BerryLMForCausalLM.
- Solo soporta ruso e ingles; no se documentan otros idiomas.
- La longitud de contexto no esta disponible, lo que dificulta planificar despliegues con ventanas largas.
- Las cuantizaciones de 1,70 bpw y 4,32 bpw degradan la precision respecto al modelo base; no se publican evaluaciones que cuantifiquen la perdida.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base rwb-ai/BerryLM-OS no tiene licencia documentada en esta ficha; conviene verificar la del modelo original antes de produccion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- El modelo fue creado en diciembre de 2026 segun los metadatos; verificar la vigencia de los commits de TabbyAPI y del fork de ExLlamaV3 referenciados.

## Enlaces

- Hugging Face: https://huggingface.co/Freigus/BerryLM-OS-18B-A3B-exl3-custom
- Modelo base: https://huggingface.co/rwb-ai/BerryLM-OS
- Fork de ExLlamaV3: https://github.com/AndrewRocky/exllamav3
- TabbyAPI (commit probado): https://github.com/theroyallab/tabbyAPI/commit/5a9afb1620734c22aeb46af86cdd6642ea7fa970
