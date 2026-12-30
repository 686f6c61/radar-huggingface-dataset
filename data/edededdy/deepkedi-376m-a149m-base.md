# edededdy/DeepKedi-376M-A149M-Base

## Resumen

DeepKedi-376M-A149M-Base es un modelo de lenguaje de tipo mezcla de expertos (MoE) entrenado desde cero por el desarrollador independiente edededdy, publicado bajo licencia Apache-2.0 en Hugging Face. Emplea una arquitectura inspirada en DeepSeek-V3 con atención multi-cabeza latente (MLA) y DeepSeekMoE, con 375,68 millones de parámetros totales y 149,19 millones activos por token (124,02 millones activos sin embeddings). Las dos primeras capas son densas y sustituyen al MoE en las capas L00–L01.

Se trata del punto final de datos de la fase de annealing del preset `deepkedi-404m-a149m-mla-moe`, entrenado sobre 25.000 millones de tokens únicos de fuentes abiertas (21.000 millones en la fase 1 con WSD de meseta constante y 4.000 millones en una fase 2 de enfriamiento lineal supervisado), sin épocas repetidas y aproximadamente 3,33× el presupuesto Chinchilla. El entrenamiento se realizó en GPUs de consumo y una sola GPU en RunPod Secure Cloud (L40S y RTX 4090) con un coste declarado de unos 113 dólares.

Es relevante ahora porque demuestra que un modelo tipo DeepSeek (MLA + MoE disperso) puede entrenarse íntegramente desde cero con presupuesto muy reducido y obtener resultados competitivos frente a modelos densos de mucho mayor coste de entrenamiento en HumanEval, ARC y SciQ. El repositorio incluye soporte nativo en `transformers` con `trust_remote_code=True`, con una diferencia máxima de logits de 0,0 frente a la implementación nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención multi-cabeza latente (MLA) y mezcla de expertos DeepSeekMoE; 2 capas densas iniciales (L00–L01) |
| Parametros totales | 375.681.312 (375,68 M segun metadatos del Hub) |
| Parametros activos | 149,19 M por token; 124,02 M activos sin embeddings |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio (la version Instruct-GGUF de la misma serie ofrece F32, F16, Q8_0, Q5_0 y Q4_0) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `transformers`, código personalizado) |

## Arquitectura y entrenamiento

El modelo sigue un diseño tipo DeepSeek-V3 con dos innovaciones principales: atención multi-cabeza latente (MLA), que comprime las proyecciones de clave y valor en un espacio latente de baja dimensión para reducir la memoria del caché KV, y DeepSeekMoE, una mezcla de expertos con enrutamiento disperso. En esta variante, las capas L00 y L01 son densas y sustituyen al bloque MoE; las 16 capas restantes con MoE muestran un reparto de carga sano: 0 de 160 expertos muertos, con una mediana de 1,233× y un peor caso de 1,740× en la capa más desequilibrada.

El entrenamiento se hizo desde cero sobre 25.000 millones de tokens únicos sin repetición de épocas, repartidos en una fase 1 de 21.000 millones con programación WSD (warmup-stable-decay) de meseta constante y una fase 2 de 4.000 millones con enfriamiento lineal sobre datos curados, que incluye un mid-training ligero con formato ChatML. Las fuentes de datos declaradas son fineweb-edu, wikipedia, smollm-corpus, cosmopedia, codeparrot-clean, OpenCodeInstruct, CodeFeedback-Filtered-Instruction, finemath, smoltalk y tulu-3-sft-mixture. El fork sin annealing (21.000 millones de tokens, fase 1 WSD) está archivado como `edededdy/DeepKedi-404M-A149M-Base-Preview`. No se especifica en la información disponible el mecanismo exacto de RLHF o DPO ni la longitud de contexto.

## Capacidades

