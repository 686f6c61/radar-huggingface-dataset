# karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw

## Resumen
VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw es una cuantización GGUF nativa en formato FITQ-128 realizada por el usuario karwin7664 sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de una cuantización "calibration-free" (sin imatrix), pensada especificamente para el motor de inferencia VoltaXceed, un fork de CUDAXceed orientado a GPU Volta (V100, Titan V). El objetivo es desplegar el modelo en una unica Tesla V100 de 16 GB manteniendo el nucleo residente en VRAM y descargando a RAM del host el shard PLE de 11,52 GB.

El modelo adapta el Qwen4-35B-A3B al coreano mediante una LoRA fusionada en las proyecciones densas Q8_0 (`KO-LoRA m=0.15`), reduciendo la probabilidad de fugas de tokens de otros idiomas en 87,7 veces (de 1,9206 % a 0,0219 %). Ademas, incluye embebido el drafter MTP oficial del 7 de diciembre de 2026 para decodificacion especulativa, optimizando el throughput en hardware Volta.

Es relevante porque demuestra una via de cuantizacion extrema (2,2 bits por peso) para modelos MoE grandes en GPU off-the-shelf, permitiendo ejecutar un modelo de 35B parametros (56.376.690.560 parametros totales reportados por metadatos del Hub) en un entorno de 16 GB de VRAM con motor especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (Qwen4, codename `qwen4exp`): 40 capas, H = 2048, 256 expertos enrutados (8 activos + 1 compartido), d.ff = 512 |
| Parametros totales | 35B (indicado en el nombre); 56.376.690.560 parametros de pesos completos segun metadatos del Hub |
| Parametros activos | ~3B (indicado en el nombre "35B-A3B") |
| Longitud de contexto | no disponible (no se indica explicita en la informacion proporcionada) |
| Tipos de cuantizacion | FITQ-128 (tipos GGUF nativos `FITQ_T2..FITQ_T5`, IDs 58..63); Q8_0 en proyecciones densas; BF16 en routers; IQ4_NL en expertos del drafter MTP; ~2,2 bpw |
| Idiomas soportados | coreano (ko), ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado, con cabecera de drafter MTP embebido) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con dimension oculta de 2048, 256 expertos enrutados (8 activos por token + 1 experto compartido) y dimension feed-forward por experto de 512. La cuantizacion aplica una receta FITQ-128 "zero-imatrix" con `FITQ_T2` en las matrices `gate`, `up` y `down` de los expertos, manteniendo en Q8_0 las proyecciones densas y en BF16 los routers (con un SQNR reportado de 10,49 / 10,48 dB).

Sobre las proyecciones densas Q8_0 se fusiona una LoRA coreana (`KO-LoRA m=0.15`) que mitiga el sangrado entre idiomas. Ademas, se incrusta el drafter MTP oficial `blk.40` de la actualizacion del 7 de diciembre de 2026 de `Qwen/Qwen4-35B-A3B` (revision `e45bb95`), con proyecciones densas Q8_0 y expertos IQ4_NL, junto con un vocabulario de drafting de 64K preservando Hangul (`qwen4_ko_vocab64k_ids.txt`). Se soporta ademas un drafter auxiliar opcional `4+1` (`karwin7664/Qwen4-35B-A3B-KO-DMTP-v3`, 770 MiB, con taps `attn_mix` en las capas 20/24/28/32/36) sobre una segunda V100.

No se documenta el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion disponible.

## Capacidades
- Generacion de texto conversacional en coreano, ingles y chino (tags `conversational`, `text-generation`).
- Razonamiento multi-paso y generacion de codigo (heredados del modelo base Qwen4-35B-A3B; no se detallan en la ficha del autor).
- Cumplimiento de formato estructurado JSON y gramaticas GBNF (mencionado como funcional con `--lang-guard auto`).
- Decodificacion especulativa via drafter MTP embebido (capa `blk.40` Q8_0+IQ4_NL) y drafter auxiliar opcional.
- Filtrado de idioma (`--lang-guard auto`) que bloquea fugas CJK al generar coreano (0/15 fugas en `komix15`) sin afectar a prompts en chino/japones.
- Soporta peticiones estructuradas y tool calling solo si el modelo base lo soporta; no se detalla en la informacion disponible.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso
- Atencion al cliente en coreano: el modelo puede gestionar conversaciones multi-turno en coreano con un filtro de idioma que reduce las fugas de otros idiomas a 0,0219 %, evitando respuestas fuera de idioma en produccion.
- Despliegue en infraestructura legada Volta: apropiado para organizaciones con Tesla V100 que quieren servir un MoE de 35B sin adquirir GPU nuevas, gracias a la combinacion FITQ-128 + VoltaXceed.
- Generacion de codigo y configuracion con latencia optimizada: la decodificacion especulativa mediante el drafter MTP embebido permite reducir la latencia en tareas generativas largas en la V100.
- Prototipado de asistentes bilingues (coreano/ingles): el modelo hereda capacidades bilingues del Qwen4-35B-A3B y la LoRA coreana mejora la coherencia en coreano.
- Generacion estructurada JSON/GBNF: cumple requisitos de salida estructurada para pipelines de extraccion de datos, siempre que se ejecute con VoltaXceed.
- Investigacion sobre cuantizacion extrema (~2,2 bpw): ofrece un punto de referencia para estudiar el equilibrio entre calidad y compresion en MoE con receta FITQ-128 calibration-free.
- Evaluacion de decodificacion especulativa MTP: permite validar drafteres MTP y auxiliares en entornos con dos V100 (drafter `4+1` opcional).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada. Si se reportan metricas internas de cuantizacion: SQNR de los routers BF16 de 10,49 dB y 10,48 dB, reduccion de fugas en 87,7 veces (de 1,9206 % a 0,0219 %) y 0/15 fugas CJK en `komix15` con `--lang-guard auto`.

