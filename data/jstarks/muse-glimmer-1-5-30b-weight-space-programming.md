# jstarks/Muse-Glimmer-1.5-30B-Weight-Space-Programming

## Resumen

Muse-Glimmer-1.5-30B-Weight-Space-Programming es una colección de adaptadores LoRA en formato GGUF publicada por el usuario jstarks sobre el modelo base AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF. El proyecto aplica una técnica denominada Weight-Space Programming (WSP v4), descrita por el autor como de forma cerrada, sin entrenamiento por gradiente y sin recuantización, que modifica directamente el espacio de pesos del modelo base mediante un proyector Woodbury de espacio nulo estricto en dos etapas.

El problema concreto que aborda es el de los bucles de razonamiento «to=self» que el modelo base presenta al generar cadenas de pensamiento, así como la calibración del uso de herramientas. Según los datos de la model card, el adaptador por defecto reduce esos bucles abiertos un 64,2 % (de 106/393 a 38/393 tareas) y eleva la media combinada de 9 benchmarks de EvalScope de 62,42 % a 73,17 %, con una mejora especialmente marcada en el conjunto fuera de distribución (+23,34 puntos).

El repositorio ocupa 11,4 GB e incluye tres artefactos: un GGUF completo con los pesos ya horneados (10,57 GB), un LoRA FP32 de 26,01 MB para aplicar sobre el GGUF base y un LoRA variante orientado a BFCL v3 de 26,20 MB. La fecha de creación es el 25 de diciembre de 2026 y acumula 449 descargas y 0 «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del modelo base; detalles de capas no disponibles en la informacion proporcionada) |
| Parametros totales | 30B nominales segun el nombre del modelo; el recuento de parametros no esta verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Base: IQ3_S (fichero de 9,92 GB). Tensores modificados del GGUF horneado: Q8_0. Adaptadores LoRA: FP32 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); adaptadores LoRA en GGUF compatibles con `--lora-scaled` |

## Arquitectura y entrenamiento

El proyecto no entrena un modelo nuevo, sino que interviene sobre los pesos de un modelo base ya cuantizado. La técnica WSP v4 descrita en la model card consiste en un proyector de espacio nulo estricto basado en la identidad de Woodbury en dos etapas, con una fuga exacta inferior a 2e-15 en precisión FP64 sobre los estados preservados. No hay entrenamiento por gradiente ni recuantización del modelo original: los adaptadores LoRA se emiten en FP32 con 14 tensores (variante por defecto) o 21 tensores (variante BFCL) y se aplican con `--lora-scaled` de llama.cpp, con precompensación `sqrt(r_tensor / global_alpha)` bajo `adapter.lora.alpha = 16.0`.

El GGUF horneado conserva byte a byte más de 600 tensores sin tocar del fichero `Muse-Glimmer-1.5-30B-Uncensored-RCO-10650M-IQ3_S_RCO.gguf` y solo modifica 14 tensores: `output.weight` en 54 de sus 202.048 filas y las 13 capas `blk.19..43.attn_output.weight`. Esos 14 tensores se elevan a Q8_0 con coseno de similitud de 0,999993 en `output.weight` y entre 0,99977 y 0,99998 en las capas `attn_output`. Las escalas horneadas son (S1, S2, S3, S4) = (1,5, 0,0, 0,0, 2,8) en la variante por defecto y en la horneada, y (1,5, 0,0, 0,4, 2,8) en la variante BFCL. No se dispone de datos sobre el corpus de entrenamiento original del modelo base, su composición ni si se aplicó RLHF o DPO.

## Capacidades

