# chleba/Breadory2.0-4B-lora

## Resumen

Breadory2.0-4B-lora es un adaptador LoRA de PEFT publicado por el usuario chleba sobre el modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16. No es un modelo independiente, sino un conjunto de pesos de adaptacion (70 modulos attn_mlp en BF16, rango 24, alpha 48, con rsLoRA activado) que ocupa unos 76 MB y se aplica al transformer recurrente ("looped transformer") de Nvidia. El adaptador se entrena de forma 100 % on-policy partiendo del base intacto, sin destilacion de profesores externos.

El modelo base pertenece a la familia Dory2 de Nemotron Labs, un transformer recurrente que reutiliza 24 capas recurrentes k veces (k = 1, 2 o 4), lo que da lugar a 52, 76 o 100 capas virtuales. Sobre esa arquitectura, el adaptador incorpora un esquema que el autor denomina MoJEPA v5, etiquetado como jepa / jepa-rsi, y un amortiguamiento del learning rate de 0,5x en las capas recurrentes (L14 a L37) para estabilizar el entrenamiento a profundidades de bucle elevadas.

La relevancia practica del artefacto esta en que los autores reportan mejoras verificadas frente al base en tareas de razonamiento, abstencion, generacion creativa de codigo web/3D y escalado de profundidad de bucle, manteniendose como un adaptador PEFT estandar que puede fusionarse (merge) en pesos BF16 sin hooks de inferencia personalizados. El autor recomienda ademas un motor de inferencia propio, BreadGin, que explota la arquitectura recurrente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rsLoRA) sobre transformer recurrente con bucle ("looped transformer") |
| Parametros totales | 4B (heredados del modelo base Dory2.0-4B; no disponible el desglose exacto del adaptador, 70 modulos target) |
| Parametros activos | No aplica (no es MoE; la recurrencia k si varia el coste computacional por token) |
| Longitud de contexto | No disponible (el modelo base no lo especifica en la informacion proporcionada; el autor menciona entrenamiento con hasta 7.168 tokens) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en BF16; cuantizacion del merge no especificada) |
| Idiomas soportados | Ingles (en) |
| Licencia | Other; licencia nombrada openmdw-1.1 (https://openmdw.ai/license/1-1/) |
| Formato de pesos | PEFT safetensors (adaptador); el autor publica tambien el merge BF16 bit-exacto en chleba/Breadory2.0-4B |

## Arquitectura y entrenamiento

El modelo hereda de NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 un diseno de transformer recurrente ("looped transformer"): 14 capas de entrada + 24 capas recurrentes reutilizadas k veces + 14 capas de salida, lo que genera 52, 76 o 100 capas virtuales para k = 1, 2 o 4 respectivamente. El adaptador es un rsLoRA con rangos configurados (r=24, alpha=48, use_rslora=true) sobre 70 matrices attn_mlp en BF16, con un total de 76 MB.

El entrenamiento se realizo a partir del modelo base sin modificar, de forma 100 % on-policy y sin destilacion externa, con datos generados por el propio modelo (evaluados y filtrados). Se aplico un amortiguamiento del 0,5x en el learning rate de las capas recurrentes (L14-L37) y un regimen de "mixed-k looped RFT" con k en {1, 2, 4}, para que el adaptador no degrade el rendimiento en los bucles mas profundos. El autor reporta que la divergencia KL entre k=4 y k=2 se mantiene en 0,964x (Step-0 KL = 0,0), lo que indica estabilidad del adaptador a todas las profundidades.

El dataset de entrenamiento consistio en 922 trazas en 22 dominios, harvestadas on-policy y decontaminadas contra los benchmarks de evaluacion (Frontier Canary, OpenFrontier Mini, Three Nicefy y Matilda-24), incluyendo context distillation de director creativo para escenas 3D/Web de hasta 7.168 tokens.

## Capacidades

- Generacion de texto en ingles con capacidades de razonamiento marcadas mediante etiquetas think.
- Razonamiento en dominios de abstencion, low-refusal, CLI/SWE y tareas STEM (con rendimiento bajo en estas ultimas).
- Generacion de codigo web interactivo y escenas 3D (HTML, SVG, Three.js) en una sola consulta.
- Soporte de tool calling: no disponible explicitamente en la informacion.
- Soporte de agentes y razonamiento multi-paso: implicitamente, mediante cadenas de razonamiento largas; no se documentan APIs de agentes.
- Capacidad multilingue: solo ingles segun la etiqueta de idioma.
- Comportamiento de bucle (loop depth) ajustable en inferencia entre k = 1, 2 y 4, lo que permite intercambiar rendimiento y velocidad/calidad segun el motor BreadGin.
- Compatible con el motor de inferencia BreadGin (no oficial de Hugging Face), ademas de la infraestructura PEFT/Transformers estandar.

## Casos de uso

- Razonamiento asistido con profundidad ajustable: en tareas donde se requiere un extra de computo por token, se puede ejecutar el modelo con k=2 o k=4 (76 o 100 capas virtuales) para mejorar la tasa de exito en benchmark como Frontier Canary (de 25 % base a 35 % con el adaptador).
- Generacion de prototipos web interactivos: el adaptador saca del bloqueo de la etiqueta think al modelo y produce HTML/SVG/Three.js completos (4.537 caracteres medios de codigo frente a 0 del base), util para herramientas de creacion rapida de prototipos.
- Evaluacion de modelos con comportamiento de abstencion: en tareas de "of_abstention" pasa de 75 % a 91,7 % y en "of_low_refusal" de 91,7 % a 100 %, lo que lo hace util como modelo de investigacion para estudios sobre calibracion y rechazo.
- Investigacion sobre transformers recurrentes: sirve como caso de referencia para estudiar el efecto de adaptadores LoRA sobre modelos con bucles de profundidad variable, dado que el autor publica metricas de KL entre k=1/2/4.
- Inferencia en produccion en una GPU consumer con cuantizacion del merge BF16: al ser un adaptador de 76 MB fusionable en 4B, permite desplegar el comportamiento ajustado sin anadir coste de memoria respecto al base.
- Generacion de tareas CLI/SWE de baja complejidad: en of_swe_cli el adaptador mejora de 16,7 % a 20,8 % y reduce a la vez el numero de tokens consumidos (3.563 a 2.975 de media), lo que ayuda a reducir coste por consulta en pipelines de evaluacion.

## Benchmarks y rendimiento

| Suite (pesos fusionados, sin juez LLM) | Base Dory2.0-4B-BF16 | Breadory2.0-4B | Delta verificado |
|---|---|---|---|
| Frontier Reasoning Canary (n=100, 13 dominios, k=2) | 25,0 % (67 % spirals) | 35,0 % (38 % spirals) | +10,0 % |
| Held-Out OpenFrontier Mini-Eval (n=120, 7 dominios, k=2) | 21,67 % (89 caps, 3.407 tok) | 25,00 % (77 caps, 3.044 tok) | +3,33 % (6W/2L, 0/7 regresiones) |
| Creative 3D & Interactive Web, Three Nicefy (n=14, 6144 tok, k=2) | 0,0 % (0 chars) | 28,6 % (4.537 chars) | +28,6 %; web_creative_html 66,7 % |
| Matilda-24 Stratified Check (n=72, 24/24 benches, k=2) | 58,33 % (12,3 min) | 58,33 % (9,4 min) | 0,00 % (24 % mas rapido; 2W/2L/20T) |

Escalado por profundidad de bucle (Dry Test L-2, n=30):

| k | Capas virtuales | Velocidad SM80 BreadGin (1 GPU / 4xDP1) | Base | Breadory (fusionado) | Delta |
|---|---|---|---|---|---|
| 1 | 52 | 140,5 / 551,8 tok/s | 20,0 % | 36,7 % | +16,7 % |
| 2 | 76 | 101,1 / 398,7 tok/s | 26,7 % | 33,3 % | +6,7 % |
| 4 | 124 | 64,1 / 253,8 tok/s | 36,7 % | 40,0 % | +3,3 % |

Desglose OpenFrontier Mini-Eval por dominio (n=120): of_abstention 75,0 % -> 91,7 %; of_low_refusal 91,7 % -> 100,0 %; of_swe_cli 16,7 % -> 20,8 %; of_cyber/of_kernel/of_math/of_science 2,8 % -> 2,8 % (sin cambios).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 4 GB en BF16 para el modelo base fusionado con el adaptador (el adaptador en si suma 76 MB). Con cuantizacion GGUF no se especifica soporte; no disponible.
- GPU recomendadas: Nvidia A100 o H100 para despliegues a escala; el autor reporta velocidades en SM80 (tarjetas Ampere, p. ej. A100) usando BreadGin, con 140,5 tok/s a k=1 (1 GPU) y hasta 551,8 tok/s con 4x DP1.
- GPU consumer: el modelo base de 4B en BF16 cabe en GPUs consumer con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) siempre que se disponga de suficiente VRAM para contexto largo; no se han publicado cifras especificas para consumption en la informacion disponible.
- Despliegue: motor recomendado BreadGin (https://github.com/Chleba/breadgin); por ser PEFT estandar es compatible teoricamente con Transformers, PEFT y llama.cpp si se exporta a GGUF, aunque no se documenta en la ficha. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput: las cifras de velocidad anteriores (tok/s) se reportan por el autor para BreadGin en SM80; no se aportan p50/p95 ni detalles de batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (base) | 4B | no disponible | Frontier Canary 25,0 %; OpenFrontier 21,67 %; Three Nicefy 0,0 % | no disponible en la informacion | Hugging Face |
| chleba/Breadory2.0-4B (merge) | 4B | no disponible | Frontier Canary 35,0 %; OpenFrontier 25,00 %; Three Nicefy 28,6 % | openmdw-1.1 | Hugging Face |
| chleba/Breadory2.0-4B-lora (adaptador) | 4B base + 76 MB LoRA | no disponible | Mismas metricas del merge (70/70 bit-exact BF16) | openmdw-1.1 | Hugging Face |

No se dispone de datos comparativos con modelos de otra categoria (p. ej. Qwen, Llama, Mistral) en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Riesgo de alucinacion: no se aportan metricas de calibracion ni tasas de alucinacion; el autor reporta abstencion mejorada en un dominio concreto, pero no es una garantia general.
- Rendimiento muy bajo en tareas STEM (of_cyber, of_kernel, of_math, of_science: 2,8 % en todos ellos), lo que limita su uso en aplicaciones tecnicas exigentes.
- El adaptador depende de la arquitectura recurrente especifica del modelo base (k variable); aplicarlo a otro base distinto o con otro numero de bucles no esta soportado.
- Los datos de benchmarks son auto-reportados por el autor en su model card; no se aporta verificacion externa ni evaluacion por terceros.
- Licencia openmdw-1.1: las condiciones exactas de uso comercial y redistribucion deben consultarse en el enlace de licencia; no se resumen en la ficha.
- El uso de la etiqueta think en tareas de chat puede provocar truncamiento si no se configura max_tokens suficiente (el autor observa 14/14 truncamientos en el base con 6144 tokens), incluso con el adaptador en escenarios creativos.
- El modelo se ha creado el 30 de diciembre de 2026 y tiene 0 descargas y 0 likes; no hay evidencia publica de uso en produccion.
- Posible dependencia de versiones concretas de Transformers/PEFT para cargar el adaptador (rsLoRA); no se documenta una matriz de compatibilidad.

## Enlaces

- Adaptador LoRA: https://huggingface.co/chleba/Breadory2.0-4B-lora
- Modelo fusionado: https://huggingface.co/chleba/Breadory2.0-4B
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Motor de inferencia BreadGin: https://github.com/Chleba/breadgin
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Paper o blog adicional: no disponible en la informacion proporcionada