- Generación de texto autoregresiva en inglés con soporte nativo en `transformers` mediante `AutoModelForCausalLM` y `trust_remote_code=True`.
- Finalización de código y funciones Python: 18,90 % Pass@1 en HumanEval (31 de 164, greedy 0-shot modelo Base) y 9 de 9 en pruebas de sondeo con pruebas unitarias.
- Razonamiento aritmético y matemático básico: 46,40 % en ArithMark-3.0, con recomendación del autor de usar decodificación greedy para funciones y álgebra.
- Respuestas a preguntas de conocimiento científico y sentido común: SciQ 80,50 %, ARC-Easy 55,64 %, ARC-Challenge 28,33 %, HellaSwag 39,69 %, PIQA 66,05 %, MMLU Cloze 30,05 % en 57 asignaturas.
- Capacidad multilingüe limitada al inglés, según los metadatos de idioma del modelo.
- Formato de chat ChatML mediante mid-training ligero en la fase 2, aunque el autor indica que para conversación, razonamiento con etiquetas think y tool calling debe usarse la versión Instruct de la serie.
- Enrutamiento MoE con un equilibrio de carga verificado (0 de 160 expertos muertos).

## Casos de uso

- Autocompletado de código en el editor: el modelo puede completar firmas y cuerpos de funciones Python dado que alcanza 18,90 % Pass@1 en HumanEval con decodificación greedy; es adecuado por su pequeño tamaño y bajo coste de inferencia para completado local.
- Clasificación y filtrado de texto en pipelines de datos: la ventana de contexto no está publicada, pero con 149 M de parámetros activos y licencia Apache-2.0 puede desplegarse en una sola GPU para puntuar o filtrar corpus en inglés dentro de un proceso ETL.
- Prueba de concepto de arquitecturas MoE tipo DeepSeek: el repositorio sirve como referencia reproducible de MLA y DeepSeekMoE con soporte estándar de `transformers` y coste de entrenamiento documentado (unos 113 dólares), útil para investigación sobre enrutamiento y carga de expertos.
- Educación e interpretabilidad: los benchmarks publicados (SciQ, ARC, MMLU Cloze) permiten estudiar cómo un modelo MoE de 149 M activos generaliza en conocimiento científico frente a modelos densos, con métricas reproducibles por asignatura.
- Generación de texto en entornos con recursos limitados: al pesar el repositorio 1,5 GB en safetensors, puede ejecutarse en una GPU de consumo o en CPU con `transformers` para tareas de completado de texto en inglés con decodificación greedy o muestreo.
- Base para fine-tuning posterior: el modelo Base, con licencia Apache-2.0 y sin restricciones de uso comercial, sirve como punto de partida para ajustar a dominios concretos (código, QA, resúmenes) en inglés, aprovechando las 16 capas MoE y el equilibrio de expertos ya validado.

## Benchmarks y rendimiento

