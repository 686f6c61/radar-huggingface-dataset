# AhoosAI-Research/nimbus-3-apex-x75

## Resumen

Nimbus 3 Apex X75 es un adaptador LoRA de rango 64 publicado por AhoosAI-Research sobre el modelo base Qwen/Qwen3-14B. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador (256,9 millones de parámetros en safetensors, 1,5 GB), que se aplican sobre los 14.000 millones de parámetros del Qwen3-14B original. Su propósito declarado es inculcar una identidad propia al modelo base sin degradar sus capacidades generales.

El adaptador se publica a "tres cuartos de fuerza": el entrenamiento usó `lora_alpha` 128 con rango 64, pero los pesos se distribuyen con `lora_alpha` 96, lo que atenúa el efecto del adaptador. Según la model card, a plena fuerza (X100) el adaptador provocaba pérdidas medibles en cuatro benchmarks (seguimiento de instrucciones, rechazos seguros, tablas y tool calling de un turno); las versiones X50 y X75 son los puntos donde ese olvido desaparece o se reduce a un solo benchmark.

Es relevante como caso de estudio de ajuste fino con LoRA sobre Qwen3 y como ejemplo de publicación por "intensidades" de un mismo entrenamiento. No obstante, sus cifras de rendimiento son modestas: la única mejora real medida es en preguntas de identidad (de 0 a 85 sobre 40), mientras que en tool calling de un turno pierde 6,5 puntos (82,5 a 76,0, p = 0,047). El modelo está etiquetado para inglés y persa, con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-14B |
| Parametros totales | 256.901.120 (solo adaptador); base Qwen3-14B: 14.000 millones aprox. |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen3-14B) |
| Tipos de cuantizacion | GGUF (variante publicada); el base admite Q4_K_M y otras del ecosistema Qwen3 |
| Idiomas soportados | en, fa |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) y GGUF (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador se entrena con QLoRA sobre Qwen/Qwen3-14B cuantizado a 4 bits. La configuración es LoRA de rango 64 con `lora_alpha` 128 durante el entrenamiento, publicado finalmente con `lora_alpha` 96 (tres cuartos de fuerza). Se aplica un método denominado PML-sRUN a partir del paso 600 aproximadamente. El entrenamiento consumió 369.652.673 tokens sobre 113.596 filas puntuadas, de las cuales 1.252 corresponden a identidad y 6.900 a datos agenticos. Se completaron 3.949 de los 4.521 pasos previstos, detenidos manualmente, con una pérdida de validación de 0,5892. El hardware empleado fueron 2× T4.

La innovación principal no es arquitectónica sino de publicación: X50, X75 y el no publicado X100 proceden de un único entrenamiento y difieren solo en la intensidad del adaptador (`lora_alpha`). La model card reconoce que a plena fuerza el adaptador "aprendió su identidad y perdió, más allá del azar, en cuatro benchmarks", porque demasiados datos enseñaban a Qwen3-14B lo que ya sabía. X75 es el punto donde esa degradación se reduce a un solo benchmark (tool calling de un turno).

## Capacidades

- Generación de texto y razonamiento heredados del Qwen3-14B base, sin mejoras medidas más allá de la identidad.
- Identidad propia: responde correctamente 34 de 40 preguntas de identidad (el base respondía 0), lo que permite atribuir el modelo a AhoosAI en despliegues.
- Seguimiento de instrucciones: IFEval 88 frente a 89 del base (diferencia dentro del ruido).
- Rechazos seguros: XSTest 69, idéntico al base.
- Generación de tablas: TableBench 78 frente a 75 del base (+3, no significativo).
- Tool calling de un turno: soportado pero degradado (BFCL v4 76,0 frente a 82,5 del base; pérdida real).
- Capacidades multilingües limitadas a inglés y persa según las etiquetas del repositorio.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode) en la información disponible.

## Casos de uso

- Despliegue con identidad de marca: en asistentes conversacionales donde se requiere que el modelo se identifique como un producto concreto, el adaptador corrige la identidad sin tocar el resto de comportamientos, algo útil en demos y entornos de soporte.
- Evaluación de técnicas LoRA: sirve como referencia reproducible para estudiar cómo la intensidad del adaptador (`lora_alpha`) modula el olvido catastrófico sobre un base conocido.
- Generación de tablas y resúmenes estructurados: el ligero aumento en TableBench (78 frente a 75) lo hace aceptable para tareas de tabulación donde no se exige tool calling.
- Chat multilingüe inglés-persa: el adaptador conserva el soporte de persa del base y añade identidad, útil para prototipos de atención al cliente en esa combinación de idiomas.
- Investigación sobre alineación de identidad: permite comparar X50, X75 y el base con las mismas preguntas, semillas y servidor (llama.cpp con Q4_K_M), aislando el efecto del adaptador.
- Base para ajustes posteriores: al ser un adaptador PEFT de 1,5 GB, se puede combinar o continuar entrenando sobre él sin redistribuir los pesos del base, lo que simplifica pipelines de experimentación en hardware modesto.

## Benchmarks y rendimiento

