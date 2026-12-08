# Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw

## Resumen

DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw es una cuantización de los expertos enrutados (routed experts) del modelo DeepSeek-V4.1-Flash-1017, publicado por el usuario Mbelli1. No se trata de un modelo independiente, sino de un conjunto de 40 shards (L00–L39) que contienen los 15.360 expertos del modelo base, cuantizados desde los pesos nativos MXFP4 a un formato FITQ 1.0 SyAv uniforme de 3,0 bits por peso (bpw). El objetivo es reducir el espacio de VRAM de los pesos enrutados de 6,72 GiB por capa (MXFP4 nativo) a 4,76 GiB por capa, manteniendo una divergencia KL baja frente al modelo original.

El modelo base es un transformer con arquitectura MoE (mixture of experts) multimodal image-text-to-text, con torre de visión en BF16, pesos densos/atención/shared/LM-head en FP8 y un drafter MTP DSpark en MXFP4. Este repositorio contiene únicamente los shards cuantizados de los expertos enrutados más metadatos; el resto de pesos debe tomarse del repositorio oficial de DeepSeek. La licencia declarada es MIT.

La relevancia de esta publicación radica en que permite ajustar el presupuesto de VRAM y KV combinando shards de 3,0 bpw con capas nativas MXFP4 y shards de 2,5 bpw de otro repositorio del mismo autor, para desplegar el modelo en configuraciones de 3× 80 GB con contexto de 524.288 tokens. El autor reporta métricas de KL frente a la API oficial y resultados de HumanEval sobre el montaje híbrido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); cuantización FITQ 1.0 SyAv sobre expertos enrutados |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (según benchmarks del autor) |
| Tipos de cuantización | FITQ 1.0 SyAv uniforme t3 (3,0 bpw) en gate_proj (w1), up_proj (w3) y down_proj (w2); modelo base con pesos densos FP8, expertos nativos MXFP4, torre de visión BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (40 shards, 190,50 GiB; kernels INT8 Tensor Core sm_80, Codebook=5) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1017 emplea una arquitectura MoE con 40 capas de expertos enrutados (L00–L39) que suman 15.360 expertos, además de pesos densos, atención, capas shared y LM-head en FP8, un drafter MTP DSpark en MXFP4 (L40–L42), torre de visión en BF16, tokenizer y tablas Engram. Esta publicación no entrena el modelo: cuantiza los pesos nativos MXFP4 de los expertos enrutados a FITQ 1.0 SyAv con esfuerzo de haz 1x (keep=128) y RHT (max_block_in=128, max_block_out=128) con signos de entrada gate_up compartidos fijados (suh).

Cada proyección incluye un marcador int32 1179210833 (0x46495451, "FITQ") y empaqueta la magnitud de escala en base rotada |svh| y los signos de salida post-H128 sign(svh) en svh = copysign(fp16(s_row), out_signs), sin coste adicional de VRAM. El despacho se realiza mediante kernels INT8 Tensor Core sm_80 con Codebook=5 (key 262, 0 bytes de derrame de registros). La verificación recogida en manifest.json confirma 15.360/15.360 expertos verificados, 40/40 capas PASS, 0 expertos defectuosos, 0 valores no finitos y un error máximo de decodificación round-trip relativo de 2,904e-07.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base DeepSeek-V4.1-Flash-1017.
- Procesamiento multimodal image-text-to-text (pipeline declarado), con torre de visión en BF16 tomada del repositorio oficial.
- Generación de código: el autor reporta HumanEval 159/164 (96,95%) sobre el montaje híbrido hyb6mx-14t3.
- Decodificación especulativa mediante el drafter MTP DSpark (L40–L42) del modelo base.
- Soporte de contexto largo: benchmarks a 524.288 tokens.
- Tool calling, function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de DeepSeek-V4.1-Flash-1017 en 3× GPU de 80 GB: combinando los 40 shards de 3,0 bpw con los pesos densos, de atención y visión del repositorio oficial, se obtiene un montaje completo apto para hardware sm_80 con TP3, según la configuración de referencia del autor.
- Ajuste fino del presupuesto de VRAM: mezclando shards de 3,0 bpw (4,76 GiB/capa) con capas nativas MXFP4 (6,72 GiB/capa) y shards de 2,5 bpw (4,24 GiB/capa) del repositorio hermano, se puede calibrar el equilibrio entre calidad y memoria para un hardware concreto.
- Inferencia con contexto muy largo: el montaje hyb6mx-14t3 alcanza 1.049.935 tokens de KV en 1,99 GiB (2,00× de concurrencia a 524K), adecuado para análisis de documentos extensos y conversaciones multi-turno de gran longitud.
- Generación de código en pipelines: el autor reporta HumanEval 96,95% y velocidad de 396,4 tok/s en el montaje híbrido, lo que permite integrar el modelo en flujos de asistencia a programación.
- Evaluación de técnicas de cuantización: los shards y el manifest.json con verificación round-trip sirven como material de referencia para reproducir los experimentos de KL del autor.
- Servicio de inferencia con vLLM: la librería declarada es vllm y el autor publica un stack de servicio (mattbelli/ds41-flash-3x80gb), lo que facilita el despliegue en producción sobre GPUs Ampere.

