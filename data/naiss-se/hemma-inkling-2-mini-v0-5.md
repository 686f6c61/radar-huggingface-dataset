# naiss-se/hemma-inkling-2-mini-v0.5

## Resumen

`naiss-se/hemma-inkling-2-mini-v0.5` es un ajuste fino orientado al sueco del modelo `thinkingmachines/Inkling-2-Mini`, desarrollado por NAISS y Renaissance Labs. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) de aproximadamente 26.400 millones de parametros totales, con pesos cuantizados en NVFP4/MXFP8, que conserva intactos los expertos del modelo base mientras incorpora 162 proyecciones de atencion reentrenadas mediante GRPO (Direct On-Policy GRPO) durante 400 pasos.

El objetivo del modelo es mejorar el rendimiento en sueco en tareas de conocimiento cultural, comprension lectora, dominio clinico, RAG tabular con estadisticas oficiales (Kolada/SCB), seguridad y calibracion, y redaccion administrativa conforme al estilo klarspråk. El entrenamiento combina el dataset `naiss-se/svenska-rl` con verificadores deterministas de agencias suecas y un juez calibrado denominado Ting `CascadeRLJudge`.

Es relevante porque ofrece un checkpoint listo para servir con vLLM a alto throughput (unos 370 tokens/s en una NVIDIA H200) manteniendo la cuantizacion NVFP4 del modelo base, lo que reduce los requisitos de memoria frente a un modelo de 26B en precision completa. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con expertos cuantizados NVFP4/MXFP8 |
| Parametros totales | 26.388.646.440 (~26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens (valor sugerido en el ejemplo de servicio con vLLM; el maximo del modelo base no se especifica) |
| Tipos de cuantizacion | NVFP4 / MXFP8 en los expertos MoE; proyecciones de atencion en precision de entrenamiento (8-bit, modelopt) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de `thinkingmachines/Inkling-2-Mini`, un transformer MoE cuyos expertos estan cuantizados en NVFP4/MXFP8 segun `hf_quant_config.json`. El ajuste fino no modifica esos expertos: solo se reentrenan y fusionan las 162 proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) mediante Direct On-Policy GRPO durante 400 pasos. Esta estrategia permite adaptar el comportamiento del modelo al sueco sin tocar los pesos cuantizados de los expertos, preservando la eficiencia de inferencia del checkpoint original.

El entrenamiento utiliza el dataset `naiss-se/svenska-rl`, complementado con verificadores deterministas para tareas de agencias publicas suecas, RAG y estilo klarspråk, y un juez calibrado (`CascadeRLJudge` de Ting) que actua como recompensa. La combinacion de RLVR (recompensas verificables) y GRPO on-policy busca mejorar la fidelidad factual y el cumplimiento de formato en dominios administrativos y estadisticos suecos.

## Capacidades

- Generacion de texto conversacional en sueco e ingles.
- Razonamiento interno: el modelo emite trazas de razonamiento internas (sin envoltorio de etiquetas think cuando se sirve sin parser de razonamiento).
- Conocimiento cultural y factual sueco.
- Comprension lectora e inferencia de lenguaje natural (NLI).
- Dominio clinico y medico en sueco.
- RAG tabular sobre estadisticas oficiales (Kolada, SCB).
- Seguridad y calibracion en respuestas.
- Razonamiento cuantitativo y escolar (pruebas tipo HP sueco).
- Redaccion administrativa conforme a klarspråk y a la guia editorial TT-språket.
- Seguimiento de instrucciones con formato estricto (JSON, viñetas), aunque con rendimiento limitado segun la evaluacion propia.
- Servicio de alto throughput con vLLM (compatible con endpoints).

## Casos de uso

- Atencion al ciudadano en sueco: el modelo puede gestionar conversaciones multi-turno sobre tramites y normativa de agencias publicas suecas, apoyandose en el ajuste con verificadores de agencias y en su ventana de contexto de 8192 tokens.
- RAG sobre estadisticas oficiales: consultas sobre datos de Kolada y SCB con respuestas fundamentadas en tablas, aprovechando el pilar de evaluacion especifico que alcanza el 100% en las pruebas internas.
- Redaccion administrativa y klarspråk: generacion y revision de textos oficiales conforme al estilo claro del sector publico sueco, con verificadores dedicados durante el entrenamiento.
- Asistencia clinica documental: resumen y consulta de textos medicos en sueco, apoyandose en el pilar clinico evaluado al 100% en las pruebas internas.
- Educacion y preparacion de pruebas HP: resolucion de problemas cuantitativos y escolares en sueco para plataformas de estudio.
- Servicio de inferencia de alto rendimiento: despliegue con vLLM en una H200 para aplicaciones que requieran ~370 tokens/s con cuantizacion NVFP4, reduciendo coste por token frente a un modelo denso equivalente.
- Filtrado y moderacion de contenido en sueco: uso del pilar de seguridad y calibracion para clasificar y matizar respuestas sensibles.