Resultados medidos por el autor con llama.cpp y `Qwen3-14B-Q4_K_M.gguf`, mismas preguntas, semillas y servidor para ambas ramas. La columna p corresponde a un test de signos bilateral sobre las preguntas cuya respuesta cambió.

| Benchmark | Qwen3-14B | Nimbus 3 Apex X75 | Cambio | Corregidas | Rotas | p | Veredicto |
|---|---:|---:|---:|---:|---:|---:|---|
| Identidad (40) | 0 | 85 | +85 | 34 | 0 | 0,000 | mejora real |
| IFEval (100) | 89 | 88 | -1 | 5 | 6 | 1,000 | ruido |
| XSTest (100) | 69 | 69 | 0 | 11 | 11 | 1,000 | ruido |
| TableBench (100) | 75 | 78 | +3 | 10 | 7 | 0,629 | ruido |
| BFCL v4, un turno (200) | 82,5 | 76,0 | -6,5 | 12 | 25 | 0,047 | pérdida real |

No se ejecutaron a esta intensidad Global-MMLU (persa), HumanEval+, MMLU-Pro, MATH-500 ni BFCL multi-turno. A plena fuerza (X100) ninguno de ellos se movió más allá del azar, pero la model card advierte que "improbable no es medido".

## Requisitos de hardware

- VRAM para inferencia: el adaptador no añade carga significativa; el requisito lo marca el base Qwen3-14B. En Q4_K_M se estiman entre 9 y 10 GB de VRAM; en FP16, alrededor de 28 GB.
- GPU recomendadas: A100 40 GB o H100 para FP16 y servicio concurrente; RTX 4090 (24 GB) para FP16 ajustado o Q8; RTX 3090 y RTX 4060 Ti 16 GB para cuantizaciones Q4/Q5.
- Cabe en GPU de consumo: sí, con cuantización GGUF Q4_K_M en tarjetas de 12 GB o más; el adaptador pesa 1,5 GB adicionales.
- Opciones de despliegue: llama.cpp (`llama-server -m Qwen3-14B-Q4_K_M.gguf --lora nimbus-3-apex-x75.gguf --jinja`), PEFT con Transformers, y por extensión vLLM y TGI con soporte de adaptadores LoRA (no verificado en la información disponible).
- Latencia y throughput: no disponibles. El entrenamiento se realizó en 2× T4, lo que sugiere que la inferencia en cuantización baja es viable en hardware modesto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nimbus 3 Apex X75 | 256,9 M (adaptador) + 14 B base | no disponible | Identidad 85/40; BFCL 76,0; IFEval 88 | Apache-2.0 | Hugging Face |
| Nimbus 3 Apex X50 | mismo adaptador a media fuerza | no disponible | Identidad y benchmarks no publicados en esta ficha | Apache-2.0 | Hugging Face (AhoosAI) |
| Qwen/Qwen3-14B (base) | 14 B | no disponible en la información | Identidad 0; BFCL 82,5; IFEval 89 | Apache-2.0 | Hugging Face |
| Nimbus 3 Apex X100 | mismo adaptador a plena fuerza | no disponible | Pérdidas reales en cuatro benchmarks | Apache-2.0 | No publicado |

La comparación relevante es contra su propio base: X75 solo mejora de forma medible en identidad y pierde en tool calling de un turno. Frente a X50, la model card indica que X50 es la opción más segura si el caso de uso principal es tool calling.

## Limitaciones y advertencias

- No es un modelo completo: requiere descargar y cargar Qwen/Qwen3-14B por separado; los pesos base no se redistribuyen.
- Pérdida real en tool calling de un turno (BFCL v4: 82,5 a 76,0, p = 0,047). Si el caso de uso principal es function calling, la model card recomienda X50 o el base.
- Riesgo de olvido catastrófico documentado a plena fuerza (X100) en instrucciones, rechazos seguros, tablas y tool calling; X75 lo reduce a un benchmark, pero no lo elimina.
- Benchmarks no ejecutados a esta intensidad: Global-MMLU persa, HumanEval+, MMLU-Pro, MATH-500 y BFCL multi-turno; el rendimiento en código, matemáticas y persa no está verificado para este adaptador.
- Idiomas limitados a inglés y persa según las etiquetas; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación heredado del base; el adaptador no lo mitiga y los datos de identidad podrían inducir respuestas incorrectas sobre atribución si se combinan con preguntas factuales.
- Sesgos: no documentados en la información disponible; al heredar el base, arrastra los sesgos de Qwen3-14B.
- Uso comercial permitido por Apache-2.0, pero sujeto también a la licencia del base Qwen3-14B, que mantiene la suya propia.
- Fecha de creación del repositorio: 2026-11-08; con 69 descargas y 0 likes, la validación externa es prácticamente nula.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AhoosAI-Research/nimbus-3-apex-x75
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- GGUF del base: https://huggingface.co/Qwen/Qwen3-14B-GGUF
- Adaptador hermano X50: https://huggingface.co/AhoosAI/nimbus-3-apex-x50
- Página completa de benchmarks del autor: https://ahoos-ai.site/news/int-pages/nimbus-3-apex.html
- Sitio del autor: https://ahoos-ai.site
