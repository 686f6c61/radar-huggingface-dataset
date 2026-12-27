# guibibeau/Inkling-2-Mini-Frontier-OPD2

## Resumen

Inkling-2-Mini-Frontier-OPD2 es un adaptador LoRA PEFT de rango 32 (`alpha=32`) entrenado por el usuario guibibeau sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4B parámetros totales y 3,4B activos con 128 expertos. El adaptador aplica dos etapas de destilación on-policy (`OPD^2`) usando como profesor a thinkingmachines/Inkling-2-Small (594B totales, 17B activos) previamente ajustado con TeacherGRPO, a través de la API Tinker de Thinking Machines.

Resuelve un problema muy concreto: mejorar la síntesis de código Rust de precisión y las trayectorias de matemáticas FP64 en contratos de ejecución verificada, sin degradar el modelo base. El conjunto de entrenamiento, guibibeau/inkling-2-frontier-k20-distill, contiene 1.409 trayectorias verificadas por ejecución (rustc --test y verificadores Python FP64) con 10,38M de tokens y cero solapamiento con el conjunto de evaluación.

Su relevancia actual radica en dos hallazgos: por un lado, el adaptador eleva Pass@1 en el benchmark de 252 contratos del 40,87% al 59,92% (+19,05 pp, McNemar p=3,50e-11) y Pass@4 del 51,98% al 83,33%; por otro, documenta empíricamente un fenómeno de interferencia por verbosidad del profesor en destilación on-policy, con una ablación controlada que compara RL-only frente a OPD^2 con profesor de 594B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 128 expertos (modelo base); adaptador PEFT LoRA de rango 32 con alpha=32 sobre capas lineales de atención y MoE |
| Parametros totales | 26,4B en el modelo base; el adaptador LoRA ocupa 1.390,9 MB en safetensors FP32 |
| Parametros activos | 3,4B (modelo base MoE) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento y la evaluación operan con un techo de 16.384 tokens |
| Tipos de cuantizacion | FP32 (adaptador en safetensors); el punto de control fusionado se sirvió en NVFP4+BF16; MXFP8 mencionado en los bancos MoE |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT), librería peft |

## Arquitectura y entrenamiento

El adaptador se monta sobre thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos con 26,4B parámetros totales, 3,4B activos y 128 expertos. El LoRA de rango 32 (alpha=32) cubre las capas lineales de atención y las capas lineales MoE de los 128 expertos. El repositorio ocupa 1,5 GB y contiene 432 tensores LoRA en FP32: 144 de atención en BF16 y 48 bancos MoE de 128 expertos en NVFP4/MXFP8.

El entrenamiento son dos etapas de destilación on-policy (`OPD^2`): 60 pasos de SFT seguidos de 24 pasos de destilación on-policy con un profesor Inkling-2-Small de 594B (17B activos) entrenado con TeacherGRPO, ejecutado sobre la API Tinker. Los datos provienen del dataset verificado por ejecución guibibeau/inkling-2-frontier-k20-distill: 1.409 trayectorias de Rust y matemáticas FP64, 10,38M tokens, verificadas localmente con rustc --test y verificadores Python de precisión doble. La ablación controlada con la misma semilla muestra que la destilación con el profesor de 594B mejora el razonamiento matemático denso, pero perjudica la síntesis de Rust sujeta a truncamiento a 16.384 tokens, porque la distribución del profesor (rollouts de unos 15k tokens) compite contra la compresión de longitud.

## Capacidades