## Benchmarks y rendimiento

El autor publica una comparativa de divergencia KL frente a la API oficial de DeepSeek-V4.1-Flash (suite de 40 textos, 13.753 posiciones), además de métricas de HumanEval y throughput sobre el montaje híbrido. Los datos corresponden al montaje completo (shards de este repositorio combinados con pesos del modelo base), no a los shards aislados.

| Layout | Mezcla (MXFP4 / t3 / 2.5d3) | KL global | KL código | KL técnico | KL prosa | Top-1 (prosa) | KV GPU a 524K |
|---|---|---:|---:|---:|---:|---:|---|
| hyb6mx-14t3 | 6 / 14 / 20 | 0,0307 | 0,0054 | 0,0145 | 0,0777 | 96,8% (93,7%) | 1,99 GiB (2,00×) |
| hyb6mx-dropL35 | 6 / 10 / 24 | 0,0324 | 0,0059 | 0,0153 | 0,0816 | 96,7% (93,7%) | 2,69 GiB (2,71×) |
| r1-fitq33 | 7 / 6 / 27 | 0,0325 | 0,0062 | 0,0154 | 0,0816 | 96,6% (93,3%) | 2,56 GiB (2,56×) |
| hyb5mx-15t3 | 5 / 15 / 20 | 0,0325 | 0,0055 | 0,0154 | 0,0825 | 96,4% (93,2%) | 2,64 GiB (2,66×) |
| hyb6mx-10t3 | 6 / 10 / 24 | 0,0327 | 0,0058 | 0,0153 | 0,0830 | 96,6% (93,3%) | 2,68 GiB (2,69×) |
| hyb4mx-20t3 | 4 / 20 / 16 | 0,0328 | 0,0051 | 0,0149 | 0,0845 | 96,5% (93,0%) | 2,57 GiB (2,58×) |
| all40-t3 (solo este repo) | 0 / 40 / 0 | 0,0359 | 0,0051 | 0,0158 | 0,0935 | 96,4% (92,9%) | 2,33 GiB (2,35×) |
| r1-all-tc (v1 A4NX) | 7 / 0 / 33 A4NX | 0,0378 | 0,0075 | 0,0187 | 0,0936 | 96,3% (92,9%) | 2,56 GiB (2,56×) |

Datos adicionales del autor sobre hyb6mx-14t3 en 3× 80 GB sm_80 TP3: HumanEval 159/164 (96,95%, 396,4 tok/s), decodificación 1u MIA de 374,7 / 280,0 / 183,9 tok/s, 4u MIA por usuario de 190,1 / 142,7 / 101,8 tok/s y prefill en frío de 50K de 1.799 t/s (dato truncado en la información disponible). La comparación de KL entre hyb6mx-14t3 y r1-fitq33 arroja -0,001785 (IC bootstrap 95%: [-0,002824, -0,000928]), es decir, un -5,5% de KL, y un -18,7% frente al montaje v1 A4NX.

