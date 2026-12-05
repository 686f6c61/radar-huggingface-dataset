# CanadaApollo6/Qwen3.8-27B-DFlash2

## Resumen

Qwen3.8-27B-DFlash2 es un modelo borrador (draft model) para decodificación especulativa, no un modelo de lenguaje autónomo. Lo desarrolla Inco AI (repositorio original en `incoai/Qwen3.8-27B-DFlash2`, con espejos en `z-lab` y en la cuenta `CanadaApollo6` que nos ocupa) y está diseñado para acelerar la inferencia del modelo objetivo `Qwen/Qwen3.8-27B` mediante la técnica DFlash 2, un esquema de block diffusion que predice bloques completos de tokens en una sola pasada.

La relevancia del artefacto es práctica: la decodificación especulativa es hoy una de las palancas más eficaces para reducir coste por token en producción, y DFlash 2 mejora los mecanismos integrados del propio Qwen3.8 (su MTP de siete tokens) y a otros drafters de la comunidad como DSpark. Según la model card, con un tamaño de bloque de 8 consigue aceleraciones de hasta 3,43× frente a decodificación autorregresiva en concurrencia 1 y mantiene ganancias de 1,01×–1,45× en concurrencia 32, donde la mayoría de los drafters pierden rendimiento.

El checkpoint pesa 3,8 GB y contiene 1.924.404.480 parámetros según los safetensors publicados, lo que lo sitúa en el rango de los ~1,9 mil millones de parámetros. La licencia es Apache-2.0 y requiere motores con soporte explícito para el algoritmo DFLASH (SGLang o una build concreta de vLLM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador con backbone de block diffusion y convoluciones dinámicas de dos tomas (two-tap dynamic convolutions); selector ligero de trayectoria sobre candidatos por posición |
| Parametros totales | 1.924.404.480 (según safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo objetivo Qwen3.8-27B, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión original) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

DFlash 2 es un drafter de difusión por bloques para decodificación especulativa. En lugar de generar tokens de uno en uno, predice un bloque completo en una sola pasada y conserva los mejores candidatos en cada posición; después, un selector ligero traza una trayectoria coherente a través de esos candidatos. Las convoluciones dinámicas de dos tomas en el backbone evitan que la calidad del borrador decaiga hacia el final del bloque, un problema habitual en drafters paralelos. La decodificación es sin pérdida: la salida greedy coincide exactamente con la del modelo objetivo y el muestreo preserva su distribución.

El checkpoint es un fine-tune sobre `Qwen/Qwen3.8-27B` según los metadatos de Hugging Face, y se distribuye como modelo borrador acoplado a ese objetivo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO específicas para el drafter. La evaluación publicada se realizó con SGLang sobre una NVIDIA H200, FlashAttention 3 para atención del objetivo y del borrador, tamaño de bloque 8 (7 tokens borrador por paso de verificación), parámetros de muestreo recomendados por Qwen3.8 (temperatura 1.0, top-p 0.95, top-k 20) con esfuerzo de razonamiento `xhigh` y un máximo de 4096 tokens nuevos.

## Capacidades

- Generación especulativa de tokens: propone bloques de hasta 7 tokens borrador por paso de verificación para que el modelo objetivo los valide en paralelo.
- Decodificación sin pérdida: la salida greedy es idéntica a la del objetivo y el muestreo conserva la distribución, por lo que no altera la calidad final.
- Aceleración de razonamiento, matemáticas y código: los benchmarks reportados cubren GSM8K, MATH-500, HumanEval, MBPP y MT-Bench.
- Integración con motores de inferencia: soporte nativo en SGLang (`--speculative-algorithm DFLASH`) y en vLLM mediante `--speculative-config` con método `dflash`.
- No soporta tool calling, function calling, agentes ni capacidades multimodales por sí mismo: esas capacidades pertenecen al modelo objetivo Qwen3.8-27B, no al drafter.
- No es un modelo conversacional: no debe desplegarse como endpoint de chat independiente.

## Casos de uso

- Servicio de chat o asistente con Qwen3.8-27B en producción: desplegar el objetivo con DFlash 2 como drafter en SGLang reduce la latencia por token hasta 3,43× en concurrencia 1, lo que se traduce directamente en menor tiempo hasta el primer token completo de respuesta y menor coste por petición.
- Generación de código en pipelines de CI/CD: HumanEval y MBPP son los escenarios con mayor aceleración medida (3,11× y 3,29× en concurrencia 1), adecuados para tareas de autocompletado y generación de tests donde el throughput importa.
- Razonamiento matemático por lotes: GSM8K y MATH-500 alcanzan 3,43× y 3,34× de speedup con concurrencia 1, útil en procesos de evaluación o generación de soluciones a gran escala.
- Reducción de coste en despliegues con GPU H200 o H100: el drafter añade 3,8 GB de pesos y un coste computacional acotado por paso, pero multiplica el throughput del objetivo, lo que rebaja el coste por millón de tokens en cargas interactivas.
- Servicio multi-tenant con concurrencia moderada (8 peticiones simultáneas): DFlash 2 mantiene 2,27×–2,85× de aceleración, mientras que MTP y DSpark caen por debajo de 2,3×, lo que lo hace preferible en APIs con tráfico real.
- Evaluación comparativa de técnicas de decodificación especulativa: sirve como referencia reproducible para medir acceptance length y throughput frente a MTP y DSpark con los mismos prompts y parámetros de muestreo.

## Benchmarks y rendimiento

Los datos publicados miden el rendimiento del sistema completo (objetivo + drafter), no la calidad del drafter de forma aislada. La acceptance length es la media por petición de tokens de completion dividida entre pasos de verificación.

| Tarea | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: |
| GSM8K | 5,02 | 4,36 | 5,46 |
| MATH-500 | 4,72 | 3,92 | 5,28 |
| HumanEval | 3,91 | 3,30 | 4,39 |
| MBPP | 3,99 | 3,51 | 4,79 |
| MT-Bench | 3,74 | 3,01 | 4,10 |

Throughput en concurrencia 1 (tokens de salida por segundo, con speedup frente a autorregresivo entre paréntesis):

| Tarea | Autorregresivo | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 68,9 | 178,5 (2,59×) | 185,3 (2,69×) | 236,1 (3,43×) |
| MATH-500 | 69,0 | 172,8 (2,51×) | 174,5 (2,53×) | 230,7 (3,34×) |
| HumanEval | 69,0 | 151,9 (2,20×) | 159,9 (2,32×) | 214,6 (3,11×) |
| MBPP | 69,0 | 153,1 (2,22×) | 163,3 (2,37×) | 226,9 (3,29×) |
| MT-Bench | 68,9 | 134,9 (1,96×) | 137,6 (2,00×) | 184,0 (2,67×) |

Throughput en concurrencia 32 (tokens de salida por segundo, con speedup entre paréntesis):

| Tarea | Autorregresivo | MTP | DSpark | DFlash 2 |
| :--- | ---: | ---: | ---: | ---: |
| GSM8K | 1.329,8 | 1.381,1 (1,04×) | 1.506,5 (1,13×) | 1.922,5 (1,45×) |
| MATH-500 | 1.505,8 | 1.415,6 (0,94×) | 1.429,0 (0,95×) | 1.951,8 (1,30×) |
| HumanEval | 1.546,5 | 1.296,8 (0,84×) | 1.330,1 (0,86×) | 1.799,0 (1,16×) |
| MBPP | 1.507,7 | 1.314,9 (0,87×) | 1.361,3 (0,90×) | 1.886,8 (1,25×) |
| MT-Bench | 1.507,4 | 1.159,7 (0,77×) | 1.115,5 (0,74×) | 1.525,3 (1,01×) |

En concurrencia 8, DFlash 2 alcanza 1.328,7 tok/s en GSM8K (2,84×), 1.368,3 en MATH-500 (2,85×), 1.291,5 en HumanEval (2,67×), 1.328,0 en MBPP (2,78×) y 1.090,2 en MT-Bench (2,27×). El patrón es claro: MTP y DSpark pierden rendimiento frente a autorregresivo a concurrencia 32, mientras que DFlash 2 sigue por encima en todas las tareas salvo MT-Bench, donde queda prácticamente empatado (1,01×).

## Requisitos de hardware

- VRAM adicional para el drafter: aproximadamente 3,8 GB en precisión original (tamaño del repo); no se publican cuantizaciones GGUF ni AWQ/GPTQ de este checkpoint.
- GPU de referencia en la evaluación: NVIDIA H200, con FlashAttention 3 tanto en objetivo como en borrador.
- GPU recomendadas: H200 o H100 para el sistema completo con Qwen3.8-27B; el drafter por sí solo cabe en GPUs consumer de gama alta (RTX 4090 de 24 GB, RTX 3090 de 24 GB) junto con el objetivo solo si este se cuantiza agresivamente y se reparte en varias GPU.
- Cabe en consumer GPU: el drafter sí; el sistema completo con Qwen3.8-27B en BF16 no cabe en una sola GPU consumer.
- Despliegue: SGLang (instalación desde git con `sglang[all]`) o vLLM desde la build del PR 52816. No se documenta soporte en llama.cpp, Ollama ni TGI para el algoritmo DFLASH.
- Latencia y throughput: ver tabla de benchmarks; con 7 tokens borrador por paso de verificación y bloque de 8, la acceptance length medida va de 4,10 (MT-Bench) a 5,46 (GSM8K).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Acceptance length (GSM8K) | Speedup concurrencia 1 (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DFlash 2 (este) | Drafter block diffusion | 1,92 B | 5,46 | 3,43× | Apache-2.0 | HF (incoai, z-lab, CanadaApollo6) |
| MTP de Qwen3.8 | Drafter integrado en el objetivo | no disponible | 5,02 | 2,59× | Apache-2.0 (Qwen3.8) | Integrado en Qwen3.8-27B |
| DSpark | Drafter de la comunidad | no disponible | 4,36 | 2,69× | no disponible | `RadixArk/Qwen3.8-27B-DSpark` |
| Decodificación autorregresiva | Línea base sin drafter | 0 | 1,00 (referencia) | 1,00× | n/a | n/a |

DFlash 2 supera a MTP y DSpark en acceptance length en las cinco tareas evaluadas y mantiene la ventaja en concurrencia alta, donde los otros dos pierden rendimiento. La comparación con drafters de otros modelos objetivo no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: ejecutarlo sin un servidor de decodificación especulativa que lo empareje con Qwen3.8-27B no produce resultados válidos. La model card marca `inference: false` en el pipeline estándar.
- Dependencia de versiones concretas: SGLang desde git y una build específica de vLLM (PR 52816); no hay soporte estable en la rama principal de vLLM en el momento de publicación.
- Acoplamiento al objetivo: solo funciona con `Qwen/Qwen3.8-27B`; no es reutilizable con otros modelos sin reentrenamiento.
- Rendimiento dependiente de la carga: a concurrencia 32 la ganancia se reduce a 1,01×–1,45× y en MT-Bench queda prácticamente empatado con autorregresivo; el beneficio real depende del perfil de tráfico.
- Sin datos de sesgo, alucinación o robustez propios: al heredar la distribución del objetivo, los riesgos de sesgo y alucinación son los de Qwen3.8-27B, no evaluados en esta ficha.
- Idiomas no declarados: la model card no especifica cobertura lingüística; depende enteramente del modelo objetivo.
- Mirror no oficial: este repositorio es una copia sin cambios de `incoai/Qwen3.8-27B-DFlash2` mantenida por un tercero (`CanadaApollo6`) para un catálogo; para producción conviene referenciar el repo original o el de `z-lab`.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3.8-27B por separado.

## Enlaces

- Repositorio en Hugging Face (este mirror): https://huggingface.co/CanadaApollo6/Qwen3.8-27B-DFlash2
- Repositorio original: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Mirror de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Blog de DFlash 2: https://inco.ai/blog/dflash2/
- Repositorio GitHub de DFlash: https://github.com/z-lab/dflash
- Drafter de la comunidad DSpark: https://huggingface.co/RadixArk/Qwen3.8-27B-DSpark
- SGLang: https://github.com/sgl-project/sglang
- vLLM (PR 52816): https://github.com/vllm-project/vllm/pull/52816
- Paper DFlash (ICML 2026): no disponible como enlace directo en la información proporcionada; cita en la model card como Chen, Liang y Liu, "DFlash: Block Diffusion for Flash Speculative Decoding"
