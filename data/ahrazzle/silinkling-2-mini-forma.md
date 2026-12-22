# ahrazzle/SilInkling-2-Mini-FormA

## Resumen

SilInkling-2-Mini-FormA es una version cuantizada y refinada del modelo thinkingmachines/Inkling-2-Mini, publicado por ahrazzle (Moissanite Labs / Foundation-0) bajo licencia Apache 2.0 heredada. Se trata de un modelo de lenguaje tipo Mixture of Experts (MoE) con un nucleo recursivo ("looped core"): 24 capas fisicas en las que las capas 6 a 17 se ejecutan tres veces, comportandose como 48 capas logicas, con 128 expertos enrutados por capa y top-8 activos por token. El modelo base tiene 26,39B parametros totales y 5,35B activos con K=3.

La propuesta principal es comprimir ese modelo hasta un peso serializado de 14,22 GB (25,48B pesos cuantizados) para ejecutarlo en una GPU de consumo de 8 GiB (RTX 3080 Laptop) con 31 GiB de RAM de sistema, alcanzando 6,1063 GiB de VRAM pico asignada. La cuantizacion emplea una retícula A16 Block-H4 con codigo Extended Hamming [16, 11, 4] (SECDED), y el refinamiento se limita a 168 tensores BF16 del bucle mediante estrategia evolutiva sin retropropagacion.

Es relevante porque documenta de forma transparente un resultado de verificacion fallido: la release esta marcada como KILL_FALSIFIED con solo 1 de 4 suites de aceptacion superadas. Ademas, omite la torre de vision del modelo base, por lo que solo procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con nucleo recursivo (24 capas fisicas, capas 6-17 ejecutadas 3 veces = 48 capas logicas) |
| Parametros totales | 26,39B en el modelo base; 25.481.267.712 pesos cuantizados en esta release |
| Parametros activos | 5,35B con K=3 |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Retícula A_16 Block-H4 con Extended Hamming [16, 11, 4] (SECDED); objetivo 3,0 bpw en expertos de capas L0-L19 y 4,5 bpw en otras; 8-bit en tags; nucleo del bucle en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (heredada de thinkingmachines/Inkling-2-Mini) |
| Formato de pesos | safetensors (25 shards, 14.218.151.341 bytes, con tablas CSR dispersas) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y conserva su arquitectura MoE con 128 expertos por capa y top-8 enrutado por token. La innovacion estructural es el nucleo recursivo: las capas fisicas 6 a 17 se ejecutan tres veces, de modo que el modelo opera como si tuviera 48 capas con el coste de almacenar 24. Se anade "prefix hoisting": las primeras 6 capas se calculan una vez y se reutilizan, ya que no cambian entre pasadas.

La cuantizacion aplica una retícula A_16 Block-H4 con codigo Extended Hamming [16, 11, 4] que permite deteccion y correccion de errores (SECDED) sobre los pesos empaquetados; la release reporta 0 errores SECDED. Se implementa una cache de expertos HYST_2 con pool limitado por bytes y ponderacion por frecuencia de uso, con una tasa de acierto del 86,07% en servicio. El refinamiento se realiza exclusivamente sobre 168 tensores BF16 del bucle mediante estrategia evolutiva (zero-backprop), sin gradientes y sin modificar los pesos de los expertos enrutados (0 de 24,46B modificados). No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles con arquitectura MoE de gran escala comprimida para hardware de consumo.
- Razonamiento multi-paso mediante el nucleo recursivo de 3 pasadas (K=3), con comportamiento equivalente a 48 capas logicas.
- Ejecucion en GPU de 8 GiB con 31 GiB de RAM de sistema, gracias a la cuantizacion en retícula y la cache de expertos.
- Carga mediante transformers con from_pretrained y trust_remote_code=True.
- No soporta vision: la torre de vision del modelo base ha sido omitida en esta release.
- No se documenta soporte de tool calling, function calling ni modo thinking en la informacion disponible.
- Multilingue: solo ingles segun los metadatos.

## Casos de uso

