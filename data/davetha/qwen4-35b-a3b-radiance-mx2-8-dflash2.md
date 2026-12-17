# davetha/Qwen4-35B-A3B-Radiance-MX2.8-DFlash2

## Resumen

Qwen4-35B-A3B-Radiance-MX2.8-DFlash2 es una cuantización de precisión mixta del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) publicada por el usuario davetha. El paquete combina el contenedor Radiance 2.5.0 con expertos en precisión mixta por capa (mayoritariamente 3 bits, con las proyecciones gate_up de las capas 24 a 35 en 2 bits) y el drafter DFlash2 de RadixArk fusionado para decodificación especulativa. El objetivo es ejecutar el modelo completo en una GPU con 16 GiB de VRAM, algo imposible con pesos bf16.

La selección de la mezcla de bits no es arbitraria: se midió la divergencia KL frente al modelo bf16 para 20 unidades (banda de 4 capas × gate_up/down) y se resolvió un problema de mochila exacto para minimizar la KL dentro del presupuesto de bytes. El resultado, con 11,90 GiB en expertos y 2,8 bits medios, obtiene una KL media de 0,0682 frente a 0,1365 de una cuantización uniforme de 2 bits (IQ2R-V4) y se queda a un 0,92 % de la perplejidad de bf16.

Es relevante porque demuestra que es posible servir un MoE de 35B con contexto de 32K y decodificación especulativa en hardware de consumo profesional (Radeon AI PRO R9700), con 274,8 tok/s de decodificación media en un solo stream y todos los expertos residentes en VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos y componentes SSM; el modelo base incluye torre de visión) |
| Parametros totales | 35B (Qwen4-35B-A3B) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens (configuración de servicio verificada) |
| Tipos de cuantizacion | Precisión mixta IQR-V4: expertos en 2 y 3 bits (trellis fwht128-rotado, act order, 2 bits con tcq=15), entradas de trunk attn_qg/ssm_inz en 5 bits trellis, resto int8 rotado, mixers y tabla n-gram en E4M3, torre de visión en bf16, lineales del drafter en int8 rotado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor Radiance (.rad), con recetas .recipe y configuración .radiance.yaml |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35.000 millones de parámetros totales y 3.000 millones activos por token, con atención y componentes SSM (se referencian entradas `attn_qg` y `ssm_inz` en el trunk) y una torre de visión de 0,83 GiB. Sobre él, esta publicación aplica una cuantización GPTQ-calibrada con códecs trellis IQR-V4: los expertos enrutados usan pesos trellis rotados con FWHT de 128 puntos y orden de activación, mientras que el trunk y el drafter emplean int8 rotado o trellis de 5 bits según la proyección.

La innovación principal es la asignación de precisión por unidad: cada una de las 20 unidades (banda de 4 capas × proyección gate_up o down) se evaluó individualmente a 2, 3, 4 y 5 bits (60 intercambios) midiendo el cambio de KL frente a bf16, y un algoritmo de mochila exacto eligió la combinación de menor KL que cabe en el presupuesto de bytes. La mezcla final pone todo a 3 bits salvo gate_up en capas 24-35 a 2 bits. Además se fusiona el drafter DFlash2 de RadixArk para decodificación especulativa, que acelera la generación sin cambiar los pesos del modelo objetivo. La evaluación de calidad se hizo sobre 48 documentos retenidos (106.780 posiciones puntuadas) sin solapamiento con los datos de calibración.

## Capacidades

