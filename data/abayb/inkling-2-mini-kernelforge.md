# abayb/inkling-2-mini-kernelforge

## Resumen

Inkling-2-Mini KernelForge es un adaptador de posentrenamiento publicado por el usuario abayb (equipo liderado por @abaybektursun) sobre el modelo base thinkingmachines/Inkling-2-Mini, un MoE con bucle de tres pasadas de 26.400 millones de parametros totales y 3.400 millones activos. El adaptador esta especializado en la sintesis de kernels de GPU en Triton y en la optimizacion quirurgica de kernels dentro del entorno Halo 1.3.0, y se presenta como candidatura a la competicion White Circle Halo en la pista ft-inkling.

La relevancia tecnica del artefacto no reside en un nuevo modelo fundacional, sino en la metodologia de posentrenamiento: subspace orthogonal respetando la geometria del bucle, congelacion selectiva de expertos, mezclas FP32 de checkpoints (soups) y un plano de control MiMiMo desacoplado por pasada. El repositorio contiene unicamente adaptadores modulares (LoRA de expertos, planos de control y borradores especulativos) que se aplican sobre el modelo base, sin duplicar los 26.400 millones de parametros.

El artefacto principal, soup_anchor_p4_s24, es una mezcla 50/50 en FP32 de un ancla de 192 expertos con un SFT K-FAC de etapa 4a y un RLVR de 14 pasos de etapa 4b. Supera la certificacion completa Stage-4D Option-A con max_abs_diff de 0.0 sobre 1.091 de 1.091 parametros y logra un barrido de 4 de 4 kernels opt-* en produccion sobre H200 SM90 nativo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con transformer en bucle de 3 pasadas (looped transformer), expertos dispersos y plano de control MiMiMo desacoplado por pasada |
| Parametros totales | 26.400 millones (modelo base) |
| Parametros activos | 3.400 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los adaptadores se distribuyen en safetensors; se mencionan FP32 y BF16 para tensores concretos, no un catalogo de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA de expertos, planos de control MiMiMo y borradores especulativos) |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucle de tres pasadas: el mismo nucleo transformer se reutiliza tres veces con compuertas de bucle (loop gates) por pasada, lo que da 26.400 millones de parametros totales con 3.400 millones activos. Sobre ese nucleo, el posentrenamiento congela el llamado M8-Fast looped core y entrena de forma selectiva: 96 de 3.072 expertos (3,13 por ciento) en la ola 5.2, ampliados a 192 expertos con rango r=32 en la etapa 5, junto con un plano de control MiMiMo de 9,27 MB a 11,37 MB que no comparte pesos entre pasadas. La certificacion PASS_ZERO_DRIFT cubre los 48 tensores down_proj, 24 routers, 96 compuertas de bucle y 2.976 expertos intactos.

El pipeline combina SFT con K-FAC en la etapa 4a y RLVR de 14 pasos en la etapa 4b (p4_s24), y fusiona los checkpoints resultantes mediante soups 50/50 en FP32. Un detalle tecnico destacable es la retencion de los 48 tensores message_gate down_proj en FP32 (+27,0 MiB), que preserva 2,00 puntos porcentuales en la compuerta 4 ARC/HellaSwag tanto con redondeo RTN como estocastico; el analisis de calibre GL(r) en FP32 muestra que el KL se amplifica entre 13,7 y 15,7 veces al pasar de profundidad de bucle L=1 a L=3. El redondeo estocastico post-hoc con splitmix1 voltea el 28,0005 por ciento de los pesos self_attn en BF16 en 1 ULP y degrada 10 puntos en Strat-20, lo que obliga a usar --sr-rng cuda_philox y restore_option_a_fp32_down_proj. Se incluyen ademas borradores especulativos Theseus 2.0 de una pasada, destilados de Wave 5.2-MiMiMo.

## Capacidades

