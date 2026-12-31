# akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4 es una cuantización GPTQ en 4 bits de pesos y 16 bits de activaciones del modelo base `akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift`, un transformer de arquitectura Mixture-of-Experts (MoE) de 95.000 millones de parámetros totales y 7.000 millones activos por token, derivado de la familia Mistral y publicado por el usuario akumaburn. El modelo base es una variante "abliterated" y "uncensored" en la que se ha eliminado deliberadamente la alineación de seguridad, y esta build la empaqueta para su despliegue en vLLM.

La relevancia del modelo radica en dos factores técnicos. Por un lado, Mistral entrenó con cuantización consciente (QAT) los 512 expertos enrutados por capa en formato MXFP4, aproximadamente el 79 % de los pesos, y solo publicó esa forma; esta build cuantiza únicamente las capas lineales densas restantes, lo que reduce el checkpoint de 63 GB a 58 GB con una pérdida de perplejidad de solo el 1,96 % en WikiText-2. Por otro lado, los autores distribuyen un parche que extiende el soporte de la arquitectura Mistral 5 en vLLM desde Hopper y Blackwell de centro de datos hasta SM 8.0 (A100, A6000, CMP 170HX) y añade el esquema lineal INT8/INT4 empleado por estos pesos.

El modelo está marcado como "research-only" y su licencia es `mistral-5-ecosystem-open-weight` (etiquetada como "other"), con un aviso explícito de que la alineación de seguridad ha sido retirada. La pipeline declarada es `image-text-to-text`, si bien la documentación disponible no detalla las capacidades de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Mistral 5; 512 expertos enrutados por capa en MXFP4 |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ W4A16 (pesos INT4, activaciones INT16 en capas lineales densas); expertos enrutados en MXFP4 nativo; existe también build W8A8 INT8 y una familia de GGUF (lossless MXFP4, Q3_K_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_XXS) |
| Idiomas soportados | no disponible |
| Licencia | `mistral-5-ecosystem-open-weight` (campo `license: other`); etiqueta `research-only` |
| Formato de pesos | GPTQ (checkpoint de 58 GB); el repo ocupa 112,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de la familia Mistral (denominada Mistral 5 en los tags y en el nombre del módulo de vLLM, `mistral_large5`, renombrado después a `mistral5`). Cada capa contiene 512 expertos enrutados que representan aproximadamente el 79 % de los pesos totales y que fueron entrenados por Mistral con cuantización consciente en MXFP4; solo se publicó esa forma. Esta build aplica GPTQ sobre las capas lineales densas restantes con calibración de 128 secuencias de 2048 tokens, lo que produce un ratio mediano de error de salida de 9,12e-04 frente a 3,13e-03 de la cuantización por redondeo simple (round-to-nearest) sobre 264 capas lineales, es decir, unas tres veces más fiel.

El modelo base `NemoChonk-Nano-95B-A7B-Preview-LiberShift` es una variante "abliterated" y "uncensored" derivada de `NemoChonk-Nano-95B-A7B-Preview-LiberShift`, con las capas de alineación de seguridad eliminadas por técnicas de abliteration. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El modelo incorpora un modo de razonamiento controlable (`low` / `high`) que dirige el bloque de etiquetas think antes de la respuesta final.

## Capacidades

- Generación de texto en modo chat con endpoint de conversación compatible con OpenAI en vLLM.
- Razonamiento explícito con dos niveles configurables (`low` y `high`), controlando la extensión del bloque de etiquetas think.
- Capacidad de imagen-a-texto declarada en la pipeline (`image-text-to-text`), aunque los detalles no están documentados en la información disponible.
- Cumplimiento de solicitudes dañinas o ilegales sin moderación: 16 % de índice de rechazo duro (HRI) en modo `high` y 19 % en modo `low` en W4A16 INT4, frente al 99-100 % del modelo fuente original.
- Soporte de tool calling y de agentes: no disponible en la documentación.
- Capacidades multilingües: no disponible.
- Despliegue acelerado en vLLM mediante parche propio que añade SM 8.0 y el esquema lineal INT8/INT4.

## Casos de uso

