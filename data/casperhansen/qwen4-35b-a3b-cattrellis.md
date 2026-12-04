# casperhansen/Qwen4-35B-A3B-CatTrellis

## Resumen

Qwen4-35B-A3B-CatTrellis es una cuantizacion agresiva del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma casperhansen, autor del conocido proyecto de cuantizacion, y emplea una tecnica propia llamada CatTrellis, que combina codigos trellis con asignacion de tasa de bits mixta guiada por sensibilidad, inicializacion block-LDLQ bilateral (YAQA), reconstruccion por ventana deslizante y destilacion KL extremo a extremo contra el modelo BF16 de referencia.

El resultado es un modelo que comprime los pesos hasta 1,76-2,25 bits por peso (bpw) manteniendo una fidelidad notable: en la variante de 2,05 bpw se obtiene un 84,00% de coincidencia top-1 con el modelo original en posiciones reservadas, y una perplejidad en WikiText-2 de 6,330 frente a 6,751 del BF16. La relevancia practica es clara: permite servir un MoE de 35B parametros totales con solo ~9,3-11,3 GiB de pesos en GPU, frente a los 65,45 GiB del modelo en BF16, lo que lo hace viable en hardware consumer de gama alta.

El modelo se distribuye en tres ramas de cuantizacion (1.76bpw, 2.05bpw y 2.25bpw), cada una en su propia rama del repositorio, y esta pensado para servirse nativamente en vLLM con el plugin de serving de CatTrellis. Incluye ademas un drafter MTP de decodificacion especulativa a 3 bits y una torre de vision cuantizada a 6 bits RTN, lo que apunta a un modelo base multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForConditionalGeneration) |
| Parametros totales | 35B (34,63B nominal; 33,62B en decoder) |
| Parametros activos | ~3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (evaluado al menos hasta 8k) |
| Tipos de cuantizacion | CatTrellis trellis a 1,76 / 2,05 / 2,25 bpw; torre de vision 6-bit RTN; drafter MTP 3-bit QAT |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (servido en vLLM con plugin) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture-of-experts con 35B parametros totales y aproximadamente 3B activos por token, lo que le confiere un coste de inferencia muy inferior al de un denso de su mismo tamano. La cuantizacion CatTrellis actua sobre este modelo mediante codigos trellis con asignacion de tasa de bits mixta guiada por sensibilidad: las capas o bloques mas sensibles reciben mas bits y los menos sensibles menos, optimizando la relacion tamano/fidelidad. La inicializacion se realiza con YAQA, un esquema block-LDLQ bilateral, seguido de reconstruccion por ventana deslizante y una fase final de destilacion KL extremo a extremo contra el modelo BF16.

Cada exportacion incluye un drafter MTP (multi-token prediction) cuantizado a 3 bits mediante QAT (Scheme-A), con 3 tokens de borrador y una longitud media de aceptacion greedy de 2,50 en vLLM sobre la variante de 2,05 bpw. Tambien incorpora una tabla de embeddings n-gram PLE de 20,48B parametros (~38,2 GiB en BF16) que se mantiene congelada y offloaded a CPU, no residiendo en GPU. La verificacion nativa en vLLM contra la referencia BF16 desquantizada se realizo sobre 6.132 posiciones reservadas sin fallos, con kl_top20 entre 0,0123 y 0,0146 y top1_agree entre 95,92% y 96,33%.

## Capacidades

- Generacion de texto y razonamiento: el modelo base Qwen4-35B-A3B soporta tareas de razonamiento general y multistep, con evaluacion especifica en el conjunto "Reason" reportada por el autor.
- Codigo y matematicas: capacidades heredadas del modelo base, no verificadas de forma independiente en esta cuantizacion.
- Vision: el export incluye una torre de vision cuantizada a 6 bits RTN, lo que indica soporte multimodal de entrada de imagen.
- Tool calling / function calling: no documentado explicitamente en la informacion disponible; depende del modelo base.
- Agentes y razonamiento multistep: soportado por la naturaleza del modelo base, sin garantias especificas documentadas en la model card de la cuantizacion.
- Decodificacion especulativa: drafter MTP integrado con 3 tokens de borrador, pensado para acelerar la generacion en vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no documentado en la informacion disponible.

## Casos de uso

- Despliegue de un MoE de 35B en GPU consumer: gracias a los ~9,3-11,3 GiB de pesos en GPU, el modelo puede servirse en tarjetas de 16-24 GB de VRAM, algo inviable con el BF16 de 65,45 GiB. Adecuado para laboratorios y desarrolladores con hardware limitado.
- Servicio de inferencia de bajo coste: la combinacion de solo ~3B parametros activos por token y cuantizacion a 2 bpw reduce drasticamente el coste por token en produccion, apropiado para APIs internas de generacion de texto.
- Razonamiento asistido con contexto largo: la evaluacion a 8k tokens con KL de 0,3313 y top-1 de 85,27% en la variante de 2,25 bpw sugiere uso en tareas de resumen y analisis de documentos largos, siempre que el contexto real del modelo base lo permita.
- Procesamiento multimodal de documentos: la torre de vision a 6 bits permite tareas de comprension de imagen y OCR ligero en el mismo endpoint, util para digitalizacion y extraccion de datos.
- Aceleracion con decodificacion especulativa: el drafter MTP integrado hace que el modelo sea adecuado para entornos interactivos donde la latencia importa, como asistentes de chat o autocompletado.
- Investigacion en cuantizacion extrema: el modelo sirve como referencia reproducible para estudiar el impacto de tecnicas trellis y destilacion KL en modelos MoE, con metricas de fidelidad publicadas por el autor.
- Fine-tuning sobre modelo cuantizado: aunque no esta documentado, la licencia Apache 2.0 permite adaptaciones; conviene validar la calidad tras el ajuste dado el bajo bpw.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (fidelidad frente al BF16 y perplejidad):

| Metrica | 1.76bpw | 2.05bpw | 2.25bpw | BF16 |
|---|---:|---:|---:|---:|
| bpw nominal (34,63B) | 1,760 | 2,049 | 2,249 | 16 |
| bpw decoder (33,62B) | 1,709 | 2,008 | 2,198 | 16 |
| Tamano total ficheros (GiB) | 47,51 | 48,67 | 49,48 | 65,45 (solo GPU) |
| KL held-out | 0,2912 | 0,2476 | 0,2297 | 0 |
| Top-1 held-out | 81,97% | 84,00% | 85,03% | 100% |
| C4 KL / Top-1 | 0,1928 / 80,86% | 0,1434 / 83,43% | 0,1225 / 84,75% | - |
| Reason KL / Top-1 | 0,3097 / 82,53% | 0,2730 / 84,08% | 0,2518 / 85,22% | - |
| Long (8k) KL / Top-1 | 0,3851 / 82,95% | 0,3454 / 84,55% | 0,3313 / 85,27% | - |
| WikiText-2 PPL | 6,630 | 6,330 | 6,237 | 6,751 |

Verificacion nativa en vLLM (6.132 posiciones reservadas, 0 fallos):

| Metrica | 1.76bpw | 2.05bpw | 2.25bpw |
|---|---:|---:|---:|
| kl_top20 | 0,0123 | 0,0131 | 0,0146 |
| top1_agree | 96,33% | 96,22% | 95,92% |
| mean_abs_dlogp_top1 | 0,0474 | 0,0489 | 0,0515 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para pesos en GPU: ~9,3 GiB (1.76bpw) a ~11,3 GiB (2.25bpw), frente a 65,45 GiB en BF16.
- Nota importante: el tamano total de ficheros (47-49 GiB) incluye la tabla PLE de 20,48B parametros offloaded a CPU (~38,2 GiB); es necesario disponer de RAM suficiente para alojarla.
- GPU consumer: cabe en tarjetas de 16 GB (RTX 4060 Ti 16GB, RTX 4070 Ti Super) y de 24 GB (RTX 4090, RTX 3090) con margen para KV cache y activaciones.
- GPU profesional: A100 40/80 GB, H100, L40S y similares, con amplio margen para lotes grandes y contexto extendido.
- Despliegue: vLLM es el unico runtime soportado nativamente segun la model card, requiriendo una build con soporte `Qwen4MoeForConditionalGeneration` (p. ej. `vllm/vllm-openai:qwen4`) y el plugin de serving CatTrellis. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma absoluta; el autor reporta una longitud media de aceptacion greedy de 2,50 con el drafter MTP a 3 tokens sobre la variante de 2,05 bpw en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B | ~3B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-CatTrellis 2.05bpw | 35B | ~3B | no disponible | 2,05 bpw trellis | Apache 2.0 | Hugging Face (rama) |
| Qwen4-35B-A3B-CatTrellis 2.25bpw | 35B | ~3B | no disponible | 2,25 bpw trellis | Apache 2.0 | Hugging Face (rama) |
| Otras cuantizaciones del modelo base (GGUF, AWQ, GPTQ) | 35B | ~3B | no disponible | 4-8 bits tipico | Apache 2.0 | no disponible en la informacion |

La comparativa con alternativas de cuantizacion de otros autores no esta disponible en la informacion proporcionada. Frente al modelo base BF16, CatTrellis reduce el espacio en GPU de 65,45 GiB a ~9,3-11,3 GiB con una perdida de top-1 del 15-18% en posiciones reservadas, un compromiso favorable para despliegues con VRAM limitada.

## Limitaciones y advertencias

- Perdida de fidelidad no trivial: incluso en la variante de 2,25 bpw, el top-1 held-out es del 85,03%, lo que implica divergencias respecto al BF16 en aproximadamente 1 de cada 7 tokens; no recomendable para tareas donde la exactitud sea critica sin validacion adicional.
- Degradacion en contexto largo: el KL en 8k sube a 0,3313-0,3851, superior al de C4, lo que sugiere mayor deriva en generaciones largas.
- Dependencia estricta de vLLM: requiere build especifica y plugin CatTrellis; no hay soporte documentado para otros runtimes, lo que limita la portabilidad.
- Tabla PLE offloaded a CPU: el despliegue necesita RAM adicional (~38,2 GiB) para los embeddings n-gram, lo que puede ser un cuello de botella en entornos con poca memoria.
- Idiomas: no se especifican los idiomas soportados en la informacion disponible; heredados del modelo base sin verificacion independiente.
- Riesgo de alucinacion: no cuantificado en la model card; al ser una cuantizacion agresiva, el riesgo puede aumentar respecto al BF16.
- Uso comercial: permitido por la licencia Apache 2.0, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B, que pueden imponer condiciones adicionales.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria independiente; tratar como experimental.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K) que permitan comparar calidad aguas abajo.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis
- Rama 2.25bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/2.25bpw
- Rama 2.05bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/2.05bpw
- Rama 1.76bpw: https://huggingface.co/casperhansen/Qwen4-35B-A3B-CatTrellis/tree/1.76bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio CatTrellis: https://github.com/casper-hansen/CatTrellis
- Documentacion de vLLM: https://docs.vllm.ai