- Inferencia local en portatil con GPU de 8 GiB: el modelo cabe en una RTX 3080 Laptop con 6,1063 GiB de VRAM pico asignada y 31 GiB de RAM de sistema, lo que permite ejecutar un MoE de 26,39B en un equipo de consumo sin servidor dedicado.
- Experimentacion con cuantizacion en retícula y correccion de errores: investigadores pueden evaluar el esquema A_16 Block-H4 con Extended Hamming [16, 11, 4] y la cache HYST_2 sobre un modelo real, comparando tasas de acierto (86,07%) y errores SECDED (0).
- Estudio de refinamiento sin retropropagacion: los 168 tensores BF16 del bucle se ajustan con estrategia evolutiva, lo que sirve como caso practico para investigar zero-backprop en modelos MoE.
- Evaluacion de arquitecturas con nucleo recursivo: el modelo permite medir el efecto de ejecutar capas 6-17 tres veces frente a un modelo de 48 capas fisicas, con datos de NLL en tareas como Countdown (1,237713 frente a 1,262549 antes del refinamiento).
- Prototipado de pipelines de generacion de texto en ingles con transformers y trust_remote_code, integrable en entornos de investigacion que ya usan la libreria.
- Analisis de compromisos memoria-velocidad: con 3,608 tok/s y 11,668025 J/tok en K=3, sirve para estudiar el equilibrio entre compresion, latencia y consumo energetico en hardware de 80 W.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Countdown NLL (K=3) | 1,237713 (mejora desde 1,262549) |
| GSM8K NLL (K=3) | +0,008869 nats (empeora) |
| Contraction rho4 (K=4) | 0,676245 (umbral 0,618) |
| cos34 | 0,267666 (umbral 0,75) |
| Tasa de acierto de cache en servicio | 86,07% |
| Reduccion de "chatter" en cache | 48,88% (objetivo 60%) |
| VRAM pico asignada | 6,1063 GiB |
| VRAM reservada | 6,9629 GiB (limite 6,5 GiB) |
| Velocidad | 3,608 tok/s a K=3 |
| Consumo | 11,668025 J/tok (build previo al hardening) |
| Errores SECDED | 0 |
| Suites de aceptacion superadas | 1/4 (disposicion KILL_FALSIFIED) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible; los datos anteriores son metricas internas de verificacion con muestras pequenas (n=4 / n=2 Pass@1).

## Requisitos de hardware

- VRAM estimada: 6,1063 GiB pico asignada, 6,9629 GiB reservada; wire nominal de computo de 10,0202 GiB (10,8829 GiB en texto).
- GPU recomendada segun el autor: una NVIDIA RTX 3080 Laptop (clase 80 W) de 8 GiB.
- RAM de sistema: 31 GiB.
- Cabe en GPU de consumo de 8 GiB; no se documenta compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: transformers con from_pretrained y trust_remote_code=True; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 3,608 tok/s a K=3; consumo de 11,668025 J/tok en el build previo al hardening.
- Almacenamiento: repositorio de 14,2 GB con 25 shards safetensors.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SilInkling-2-Mini-FormA | 26,39B totales / 5,35B activos (K=3); 25,48B cuantizados | no disponible | Apache 2.0 | Hugging Face (ahrazzle) |
| thinkingmachines/Inkling-2-Mini (base) | 26,39B totales / 5,35B activos | no disponible | Apache 2.0 | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-A16-BlockH4-ZeroBackpropES-mlabs | no disponible | no disponible | Apache 2.0 (heredada) | Hugging Face (ahrazzle) |

No se dispone de datos de benchmarks comparativos frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- La release esta marcada como KILL_FALSIFIED con solo 1 de 4 suites de aceptacion superadas: la VRAM reservada (6,9629 GiB) supera el limite de 6,5 GiB, la reduccion de chatter (48,88%) no alcanza el 60% objetivo, la contraccion K=4 (rho4 = 0,676245) y cos34 (0,267666) incumplen umbrales, y el NLL de GSM8K empeora +0,008869 nats.
- Las metricas de verificacion se basan en muestras muy pequenas (n=4 / n=2 Pass@1), por lo que su significacion estadistica es limitada.
- Solo soporta ingles; no hay datos de rendimiento en otros idiomas.
- No incluye torre de vision: no acepta entrada de imagenes.
- Longitud de contexto no disponible, lo que impide evaluar su idoneidad para tareas de contexto largo.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo refinado con estrategia evolutiva sobre 168 tensores, el impacto en la fidelidad factual no esta documentado.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar los terminos del LICENSE enlazado antes de uso comercial.
- Requiere trust_remote_code=True, lo que implica ejecutar codigo personalizado del repositorio.
- El rendimiento de 3,608 tok/s es bajo para aplicaciones interactivas en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SilInkling-2-Mini-FormA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia: https://huggingface.co/thinkingmachines/Inkling-2-Mini/blob/main/LICENSE
- Repositorio GitHub (Moissanite-Labs/quant): https://github.com/Moissanite-Labs/quant
- Coleccion de LLMs cuantizados: https://huggingface.co/collections/ahrazzle/best-in-class-standard-stack-6b060e6988afd65942cd7768
- Release relacionada: https://huggingface.co/ahrazzle/Inkling-2-Mini-A16-BlockH4-ZeroBackpropES-mlabs