- Generación de texto y razonamiento en inglés y otros idiomas no especificados en la model card.
- Generación de código y respuesta a preguntas técnicas, según los conjuntos de evaluación empleados (código fuente, Q&A de código, prosa técnica).
- Tool calling y function calling: la model card indica que las comprobaciones de corrección incluyen una llamada a herramienta.
- Razonamiento multi-paso y agentes: el modelo base Qwen4-35B-A3B está orientado a uso agéntico; el paquete conserva esa capacidad con cuantización de 2,8 bits medios.
- Capacidades de visión: incluye torre de visión (0,83 GiB) que en la configuración de 16 GiB se mantiene en RAM del sistema.
- Contexto largo: ventana de 32.768 tokens en la configuración verificada, con documentos de evaluación de hasta ~24K tokens.
- Decodificación especulativa integrada mediante el drafter DFlash2, con ventana adaptativa (`draft-window: adaptive`).
- Offload jerárquico de expertos: Radiance puede mantener los expertos más usados en VRAM y el resto en RAM fijada, con prefetch por capa durante decodificación.

## Casos de uso

- Servicio de inferencia en GPU de 16 GB: desplegar Qwen4-35B-A3B completo en una Radeon AI PRO R9700 o tarjeta equivalente con 16 GiB, con 32K de contexto y dos secuencias concurrentes, usando la configuración YAML incluida y el contenedor Docker de Radiance 2.5.0.
- Asistente de código en estación de trabajo: el modelo mantiene tool calling y Q&A de código con una KL de 0,068 frente a bf16; puede integrarse en un IDE o CLI local para autocompletado, explicación de código y llamadas a herramientas, evitando enviar código propietario a la nube.
- Agentes multi-paso con contexto largo: la ventana de 32K y el soporte de tool calling permiten cadenas de razonamiento con varias llamadas a herramientas; el drafter DFlash2 acelera el bucle de decodificación, crítico en agentes que generan muchos tokens cortos.
- Procesamiento de documentos técnicos largos: con 24K tokens de contexto evaluados y una degradación de perplejidad inferior al 1 % frente a bf16, es adecuado para resumir, extraer y responder sobre informes técnicos o bases de código extensas.
- Evaluación comparativa de cuantizaciones: el repositorio incluye recetas para IQ4R-V4 y configuraciones de offload jerárquico, lo que permite a investigadores reproducir el análisis KL y comparar precisión mixta frente a cuantización uniforme en el mismo hardware.
- Despliegue con offload en RAM para mayor precisión: si hay RAM del sistema disponible, la misma configuración puede servir IQ4R-V4 + DFlash2 con `placement: expert_tiered` y 16 GiB de RAM fijada, manteniendo los expertos calientes en VRAM y el resto en host.
- Visión en RAM: en entornos con VRAM muy ajustada, la torre de visión puede residir en RAM del sistema (`vision-tower-placement: ram`) y liberar 0,83 GiB para expertos o caché KV.

## Benchmarks y rendimiento

Calidad de cuantización (KL frente a bf16, menor es mejor; 48 documentos retenidos, 106.780 posiciones):

| Build | Pesos de expertos | Bits medios | KL media | Mediana | p99.9 | Top-1 match | PPL vs bf16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ2R-V4 (2 bits uniforme) | 8,90 GiB | 2,0 | 0,1365 | 0,0400 | 4,26 | 86,5 % | +4,34 % |
| MX2.8 (este modelo) | 11,90 GiB | 2,8 | 0,0682 | 0,0178 | 2,83 | 90,7 % | +0,92 % |
| IQ3R-V4 (3 bits uniforme) | 12,66 GiB | 3,0 | 0,0558 | 0,0140 | 2,32 | 91,5 % | +0,77 % |
| MX3.2 | 13,40 GiB | 3,2 | 0,0493 | 0,0123 | 2,42 | 92,0 % | +0,68 % |
| IQ4R-V4 (4 bits uniforme) | 16,40 GiB | 4,0 | 0,0327 | 0,0077 | 1,49 | 93,5 % | +0,33 % |
| IQ5R-V4 (5 bits uniforme) | 20,50 GiB | 5,0 | 0,0254 | 0,0058 | 1,10 | 94,2 % | +0,21 % |

Rendimiento de decodificación: BetterBench quick, single stream, 274,8 tok/s de media en decodificación, 40/40 tareas completadas, sobre una Radeon AI PRO R9700 con presupuesto de 16 GiB de VRAM, 32K de contexto y 2 secuencias.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 16 GiB para el presupuesto verificado; los expertos ocupan 11,90 GiB y el resto del modelo (trunk, lm_head, mixers, torre de visión, drafter) añade unos 4 GiB. La tabla n-gram de 19 GiB permanece en RAM del sistema.
- GPU verificada: Radeon AI PRO R9700 (RDNA4, ROCm) con `gpu-memory-mib: 16384`.
- GPU recomendadas: cualquier GPU con 16 GiB o más; el stack Radiance está orientado a ROCm/RDNA4, por lo que no hay datos de ejecución en NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas con 16 GiB de VRAM (o 16 GiB libres en una mayor), siempre que el stack Radiance soporte la GPU.
- Opciones de despliegue: contenedor Docker `stilldeadcode/radiance:2.5.0` con configuración YAML; requiere `--device /dev/kfd --device /dev/dri`, `--ulimit memlock=-1:-1` y `--shm-size 64m`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Offload: `placement: expert_tiered` con `host-pool-mib` permite mantener expertos en RAM fijada; en amdgpu el total fijado está limitado a aproximadamente RAM − RAM/64 − 1,5 GiB.
- Latencia y throughput: 274,8 tok/s de decodificación media en un solo stream con DFlash2 y 2 secuencias; no se proporcionan datos de prefill ni de latencia p99.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs bf16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-MX2.8-DFlash2 | 35B totales / 3B activos | 32K | 0,0682 | Apache 2.0 | Hugging Face, contenedor Radiance |
| Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 (davetha) | 35B / 3B | 32K (con offload) | 0,0327 | Apache 2.0 | Hugging Face, requiere offload para 16 GiB |
| Qwen4-35B-A3B-Radiance-IQ4.3R-RCO (rkcth) | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| Qwen4-35B-A3B (base, bf16) | 35B / 3B | no disponible | referencia | Apache 2.0 | Hugging Face |

Frente a IQ4R-V4, MX2.8 sacrifica algo de calidad (KL 0,0682 frente a 0,0327) a cambio de caber íntegramente en 16 GiB sin offload; frente a IQ2R-V4, gana la mitad de KL con 3 GiB más de expertos. La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,8 bits medios introduce una degradación medible: KL media de 0,0682, mediana de 0,0178 y p99.9 de 2,83, con un 90,7 % de coincidencia top-1 frente a bf16. En tareas sensibles a precisión (matemáticas complejas, código sutil) puede haber errores que bf16 no comete.
- La mezcla es por capa y proyección, no por experto: Radiance sirve una codificación por capa, lo que limita la granularidad de la asignación de bits.
- El rendimiento verificado es en una única GPU AMD RDNA4 con ROCm; no hay datos de funcionamiento en NVIDIA ni en otros backends.
- La tabla n-gram de 19 GiB debe residir en RAM del sistema, lo que exige al menos ~21 GiB de RAM además de la VRAM.
- La torre de visión se coloca en RAM en la configuración de 16 GiB, lo que puede añadir latencia en tareas multimodales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.
- La licencia Apache 2.0 del modelo base se mantiene, pero conviene verificar los términos del contenedor Radiance y del drafter DFlash2 antes de uso comercial.
- No se especifican los idiomas soportados ni sesgos conocidos en la model card; el modelo base Qwen4 puede heredar sesgos de sus datos de entrenamiento.
- El contexto máximo verificado es de 32K tokens; no hay datos sobre ventanas mayores ni sobre degradación más allá de ese límite.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-MX2.8-DFlash2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Radiance: https://codeberg.org/StillDeadcode/radiance
- IQ4R-V4 + DFlash2 (mismo autor): https://huggingface.co/davetha/Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2
- IQ4.3R-RCO (rkcth): https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Imagen Docker: stilldeadcode/radiance:2.5.0
