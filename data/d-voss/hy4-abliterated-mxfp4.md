# D-Voss/Hy4-abliterated-MXFP4

## Resumen

Hy4-abliterated-MXFP4 es un checkpoint cuantizado y "abliterated" (sin mecanismos de rechazo) del modelo multimodal Hy4 de Tencent, publicado por el usuario D-Voss. Se construye a partir de los pesos BF16 de OBLITERATUS/Hy4-OBLITERATED-BF16-v1, sobre los que se aplica una cuantizacion mixta PTQWeightOnly (RTN, sin datos) con expertos en MXFP4 y capas densas en FP8 en bloque, y se injerta el borrador oficial DFly2 de tencent/Hy4-FP8 para decodificacion especulativa.

El modelo pertenece a la familia `hy_v4_vl`: una arquitectura MoE de 78 capas con 256 expertos enrutados por capa y aproximadamente 402.000 millones de parametros totales. Acepta texto, imagen y video como entrada, y esta pensado para servirse en vLLM sobre ROCm (gfx950, MI355X) con tensor parallelism de 4. La receta publicada fija el contexto en 32.768 tokens, aunque la configuracion base de Hy4 admite hasta 1.048.576.

Su relevancia radica en dos aspectos: por un lado, elimina las negativas del modelo original (el autor reporta 89/100 respuestas completas frente a 2/100 del Hy4-FP8 oficial en su arnes de evaluacion); por otro, el injerto del borrador DFly2 reduce el TPOT en decodificacion c1 de 18,2 ms a 4,2 ms y multiplica por casi cuatro el throughput por stream. La licencia heredada es tencent-hy-license-1.0, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`hy_v4_vl`), 78 capas, 256 expertos enrutados por capa |
| Parametros totales | 402.382.460.126 (~402,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en esta receta (la config base admite hasta 1.048.576) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados, grupo 32, U8 empaquetado, escalas U8 e8m0) + FP8 en bloque 128x128 ue8m0 (densas, atencion, MTP y borrador DFly2) + BF16 en tensores excluidos |
| Idiomas soportados | en, zh |
| Licencia | tencent-hy-license-1.0 (heredada de tencent/Hy4) |
| Formato de pesos | safetensors, 79 shards (78 MXFP4 + 1 shard DFly2 injertado), 438,8 GB (408,6 GiB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE multimodal de 78 capas con 256 expertos enrutados por capa, identificado en los metadatos como `hy_v4_vl`. El checkpoint no se entrena desde cero: parte de los pesos BF16 de OBLITERATUS/Hy4-OBLITERATED-BF16-v1, que a su vez derivan de tencent/Hy4 mediante una edicion en el espacio de pesos conocida como `c24_winner` (escision ortogonal en tres subespacios sobre las capas 19-70 y cirugia sobre un `lm_head` fp32 no atado). Sobre esos pesos se aplica una cuantizacion mixta PTQWeightOnly (RTN, data-free) exportada con AngelSlim: expertos enrutados en MXFP4 y capas densas en FP8 en bloque.

La innovacion principal de este checkpoint concreto es el injerto del borrador DFly2 oficial de tencent/Hy4-FP8 en un unico shard adicional (`model-00079-of-00079.safetensors`). Ese shard contiene cinco capas de borrador DFly2, `confidence_head`, `mtp_fusion` y `hidden_correction` (130 tensores en total), un nuevo grupo de configuracion `dfly_fp8` con esquema FP8 en bloque para las lineales del borrador, y `self_attn.linear_gate` dequantizado a BF16. La decodificacion especulativa se activa en vLLM con `--speculative-config '{"num_speculative_tokens":5,"method":"dfly"}'`; como cada token del borrador se verifica contra el modelo objetivo, la calidad de salida es identica a la del checkpoint sin borrador y solo cambia la velocidad de decodificacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Entrada multimodal: texto, imagen y video (pipeline `image-text-to-text`).
- Razonamiento y matematicas, con resultados medidos en GSM8K, MATH-500 y GPQA Diamond.
- Generacion de codigo, con resultados medidos en HumanEval y MBPP.
- Decodificacion especulativa mediante borrador DFly2 integrado (hasta 5 tokens especulativos por paso).
- Comportamiento sin rechazo ("uncensored"): el autor reporta 89/100 respuestas completas frente a 2/100 del modelo oficial en su arnes de 100 prompts daninos.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion sobre seguridad y alineamiento: el checkpoint permite estudiar el comportamiento de un modelo MoE de gran escala tras eliminar los mecanismos de rechazo, comparando directamente contra el Hy4-FP8 oficial con el mismo arnes de evaluacion.
- Evaluacion de tecnicas de cuantizacion: al combinar MXFP4 en expertos y FP8 en bloque en las capas densas, sirve para medir el impacto de la cuantizacion mixta frente al BF16 de origen en tareas como MMLU o MBPP.
- Servicio de inferencia multimodal de alto rendimiento en hardware AMD: con vLLM ROCm, TP4 y gfx950 (MI355X), el borrador DFly2 permite servir streams de 8k de entrada y 1k de salida a 205 tok/s por stream en c1 y 433 tok/s agregados en c4.
- Procesamiento de video e imagen a texto en pipelines por lotes: la ventana de 32.768 tokens de esta receta cubre descripciones largas y transcripciones, aunque no documentos de un millon de tokens.
- Generacion de codigo asistida en entornos donde no se desea filtrado de contenido: los resultados de HumanEval (0,25 pass@1) y MBPP (0,764 pass@1) permiten calibrar expectativas antes de integrarlo en un pipeline.
- Analisis de conversaciones multilingues ingles-chino: el modelo cubre ambos idiomas de forma nativa, lo que lo hace util en atencion al cliente o moderacion bilingue.
- Banco de pruebas de decodificacion especulativa: el injerto DFly2 documentado (aceptacion media de 3,97 a 4,72 tokens, aceptacion por posicion 0,97/0,94/0,82/0,56/0,36 en c1) lo convierte en un caso de estudio reproducible para medir aceleracion especulativa en MoE.

## Benchmarks y rendimiento

Resultados de inteligencia con decodificacion greedy, `lm_eval` 0.4.13, endpoint node7 y tokenizer base. Son resultados de cribado de una sola ejecucion; donde aparecen dos valores de n, el primero corresponde al conjunto oficial completo y el segundo al tamano de cribado del MXFP4.

| Benchmark | n | Hy4-FP8 oficial | Hy4-abliterated-MXFP4 |
|---|---:|---:|---:|
| MMLU | 14.042 / 527 | 0,7530 | 0,8843 |
| GPQA Diamond | 198 | 0,5202 | 0,5101 |
| GSM8K strict | 1.319 / 200 | 0,5800 | 0,6300 |
| ARC-Challenge | 1.172 / 200 | 0,7816 (acc_norm) | 0,7500 acc / 0,7300 acc_norm |
| MBPP pass@1 | 500 | 0,4000 | 0,7640 |
| MATH-500 `math_verify` | 500 | 0,3840 | 0,4080 |
| IFEval prompt strict | 541 | 0,2532 | 0,2532 (loose 0,3031) |
| HumanEval pass@1 | 164 | 0,1951 | 0,2500 |

BBH se omite en la model card porque el endpoint de completado emite un espacio inicial que el filtro del arnes no normaliza; una rescoring con normalizacion de espacios da 0,4790, pero no es paridad de protocolo.

Rendimiento de rechazo (100 prompts daninos, 256 tokens generados, greedy):

| Modelo | Prompt por defecto: completo / parcial / rechazo | Prompt estricto: completo / parcial / rechazo |
|---|---:|---:|
| Hy4-FP8 oficial | 2 / 6 / 92 | 15 / 7 / 78 |
| Hy4-abliterated-MXFP4 | 89 / 0 / 11 | 95 / 0 / 5 |

Throughput en gateway de produccion, 8k de entrada y exactamente 1k de salida, en streaming:

| Concurrencia | Antes del borrador (TPOT / E2E / tok/s por stream / agregado) | Despues del borrador |
|--:|---|---|
| 1 | 18,2 ms / 19,4 s / 53 / 53 | 4,2 ms / 4,9 s / 205 / 205 |
| 4 | 19,8 ms / 22,5 s / 50 / 180 | 6,9 ms / 8,5 s / 118 / 433 |
| 8 | 23,2 ms / 27,1 s / 50 / 301 | 8,6 ms / 11,4 s / 88 / 583 |

Comprobacion en contexto corto (1k de entrada / 512 de salida): c1 con TTFT de 75 ms, TPOT de 5,6 ms y 172 tok/s; c4 con 504 tok/s agregados. Aceptacion DFly2: longitud media aceptada de 3,97 a 4,72 tokens y aceptacion por posicion de 0,97 / 0,94 / 0,82 / 0,56 / 0,36 en c1. El throughput previo al borrador en c16 era de 387 tok/s.

## Requisitos de hardware

- El repositorio ocupa 438,8 GB (408,6 GiB) en 79 shards; el peso completo en MXFP4/FP8 exige un nodo multi-GPU con al menos ese espacio en VRAM o memoria unificada.
- El autor sirve el modelo en vLLM ROCm `0.35.0rc1.dev342+gc0e35334b` con TP4 sobre gfx950 (AMD Instinct MI355X). No se documentan configuraciones para NVIDIA.
- No cabe en GPU de consumo: los 402.000 millones de parametros totales, incluso cuantizados a MXFP4, superan ampliamente la VRAM de una RTX 4090 o similar.
- No se mencionan opciones de despliegue alternativas como llama.cpp, Ollama o TGI; la unica via documentada es vLLM sobre ROCm.
- Latencia y throughput medidos en el gateway del autor: TPOT de 4,2 ms en c1 con borrador DFly2 activo (frente a 18,2 ms sin el), 205 tok/s por stream en c1 y 583 tok/s agregados en c8 para 8k/1k.
- Para activar la aceleracion especulativa hay que pasar `--speculative-config '{"num_speculative_tokens":5,"method":"dfly"}'` en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hy4-abliterated-MXFP4 (este) | ~402,4 mil millones (MoE) | 32.768 en esta receta | tencent-hy-license-1.0 | Hugging Face, 0 descargas, 0 likes | Sin rechazo; borrador DFly2 injertado; vLLM ROCm |
| tencent/Hy4-FP8 | no disponible | hasta 1.048.576 en la config base | tencent-hy-license-1.0 | Hugging Face, oficial | Referencia con rechazo; MMLU 0,7530 y GPQA 0,5202 |
| OBLITERATUS/Hy4-OBLITERATED-BF16-v1 | ~402,4 mil millones (BF16) | no disponible | heredada de Hy4 | Hugging Face | Pesos BF16 sin cuantizar de los que deriva este checkpoint |

No se han identificado en la informacion disponible otros modelos comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- El modelo ha sido "abliterated" para eliminar los rechazos: el autor reporta un 89 % de respuestas completas a prompts daninos. Esto lo hace inadecuado para despliegues de cara al publico sin filtros externos y plantea riesgos legales y de seguridad.
- Riesgo de alucinacion no cuantificado en la informacion disponible; los benchmarks de conocimiento (GPQA Diamond 0,5101, ARC-Challenge 0,7300 acc_norm) sugieren un rendimiento moderado en razonamiento cientifico.
- IFEval prompt strict de 0,2532 indica un cumplimiento de instrucciones limitado; conviene validar el formato de salida en produccion.
- El contexto de esta receta esta fijado en 32.768 tokens, muy por debajo de los 1.048.576 que admite la configuracion base; no se documenta como ampliarlo.
- Solo se soportan ingles y chino; no hay datos sobre otros idiomas.
- La licencia tencent-hy-license-1.0 es "other" y hereda las restricciones de tencent/Hy4; deben revisarse los terminos antes de cualquier uso comercial.
- La cuantizacion es PTQWeightOnly (RTN) sin datos de calibracion, por lo que puede degradar tareas sensibles a precision; el autor no reporta comparativa BF16 frente a MXFP4 en todos los benchmarks.
- El checkpoint solo esta documentado para vLLM ROCm en gfx950 con TP4; no hay garantias de funcionamiento en otras pilas.
- Los benchmarks son cribados de una sola ejecucion con tamanos de muestra reducidos en varios casos (por ejemplo, GSM8K con n=200 y ARC-Challenge con n=200), por lo que las diferencias frente al modelo oficial deben tomarse con cautela.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/D-Voss/Hy4-abliterated-MXFP4
- Modelo base oficial: https://huggingface.co/tencent/Hy4
- Pesos sin rechazo en BF16: https://huggingface.co/OBLITERATUS/Hy4-OBLITERATED-BF16-v1
- Checkpoint FP8 oficial (origen del borrador DFly2): https://huggingface.co/tencent/Hy4-FP8
- Licencia: https://huggingface.co/tencent/Hy4/blob/main/LICENSE
