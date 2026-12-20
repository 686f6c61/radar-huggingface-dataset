# jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA

## Resumen

Qwen4-35B-A3B-Pi-Agent-LoRA es un adaptador LoRA de rango 8 (r=8, α=16, 25,87 MiB en F16) desarrollado por James Arslan sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos. El adaptador está especializado en comportamiento de agente de código: tool calling, function calling, integración con MCP (Model Context Protocol) y flujos multi-paso propios de un coding agent (Pi coding agent / SWE-agent).

La versión v5.0 se genera mediante destilación KL de doble profesor (un profesor de herramientas v4 y un ancla de código "Stock"), PCGrad amortiguado con GDN y un model soup con reducción de rango mediante SVD (de rango 12 a rango 8, reteniendo el 99,78 % de la energía del valor singular mínimo). El resultado es un adaptador cuatro veces más pequeño que la v4.0 (103,39 MiB), con mejor rendimiento en tool calling y sin bucles multi-turno.

Su relevancia actual radica en que demuestra que un adaptador de menos de 26 MiB puede mejorar de forma medible el comportamiento agéntico de un MoE grande, ejecutándose íntegramente en una única GPU de consumo (RTX 5090 de 32 GB) con contexto de hasta 262.144 tokens gracias a que 30 de las 40 capas usan atención lineal Gated-DeltaNet con memoria constante.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer MoE híbrido: 30 capas con atención lineal Gated-DeltaNet y 10 capas GQA |
| Parámetros totales | No disponible para el adaptador; el modelo base Qwen4-35B-A3B declara 35B totales (dato del nombre del modelo base) |
| Parámetros activos | 3B (según el identificador A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (256K), con KV cache reducida por las capas Gated-DeltaNet |
| Tipos de cuantización | GGUF en 6 niveles: UD-IQ3_XXS hasta Q8_0; el adaptador se distribuye en F16 (25,87 MiB) y también como PEFT safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (adaptador LoRA) y GGUF (adaptador y versiones fusionadas en 2 shards) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token. La arquitectura del modelo base combina 30 capas de atención lineal Gated-DeltaNet (memoria constante, sin crecimiento de KV cache) con 10 capas de atención GQA clásica, lo que permite sostener ventanas de 262.144 tokens en una GPU de 32 GB con cuantización q8_0 de KV cache y flash attention activado. El adaptador LoRA tiene rango 8 (r=8, α=16) y 310 tensores siempre activos, excluyendo los módulos visual y mtp del modelo base.

El entrenamiento de la v5.0 emplea destilación KL de doble profesor: un profesor de herramientas (v4) y un ancla de código ("Stock"), combinados mediante PCGrad con amortiguación GDN para evitar conflictos de gradiente entre tareas. Posteriormente se aplica un model soup con reducción de rango por SVD (de rango 12 a rango 8) que retiene el 99,78 % de la energía del valor singular mínimo. El adaptador se distribuye también como GGUF F16 para su uso con llama.cpp, y existe una versión fusionada en seis niveles de cuantización (UD-IQ3_XXS a Q8_0) en el repositorio hermano jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF.

## Capacidades

- Generación de texto y razonamiento en inglés con modo de pensamiento acotado (etiquetas think, con presupuesto de razonamiento configurable, por ejemplo 3072 tokens).
- Tool calling y function calling, evaluado en BFCL v3 y When2Call.
- Integración con MCP (Model Context Protocol) para flujos de agente con herramientas externas.
- Comportamiento de coding agent: edición multi-archivo, ejecución de tests y resolución de parches (evaluado en Pi20, Aider Polyglot y SWE-bench Verified).
- Decodificación especulativa mediante MTP (multi-token prediction) del modelo base, con `--spec-draft-n-max 5` recomendado para v5.0.
- Soporte de agentes multi-paso sin bucles repetitivos (0 loops en las evaluaciones Pi20 y Aider reportadas).
- Capacidad multilingüe limitada: el adaptador declara únicamente inglés.

## Casos de uso

- Agente de código en local sobre GPU de consumo: el adaptador de 25,87 MiB se aplica sobre el modelo base cuantizado en UD-IQ4_XS y cabe completo en una RTX 5090 de 32 GB, permitiendo sesiones agénticas de varias horas con contexto de 256K sin salir de la máquina.
- Automatización de edición multi-archivo con tests: el adaptador está entrenado para el flujo de Pi coding agent (editar, ejecutar tests, corregir) y reporta 93,33 % de parches que pasan tests en Pi20 con 3 semillas, lo que lo hace adecuado para pipelines de reparación de código.
- Integración de herramientas vía MCP: con 87,08 % en la superficie de primera decisión Pi 1.8.0 + MCP, es apto para orquestadores que exponen herramientas mediante Model Context Protocol y necesitan decidir correctamente cuándo invocar cada una.
- Enrutado de llamadas a herramientas (tool triage): el 87,5 % en When2Call (216 casos held-out) lo hace útil en asistentes que deben decidir si llamar a una herramienta, cuál y con qué argumentos antes de responder.
- Generación de código en producción con validación de formato: el 89,02 % pass@1 en HumanEval+ y el 79,3 % en IFEval estricto permiten usarlo en pipelines que exigen salidas conformes a instrucciones y código ejecutable.
- Migración de parches en múltiples lenguajes: el 96,61 % de limpieza en Aider Polyglot (118 casos) con un 39,4 % menos de tiempo de pared que la v4.0 lo hace adecuado para tareas de edición políglota en CI.
- Servido con decodificación especulativa: con `--spec-draft-n-max 5` alcanza 268,0 tok/s en RTX 5090, lo que permite usarlo en herramientas interactivas de desarrollo donde la latencia percibida es crítica.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en 11 suites emparejadas sobre RTX 5090 con llama.cpp b13043 y cuantización UD-IQ4_XS más el LoRA v5.0:

| Benchmark | Métrica | Resultado |
|---|---|---|
| BFCL v3 (7 splits, 1.820 casos) | accuracy | 88,85 % |
| IFEval-541 prompt-strict | accuracy | 79,30 % |
| Pi 1.8.0 + MCP first-decision (240, thinking on) | accuracy | 87,08 % |
| When2Call held-out tool triage (216, seed 12449) | accuracy | 87,50 % |
| Pi20 held-out 3-seed (60 runs, 0 loops) | pass rate | 88,33 % |
| Pi20 held-out 3-seed tests pass (60 runs) | pass rate | 93,33 % |
| Aider Polyglot 118 (seed 6011, 0 loops) | pass rate | 96,61 % |
| HumanEval+ (164) | pass@1 | 89,02 % |
| SWE-bench Verified 20 (seed 8333, límite 240 s) | pass rate | 70,00 % |

El autor reporta además mejoras relativas frente a la v4.0: +13,19 pp en BFCL v3 frente al modelo base (p = 0,0114), +0,99 pp frente a v4, 21,1 % menos tokens en Pi+MCP y 39,4 % menos tiempo de pared en Aider Polyglot. La velocidad de decodificación pasa de 213,5 tok/s (v4 por defecto) a 268,0 tok/s con `--spec-draft-n-max 5` (+25,5 %).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita para el adaptador; el autor indica que el modelo base cuantizado en UD-IQ4_XS más el LoRA v5.0 y mtp5 cabe en una RTX 5090 de 32 GB con contexto de 262.144 tokens usando `-ctk q8_0 -ctv q8_0 -fa on -ot per_layer_token_embd=CPU`.
- GPU recomendadas: RTX 5090 (32 GB) es la plataforma de referencia de las evaluaciones; no se han publicado mediciones en A100, H100 ni otras GPU.
- GPU de consumo: sí, cabe en RTX 5090 de 32 GB según el autor; no hay datos para tarjetas de 24 GB o menos.
- Opciones de despliegue: llama.cpp (b13043 o superior) con el adaptador en GGUF F16 o con las versiones fusionadas en GGUF de 2 shards; PEFT para cargar el adaptador sobre el modelo base en PyTorch; entrenamiento/ajuste con Unsloth según las etiquetas del repositorio.
- Latencia y throughput: 268,0 tok/s en decodificación con `--spec-draft-n-max 5` sobre RTX 5090 (dato del autor); no se reportan latencias de prefill ni throughput en otras configuraciones.
- Ajustes recomendados por el autor: `--presence-penalty 0.0` (valores mayores reducen las tasas de parche multi-archivo entre un 15 % y un 20 %) y `--reasoning-budget 3072`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. El autor solo compara la v5.0 con su propia v4.0 y con el modelo base "Stock" en las mismas suites:

| Modelo | Tamaño del adaptador | BFCL v3 | Aider Polyglot 118 | Velocidad decodificación |
|---|---|---|---|---|
| Pi-Agent v5.0 (este) | 25,87 MiB (r=8) | 88,85 % | 96,61 % | 268,0 tok/s (mtp5) |
| Pi-Agent v4.0 | 103,39 MiB (r=32) | ~87,86 % (+0,99 pp para v5) | 94,92 % (112/118) | 213,5 tok/s (por defecto) |
| Qwen4-35B-A3B base ("Stock") | sin adaptador | ~75,66 % (−13,19 pp para v5) | no disponible | no disponible |

No hay datos de comparación con otros adaptadores de agente de código ni con modelos de la competencia en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el adaptador declara únicamente el idioma en, por lo que el soporte multilingüe depende del modelo base y no está validado.
- Benchmarks no verificados: todos los resultados del model-index tienen `verified: false` y proceden del propio autor; deben tratarse como declaraciones no auditadas.
- Evaluaciones con tamaños de muestra pequeños en algunas suites: SWE-bench Verified solo con 20 casos, Pi20 con 60 ejecuciones y Aider Polyglot con 118 casos, lo que limita la significación estadística.
- Restricción de decodificación: el autor advierte de que `--presence-penalty > 0` degrada las tasas de parche multi-archivo entre un 15 % y un 20 %; usar 0,0 en agentes de código.
- Dependencia del modelo base: el adaptador no es autónomo; requiere Qwen/Qwen4-35B-A3B y hereda sus sesgos y riesgos de alucinación.
- Riesgo de alucinación en tool calling: aunque los benchmarks de BFCL y When2Call son altos, no se reportan tasas de invocación errónea de herramientas en producción ni evaluaciones de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado; el adaptador no incluye los pesos base.
- Sin datos de hardware fuera de RTX 5090: no hay mediciones de VRAM ni rendimiento en A100, H100 u otras GPU, lo que dificulta planificar despliegues en servidor.
- Versión mínima de llama.cpp: requiere b13043 o superior para las recetas recomendadas; versiones anteriores pueden no soportar mtp5 ni las opciones de contexto indicadas.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA
- Repositorio de GGUFs fusionados v5.0: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-GGUF
- Tag v4.0 preservado: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/tree/v4.0
- Adaptador v4 en GGUF F16: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/blob/main/Qwen4-35B-A3B-Pi-Agent-v4-LoRA-F16.gguf
- Directorio PEFT v4: https://huggingface.co/jamesarslan/Qwen4-35B-A3B-Pi-Agent-LoRA/tree/main/v4-peft
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web del autor con el informe de investigación: https://jamesarslan.com/qwen4-pi-agent