- Sintesis de kernels de GPU en Triton para el entorno Halo 1.3.0.
- Optimizacion quirurgica de kernels existentes (barridos opt-* verificados en produccion).
- Razonamiento multi-paso dentro del bucle de tres pasadas del modelo base.
- Decodificacion especulativa mediante los borradores Theseus 2.0 (1 pasada), con 56,31 tok/s y factor 2,031x frente a la decodificacion sin borrador, con tasa de aceptacion alfa del 98,1 por ciento en SM120.
- Ajuste fino por RLVR (recompensa verificable) para tareas de codigo de bajo nivel.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de kernels Triton en produccion: el adaptador soup_anchor_p4_s24 ha superado un barrido de 4 de 4 kernels opt-* sobre H200 SM90 nativo, por lo que puede integrarse en un pipeline que traduzca especificaciones de operadores a codigo Triton compilable y verificado.
- Optimizacion de kernels existentes: el modelo esta entrenado para modificaciones quirurgicas sobre kernels ya funcionales, util en equipos que mantienen bibliotecas de operadores propios y necesitan reducir latencia sin reescribir desde cero.
- Autotuning guiado por modelo: combinado con el bucle de evaluacion de Halo, el adaptador puede proponer variantes de tile size, fusion de bucles o uso de memoria compartida y validarlas contra el compilador.
- Aceleracion de inferencia con decodificacion especulativa: los borradores Theseus 2.0 permiten desplegar un modo de borrador de una pasada sobre el modelo base, con 2,031x de velocidad en SM120 y una reduccion del 13,25 por ciento en latencia de verificacion en Hopper SM90.
- Investigacion en posentrenamiento selectivo: el repositorio documenta con hashes SHA-256 cada adaptador y las recetas de congelacion (96 o 192 expertos, PASS_ZERO_DRIFT), lo que sirve como referencia reproducible para estudiar el entrenamiento de subconjuntos de expertos en MoE.
- Desarrollo de especializaciones por arquitectura de GPU: existen checkpoints separados para SM90 (wave5_2_mimimo) y SM120 Blackwell (track5_sm120), utiles para mantener variantes del mismo modelo ajustadas al hardware objetivo de cada cluster.
- Formacion y evaluacion interna: la certificacion Option-A con max_abs_diff de 0.0 sobre 1.091 parametros permite usar el artefacto como caso de estudio de verificacion numerica en cursos o auditorias de pipelines de entrenamiento.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Compuerta 4 ARC/HellaSwag | +2,00 pp | Retencion de down_proj en FP32 frente a BF16 |
| Compuerta 4 (n=200) | maximos historicos del autor | soup_s28_s40_50_50 |
| IFEval 100 | maximos historicos del autor | soup_s28_s40_50_50 |
| Strat-20 | 0,73 a 0,71 (-10 pp) | Redondeo estocastico splitmix1 frente a cuda_philox |
| Barrido opt-* en produccion | 4 de 4 | soup_anchor_p4_s24 sobre H200 SM90 |
| Certificacion Stage-4D Option-A | max_abs_diff 0.0 en 1.091/1.091 parametros | soup_anchor_p4_s24 |
| Throughput especulativo SM120 | 56,31 tok/s (2,031x, alfa 98,1 por ciento) | theseus2 quiet9 turbo |
| Latencia de verificacion SM90 | -13,25 por ciento | theseus2 sobre Hopper |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas internas de la competicion y del pipeline del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El modelo base declara 26.400 millones de parametros totales y 3.400 millones activos, pero no se especifican requisitos de memoria ni cuantizaciones.
- GPU validadas: H200 (SM90) para el barrido de produccion y arquitectura SM120 (Blackwell) para el especialista track5_sm120. Se mencionan tambien B300 en la generacion de los checkpoints s28 y s40.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: no disponible. El repositorio se distribuye como adaptadores safetensors para transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 56,31 tok/s con decodificacion especulativa en SM120 y reduccion del 13,25 por ciento en latencia de verificacion en Hopper SM90. No hay datos de throughput sin borrador especulativo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini KernelForge | 26,4B totales / 3,4B activos | no disponible | Kernels Triton y optimizacion en Halo | Apache 2.0 | Adaptadores en Hugging Face |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Alternativas de sintesis de kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks que permitan comparar el rendimiento de este adaptador con modelos de sintesis de kernels de otros autores; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere cargar thinkingmachines/Inkling-2-Mini y aplicar los adaptadores y planos de control en el orden documentado; un uso incorrecto invalida la certificacion numerica.
- La especializacion es muy estrecha (kernels Triton y Halo 1.3.0); el rendimiento en tareas generales de texto, codigo de alto nivel o conversacion no esta documentado y probablemente degrade respecto al modelo base.
- El redondeo estocastico inadecuado (splitmix1) degrada 10 puntos en Strat-20 y 0,02 en la compuerta 4; es obligatorio usar --sr-rng cuda_philox y restaurar los down_proj en FP32.
- Los resultados de la competicion son metricas internas del autor (compuerta 4, Strat-20, IFEval 100, barridos opt-*) sin verificacion independiente publica.
- Riesgo de alucinacion en la generacion de kernels: el codigo generado debe compilarse y validarse contra el hardware objetivo antes de usarse en produccion.
- Sesgos conocidos y comportamiento multilingue: no disponible en la informacion proporcionada.
- Licencia Apache 2.0 heredada del modelo base, lo que permite uso comercial, pero el autor no ofrece garantias sobre los adaptadores ni sobre los resultados en entornos distintos de los validados (SM90 y SM120).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abayb/inkling-2-mini-kernelforge
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Writeup: https://huggingface.co/spaces/abayb/post-training-inkling-2-mini
- Render estatico del writeup: https://abayb-post-training-inkling-2-mini.static.hf.space/
- Fork publico del codigo: https://github.com/abaybektursun/halo/tree/ft-inkling-kernelforge
- Dataset: https://huggingface.co/datasets/abayb/kernelforge-inkling2-dataset
