# legaltextai/gemma4-26b-a4b-tax2026-champion-lora

## Resumen

`legaltextai/gemma4-26b-a4b-tax2026-champion-lora` es un adaptador LoRA de rango 224 entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos. Lo desarrolla el equipo `legaltextai` en el marco de la competicion White Circle Halo, y esta especializado en fiscalidad federal estadounidense del ejercicio 2026 (incluyendo las novedades de la ley OBBBA), el formulario 1040 y contabilidad bajo normas US GAAP.

El problema que aborda es la baja fiabilidad del modelo base en tareas fiscales y contables que requieren calculo aritmetico paso a paso, aplicacion correcta de esquemas contables (asientos de diario US GAAP) y citacion de fuentes normativas sin inventarlas. El adaptador eleva la precision de respuesta final del 47,4 % al 53,6 % en el conjunto estatico y reduce la tasa de alucinacion de citas del 10,26 % al 0,26 %, segun los datos publicados por el autor.

La relevancia actual radica en que demuestra una receta de post-entrenamiento reproducible (SFT, GRPO offline con verificadores deterministas y composicion algebraica exacta de LoRA) aplicada a un dominio regulado y de alto riesgo. El adaptador pesa aproximadamente 840 MB, se distribuye en formato safetensors compatible con PEFT y se sirve con vLLM 0.32.0 sobre una unica GPU H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma 4); adaptador LoRA de rango 224 |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | 4.000 millones (modelo base MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de servicio usa `max-model-len 8192`) |
| Tipos de cuantizacion | No disponible (el adaptador se publica en precision completa; el ejemplo de servicio usa `bfloat16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de licencia de Google para Gemma) |
| Formato de pesos | safetensors (adaptador PEFT LoRA, ~840 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo MoE con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador es un LoRA de rango exacto 224 (aproximadamente 840 MB) que, segun el autor, reproduce el merge secuencial denso con un error absoluto maximo de 1,16e-10, e incluye el tokenizer completo de Gemma 4 (262.000 tokens).

El entrenamiento consta de cinco etapas con el framework Halo 1.3.0. La etapa 1 es un SFT sobre 2.987 filas de "workpapers" aritmeticos paso a paso, 880 preguntas y respuestas fiscales de 2026 atribuidas a fuentes oficiales (irs.gov, LII, eCFR) y 157 filas de replay general. La etapa 2 aplica GRPO offline controlado, combinando un 70 % de recompensas de verificador deterministas con un 30 % de puntuacion de politicas de dominio (6 politicas activas de CPA, fiscalidad, GAAP y anti-repeticion), con una mejora medida de +0,034 en el conjunto estatico y +0,045 en el fresco. La etapa 3 encadena SFT y GRPO offline. La etapa 4 compone algebraicamente dos adaptadores (50 % etapa 2B y 50 % etapa 3, rango 192). La etapa 5 anade un SFT quirurgico sobre las cinco familias con mayor margen de mejora (2.400 filas disjuntas por semilla, rango 32) y lo compone con amortiguacion del 50 % sobre el adaptador de la etapa 4, dando lugar al checkpoint final de rango 224. No se detalla en la informacion disponible el volumen total de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento fiscal y contable en ingles, con enfasis en el ejercicio fiscal 2026 y las disposiciones de la ley OBBBA.
- Resolucion de problemas del formulario 1040 con calculo aritmetico paso a paso en formato de "workpaper".
- Aplicacion de asientos de diario bajo US GAAP (puntuacion JE de 0,9520 en el conjunto estatico).
- Citacion de fuentes normativas con tasa de alucinacion medida del 0,26 % en el conjunto estatico y del 1,54 % en el fresco.
- Cobertura de familias contables especificas: reconocimiento de ingresos ASC 606, contabilidad de arrendamientos ASC 842, conciliacion libro-fiscal ASC 740, beneficio por accion diluido ASC 260 y depreciacion MACRS.
- Formato de salida estructurado y consistente (puntuacion de formato del 99,0 % en el conjunto estatico).
- Capacidades generales del modelo base preservadas: la suite anti-olvido `general_check` se mantiene en 93,33 %, identica al modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales, de audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Preparacion asistida de declaraciones del formulario 1040: el adaptador genera workpapers aritmeticos paso a paso para lineas de ingresos, deducciones y creditos del ejercicio 2026, con formato de salida consistente (99,0 % de puntuacion de formato), lo que facilita la revision humana posterior.
- Conciliacion libro-fiscal (ASC 740): el modelo mejora de 0,475 a 0,840 en el conjunto fresco de esta familia, por lo que resulta adecuado para borradores de calculo de diferencias temporales y permanentes entre resultado contable y base fiscal.
- Registro de asientos contables bajo US GAAP: con una puntuacion JE de 0,9520, puede proponer asientos de diario para reconocimiento de ingresos (ASC 606) o arrendamientos (ASC 842) que un contador revisa y aprueba antes de contabilizar.
- Analisis de arrendamientos bajo ASC 842: la familia de arrendamientos pasa de 0,402 a 0,694 en el conjunto estatico, lo que lo hace util para clasificar arrendamientos operativos frente a financieros y calcular pasivos por derecho de uso.
- Calculo de depreciacion fiscal MACRS: con una puntuacion de 0,950 y 0 % de alucinaciones de citas, sirve para generar tablas de depreciacion por clase de activo y ejercicio.
- Auditoria de citas normativas: dado su 0,26 % de alucinacion de citas en el conjunto estatico, puede emplearse como primer filtro para verificar que una respuesta fiscal cita disposiciones reales, siempre con validacion humana contra las fuentes oficiales.
- Evaluacion comparativa de modelos fiscales: el repositorio incluye un entrypoint de evaluacion reproducible (`accounting_tax.hf_eval_entrypoint`) con 195 problemas retenidos y tres semillas, util para equipos que quieran medir su propio modelo frente a este checkpoint.

## Benchmarks y rendimiento

Resultados publicados por el autor, media mas menos desviacion tipica sobre tres semillas (42, 43, 44), temperatura 0,2, `max_tokens` 3072, en una GPU NVIDIA H200. Conjunto estatico: 130 problemas; conjunto fresco: 65 problemas.

| Modelo | Split | Recompensa compuesta | Precision final | Puntuacion JE US GAAP | Formato | Alucinacion de citas | General (n=15) |
|---|---|---|---|---|---|---|---|
| Base `gemma-4-26B-A4B-it` | estatico | 0,6301 ± 0,0117 | 47,4 % ± 1,8 % | 0,7776 ± 0,0073 | 96,5 % ± 1,8 % | 10,26 % ± 1,9 % | 93,33 % |
| `blend_50_50` (etapa 4, r=192) | estatico | 0,6885 ± 0,0130 | 52,6 % ± 1,6 % | 0,9083 ± 0,0144 | 95,9 % ± 1,9 % | 4,36 % ± 1,2 % | 93,33 % |
| `r2_champion` (etapa 5, r=256) | estatico | 0,6936 ± 0,0044 | 53,3 % ± 0,9 % | 0,9091 ± 0,0073 | 96,3 % ± 0,2 % | 5,64 % ± 1,6 % | 93,33 % |
| Champion (`hard5_damp50`, r=224) | estatico | 0,7025 ± 0,0059 | 53,6 % ± 0,4 % | 0,9520 ± 0,0153 | 99,0 % ± 1,2 % | 0,26 % ± 0,44 % | 93,33 % |
| Base `gemma-4-26B-A4B-it` | fresco | 0,6506 ± 0,0089 | 51,3 % ± 1,8 % | 0,7805 ± 0,0049 | 99,5 % ± 0,9 % | 10,26 % ± 3,9 % | no disponible |
| Champion (`hard5_damp50`, r=224) | fresco | 0,6985 ± 0,0099 | 53,9 % ± 1,5 % | 0,9409 ± 0,0188 | 98,2 % ± 1,6 % | 1,54 % ± 1,54 % | no disponible |

Mayores mejoras por familia (base a champion, tres semillas):

| Familia | Split | Base | Champion | Delta |
|---|---|---|---|---|
| `asc606_revrec` | estatico | 0,590 | 0,963 | +0,373 |
| `asc740_book_to_tax` | fresco | 0,475 | 0,840 | +0,365 |
| `asc740_book_to_tax` | estatico | 0,402 | 0,697 | +0,295 |
| `asc842_lease` | estatico | 0,402 | 0,694 | +0,292 |
| `asc260_diluted_eps` | estatico | 0,963 | 0,993 | +0,030 |
| `depreciation_macrs` | estatico | 0,919 | 0,950 | +0,031 |

Integridad de citas: 10 de 11 familias alcanzaron 0,0 % de alucinaciones en las tres semillas (formulario 1040 del 30,0 % al 0,0 %, comparacion de entidades del 26,7 % al 0,0 %, OBBBA 2026 del 15,0 % al 0,0 %). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 26.000 millones de parametros en `bfloat16` requiere del orden de 52 GB solo para pesos, mas cache KV y overhead; el adaptador anade unos 840 MB. En cuantizacion de 4 bits el modelo base quedaria en torno a 13-15 GB, aunque el autor no publica cuantizaciones del adaptador.
- GPU recomendadas: el autor evalua y sirve en una unica NVIDIA H200. Una A100 de 80 GB es suficiente por memoria; una A100 de 40 GB requeriria cuantizacion o tensor parallelism.
- GPU de consumo: en `bfloat16` no cabe en GPU de consumo de 24 GB (RTX 4090, 3090). Solo seria viable con cuantizacion del modelo base, opcion no documentada por el autor.
- Despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 256` y `--max-model-len 8192`, segun el ejemplo del autor. Otros motores (llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que la evaluacion completa de tres semillas sobre 195 problemas tarda aproximadamente 15 minutos en una H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `legaltextai/gemma4-26b-a4b-tax2026-champion-lora` | 26B totales / 4B activos (base) | no disponible | LoRA fiscal 2026 y US GAAP sobre Gemma 4 | Gemma | Hugging Face |
| `google/gemma-4-26B-A4B-it` | 26B totales / 4B activos | no disponible | Modelo base generalista | Gemma | Hugging Face |
| `Qwen/Qwen3-30B-A3B-Instruct-2507` | 30B totales / 3B activos | no disponible | Modelo generalista usado por el autor para generar datos fiscales | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros adaptadores fiscales de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Techo aritmetico en el formulario 1040: sin calculadora externa, el calculo mental de una sola pasada sobre lineas multiples tiene un limite que el autor reconoce explicitamente.
- Riesgo de alucinacion: aunque la tasa de citas inventadas baja al 0,26 % en el conjunto estatico, persiste un 1,54 % en el conjunto fresco; toda salida debe validarse contra fuentes oficiales.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otras lenguas.
- Dominio estrecho: especializado en fiscalidad federal estadounidense de 2026 y US GAAP; el rendimiento fuera de ese dominio no esta evaluado.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de licencia de Google para Gemma, que imponen restricciones y obligaciones de atribucion.
- Aviso legal: el propio autor declara que el modelo es un artefacto de investigacion y educacion y no constituye asesoramiento fiscal, legal o contable profesional.
- Dependencia del modelo base: requiere descargar `google/gemma-4-26B-A4B-it` ademas del adaptador, con el coste de almacenamiento y memoria asociado.
- Adopcion practica: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- Sin benchmarks estandar publicados (MMLU, HumanEval, GSM8K), lo que dificulta la comparacion con modelos generalistas.

## Enlaces

- Hugging Face: https://huggingface.co/legaltextai/gemma4-26b-a4b-tax2026-champion-lora
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset de SFT: https://huggingface.co/datasets/legaltextai/halo-tax2026-sft
- Demo interactiva y writeup: https://pixel-perfect-replay-55887.lovable.app/
- Modelo usado para generacion de datos fiscales: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