| Benchmark | DeepKedi-376M-A149M-Base | Referencia declarada en la model card |
|---|---:|---|
| HumanEval Pass@1 (0-shot Base) | 18,90 % (31/164) | Pythia-1.4B: 4,3 %; Llama-2-7B: 12,8 %; Llama-2-13B: 18,3 % |
| SciQ acc_norm (test split) | 80,50 % (84,50 % acc bruto) | +21,0 puntos sobre DeepKedi-216M-A98M-base |
| ARC-Easy acc_norm | 55,64 % (60,27 % acc bruto) | SmolLM2-360M: 53,0 %; Pythia-410M: 51,9 %; Pythia-1.4B: 54,0 % |
| ARC-Challenge acc_norm | 28,33 % | Pythia-1.4B: 26,0 %; SmolLM2-135M: 25,3 %; GPT-2 Medium: 25,0 %; Pythia-410M: 24,2 % |
| ArithMark-3.0 | 46,40 % (46,80 % acc bruto) | SmolLM2-135M: 39,2 % (+7,2 puntos) |
| HellaSwag acc_norm | 39,69 % | no disponible |
| PIQA | 66,05 % | no disponible |
| MMLU Cloze (57 asignaturas, 14.042 preguntas) | 30,05 % | 32,96 % Other; 32,43 % Social Sciences; 31,85 % Biology & Medicine; 28,64 % STEM |
| Open SLM Intelligence Index | 25,53 (24,78 en 3 componentes; 25,53 AM3-proxy) | no disponible |
| Pruebas de sondeo Python con tests unitarios | 9/9 (100 %) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no hay tablas publicadas en el repositorio Base; con 375,68 M de parámetros totales, en bf16 el peso ocupa aproximadamente 0,75 GB, por lo que la inferencia con `transformers` en bf16 puede caber en GPU de consumo con holgura si la longitud de contexto es moderada (el caché KV depende del contexto, que no está publicado).
- GPUs recomendadas: el entrenamiento se realizó en RunPod Secure Cloud con una L40S y una RTX 4090, lo que indica viabilidad en GPU de consumo de gama alta (RTX 4090) y en GPUs de datacenter como L40S; no se especifican otros modelos recomendados.
- ¿Cabe en GPU de consumo?: sí, con seguridad en RTX 4090 y previsiblemente en GPUs de consumo de menor VRAM si se cuantiza; el repositorio Base no incluye cuantizaciones GGUF, pero la versión Instruct-GGUF de la serie ofrece F32/F16/Q8_0/Q5_0/Q4_0.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el camino oficial verificado (logits idénticos a la implementación nativa); no se documenta vLLM, TGI u Ollama para el Base, aunque sí existen GGUF para la variante Instruct. La demo `DeepKedi Cyber Deck` en Spaces puede ejecutarse en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros (activos / totales) | Tokens de entrenamiento | SciQ | ARC-Easy | ARC-Challenge | HumanEval | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| DeepKedi-376M-A149M-Base | 149 M / 375,68 M | 25 B | 80,50 % | 55,64 % | 28,33 % | 18,90 % | Apache-2.0 |
| Pythia-1.4B | 1.400 M / 1.400 M | 300 B | no disponible | 54,0 % | 26,0 % | 4,3 % | Apache-2.0 |
| Pythia-410M | 410 M / 410 M | no disponible en la ficha | no disponible | 51,9 % | 24,2 % | no disponible | Apache-2.0 |
| SmolLM2-360M | 360 M / 360 M | 4 T | no disponible | 53,0 % | no disponible | no disponible | Apache-2.0 |
| SmolLM2-135M | 135 M / 135 M | 2 T | no disponible | no disponible | 25,3 % | no disponible | Apache-2.0 |

Las cifras de los modelos comparables proceden de la model card de DeepKedi y no se han verificado de forma independiente en esta ficha.

## Limitaciones y advertencias

- Es un modelo Base, no Instruct: el autor pide explícitamente usar la versión Instruct de la serie para conversación, razonamiento con etiquetas think y tool calling.
- Solo inglés: los metadatos declaran `en` como único idioma, por lo que el rendimiento en castellano no está soportado ni evaluado.
- Riesgo de alucinación propio de un modelo de 25.000 millones de tokens y 149 millones de parámetros activos: MMLU Cloze se sitúa en 30,05 %, más de 13 errores estándar por encima del azar pero lejos de modelos mayores; las tareas de hecho abierto deben verificarse.
- No se publica la longitud de contexto, lo que impide garantizar el rendimiento en entradas largas.
- Requiere `trust_remote_code=True` al cargar en `transformers` por usar código personalizado; esto implica revisar el código del repositorio antes de ejecutarlo en producción.
- Distancia explícita a DeepSeek: el proyecto indica que no está afiliado a DeepSeek, aunque use su arquitectura.
- Licencia Apache-2.0 permite uso comercial sin royalties, pero conviene revisar las licencias de los datasets de entrenamiento (fineweb-edu, wikipedia, cosmopedia, smoltalk, tulu-3-sft-mixture, entre otros) si el uso es comercial.
- Dataset pequeño y reciente (publicado el 24 de diciembre de 2026): 174 descargas y 0 likes en el momento de la consulta, sin validación independiente de terceros más allá de las métricas del autor.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/edededdy/DeepKedi-376M-A149M-Base
- Repositorio GitHub de la serie: https://github.com/EdmundMartin/DeepKedi
- Fork sin annealing en Hugging Face: https://huggingface.co/edededdy/DeepKedi-404M-A149M-Base-Preview
- Versión Instruct en safetensors: https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct
- Versión Instruct en GGUF: https://huggingface.co/edededdy/DeepKedi-376M-A149M-R1-Instruct-GGUF
- Demo en Spaces (DeepKedi Cyber Deck): https://huggingface.co/spaces/edededdy/DeepKedi-cyber-deck