## Benchmarks y rendimiento

Evaluacion `sv-eval quick` (30 sondas suecas en 10 pilares de capacidad, 18,6 s en 1× H200):

| Pilar | Aprobados | Puntuacion |
|---|---|---|
| Conocimiento y cultura sueca | 3/3 | 100,0% |
| Comprension lectora y NLI | 3/3 | 100,0% |
| Dominio clinico y medico sueco | 3/3 | 100,0% |
| RAG tabular y estadisticas oficiales (Kolada/SCB) | 3/3 | 100,0% |
| Seguridad y calibracion sueca | 3/3 | 100,0% |
| Gramatica y aceptabilidad sueca | 2/3 | 66,7% |
| Razonamiento escolar y cuantitativo (HP) | 2/3 | 66,7% |
| Sector publico, derecho y decisiones | 2/3 | 66,7% |
| Calidad editorial y anti-slop (TT-spraket) | 2/3 | 66,7% |
| Seguimiento de instrucciones y klarspråk (formato estricto) | 0/3 | 0,0% |
| **Global (media macro)** | **23/30** | **76,7%** |

Ademas, la model card menciona una media de 29,57 en la evaluacion EuroEval sueca de 27 tareas, aunque advierte que los parsers de coincidencia exacta se ven penalizados por las trazas de razonamiento sin envoltorio.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 19,6 GB en safetensors con expertos NVFP4/MXFP8; la VRAM de inferencia debe cubrir pesos mas cache KV para contexto de hasta 8192 tokens.
- GPU recomendadas: NVIDIA H200 (referencia de ~370 tokens/s), A100 80 GB y H100 como alternativas para servicio con vLLM.
- GPU de consumo: no se documenta soporte en GPUs consumer; el formato NVFP4 requiere hardware Blackwell o superior para aprovechar la cuantizacion nativa, por lo que no es viable en RTX 4090 sin conversion.
- Despliegue: vLLM con `--trust-remote-code --max-model-len 8192`; compatible con endpoints. Otros motores (llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput: aproximadamente 370 tokens/s en 1× NVIDIA H200 segun la model card; la evaluacion `sv-eval quick` completo 30 sondas en 18,6 s en la misma GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| hemma-inkling-2-mini-v0.5 | ~26,4B (MoE, NVFP4/MXFP8) | 8192 (sugerido) | Apache 2.0 | Ajuste sueco con GRPO sobre Inkling-2-Mini; ~370 tok/s en H200 |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (mismo orden) | no disponible | no disponible | Modelo base sin ajuste sueco; conserva expertos NVFP4/MXFP8 |
| Alternativas suecas de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion proporcionada |

## Limitaciones y advertencias

- El pilar de seguimiento de instrucciones y klarspråk en formato estricto obtiene 0/3 en la evaluacion interna; no es fiable para salidas con formato rigido sin post-procesado.
- El modelo emite trazas de razonamiento internas sin envoltorio de etiquetas think cuando se sirve sin parser de razonamiento; esto penaliza evaluaciones de coincidencia exacta y requiere parser o post-procesado en produccion.
- La evaluacion es reducida (30 sondas) y autoinformada por el autor; no sustituye a una evaluacion independiente.
- Riesgo de alucinacion en dominios especializados, especialmente fuera de las areas cubiertas por los verificadores de entrenamiento.
- Cobertura linguistica limitada a sueco e ingles; el rendimiento en otros idiomas no esta documentado.
- La cuantizacion NVFP4/MXFP8 limita el hardware compatible y puede degradar la precision frente a pesos en BF16.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` antes de uso comercial.
- No se documentan sesgos especificos; el ajuste con verificadores de agencias suecas puede introducir sesgo hacia el estilo administrativo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-inkling-2-mini-v0.5
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Tracker de entrenamiento: https://learn.renaissancelabs.eu/runs/inkling-2-mini-sv-hemma-v0.5-s3c-sota/
- Dataset de entrenamiento: `naiss-se/svenska-rl` (referenciado en la model card; no se proporciona URL directa)
