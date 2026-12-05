# aidendle94/Inkling-2-Small-DGX-Spark

## Resumen

Inkling-2-Small-DGX-Spark es un build experimental de servicio y un adaptador de profundidad recurrente sobre el modelo base thinkingmachines/Inkling-2-Small, un transformer MoE de aproximadamente 594 mil millones de parametros. Lo publica el desarrollador independiente aidendle94 bajo licencia Apache 2.0, con un enfoque muy concreto: demostrar que se puede ganar profundidad efectiva de computo en tiempo de inferencia sin tocar ni un solo peso del modelo base. La idea central es un adaptador de 95,6 MB (23,90 millones de parametros entrenables, un 0,004% del backbone) que hace circular el bloque Core (capas fisicas 30 a 41) dos veces sobre las 48 capas fisicas congeladas, obteniendo 60 capas efectivas con solo 48 capas de VRAM.

El resultado medido es una mejora del 13,66% en la NLL de validacion (de 0,23498 a 0,20288) manteniendo el modo T=1 bit-exacto respecto al modelo original, y un crecimiento de cache KV del 0% gracias a la estrategia Last-Loop KV. El repositorio incluye ademas un stack de servicio pre-fragmentado para 4 nodos NVIDIA DGX Spark (GB10, 128 GB de RAM unificada por nodo) sobre SGLang, con un drafter MTP de 5 capas plegado en carga y una cabeza de confianza calibrada para decodificacion especulativa.

Es relevante ahora porque es un ejemplo poco habitual de investigacion reproducible con presupuesto minimo (unos 48,50 dolares de computo total) sobre un modelo de escala frontera, y porque documenta con honestidad sus limites: es una preview experimental, entrenada con SFT supervisado, que captura solo entre el 60 y el 70% del techo estimado del adaptador y que carece de evaluaciones downstream amplias por falta de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente en tiempo de test (recurrent-depth, loop-adapter); 48 capas fisicas en 8 bloques AttnRes de 6 capas, 12 capas Core (L30-L41) reutilizadas en bucle |
| Parametros totales | 383.072.987.216 (safetensors); el modelo base se anuncia como 594B en la model card |
| Parametros activos | no disponible (es MoE, pero no se publica el reparto de expertos activos) |
| Longitud de contexto | 524.288 tokens (contexto maximo del pool KV NVFP4 de 1.050.000 tokens) |
| Tipos de cuantizacion | NVFP4 para pesos y cache KV; adaptador en FP32; Pass-1 CoreLoRA empaquetado en 12 bits |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 (la model card menciona tambien MIT en el badge) |
| Formato de pesos | safetensors; pesos pre-fragmentados por nodo (rank0/-rank3/) y checkpoint completo en full/ |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 48 capas fisicas organizadas en 8 bloques AttnRes de 6 capas. El adaptador introduce profundidad recurrente en tiempo de test: en el modo T=2, el bloque Core (capas fisicas 30 a 41) se ejecuta dos veces, de modo que la red ve 60 capas de computo sobre 48 capas de memoria fisica. La innovacion clave es la estrategia Last-Loop KV: la segunda pasada sobrescribe in situ las ranuras KV fisicas [30..41] y aisla los estados de convolucion corta por pasada a traves de las 60 capas, de forma que no se anade memoria KV adicional. El adaptador universal de 95,6 MB contiene 23,90 millones de parametros entrenables en FP32, un 0,004% del backbone, y deja intactos todos los pesos base.

El entrenamiento se hizo en dos fases: primero, 3.790 trazas on-policy verificadas (9,46 dolares) para generar datos; despues, un SFT looped de 1.000 pasos (`loop_r3`) sobre 8 RTX 4090 (unos 39 dolares), con un coste total end-to-end de aproximadamente 48,50 dolares. La alineacion del drafter MTP v2 y la calibracion de la cabeza de confianza se hicieron localmente en 4 DGX Spark a coste cero. El checkpoint es el primer SFT supervisado de profundidad recurrente end-to-end del autor y, segun la model card, captura entre el 60 y el 70% del techo estimado del adaptador; quedan pendientes iteraciones de SFT de mayor rango y RL sobre el bucle. En T=1 el modelo es bit-exacto respecto al original (deriva de 0,000000 en las 48 capas).

## Capacidades

- Generacion de texto y razonamiento en ingles, heredados del modelo base Inkling-2-Small.
- Razonamiento matematico: GSM8K greedy iguala al modelo original con 96,0% (288/300).
- Vision e image-text-to-text: el pipeline declarado es image-text-to-text y el tag `vision` esta presente.
- Modo de profundidad recurrente T=2 para mayor computo en inferencia, con conmutacion a T=1 bit-exacto.
- Decodificacion especulativa integrada mediante un drafter MTP v2 de 5 capas alineado y una cabeza de confianza calibrada.
- Compatibilidad drop-in con APIs OpenAI y Ollama: se sirve como `inkling-2-small-looped` con alias `inkling-2-small`.
- Soporte de tool calling y agentes: no documentado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun el campo de idiomas.

## Casos de uso

- Investigacion sobre profundidad recurrente: el adaptador permite experimentar con computo adaptativo en tiempo de test (T=1 frente a T=2) sobre un modelo congelado, sin reentrenar el backbone, ideal para estudiar el equilibrio entre calidad y coste de inferencia.
- Despliegue en hardware de borde de alta capacidad: el stack pre-fragmentado para 4 DGX Spark (GB10) con SGLang permite servir un modelo de escala frontera en un cluster de sobremesa con 512 GB de RAM unificada agregada.
- Evaluacion de decodificacion especulativa: el drafter MTP v2 plegado en carga y la cabeza de confianza calibrada sirven como banco de pruebas para medir el impacto de tau en throughput (52,1-56,0 tok/s greedy, hasta 100,9 tok/s en BS=4).
- Prototipado de asistentes multimodales en ingles: con pipeline image-text-to-text y 524.288 tokens de contexto, encaja en tareas de analisis de documentos largos con imagenes intercaladas.
- Benchmarking de cuantizacion NVFP4: el pool KV NVFP4 de 1.050.000 tokens con 0% de crecimiento extra permite estudiar el comportamiento de la cuantizacion a contexto muy largo (hasta 394K tokens activos medidos).
- Educacion y reproduccion de investigacion: con un coste documentado de 48,50 dolares y todos los artefactos en un solo repositorio, es un caso de estudio practico de fine-tuning eficiente en parametros sobre modelos MoE grandes.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| NLL de validacion (T=2, `loop_r3`) | 0,20288 (frente a 0,23498 del stock; -13,66%, pico de -13,75% en el paso 900) |
| GSM8K greedy | 96,0% (288/300), p=1,000 frente al stock |
| Deriva en T=1 | 0,000000 en las 48 capas (bit-exacto) |
| Throughput greedy (4x DGX Spark) | 52,1-56,0 tok/s (60,1-64,0 ms/paso; pico de 57,2 tok/s con tau=0,50) |
| Throughput BS=4 | 80-100,9 tok/s |
| Throughput a contexto activo de 394K | 35-67,2 tok/s |
| Aceleracion de kernels Triton fusionados | 2,96x (7 kernels de union) |

No se han publicado resultados de benchmarks en la informacion disponible para LiveCodeBench ni para suites agenticas amplias; la propia model card lo atribuye a falta de computo.

## Requisitos de hardware

- VRAM/RAM: el stack de referencia usa 4 nodos DGX Spark (GB10) con 128 GB de RAM unificada cada uno, 512 GB agregados; el repositorio ocupa 788,8 GB en disco.
- GPU recomendadas: 4x NVIDIA DGX Spark (GB10) para el despliegue de referencia; 8x RTX 4090 se usaron para el entrenamiento del adaptador.
- No cabe en una GPU de consumo individual: el backbone de 383B parametros en NVFP4 excede la VRAM de cualquier tarjeta consumer actual.
- Opciones de despliegue: SGLang sobre la imagen Docker `aidendle94/sparkrun-sglang-inkling2-gb10` (tag `experimental-1.10`), con pesos pre-fragmentados por nodo; compatible con clientes OpenAI y Ollama mediante alias.
- Latencia y throughput: 60,1-64,0 ms por paso en greedy; 52,1-56,0 tok/s en greedy y 80-100,9 tok/s en BS=4; 35-67,2 tok/s con 394K tokens de contexto activo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Small-DGX-Spark (este) | 383B (safetensors), base 594B | 524.288 | MoE + profundidad recurrente T=2, NVFP4 | Apache 2.0 | Hugging Face, preview experimental |
| thinkingmachines/Inkling-2-Small (base) | 594B | no disponible | MoE estandar | no disponible | Hugging Face |
| Alternativas de misma escala | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de terceros para establecer una comparacion cuantitativa con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una preview experimental: el propio autor la describe como build temprano de investigacion y servicio, no como modelo listo para produccion.
- El adaptador captura solo entre el 60 y el 70% del techo estimado; el SFT de mayor rango y el RL sobre el bucle estan pendientes.
- Evaluacion downstream incompleta: no hay resultados de LiveCodeBench ni de suites agenticas amplias por falta de computo.
- Solo soporta ingles, lo que limita su uso en productos multilingues.
- Riesgo de alucinacion inherente a un modelo de lenguaje de esta escala; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la informacion disponible.
- El stack de servicio depende de una imagen Docker de desarrollo de SGLang (`experimental-1.10`), lo que implica riesgo de inestabilidad y de cambios incompatibles.
- La licencia se declara como Apache 2.0 en el campo de licencia, pero el badge de la model card menciona "Apache 2.0 / MIT"; conviene verificar antes de un uso comercial.
- El modelo base es de thinkingmachines y sus terminos pueden anadir restricciones adicionales no detalladas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aidendle94/Inkling-2-Small-DGX-Spark
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Consola de investigacion interactiva: https://aidenle.com/research
- Imagen Docker de servicio: https://hub.docker.com/r/aidendle94/sparkrun-sglang-inkling2-gb10
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