## Requisitos de hardware
- VRAM recomendada: 1× NVIDIA V100-16GB con nucleo residente en VRAM (0 fallos de enrutado segun el autor).
- RAM del host: >= 16 GB para alojar el shard PLE IQ4_NL de 11,52 GB; total aproximado 23,98 GB (12,46 GB de nucleo GPU + 11,52 GB PLE).
- GPU objetivo: familia Volta (V100, Titan V) con VoltaXceed como build nativo. Forks compatibles de CUDAXceed cubren Ampere (A100, RTX 30), Turing (T4, 2080 Ti, Quadro RTX), Ampere, Hopper (H100/H200), Ada (RTX 40, L40S) y Blackwell (B200, RTX 50) en distintos niveles (Primario / Compatible).
- Opcion de drafter auxiliar: segunda Tesla V100 con Qwen4-35B-A3B-KO-DMTP-v3 (770 MiB) para decodificacion especulativa adicional.
- Motor de inferencia: VoltaXceed (PR #7/#8+) o CUDAXceed y sus forks; requiere soporte de tipos GGUF FITQ_T2..FITQ_T5 (IDs 58..63).
- Latencia y throughput: no disponible (no se publican cifras en la informacion proporcionada).
- Alternativa compatible: karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 para llama.cpp estandar (no es este mismo artefacto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw | 35B (56,38B pesos Hub) | no disponible | No se publican benchmarks; SQNR router 10,49/10,48 dB; fugas CJK 0,0219 % | Apache 2.0 | Hugging Face (repo 24 GB) |
| Qwen/Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | No disponible en la informacion | Apache 2.0 (heredada) | Hugging Face |
| karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0 | 35B | no disponible | No disponible (variante Q8_0 para llama.cpp) | Apache 2.0 | Hugging Face |
| karwin7664/Qwen4-35B-A3B-KO-DMTP-v3 | drafter auxiliar (770 MiB) | no disponible | No disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- La cuantizacion a ~2,2 bpw es extremadamente agresiva; no se publican metricas de calidad downstream (MMLU, HumanEval, etc.), por lo que la perdida de calidad frente al modelo base no esta cuantificada.
- Requiere si o si VoltaXceed o un fork de CUDAXceed con soporte de tipos FITQ_T2..FITQ_T5; no funciona en llama.cpp estandar (el autor remite a la variante Q8_0).
- El uso de `--lang-guard auto` es necesario para garantizar fugas CJK nulas; sin el filtro, la probabilidad de fuga es de 0,0219 % (no cero).
- El modelo esta optimizado para coreano; aunque conserva capacidades en ingles y chino, la LoRA coreana puede degradar ligeramente el rendimiento en esos idiomas (no cuantificado).
- La arquitectura depende de un diseno hibrido VRAM + RAM del host (nucleo en V100 + PLE IQ4_NL en RAM), lo que introduciria latencia de acceso a memoria en GPUs con menos VRAM de la recomendada.
- El drafter MTP embebido y el auxiliar opcional amplian la superficie de configuracion y requieren validacion en produccion; no se informan cifras de throughput.
- Riesgo de alucinacion inherente al modelo base; no documentado especificamente.
- El modelo base Qwen4-35B-A3B y sus benchmarks no estan documentados en la informacion proporcionada; las afirmaciones sobre calidad se basan solo en la model card del autor.
- Licencia Apache 2.0 declarada, pero conviene revisar condiciones del modelo base y de los motores CUDAXceed / VoltaXceed antes de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-FITQ-2.2bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revision MTP 7 dic 2026: `e45bb95`)
- Repositorio CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador/configuracion GPU: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- X (Twitter): https://x.com/CudaXceed
- Sponsor: https://github.com/sponsors/wjsghk7664
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Quantizer fitq-Volta: https://github.com/wjsghk7664/fitq-Volta
- Variante Q8_0 compatible con llama.cpp: https://huggingface.co/karwin7664/VX-Qwen4-35B-A3B-KO-Q8_0
- Drafter auxiliar DMTP-v3: https://huggingface.co/karwin7664/Qwen4-35B-A3B-KO-DMTP-v3
