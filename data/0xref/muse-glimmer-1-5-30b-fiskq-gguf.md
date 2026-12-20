# 0xref/Muse-Glimmer-1.5-30B-FiskQ-GGUF

## Resumen

Muse-Glimmer-1.5-30B-FiskQ-GGUF es una release de cuantizaciones GGUF del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario 0xref bajo el metodo propio FiskQ (Fisher-Knapsack Quantization). El modelo base es un transformer causal denso de aproximadamente 29,6B parametros con un vocabulario de 202k tokens y un encoder de percepcion ViT-G/14 de unos 1,8B parametros, lo que lo habilita para tareas de imagen-texto-a-texto ademas de generacion de texto puro.

El trabajo de 0xref se centra en reducir el modelo a formatos GGUF estandar (Q4_K, Q5_K, IQ4_XS, IQ3_S, IQ3_XXS) sin requerir forks de llama.cpp. La cuantizacion combina asignacion de sensibilidad KL-Fisher por tensor, descenso de coordenadas ponderado por Hessiano y una etapa de recuperacion end-to-end de escalas y normas contra el modelo BF16 original. La relevancia practica es que la variante Q4_K (15,70 GB) cabe integramente en una GPU de 16 GB de VRAM manteniendo, segun el autor, un rendimiento en razonamiento y STEM comparable o superior al BF16 de referencia en las pruebas ejecutadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (base) + encoder de vision ViT-G/14 |
| Parametros totales | 27.854.794.240 (metadatos Hub); ~29,6B segun model card (incluye ~1,8B del encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (configuracion recomendada en la model card; no se indica el maximo nativo) |
| Tipos de cuantizacion | Q4_K, Q5_K_XL, Q5_K_M, IQ4_XS, IQ3_S, IQ3_XXS; encoder de vision en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj GGUF para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de ~29,6B parametros con vocabulario de 202k tokens, acompanado de un encoder ViT-G/14 de ~1,8B parametros para entradas de imagen y video. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se empleo RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de esta release es el pipeline de cuantizacion FiskQ, descrito por el autor como una extension del trabajo de ISTA-DASLab (GSQ+RCO). El proceso asigna los 417 tensores lineales y de embedding a formatos de bloque GGML estandar (Q8_0 a Q2_K) mediante sensibilidad KL-Fisher en modo reverso, aplica descenso de coordenadas ponderado por Hessiano en una primera etapa y ejecuta 40 pasos de recuperacion end-to-end de escalas y normas contra el profesor BF16 en una segunda etapa. En la asignacion concreta de Q4_K: 50 tensores en Q8_0, 119 en Q6_K, 45 en Q5_K, 44 en Q4_K, 124 en Q3_K y 35 en Q2_K. El resultado corre en llama.cpp estandar sin modificaciones.

## Capacidades

- Generacion de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort`: low, medium, high, xhigh; por defecto xhigh).
- Codigo agentico y tareas de programacion multi-paso (tags `agentic-coding` y `reasoning`).
- Multimodalidad imagen-texto-a-texto mediante el encoder ViT-G/14 suministrado como `mmproj` en BF16; admite imagenes y video.
- Razonamiento STEM: el autor reporta resultados en AIME 2026 y GPQA-Diamond.
- Conversacional multi-turno (tag `conversational`).
- Compatible con endpoints y con llama-server via `--jinja`.
- Soporte de tool calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo agentico en local: con 32K de contexto y modo `reasoning_effort=xhigh`, el modelo puede resolver tareas de programacion multi-paso en un flujo de trabajo tipo agente, ejecutandose en una GPU consumer de 16 GB sin offload a CPU.
- Analisis de documentos e imagenes en estaciones de trabajo: la combinacion del modelo Q4_K con el `mmproj` BF16 permite procesar capturas, diagramas o fotogramas de video junto a texto en un unico servidor llama-server.
- Razonamiento matematico y cientifico offline: los resultados reportados en AIME 2026 (96,67%) y GPQA-Diamond (86,08%) lo hacen adecuado para entornos sin acceso a APIs externas donde se necesite calidad de razonamiento alta.
- Servidor de inferencia self-hosted con API compatible: llama-server con `--jinja` expone una API HTTP que puede sustituir a un endpoint remoto en aplicaciones internas.
- Prototipado de pipelines multimodales en investigacion: el formato GGUF estandar y el `mmproj` separado facilitan experimentar con entradas de imagen/video sin infraestructura de GPU de datacenter.
- Despliegue en equipos Apple Silicon: las variantes Q4_K y IQ4_XS caben en Mac con 24 GB o mas de memoria unificada, segun la tabla de hardware recomendado del autor.
- Evaluacion comparativa de cuantizaciones: el repositorio publica metricas KL por dominio y `SHA256SUMS.txt`, util para validar fidelidad de cuantizacion en pipelines de QA de modelos.

## Benchmarks y rendimiento

Resultados reportados por el autor de la cuantizacion (evaluados con llama.cpp b13494, sampling oficial temperature=1.0, top_p=0.95, top_k=64, reasoning_effort=xhigh):

| Modelo | Tamano | AIME 2026 | GPQA-Diamond | WT2 PPL (llama.cpp) |
|---|---:|---:|---:|---:|
| Meta Base BF16 (reportado oficial) | ~59,2 GB | 94,7% | 83,5% | — |
| FiskQ Q4_K | 15,70 GB | 96,67% (29/30) | 86,08% (136/158, parcial) | 7,2099 ± 0,1170 |

Divergencia KL de vocabulario completo (202k) frente al BF16, en cuatro dominios held-out:

| Modelo | Tamano | FineWeb KL (Top-1) | WT2 OOD KL (Top-1) | Code+Math KL (Top-1) | LongCtx KL (Top-1) | Media 4 dominios |
|---|---:|---:|---:|---:|---:|---:|
| FiskQ Q4_K | 15,70 GB | 0,04272 (91,55%) | 0,05798 (89,94%) | 0,06818 (92,35%) | 0,06127 (90,06%) | 0,05754 |

Nota: el GPQA-Diamond de Q4_K es parcial (136 de 158 preguntas completadas segun la model card); el autor indica que el resto se completara. Las cifras de BF16 provienen de resultados reportados por el modelo base, no de una evaluacion independiente de esta release.

## Requisitos de hardware

- Q4_K (15,70 GB): cabe en 16 GB de VRAM; el autor reporta 15,57 GiB de VRAM en una RTX 5070 Ti con KV cache q8_0 a 32K y sin offload a CPU.
- Q5_K_XL (~20,8 GB) y Q5_K_M (~18,6 GB): recomendados para 24 GB de VRAM (RTX 3090, 4090, 5090, Mac 32+ GB).
- IQ4_XS (~14,9 GB): 16 GB de VRAM con margen extra de contexto.
- IQ3_S (~12,6 GB): 16 GB de VRAM con contexto amplio o vision activada.
- IQ3_XXS (~11,2 GB): presupuesto de 12-16 GB de VRAM.
- Encoder de vision `mmproj` BF16: 3,85 GB adicionales si se usa multimodalidad.
- Despliegue: llama.cpp (build b13494+ con soporte nativo `muse_glimmer`), llama-server; vLLM, Ollama y TGI no aparecen mencionados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B BF16 (base) | ~29,6B denso | No disponible | AIME 2026 94,7%; GPQA-D 83,5% (reportado) | Apache 2.0 | Hugging Face |
| FiskQ Q4_K (esta release) | ~29,6B denso (cuantizado) | 32K (config. recomendada) | AIME 2026 96,67%; GPQA-D 86,08% (parcial) | Apache 2.0 | Hugging Face (GGUF) |
| Alternativas de terceros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos en la informacion proporcionada sobre modelos comparables de otros desarrolladores con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta en la model card; como modelo de razonamiento con modo `xhigh`, la verbosidad y la probabilidad de afirmaciones no verificadas deben validarse en produccion.
- Idiomas: el campo de idiomas del Hub figura como no disponible; no hay garantia documentada de cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B` por si anaden restricciones.
- Las variantes Q5_K_XL, Q5_K_M, IQ4_XS, IQ3_S e IQ3_XXS figuran como "uploading live" en la model card; solo Q4_K y el `mmproj` BF16 estan verificados como disponibles.
- El resultado de GPQA-Diamond de Q4_K es parcial (136/158); no debe citarse como resultado final.
- Los benchmarks provienen del autor de la cuantizacion y comparan contra cifras reportadas del BF16, no contra una evaluacion independiente.
- Requiere llama.cpp b13494+ con soporte nativo `muse_glimmer`; versiones anteriores no cargaran el modelo.
- El rendimiento en modo multimodal depende de cargar el `mmproj` BF16 adicional (3,85 GB), lo que reduce el margen de VRAM disponible para contexto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/0xref/Muse-Glimmer-1.5-30B-FiskQ-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Codigo de cuantizacion FiskQ: https://github.com/daboisadasd/fiskq
- Referencia GSQ+RCO (ISTA-DASLab): https://huggingface.co/ISTA-DASLab
- llama.cpp: https://github.com/ggml-org/llama.cpp