- Generación de código Rust con verificación por compilación y ejecución (contratos unitarios con `rustc --test`).
- Razonamiento matemático en FP64 con operadores de precisión y composición de restricciones múltiples.
- Razonamiento multi-paso con métricas de CEGIS-3 (contraejemplos guiados por búsqueda iterativa) reportadas por el autor.
- Dominio de finanzas cuantitativas: subastas de liquidación, netting de backrun CLMM y microestructura entre venues.
- Control de impulsos ante caídas de mercado (familia crash_impulse_controller, evaluada en zero-shot).
- Transferencia zero-shot a familias no vistas en entrenamiento: Pass@1 del 79,76% al 91,67% en 84 ítems no entrenados.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Generación de módulos Rust de trading verificado: el modelo produce funciones con tests unitarios que se compilan y pasan con `rustc --test`; el Compile@1 del 75% en el benchmark de 252 contratos lo hace viable para pipelines de código con verificación automática.
- Simulación de subastas de liquidación: la familia rust_q60_60_liquidation_auction pasa del 0% al 80,56% en Pass@4, por lo que el adaptador puede generar lógica de subastas de 60 segundos y 60 niveles con tests ejecutables.
- Netting de backrun en AMM CLMM: con Pass@4 del 38,89% y Compile@1 del 33,3% en rust_clmm_backrun_netting, sirve como generador de borradores que un revisor humano o un pipeline CEGIS-3 completa.
- Cálculo de microestructura entre venues: la familia synth_cross_venue_microstructure alcanza el 75% en Pass@1, útil para generar funciones de análisis de arbitraje y liquidez entre mercados.
- Prototipado de contenido matemático FP64: con 100% en Pass@4 y 89,58% en Pass@1 en synth_frontier_math_operators (zero-shot), el adaptador es adecuado para derivar rutinas de operadores numéricos sin reentrenamiento.
- Evaluación de estrategias de control de riesgo en caídas: la familia crash_impulse_controller llega al 100% en Pass@4 y 94,44% en Pass@1, útil para generar controladores de impulsos ante movimientos abruptos.
- Servicio local de generación de código en hardware de consumo: según el autor, el checkpoint fusionado de 19 GB en NVFP4+BF16 se sirve con SGLang nativo y cabe en una GPU de 24 GB.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 252 contratos disjuntos (`N=252`, prompts crudos, verificación con `rustc --test` y verificadores FP64):

| Modelo (N=252) | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios (Pass@1) |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26,4B) | 40,87% (103/252) | 51,98% (131/252) | 41,67% (105/252) | 45,63% (115/252) | no disponible |
| Inkling-2-Mini-Frontier-OPD2 (26,4B) | 59,92% (151/252) | 83,33% (210/252) | 62,30% (157/252) | 75,00% (189/252) | 6.312 |
| Incremento emparejado (McNemar exacto) | +19,05 pp (53W/5L, p=3,50e-11) | +31,35 pp (81W/2L, p=7,21e-22) | +20,63 pp (57W/5L, p=3,07e-12) | +29,37 pp (79W/5L, p=3,40e-18) | no aplica |

Desglose por familia (corrección Holm-Bonferroni):

| Familia | n | Entrenada | Pass@4 base | Pass@4 OPD2 | Pass@1 (base -> OPD2) | p Holm |
|---|---|---|---|---|---|---|
| rust_q60_60_liquidation_auction | 36 | Sí | 0,00% | 80,56% (29/36) | 0,00% -> 22,22% | 2,0e-8 |
| synth_multi_constraint_composition | 48 | Sí | 25,00% | 87,50% (42/48) | 12,50% -> 54,17% | 3,5e-7 |
| rust_clmm_backrun_netting | 36 | Sí | 0,00% | 38,89% (14/36) | 0,00% -> 11,11% | 0,00049 |
| synth_cross_venue_microstructure | 48 | Sí | 75,00% | 85,42% (41/48) | 62,50% -> 75,00% | 0,1875 |
| rust_crash_impulse_controller | 36 | No (zero-shot) | 97,22% | 100,00% (36/36) | 75,00% -> 94,44% | 1,0 |
| synth_frontier_math_operators | 48 | No (zero-shot) | 100,00% | 100,00% (48/48) | 83,33% -> 89,58% | 1,0 |

Transferencia zero-shot agregada en 84 ítems no entrenados: Pass@1 del 79,76% (67/84) al 91,67% (77/84) (+11,90 pp, p=0,0309); Compile@1 del 83,33% al 96,43% (+13,10 pp, p=0,0074); Pass@4 del 100% (84/84).

Comparativa estratificada `N=72` (12 por familia, misma semilla) frente al profesor de 594B y a la ablación RL-only:

| Modelo (N=72) | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios (Pass@1) |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26,4B) | 41,67% | 48,61% | 44,44% | 45,83% | 9.071 |
| Ablación: SFT (60) + RL de verificador (24, w_opd=0) | 61,11% | 84,72% | 69,44% | 81,94% | 5.936 (-34,6%) |
| Inkling-2-Mini-Frontier-OPD2 (SFT 60 + OPD^2 594B 24) | 58,33% | 86,11% | 66,67% | 73,61% | 6.840 (-24,6%) |
| Referencia: Base Inkling-2-Small (594B) | 68,06% | 87,50% | 83,33% | 83,33% | 6.554 |

## Requisitos de hardware

- El adaptador LoRA en safetensors FP32 ocupa 1,5 GB, por lo que se necesita además cargar el modelo base Inkling-2-Mini de 26,4B parámetros (el repositorio del adaptador no incluye los pesos base).
- Según el autor, la fusión de los 432 tensores LoRA en un checkpoint NVFP4+BF16 ocupa 19 GB y se sirve de forma nativa con SGLang.
- Con 19 GB de peso cuantizado cabe en GPU de consumo de 24 GB de VRAM (RTX 4090, RTX 3090) para ejecución en precisión reducida; en BF16 completo el peso base ronda los 52,8 GB y exige A100 80 GB, H100 o configuración multi-GPU.
- Opciones de despliegue documentadas: SGLang (servido nativo en NVFP4+BF16). La librería del adaptador es peft. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.
- El entrenamiento se realizó sobre la API Tinker de Thinking Machines; no se indican requisitos de hardware propios para entrenar el adaptador.

## Comparativa con modelos similares

| Modelo | Parámetros (total / activos) | Contexto | Pass@4 (N=252) | Pass@1 (N=252) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Base Inkling-2-Mini | 26,4B / 3,4B | no disponible (techo 16.384 en eval) | 51,98% | 40,87% | no disponible | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-Frontier-OPD2 | 26,4B / 3,4B + LoRA r32 | no disponible (techo 16.384 en eval) | 83,33% | 59,92% | Apache 2.0 | Hugging Face (guibibeau/Inkling-2-Mini-Frontier-OPD2) |
| Inkling-2-Small (profesor) | 594B / 17B | no disponible | 87,50% (N=72) | 68,06% (N=72) | no disponible | Hugging Face (thinkingmachines/Inkling-2-Small) |
| Ablación RL-only (misma base) | 26,4B / 3,4B | no disponible | 84,72% (N=72) | 61,11% (N=72) | Apache 2.0 (dataset/adaptador) | No publicado como repositorio separado |

## Limitaciones y advertencias

- Sesgos: no han sido evaluados ni documentados por el autor; los datos de entrenamiento se limitan a Rust y finanzas cuantitativas.
- Riesgo de alucinación: el modelo genera código y trayectorias verificadas por ejecución, pero el 40,08% de Pass@1 falla en el benchmark de 252 contratos, por lo que en producción se requiere verificación con compilador y tests.
- Sesgo de truncamiento: en la familia de Rust con truncamiento largo, la destilación con el profesor de 594B empeora la compresión de longitud (Pass@1 greedy 22,22% frente a 44,44% en RL-only, p=0,0078), porque el profesor produce rollouts de ~15k tokens cerca del techo de 16.384.
- Dominio estrecho: la mejora se concentra en Rust, matemáticas FP64 y microestructura financiera; no hay evidencias de mejora en conversación general ni en otros lenguajes de programación.
- Idiomas soportados: no disponibles; no se documenta soporte multilingüe.
- Licencia: el adaptador es Apache 2.0, pero la licencia del modelo base thinkingmachines/Inkling-2-Mini no aparece en la información proporcionada y debe consultarse antes de uso comercial.
- Requiere cargar el modelo base de 26,4B además del adaptador de 1,5 GB; no es un modelo autónomo.
- Población de evaluación pequeña y de un único autor: `N=252` y `N=72`, sin revisión externa ni evaluación independiente publicada.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento estructurado, por lo que no debe asumirse en integraciones de producción.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Frontier-OPD2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill
- Plataforma Tinker de Thinking Machines: no disponible en el enlace proporcionado (mencionada como API de entrenamiento)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada
