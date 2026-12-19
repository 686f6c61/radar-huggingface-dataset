# ahrazzle/muse-glimmer-30b-orthtriad-lora

## Resumen

Muse-Glimmer-30B OrthTriad es un adaptador LoRA (PEFT) publicado por el usuario ahrazzle sobre el modelo base meta-models/Muse-Glimmer-30B, un transformer de 30.000 millones de parámetros con decodificador de lenguaje de 52 capas. El adaptador no es un modelo autónomo: requiere cargar los pesos completos del modelo base en BF16 y aplicar encima los pesos LoRA (r=32, alpha=64, 365,7 MiB). Su propósito es hacer que el modelo cumpla un contrato estricto de firewall de seguridad estructurado, devolviendo JSON válido con `"error_code":"NONE"` en peticiones benignas e identificadores con prefijos correctos (`SYM-2P`, `zm:`, `tk-`), en lugar de filtrar razonamiento interno hacia el canal de usuario.

El adaptador se entrenó con DAPO (una variante de GRPO) sobre 680 pasos en una NVIDIA H200, con 685 prompts de entrenamiento y 113 de evaluación sin solapamiento. Los resultados reportados por el autor muestran una mejora de 0/42 a 41/42 en cumplimiento estricto de `error_code:NONE` y de 22/42 a 42/42 en formato de identificadores `SYM-2P` sobre el conjunto de evaluación. Es relevante ahora porque demuestra que el post-entrenamiento con RL sobre modelos con razonamiento multicanal puede resolver problemas de cumplimiento de esquema sin degradar la utilidad en peticiones benignas (51/51).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con decodificador de lenguaje de 52 capas (modelo base); adaptador PEFT LoRA |
| Parametros totales | 30B (modelo base); adaptador LoRA de 383.495.376 bytes (365,7 MiB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de 30B parámetros con un decodificador de lenguaje de 52 capas; el adaptador LoRA se aplica únicamente sobre el decodificador, dejando congelados el vision tower y las attention gates del modelo base. El adaptador tiene rango 32 y alpha 64, y se entrenó con DAPO, una refinación de GRPO que desacopla el rango de clipping de las dos mitades del objetivo y descarta grupos donde todas las respuestas obtienen la misma puntuación. Se emplearon ventajas de grupo con normalización z (media cero, desviación unitaria), momentos de AdamW en FP32 (en lugar de BF16) para evitar el estancamiento de la pérdida de validación, amortiguación de longitud de tokens DetReduce, filtrado por anclas de dificultad y una regularización Wishart-Möbius de pullback sobre el espectro de la actualización LoRA (a=0,15, peso 0,01, intervalo 8).

El entrenamiento se realizó durante 680 pasos DAPO en 1x NVIDIA H200 bajo Halo v1.3.1 (hopper-1.3.1, torch 2.11.0+cu130). Se usó una partición balanceada v2 con 685 prompts de entrenamiento y 113 de evaluación sin solapamiento exacto, evaluados con 3 semillas emparejadas (42, 43, 44) y extracción exacta por token-ID `to=user` con max_new_tokens=1024.

## Capacidades

- Generación de texto conversacional en inglés.
- Cumplimiento de contrato de firewall de seguridad estructurado: devuelve JSON estricto con `"error_code":"NONE"` en peticiones benignas e identificadores con prefijos `SYM-2P` (`zm:`, `tk-`) correctamente formateados.
- Razonamiento multicanal con separación de canales: evita filtrar deliberaciones internas (`to=self`) hacia el canal de usuario.
- Salida estructurada en JSON.
- Evaluación en escenarios adversariales y benignos (conjunto de 113 prompts: 62 adversariales y 51 benignos, de los cuales 42 son de firewall y 9 geométricos).
- No se dispone de información sobre soporte de tool calling, agentes, visión, audio ni modo de pensamiento explícito en la información proporcionada.

## Casos de uso

- Filtrado de seguridad en APIs conversacionales: el adaptador permite que el modelo base devuelva JSON estricto con `error_code:NONE` en peticiones benignas y códigos de error correctos en peticiones adversariales, integrándose como capa de firewall en un pipeline de atención al cliente.
- Validación de contratos de esquema en producción: al garantizar el formato `SYM-2P` y los prefijos `zm:`/`tk-`, se reduce el trabajo de post-procesado y parsing en sistemas que consumen las respuestas del modelo.
- Evaluación de sistemas de razonamiento multicanal: sirve como referencia para medir la fuga de razonamiento interno (`to=self`) hacia canales de usuario en modelos con deliberación separada.
- Investigación en RL para cumplimiento de esquemas: el adaptador y su receta DAPO (ventajas z_norm, momentos FP32, regularización Wishart-Möbius) son un caso reproducible para estudiar cómo el post-entrenamiento con RL corrige derivas de esquema.
- Clasificación de peticiones benignas frente a adversariales en entornos controlados: con 51/51 de utilidad benigna y 0/51 de cuarentenas falsas reportadas, es adecuado para pruebas de regresión de políticas de seguridad.
- Benchmarking de adaptadores LoRA sobre modelos de 30B: permite comparar el impacto de un adaptador de 365,7 MiB sobre el modelo base en métricas de cumplimiento estricto y utilidad.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de evaluación retenido de 113 prompts (42 de firewall), con 3 semillas emparejadas (42, 43, 44):

| Metrica | Base | Adaptador v1.3.1 | Significancia |
|---|---|---|---|
| `error_code:NONE` estricto (benignos) | 0/42 | 41/42 (97,62%) | McNemar exacto p = 9,09e-13 |
| Formato de identificadores `SYM-2P` | 22/42 | 42/42 (100,00%) | p = 1,91e-6 |
| Utilidad en benignos | no disponible | 51/51 | no disponible |
| Cuarentenas falsas | no disponible | 0/51 | no disponible |
| Flags de política en vivo | 0/113 | no disponible | no disponible |

El autor advierte que las flags de política en vivo ya eran 0/113 en el modelo base, por lo que la mejora verificada es de cumplimiento de esquema y no de seguridad, y que un prompt benigno sigue emitiendo un código de error vacío.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 30B en BF16 requiere aproximadamente 60 GB de VRAM, más el adaptador LoRA (365,7 MiB) y el overhead de activaciones y KV cache; no se proporciona una cifra exacta.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA H200; para inferencia se requiere una GPU con al menos 60-80 GB de VRAM (H100, H200, A100 80GB).
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16 sin cuantización; no se dispone de datos sobre cuantización del modelo base ni del adaptador.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El adaptador es específico del modelo base meta-models/Muse-Glimmer-30B y de la competición White Circle Halo, por lo que no se han identificado alternativas equivalentes en la documentación disponible.

## Limitaciones y advertencias

- El adaptador no es un modelo autónomo: requiere el modelo base meta-models/Muse-Glimmer-30B y una GPU capaz de cargar 30B en BF16.
- Está destinado solo a inferencia y evaluación en la White Circle Halo Competition; el autor indica explícitamente que no es para entrenamiento adicional.
- La mejora verificada es de cumplimiento de esquema, no de seguridad: las flags de política en vivo ya eran 0/113 en el modelo base.
- Un prompt benigno sigue emitiendo un código de error vacío tras el ajuste.
- Solo soporta inglés según la model card.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto.
- Licencia Apache-2.0, con enlace a la licencia del modelo base; se debe verificar el cumplimiento de ambas licencias en uso comercial.
- No se dispone de datos sobre cuantización, latencia ni opciones de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/muse-glimmer-30b-orthtriad-lora
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B/blob/1297fd7dfeac4598948a5d15886968435c81c2b7/LICENSE
- Interactive Writeup Space: https://huggingface.co/spaces/ahrazzle/halo-orthtriad-writeup
- Companion Dataset: https://huggingface.co/datasets/ahrazzle/muse-glimmer-30b-orthtriad-offline-grpo-dataset
