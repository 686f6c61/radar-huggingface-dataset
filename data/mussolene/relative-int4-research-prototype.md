# mussolene/relative-int4-research-prototype

## Resumen

Relative INT4 Research Prototype es un paquete de investigación publicado por el usuario independiente mussolene en Hugging Face, no un modelo de lenguaje preentrenado. Implementa una técnica experimental de cuantización INT4 basada en representaciones relativas: para una capa lineal `y = x W + b` se introduce una renormalización `r = (x - c) / s` que da lugar a `W_relative = diag(s) W` y `b_relative = b + c W`, preservando la función original antes de cuantizar y aplicando después una corrección de bajo rango `W_relative ≈ W_INT4 + A B` ajustada con activaciones de calibración.

El repositorio contiene pequeños checkpoints entrenados, pruebas sintéticas y una serie de experimentos documentados (LoRA secuencial, Granite MoE con LES, destilación de base común y expertos residuales en Qwen3.5-4B, optimizaciones de backbone en CPU). El tamaño total del repo es de 0,2 GB, lo que confirma que no se distribuyen pesos de un LLM grande, sino artefactos de investigación.

Su relevancia es metodológica: documenta resultados negativos y positivos parciales sobre si la cuantización relativa INT4 supera a INT4 convencional o a Q8_0 en calidad y velocidad. El propio autor advierte que no es un LLM preentrenado, ni un checkpoint compatible con Transformers AutoModel, ni un motor de inferencia rápido de propósito general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capas lineales con renormalización relativa y corrección de bajo rango sobre cuantización INT4; experimentos sobre SmolLM2-135M, GPT-2 124M, Granite MoE y Qwen3.5-4B |
| Parametros totales | no disponible (repo de 0,2 GB con checkpoints pequeños; los modelos base usados van de 124M a 4B) |
| Parametros activos | no disponible (se menciona un modelo Granite MoE, sin cifra de activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 relativo, INT8 relativo, Q8_0, Q4 con imatrix, BF16 (como referencia) |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | safetensors; runtime Q8 propio de aproximadamente 1,44 GB fuera de Git; ejecutor nativo compilado para el experimento de clasificación de SMS |

## Arquitectura y entrenamiento

La propuesta central es una transformación de coordenadas aplicada a cada mapa lineal antes de cuantizar. Al reescribir la entrada como `r = (x - c) / s`, los pesos se reescalan a `W_relative = diag(s) W` y el sesgo se ajusta a `b_relative = b + c W`, de modo que el mapa se conserva salvo redondeo en coma flotante. Tras la cuantización, el error se compensa con una corrección de bajo rango `A B` ajustada a partir de activaciones de calibración de la entrada de cada capa. Las dimensiones lineales y el grafo del modelo circundante se mantienen intactos; no hay restricción de cuaterniones.

Los experimentos documentados incluyen entrenamiento LoRA secuencial con redistribución de rango sobre SmolLM2-135M (tres métodos, tres estados iniciales, 230.400 parámetros entrenables y 240 pasos), una comparación retenida sobre GPT-2 124M, pruebas con Granite MoE usando LES y base común, y varias iteraciones sobre Qwen3.5-4B en CPU (base común con expertos residuales, destilación, backbone con GDN en streaming, embedding/head empaquetados y proyecciones fusionadas). No se especifican volúmenes de tokens de preentrenamiento ni etapas de RLHF o DPO, porque el paquete no entrena un LLM desde cero.

## Capacidades

- Cuantización INT4 e INT8 con preservación funcional del mapa lineal antes de cuantizar y corrección de error de bajo rango.
- Calibración por capa a partir de activaciones de entrada para ajustar la corrección `A B`.
- Evaluación de calidad mediante perplejidad sobre tokens independientes (por ejemplo, 8.192 tokens nuevos en las pruebas de Qwen y Granite).
- Medición de memoria (pico RSS, memoria contable) y latencia de consultas completas en CPU sobre Mac.
- Ejecutor nativo compilado y modelo de aplicación recargable para el experimento de clasificación de SMS.
- Comparación controlada entre variantes de cuantización (Q8_0, Q8 + LES, base + LES, base en RAM, INT4 relativo).
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: no es un modelo generativo desplegable.

## Casos de uso

- Investigación en cuantización de pesos: sirve como banco de pruebas reproducible para evaluar si la renormalización relativa más corrección de bajo rango reduce el error de cuantización frente a INT4 convencional en capas lineales concretas.
- Estudio de resultados negativos: los informes documentan que el INT4 relativo no supera el umbral de calidad en Qwen3.5-4B y GPT-2 124M, lo que resulta útil para evitar repetir líneas de trabajo sin salida.
- Clasificación de SMS en CPU: el paquete incluye un ejecutor nativo y un modelo de aplicación recargable con ventaja medida específica para esa tarea y ese hardware.
- Análisis de compromiso memoria-latencia: las series con Q8, Q8 + LES, base + LES y base en RAM permiten estudiar el intercambio entre peso en disco, pico de memoria y mediana de latencia (por ejemplo, 1,761 / 1,022 / 0,941 / 1,571 GB de pico y 0,861 / 3,103 / 3,079 / 0,830 s de mediana).
- Validación de imatrix Q4: el repositorio documenta que un imatrix Q4 listo no pasó la validación de calidad, lo que sirve como referencia para pipelines de cuantización con imatrix.
- Reproducción de experimentos de destilación de base común: la destilación de base común y expertos residuales de Qwen recuperó parcialmente calidad (perplejidad 20,1589 frente a 17,8091 de Q8_0) con pesos de 4,292 frente a 4,471 GB, un caso práctico para estudiar límites de la destilación de bajo rango.
- Formación y docencia: el código, los nueve informes y los datos de verificación pequeños permiten ilustrar metodología experimental con métricas de calidad, memoria y tiempo.

## Benchmarks y rendimiento

| Experimento | Metrica | Resultado |
|---|---|---|
| LoRA secuencial en SmolLM2-135M (48 asociaciones sintéticas) | Precisión final estándar / adaptativa / aleatoria | 81,25 % / 78,47 % / 78,82 % |
| LoRA secuencial en SmolLM2-135M | Olvido (puntos porcentuales) | 23,44 / 27,08 / 25,52 |
| LoRA secuencial en SmolLM2-135M | Aumento de perplejidad del lenguaje | 2,90x / 2,47x / 2,25x |
| LoRA secuencial en SmolLM2-135M | Memoria del proceso / consulta en caliente | 0,96 GB / 180, 180 y 171 ms |
| Granite MoE con LES y base común | Pesos de trabajo | 1,421 a 1,248 GB |
| Granite MoE con LES y base común | Perplejidad del candidato base + Q4 completo | +1,44 % frente a referencia |
| Granite MoE con LES y base común | Pico de memoria Q8 / Q8 + LES / base + LES / base en RAM | 1,761 / 1,022 / 0,941 / 1,571 GB |
| Granite MoE con LES y base común | Mediana de consulta Q8 / Q8 + LES / base + LES / base en RAM | 0,861 / 3,103 / 3,079 / 0,830 s |
| Qwen3.5 destilación base común y expertos residuales | Perplejidad en 8.192 tokens nuevos frente a Q8_0 | 20,1589 frente a 17,8091 (no supera tolerancia) |
| Qwen3.5 destilación base común y expertos residuales | Pesos persistentes | 4,292 frente a 4,471 GB (reducción aproximada del 4,0 %) |
| Qwen3.5 destilación, comparación independiente | Medianas de consulta | 7,691 y 4,926 s (sin aceleración confirmada) |
| Qwen3.5 base común con 15 configuraciones | Aumento de perplejidad con rango 1536 | +17,7 % (candidato rechazado) |
| Qwen3.5 piloto FFN | Cota superior de relación de perplejidad frente a Q8_0 | 1,058 con umbral 1,05 (no supera) |
| Qwen3.5 backbone CPU y GDN en streaming | Pesos de trabajo / consulta / pico RSS | 4,35 frente a 4,47 GB; 6,037 frente a 4,744 s; 5,407 frente a 5,039 GB |
| Qwen3.5 embedding/head empaquetados y proyecciones fusionadas | Pesos / consulta | 4,35 frente a 4,47 GB; 7,627 frente a 4,749 s (sin aceleración) |
| Qwen3.5-4B en CPU | Pesos INT8 relativo frente a Q8_0 | 5,62 frente a 4,47 GB |
| Qwen3.5-4B en CPU | Mediana de consulta INT8 relativo frente a Q8_0 | 7,717 frente a 4,746 s |
| Qwen3.5-4B en CPU | INT4 relativo | Rechazado por calidad en validación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El paquete completo ocupa 0,2 GB en el repositorio; el runtime Q8 práctico conservado ocupa aproximadamente 1,44 GB fuera de Git.
- Los experimentos documentados se ejecutaron en un Mac con 16 GiB de RAM, con paging registrado en varias series.
- El experimento de LoRA secuencial consumió alrededor de 0,96 GB de memoria total del proceso.
- Para Granite MoE, el pico de memoria contable osciló entre 0,941 y 1,761 GB según la variante; para Qwen3.5-4B, el pico RSS llegó a 5,407 GB con pesos de 4,35 GB.
- No se especifican GPU recomendadas (A100, H100, RTX 4090) en la información disponible; el trabajo se centra en ejecución en CPU sobre Mac.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI; el paquete usa un ejecutor nativo propio y un runtime Q8 específico.
- Las latencias medidas son diagnósticas: varias series presentan fallos de E/S del proceso y no se aplica corrección por porcentaje de carga, por lo que no debe interpretarse como throughput de producción.

## Comparativa con modelos similares

| Modelo o técnica | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Relative INT4 Research Prototype | no disponible (checkpoints pequeños) | no disponible | Cuantización INT4 relativa con corrección de bajo rango | MIT | Hugging Face, 0 descargas |
| GPTQ (arxiv:2210.17323, citado indirectamente vía referencias del paquete) | Depende del modelo base | Depende del modelo base | Cuantización post-entrenamiento por capas con calibración | Varía según implementación | Amplia |
| AWQ (arxiv:2306.00978, referencia habitual en cuantización de LLM) | Depende del modelo base | Depende del modelo base | Cuantización consciente de activaciones salientes | Varía según implementación | Amplia |
| Q8_0 / Q4 con imatrix (referencia interna del propio paquete) | Depende del modelo base | no disponible | Cuantización estándar de llama.cpp | MIT en el caso de llama.cpp | Amplia |

La comparación directa con GPTQ y AWQ no está cuantificada en la información disponible; el paquete solo compara sus variantes contra Q8_0, Q8 + LES y base en RAM dentro de sus propios experimentos.

## Limitaciones y advertencias

- No es un LLM preentrenado ni un checkpoint compatible con Transformers AutoModel; no puede usarse para generación de texto directa.
- No es un motor de inferencia rápido de propósito general ni un framework de entrenamiento en bajo bit completado.
- Los resultados de calidad son mixtos y en varios casos negativos: el INT4 relativo fue rechazado en Qwen3.5-4B y GPT-2 124M, y la destilación de base común no superó la tolerancia de perplejidad.
- El supuesto de aceleración no se confirma: en Qwen3.5-4B, INT8 relativo fue más lento que Q8_0 (7,717 frente a 4,746 s) y ocupó más memoria (5,62 frente a 4,47 GB).
- Las mediciones de tiempo son diagnósticas por fallos de E/S y paging en el Mac de pruebas; no se aplica corrección por carga del sistema.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.
- Idiomas declarados limitados a inglés y ruso; no hay evaluación multilingüe amplia.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible, al no tratarse de un modelo generativo desplegable.
- La licencia MIT permite uso comercial del código, pero los artefactos son prototipos de investigación sin garantías de calidad ni soporte.
- Los pesos de trabajo y las configuraciones temporales se eliminaron (aproximadamente 5,07 GB liberados); la reproducibilidad depende de los informes y del código conservado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mussolene/relative-int4-research-prototype
- Paper sobre representaciones relativas citado en los tags: https://arxiv.org/abs/2402.02446
- Paper citado en los tags: https://arxiv.org/abs/1902.08153
- Paper citado en los tags: https://arxiv.org/abs/2305.14314
- Paper citado en los tags: https://arxiv.org/abs/2310.16795
- Experimento LoRA secuencial: lora_continual_experiment/README.md (dentro del repositorio)
- Experimento Granite MoE con LES: granite_moe_experiment/README.md (dentro del repositorio)
- Destilación de base común y expertos residuales Qwen: qwen35_distillation_experiment/README.md (dentro del repositorio)
- Comparación independiente de la destilación Qwen: qwen35_distilled_comparison_experiment/README.md (dentro del repositorio)
- Base común con 15 configuraciones: qwen35_basis_prior_experiment/README.md (dentro del repositorio)
- Validación de base común con tres FFN sustituidos: qwen35_basis_prior_validation_experiment/README.md (dentro del repositorio)
- Piloto FFN de base común: qwen35_basis_experiment/README.md (dentro del repositorio)
- Validación de calidad de Qwen con FFN 0 sustituido: qwen35_basis_validation_experiment/README.md (dentro del repositorio)
- Perfil de backbone CPU, GDN en streaming y fuentes musicales: qwen35_backbone_experiment/README.md (dentro del repositorio)
- Embedding/head empaquetados y proyecciones fusionadas: qwen35_optimized_experiment/README.md (dentro del repositorio)
- Resultados y limitaciones de Qwen3.5-4B en CPU: qwen35_experiment/README.md (dentro del repositorio)