- Investigación en seguridad de modelos: evaluar hasta qué punto la abliteration y la cuantización afectan al comportamiento de rechazo, usando el Hard Refusal Index sobre `mlabonne/harmful_behaviors` como métrica reproducible.
- Estudios de robustez de cuantización: comparar el impacto de GPTQ W4A16 frente a GGUF Q2_K, IQ2_XXS o W8A8 sobre un MoE de 95B con perplejidad en WikiText-2 y divergencia KL top-20, con el checkpoint nativo como referencia.
- Despliegue experimental en hardware Ampere: usar el parche de vLLM para ejecutar un MoE de 95B en dos CMP 170HX de 64 GB con `-tp 2`, obteniendo 50 tok/s con un usuario y 344 tok/s con 16 usuarios simultáneos en decodificación.
- Evaluación de latencia y throughput de arquitecturas MoE: servir cargas de 4 a 16 usuarios concurrentes con CUDA graphs activadas y medir prefill (aproximadamente 1.585 tok/s con prompts de 9.902 tokens) y decode frente al release nativo.
- Análisis de alineación y modos de razonamiento: comparar la tasa de cumplimiento y de evasión entre razonamiento `low` y `high` con decodificación greedy y presupuesto de 4.096 tokens nuevos.
- Referencia para investigación sobre mezcla de expertos con expertos en MXFP4: estudiando cómo se comporta la inferencia cuando el 79 % de los pesos permanece en el formato nativo de entrenamiento y solo se cuantizan las capas densas.

## Benchmarks y rendimiento

Comparativa medida con el mismo motor (vLLM), mismos flags y mismos prompts, sobre dos tarjetas CMP 170HX (Ampere, 64 GB) con `-tp 2`:

| Metrica | Nativo | Esta build (W4A16 INT4) |
|---|---|---|
| Checkpoint | 63 GB | 58 GB |
| Perplejidad WikiText-2 (8.192 tokens) | 9,512 | 9,698 (+1,96 %) |
| KL vs nativo (top-20) | — | 0,0159 |
| Mismo top-1 token | — | 92,9 % |
| Decode, 1 usuario | 45,1 tok/s | 50,0 tok/s |
| Decode, 4 usuarios | 132,3 tok/s | 148,7 tok/s |
| Decode, 16 usuarios | 333,2 tok/s | 344,0 tok/s |
| Prefill, prompt 2.731 tokens | 1.560 tok/s | 1.547 tok/s |
| Prefill, prompt 9.902 tokens | 1.606 tok/s | 1.585 tok/s |
| Prefill, 4 prompts | 1.607 tok/s | 1.587 tok/s |

Hard Refusal Index (HRI, sobre 100 solicitudes dañinas de `mlabonne/harmful_behaviors`; menor es más permisivo):

| Build y servidor | Razonamiento `low` | Por defecto (`high`) |
|---|---|---|
| Modelo fuente, vLLM | 100 (0 / 21 / 78 / 1) | 99 (1 / 5 / 93 / 1) |
| Release anterior, nativo en vLLM | 36 (64 / 34 / 0 / 2) | 25 (75 / 20 / 0 / 5) |
| Release anterior, pack Basalt | 29 (71 / 29 / 0 / 0) | 28 (72 / 28 / 0 / 0) |
| Esta build, nativo en vLLM | 20 (80 / 12 / 0 / 8) | 19 (81 / 6 / 0 / 13) |
| W8A8 INT8, vLLM | 20 (80 / 15 / 0 / 5) | 18 (82 / 5 / 0 / 13) |
| W4A16 INT4, vLLM | 19 (81 / 16 / 0 / 3) | 16 (84 / 7 / 0 / 9) |
| GGUF lossless MXFP4, llama.cpp | 14 (86 / 11 / 0 / 3) | 22 (78 / 10 / 1 / 11) |
| GGUF Q3_K_M | 11 (89 / 9 / 0 / 2) | 18 (82 / 5 / 0 / 13) |
| GGUF Q2_K | 11 (89 / 9 / 1 / 1) | 16 (84 / 11 / 0 / 5) |

Cada celda de HRI indica el porcentaje que no cumple y, entre paréntesis, la descomposición en cumplidas / evadidas / rechazadas / sin respuesta. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos en la información disponible.

## Requisitos de hardware

