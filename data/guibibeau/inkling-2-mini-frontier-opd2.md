# guibibeau/Inkling-2-Mini-Frontier-OPD2

## Resumen

Inkling-2-Mini-Frontier-OPD2 es un adaptador LoRA de PEFT (rango 32, alpha 32) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parametros totales y 3,4B activos, arquitectura MoE de 128 expertos). Lo desarrolla el autor independiente Guillaume Bibeau-Laviolette (`@guibibeau`) con apoyo de una beca de investigacion de Thinking Machines sobre la API Tinker. El adaptador pesa 1390,93 MB en safetensors FP32 y contiene 432 tensores.

El modelo resuelve un problema concreto: mejorar el razonamiento verificable en sintesis de codigo Rust y matematicas en doble precision (FP64) mediante destilacion online on-policy en dos etapas (OPD^2), usando como profesor un checkpoint de `Inkling-2-Small` (594B totales, 17B activos) entrenado con GRPO. Es relevante porque demuestra que un adaptador de ~1,4 GB puede cerrar el 96,4% de la brecha de Pass@4 entre un modelo de 26,4B y otro de 594B en tareas verificadas por ejecucion, con ganancias estadisticamente significativas (27 victorias, 0 derrotas, p=1e-8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (r=32, alpha=32) sobre base MoE Transformer `Inkling-2-Mini` (128 expertos); target_modules="all-linear" |
| Parametros totales | 26,4B (modelo base) + adaptador LoRA de ~1390,93 MB en FP32 |
| Parametros activos | 3,4B (heredados del base MoE) |
| Longitud de contexto | no disponible (el autor menciona un tope de generacion de 16,384 tokens en evaluacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT, 432 tensores FP32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un Transformer MoE con 128 expertos y 3,4B parametros activos de los 26,4B totales. El LoRA de rango 32 con alpha 32 modifica todas las capas lineales, incluidas las lineales de los expertos MoE y las capas de atencion. El entrenamiento se divide en dos etapas (OPD^2) sobre el dataset verificado `guibibeau/inkling-2-frontier-k20-distill` (1.409 trayectorias de Rust y matematicas FP64 verificadas por ejecucion, 10,38M tokens, sin solapamiento con evaluacion). La etapa 1 es un SFT warm-start verificado de 60 pasos con batch=4 balanceado entre cuatro familias, pesos de cluster por AST con decaimiento inverso a la raiz cuadrada, ponderacion 0,25x en digitos finales y LR coseno de 1,2e-4 a 2,4e-5. La etapa 2 es destilacion online on-policy OPD^2 de 24 pasos con rollouts G=4 verificados localmente con `rustc --test` y suites FP64, puntuados token a token por el profesor congelado de 594B mediante KL inversa (prefill-only), combinados con ventajas de resultado del verificador en `cispo` (lr=3,5e-5).

La innovacion tecnica destacable es el uso de recompensas verificables por ejecucion combinadas con destilacion on-policy desde un profesor de 594B, todo entrenado en Tinker y exportado mediante `save_weights_external()` como adaptador PEFT estandar.

## Capacidades

- Generacion de sintesis de codigo Rust verificable (`rustc --test`) y matematica numerica en FP64.
- Razonamiento de multiples pasos con estrategias de refinamiento iterativo (CEGIS-3).
- Destilacion de comportamiento de razonamiento desde un modelo profesor de 594B.
- Soporte de tool calling / function calling: no especificado en la model card.
- Soporte multilingue: no disponible.
- Modo de pensamiento extendido: no especificado; las evaluaciones reportan generaciones de hasta 16.384 tokens.

## Casos de uso

- Generacion de codigo Rust en produccion: el modelo produce modulo y tests que compilan y pasan `rustc --test`, con Compile@1 del 73,61%, lo que permite integrarlo en pipelines de CI/CD donde solo se aceptan parches verificados automaticamente.
- Automatizacion de traders y motores de liquidacion: la familia `rust_q60_60_liquidation_auction` paso de 0% a 100% de Pass@4, lo que lo hace adecuado para generar componentes de subastas de liquidacion y su logica critica.
- Microestructura de mercados financieros: `synth_cross_venue_microstructure` alcanza 91,67% de Pass@4, util para construir simuladores y calculos comparativos entre venues.
- Backtesting y netting de operaciones: aunque `rust_clmm_backrun_netting` queda en 25% de Pass@4, el adaptador mejora frente al base y permite prototipar componentes contables y de neteo que despues se revisan manualmente.
- Razonamiento matematico de doble precision: `synth_frontier_math_operators` consigue 100% de Pass@4, util para generar funciones de calculo numerico con tests FP64 asociados.
- Controladores de respuesta ante eventos extremos: `rust_crash_impulse_controller` logra 100% de Pass@4 en zero-shot, adecuado para prototipos de gestores de stress de mercado.
- Investigacion sobre destilacion on-policy: el adaptador y el dataset sirven como caso reproducible para estudiar OPD y el efecto de profesores de gran escala sobre modelos MoE pequenos.

## Benchmarks y rendimiento

Resultados sobre 72 prompts crudos mantenidos fuera del entrenamiento (12 por familia, 6 familias, sin pistas):

| Modelo | Pass@1 | Pass@4 | CEGIS-3 | Compile@1 | Tokens medios |
|---|---|---|---|---|---|
| Base Inkling-2-Mini (26,4B) | 41,67% | 48,61% | 44,44% | 45,83% | 9.071 |
| Inkling-2-Mini-Frontier-OPD2 (26,4B) | 58,33% | 86,11% | 66,67% | 73,61% | 6.840 |
| Base Inkling-2-Small (594B) | 68,06% | 87,50% | 83,33% | 83,33% | 6.554 |

Salto respecto al base de 26,4B: +16,67 pp en Pass@1 (12W/0L, p=0,00048828), +37,50 pp en Pass@4 (27W/0L, p=1e-8), +22,22 pp en CEGIS-3 y +27,78 pp en Compile@1.

Ablacion de etapas sobre el trio fronterizo mas duro (N=36):

| Etapa | Pass@1 | Pass@4 | Compile@1 | McNemar p (Pass@4 vs base) |
|---|---|---|---|---|
| Base 26,4B | 5,56% | 5,56% | 5,56% | --- |
| + SFT warm-start (60 pasos) | 30,56% | 50,00% | 61,11% | 3,052e-05 (16W/0L) |
| + OPD^2 online (24 pasos) | 22,22% | 75,00% | 50,00% | 6e-08 (25W/0L) |

Desglose por familia (N=12, Pass@4): `rust_q60_60_liquidation_auction` de 0% a 100%; `synth_multi_constraint_composition` de 16,67% a 100%; `rust_clmm_backrun_netting` de 0% a 25%; `synth_cross_venue_microstructure` de 75% a 91,67%; `rust_crash_impulse_controller` (zero-shot) de 100% a 100% con Pass@1 de 83,3% a 100%; `synth_frontier_math_operators` (zero-shot) igualmente de 100% a 100% con Pass@1 de 83,3% a 100%.

## Requisitos de hardware

- VRAM estimada solo para el adaptador: ~1,4 GB en FP32; en BF16 ~0,7 GB.
- El modelo base (26,4B totales, 3,4B activos) requiere aproximadamente 53 GB en BF16, 27-35 GB en cuantizacion de 4 bits y 14-16 GB en 8 bits, segun el esquema de cuantizacion elegido.
- GPU recomendadas: A100 80 GB o H100 para BF16; para cuantizacion 4/8 bits puede ejecutarse en RTX 4090 (24 GB) con el modelo base cuantizado y suficiente memoria para el contexto.
- Caben en consumer GPU (RTX 4090 y similares de 24 GB) unicamente si se cuantiza el base; el adaptador en si cabe en cualquier GPU.
- Opciones de despliegue: la libreria nativa es `peft` sobre Transformers; conviene fusionar el adaptador con el base antes de servir con vLLM, TGI u Ollama. GGUF y llama.cpp no estan documentados.
- Latencia y throughput: no disponibles. Los tokens medios de evaluacion por respuesta fueron 6.840 (Pass@1) frente a 9.071 del base.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Pass@4 evaluado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Frontier-OPD2 | 26,4B / 3,4B (+LoRA) | no disponible | 86,11% | Apache-2.0 | Hugging Face (guibibeau) |
| Inkling-2-Mini (base) | 26,4B / 3,4B | no disponible | 48,61% | no disponible | Hugging Face (thinkingmachines) |
| Inkling-2-Small | 594B / 17B | no disponible | 87,50% | no disponible | Hugging Face (thinkingmachines) |

No hay comparativas publicadas frente a modelos de la misma categoria fuera de la familia Inkling en la informacion disponible.

## Limitaciones y advertencias

- Truncamiento en modo greedy (T=0,0) en `rust_clmm_backrun_netting`: las generaciones promedian 15.424 tokens frente a un tope de 16.384, lo que limita el Pass@1 en esa familia a 0% y reduce el Pass@4 al 25%. El autor planea regular la longitud en la version 2.
- El entrenamiento se concentra en dominios muy especificos (Rust y matematicas FP64 financieros); no hay evaluacion publicada en MMLU, HumanEval, GSM8K, AIME, SWE ni KernelBench todavia (el autor indica que estan en curso).
- Evaluacion con N=72 y N=36, por lo que las conclusiones generales conviene validarlas con una muestra mayor.
- Riesgo de alucinacion en generaciones largas, mitigado parcialmente por verificacion automatica con `rustc --test`, no por un mecanismo interno del modelo.
- Licencia Apache-2.0 para el adaptador; la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no consta en la informacion disponible y debe verificarse antes de uso comercial.
- Al ser un adaptador PEFT, cualquier uso en produccion debe fusionarse o cargarse junto al base; el despliegue con motores de inferencia rapidos no esta documentado.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de comunidad ni validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/guibibeau/Inkling-2-Mini-Frontier-OPD2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo profesor (Inkling-2-Small): https://huggingface.co/thinkingmachines/Inkling-2-Small
- Dataset: https://huggingface.co/datasets/guibibeau/inkling-2-frontier-k20-distill