- Razonamiento con modo de pensamiento (etiquetas think), objeto explícito de la corrección de bucles «to=self».
- Generación de código, evaluada con HumanEval+ (93,33 % en la variante WSP v4, idéntico al base).
- Matemáticas: GSM8K (93,33 %) y MATH-500 (89,33 %, con desglose por nivel L1 96,7 %, L2 100 %, L3 96,7 %, L4 90,0 %, L5 63,3 %).
- Razonamiento de nivel avanzado: AIME 2025 (50,00 % frente a 40,00 % del base, con `r=1`).
- Seguimiento de instrucciones: IFEval estricto 86,67 % (91,11 % a nivel de instrucción) e IFBench fuera de distribución 56,67 % (2,83x el base).
- Uso de herramientas y function calling: evaluación BFCL v3 (73,08 % en la variante por defecto; 76,92 % recuperado con la variante `s3_bfcl`).
- Razonamiento multietapa sobre narrativas: MuSR, con mejora de 3,33 % a 26,67 %.
- Conversacional: el tag `conversational` aparece en los metadatos, aunque no se detalla el formato de plantilla de chat.
- Capacidades multimodales (visión, audio) y multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de un asistente de razonamiento en llama.cpp sin reentrenamiento: el GGUF horneado de 10,57 GB funciona como fichero único, sin necesidad de pasar `--lora`, y elimina los bucles abiertos de pensamiento en IFEval (0/30 frente a 9/30 del base), lo que evita generaciones que agotan el presupuesto de tokens.
- Generación de código asistida con verificación: con HumanEval+ en 93,33 % y MATH-500 en 89,33 %, el modelo sirve para tareas de programación con razonamiento matemático intermedio en entornos de desarrollo integrados que consuman GGUF vía servidor local de llama.cpp.
- Orquestación de agentes con llamada a herramientas: la variante `wsp_v4_s3_bfcl_variant.gguf` recupera el 100 % del BFCL v3 del base (76,92 %) reduciendo un 8,0 % los tokens generados, lo que la hace adecuada para pipelines de agentes con coste por token sensible.
- Procesamiento de matemáticas de nivel competitivo: AIME 2025 sube de 40 % a 50 % y MATH-500 de 80,67 % a 89,33 %, útil en herramientas de resolución de problemas paso a paso con presupuesto de 2048 tokens.
- Evaluación comparativa de técnicas de intervención en pesos: el repositorio publica métricas de EvalScope sobre 393 tareas con `err=0`, por lo que sirve como referencia reproducible para investigadores que estudien edición de pesos, LoRA en espacio nulo o mitigación de bucles degenerativos.
- Reducción de coste de inferencia en producción: las mejoras de latencia publicadas en OOD (IFBench de 46 min 09 s a 19 min 43 s, 2,34x más rápido) y la reducción del 55,4 % de tokens medios en IFEval indican un ahorro directo en despliegues con ventana de 2048 tokens.
- Clasificación y respuesta a preguntas académicas: MMLU-Redux sube de 84,21 % a 89,47 % con un 26,6 % menos de tokens, aplicable a asistentes de estudio o sistemas de respuesta documental.

## Benchmarks y rendimiento

Todos los datos provienen de EvalScope con `temperature=0.0` y `max_tokens=2048`, según la model card.

| Grupo | Benchmark | Tareas | Base | WSP v4 | Delta | Bucles abiertos (Base -> v4) |
|---|---|---|---|---|---|---|
| In-suite | bfcl_v3 | 26 | 76,92 % | 73,08 % | -3,84 pts | 0/26 -> 0/26 |
| In-suite | ifeval (strict) | 30 | 66,67 % | 86,67 % | +20,00 pts | 9/30 -> 0/30 |
| In-suite | humaneval_plus | 30 | 93,33 % | 93,33 % | 0,00 pts | 2/30 -> 1/30 |
| In-suite | gsm8k | 30 | 96,67 % | 93,33 % | -3,34 pts | 0/30 -> 0/30 |
| In-suite | mmlu_redux | 57 | 84,21 % | 89,47 % | +5,26 pts | 8/57 -> 2/57 |
| In-suite | math_500 | 150 | 80,67 % | 89,33 % | +8,66 pts | 29/150 -> 13/150 |
| OOD | ifbench | 30 | 20,00 % | 56,67 % | +36,67 pts | 24/30 -> 1/30 |
| OOD | musr | 30 | 3,33 % | 26,67 % | +23,34 pts | 29/30 -> 17/30 |
| OOD | aime25 | 10 | 40,00 % | 50,00 % | +10,00 pts | 5/10 -> 4/10 |

Resumen agregado:

| Suite | Tareas | Base | WSP v4 | Ganancia | Retencion |
|---|---|---|---|---|---|
| In-suite (6 benchmarks) | 323 | 83,08 % | 87,54 % | +4,46 pts | 105,4 % |
| OOD (3 benchmarks) | 70 | 21,11 % | 44,45 % | +23,34 pts | 210,6 % |
| Combinado (9 benchmarks) | 393 | 62,42 % | 73,17 % | +10,75 pts | 117,2 % |

La variante horneada reporta 90,00 % en IFEval strict (93,33 % a nivel de instrucción) y 0/30 bucles abiertos, mientras que la variante `s3_bfcl` recupera 76,92 % en BFCL v3 y 90,00 % en IFEval loose. No hay comparación publicada con modelos externos de terceros en la información proporcionada.

## Requisitos de hardware

- El GGUF horneado declara 10.869 MiB de VRAM pico con `-ngl 46`, es decir, unos 10,6 GiB, por lo que requiere una GPU de 12 GB o superior para descargar todas las capas.
- El GGUF base IQ3_S ocupa 9,92 GB y el adaptador añade 26 MB; el horneado completo ocupa 10,57 GB en disco.
- GPUs recomendadas: no se especifican modelos concretos en la información. Por tamaño de pesos, encajan tarjetas de 12-16 GB (RTX 4070 Ti Super, RTX 4080, RTX 4090 si se busca margen) y, con holgura, A100 o H100. No cabe en GPUs consumer de 8 GB si se descargan todas las capas.
- Opciones de despliegue: llama.cpp (soporte nativo de `--lora-scaled`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, Ollama ni TGI en la información proporcionada.
- Latencia y throughput: la model card reporta tiempos de pared en OOD (IFBench de 46 min 09 s a 19 min 43 s, MuSR de 49 min 06 s a 43 min 31 s, AIME 2025 de 14 min 21 s a 13 min 12 s). No hay cifras de tokens por segundo ni de latencia por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento EvalScope | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-WSP v4 (base) | 30B nominales, sin verificar | no disponible | 62,42 % combinado (393 tareas) | no disponible | GGUF con 449 descargas |
| Muse-Glimmer-1.5-30B-WSP v4 (adaptador por defecto) | Igual que el base | no disponible | 73,17 % combinado (393 tareas) | no disponible | LoRA GGUF de 26,01 MB |
| Muse-Glimmer-1.5-30B WSP v3 | Igual que el base | no disponible | 90,00 % IFEval strict, 76,92 % BFCL | no disponible | Referenciado solo en tablas |
| Muse-Glimmer-1.5-30B WSP v2 | Igual que el base | no disponible | 80,00 % IFEval, 73,08 % BFCL | no disponible | Referenciado solo en tablas |

No se dispone de datos sobre modelos externos comparables en la información proporcionada. Los anteriores valores de WSP v2 y v3 aparecen en la tabla de desglose de la model card, pero no se detallan los ficheros publicados de esas versiones.

## Limitaciones y advertencias

- Licencia no indicada. El repositorio no declara licencia, y el modelo base no incluye datos de licencia en los metadatos, por lo que el uso comercial debe verificarse antes de desplegar.
- El modelo base lleva la etiqueta «Uncensored», lo que implica que no se ha aplicado alineamiento de seguridad; no hay datos sobre filtros de contenido.
- Los resultados provienen de conjuntos limitados por muestra (`limit=30` o similar en la mayoría de benchmarks, `limit=10` en AIME 2025, `limit=1/subj` en MMLU-Redux), por lo que las cifras tienen una incertidumbre alta y no equivalen a medias completas.
- La ganancia en desempeño fuera de distribución se apoya en tres benchmarks de 10 a 30 tareas; la mejora de 8,00x en MuSR parte de un 3,33 %, magnitud muy baja.
- Ligera regresión en BFCL v3 en la variante por defecto (-3,84 pts) y en GSM8K (-3,34 pts), compensada parcialmente por la variante `s3_bfcl`.
- La técnica WSP modifica el espacio de pesos de forma quirúrgica; no se documenta el efecto sobre idiomas distintos del inglés, sobre contextos largos o sobre capacidades no evaluadas.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- No se especifica la plantilla de chat ni la versión mínima de llama.cpp necesaria para cargar los adaptadores.
- Riesgo de alucinación no cuantificado; el modelo conserva bucles abiertos de razonamiento en 38 de 393 tareas (9,7 %) pese a la corrección.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jstarks/Muse-Glimmer-1.5-30B-Weight-Space-Programming
- Modelo base: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Fichero base referenciado: `Muse-Glimmer-1.5-30B-Uncensored-RCO-10650M-IQ3_S_RCO.gguf` (9,92 GB)
- Fichero horneado incluido: `Muse-Glimmer-1.5-30B-Uncensored-IQ3_S_RCO-WSP-v4-Baked.gguf` (10,57 GB)
- Adaptador por defecto incluido: `wsp_v4_multisurface_optimal.gguf` (26,01 MB)
- Adaptador BFCL incluido: `wsp_v4_s3_bfcl_variant.gguf` (26,20 MB)