## Requisitos de hardware

- Los 40 shards de este repositorio ocupan 190,50 GiB (4,76 GiB por capa). No incluyen los pesos densos, de atención, shared, LM-head, visión ni tokenizer, que deben añadirse desde el repositorio oficial.
- Configuración de referencia del autor: 3× GPU de 80 GB con arquitectura sm_80 (por ejemplo A100 80GB) en TP3, con contexto de 524.288 tokens.
- Memoria KV a 524K según el montaje: entre 1,99 GiB (hyb6mx-14t3, 2,00× de concurrencia) y 2,69 GiB (hyb6mx-dropL35, 2,71×).
- No cabe en GPUs de consumo: el tamaño de los shards (190,50 GiB) supera la VRAM de cualquier GPU consumer individual.
- Despliegue: librería vllm, con kernels INT8 Tensor Core sm_80 (Codebook=5) y stack de servicio publicado por el autor (mattbelli/ds41-flash-3x80gb). Otras opciones como llama.cpp, Ollama o TGI no están documentadas en la información disponible.
- Throughput reportado en el montaje híbrido: 396,4 tok/s en HumanEval, 374,7 tok/s en decodificación 1u MIA y 1.799 t/s en prefill en frío de 50K (dato parcial).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / bpw | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (FITQ 3,0 bpw, expertos enrutados) | 15.360 expertos, 40 capas | 524.288 (montaje completo) | safetensors FITQ, 3,0 bpw | MIT | Hugging Face |
| Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB | shards 2,5d3.0 (4,24 GiB/capa) | 524.288 (montaje completo) | safetensors FITQ, 2,5 bpw | no disponible | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible | no disponible | MXFP4 nativo (6,72 GiB/capa en expertos) | no disponible | Hugging Face |

La comparativa de calidad entre estos montajes se recoge en la tabla de benchmarks: el montaje híbrido hyb6mx-14t3 obtiene KL global de 0,0307 frente a 0,0359 de all40-t3 y 0,0378 del montaje v1 A4NX.

## Limitaciones y advertencias

- Este repositorio no es un modelo autónomo: contiene solo los 40 shards de expertos enrutados y metadatos; requiere los pesos densos, de atención, shared, LM-head, drafter MTP, torre de visión, tokenizer y tablas Engram del repositorio oficial de DeepSeek para funcionar.
- La cuantización a 3,0 bpw introduce divergencia respecto al modelo original: el autor reporta KL global de 0,0359 para all40-t3 y de 0,0307 para el mejor montaje híbrido, con degradación mayor en prosa (KL 0,0935 y 0,0777 respectivamente).
- Los benchmarks publicados corresponden a montajes completos que combinan estos shards con pesos del modelo base y shards de otro repositorio; no miden este repositorio de forma aislada.
- El rendimiento depende del hardware: los kernels están compilados para sm_80 (Ampere); no se documenta compatibilidad con otras arquitecturas.
- Sesgos conocidos, riesgo de alucinación y limitaciones idiomáticas del modelo base: no disponible en la información proporcionada.
- La licencia MIT se declara en este repositorio, pero la licencia del modelo base DeepSeek-V4.1-Flash-1017 no se especifica en la información disponible; conviene verificar las condiciones del modelo original antes de un uso comercial.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no cuenta con validación comunitaria amplia.
- El autor indica que el montaje hyb6mx-14t3 supera a r1-fitq33 con significación estadística, pero estos resultados provienen de su propia suite de evaluación y no de benchmarks independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Repositorio hermano de shards 2,5 bpw: https://huggingface.co/Mbelli1/DeepSeek-V4.1-Flash-1017-FITQ-3.0bpw-3x80GB
- Stack de servicio: https://github.com/mattbelli/ds41-flash-3x80gb