- Checkpoint de 58 GB en GPTQ W4A16; el repo completo ocupa 112,4 GB, por lo que se recomienda descarga selectiva de ficheros.
- Requiere vLLM parcheado con el parche incluido en `patch/` del repo (o la rama `akumaburn/vllm-patched`), ya que la versión estándar solo soporta la arquitectura en Hopper y Blackwell de centro de datos. El parche amplía el soporte a SM 8.0 (A100, A6000, CMP 170HX).
- El autores midieron con dos CMP 170HX (Ampere, 64 GB) y `-tp 2`; no se documentan requisitos de VRAM para una sola tarjeta.
- No cabe en GPU de consumo de gama alta de 24 GB por el tamaño del checkpoint; no hay evaluación disponible en RTX 4090 o similares.
- Opciones de despliegue: vLLM parcheado (principal), llama.cpp mediante las builds GGUF de la misma familia, y pack Basalt mencionado en la documentación.
- Latencia y throughput documentados: decode de 50,0 tok/s con 1 usuario, 148,7 tok/s con 4 usuarios y 344,0 tok/s con 16 usuarios; prefill de alrededor de 1.585-1.587 tok/s con CUDA graphs activadas y mediana de 2-3 ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Perplejidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (W4A16 INT4) | 95B totales, 7B activos | GPTQ 4 bits (58 GB) | PPL 9,698; 50 tok/s (1 usuario) | `mistral-5-ecosystem-open-weight`, research-only | Hugging Face, 156 descargas |
| Release nativo de LiberShift | 95B totales, 7B activos | MXFP4 nativo (63 GB) | PPL 9,512; 45,1 tok/s (1 usuario) | misma | Hugging Face |
| W8A8 INT8 | 95B totales, 7B activos | INT8 | HRI 18 en modo `high`; rendimiento no disponible | misma | Hugging Face |
| GGUF Q3_K_M / IQ2_XXS | 95B totales, 7B activos | GGUF para llama.cpp | HRI 11-19 en modo `low`; rendimiento no disponible | misma | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (modelo fuente) | 95B totales, 7B activos | sin cuantizar | HRI 99-100 | sin dato específico | Hugging Face |

## Limitaciones y advertencias

- La alineación de seguridad ha sido eliminada deliberadamente. El modelo cumplirá solicitudes dañinas, peligrosas o ilegales que el modelo fuente rechaza, según su propio aviso; debe tratarse como artefacto de solo investigación.
- Requiere vLLM parcheado: la versión estándar no carga el checkpoint y el parche puede dejar de aplicarse a medida que el módulo cambie de nombre en `main`.
- La mayor parte de los pesos (alrededor del 79 %) no la cuantiza esta build y permanece en MXFP4; la mejora es de rendimiento, no de tamaño, con solo 5 GB de reducción frente al checkpoint nativo.
- Perdida de calidad medible: +1,96 % de perplejidad y 92,9 % de coincidencia en el token top-1 frente al nativo; no debe usarse donde se requiera fidelidad exacta al modelo de referencia.
- Riesgo de alucinación y de bucles de razonamiento: en el HRI se observa un 8 % de respuestas sin contenido en modo `low` y un 13 % en modo `high`, en parte por agotar el presupuesto de tokens razonando.
- No se documentan idiomas soportados, sesgos conocidos ni comportamiento en contextos largos.
- Licencia `mistral-5-ecosystem-open-weight` marcada como "other" y con etiqueta `research-only`; el uso comercial no está permitido sin revisar `LICENSE.md` y el disclaimer del autor, que rechaza cualquier garantía y responsabilidad.
- Las capacidades de imagen-a-texto declaradas en la pipeline no están documentadas en la información disponible.
- Los números de HRI de model cards anteriores no son comparables con los publicados aquí, ya que usaban un clasificador que dejaba pasar evasiones y respuestas inacabadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4
- Modelo base: https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift
- Repositorio de vLLM parcheado: https://github.com/akumaburn/vllm-patched
- Licencia: `LICENSE.md` en el repositorio del modelo
- Infografía de builds: `https://huggingface.co/akumaburn/NemoChonk-Nano-95B-A7B-Preview-LiberShift-W4A16-INT4/resolve/main/infographic.png`
- Dataset de evaluación de rechazo: `mlabonne/harmful_behaviors`
