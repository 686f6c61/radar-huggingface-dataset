# keptn/muse-glimmer-1.5-30b-uncensored-ktq

## Resumen

`keptn/muse-glimmer-1.5-30b-uncensored-ktq` es un repositorio de cuantizacion mixta en formato KTQ-v1 (Knapsack Trellis Quant, variante EXL3-V3 `mad`) del modelo multimodal `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored`, publicado por el usuario keptn. No es un modelo entrenado desde cero, sino un empaquetado optimizado para el runtime Radiance mediante el plugin `radiance-ktq`, orientado a hardware AMD RDNA 4 (ROCm).

El modelo base es un transformer multimodal de 30B parametros con pipeline `image-text-to-text`, torre de vision/video de 50 capas en BF16 y un asistente oficial DFlash-2 (cabeza de borrador `IQ8R` + `u2`) para decodificacion especulativa. Los contenedores `.rad` incluyen plantilla de chat compatible con Radiance y permiten ejecutar el modelo completo en GPUs de 32 GiB (TP1) o 64 GiB (TP2), reduciendo el peso de 55,47 GiB en BF16 a entre 23,73 y 30,82 GiB segun el tier de cuantizacion.

Es relevante porque demuestra una via practica de servir un modelo multimodal de 30B en GPUs consumer o workstation AMD con perdidas de calidad medibles y acotadas (KLD frente a BF16), algo poco habitual en el ecosistema, dominado por formatos GGUF/llama.cpp y por CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision/video de 50 capas en BF16 y asistente DFlash-2 (cabeza de borrador `IQ8R` + `u2`) |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens en configuracion TP2 (BF16 KV); >1,6M-1,8M tokens de KV `i8` en TP1; gate funcional validado a 25,8K needles |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant, EXL3-V3 `mad`) en tiers h650, m600, m550, m500 y m450; baseline `IQ8R` de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance); el modelo base usa safetensors, no confirmado en este repo |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza `OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored` con KTQ-v1, un esquema de cuantizacion trellis de precision mixta que asigna bits de forma no uniforme por capa y por tensor (de ahi "Knapsack"). Cada fichero `.rad` conserva integra la torre de vision/video en BF16 (50 capas) y empaqueta el asistente DFlash-2 oficial con cabeza de borrador `IQ8R` y `u2`, lo que habilita decodificacion especulativa con paridad exacta respecto al modelo base segun la model card.

El detalle de datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) no esta disponible en la informacion proporcionada. La innovacion tecnica destacable de este repo es el propio pipeline KTQ-v1 sobre Radiance: cuantizacion trellis con evaluacion en vivo de KLD frente a BF16 sobre dos conjuntos (wikitext-2-raw-v1 y eval160_v2 4K), con gates funcionales 9/9 (texto, rol de sistema, thinking alto/bajo, tool call, vision, needles de 25,8K y paridad DFlash-2). El modelo base se distribuye con la etiqueta `uncensored`, lo que implica un ajuste para reducir rechazos, aunque no se documenta el metodo.

## Capacidades

- Generacion de texto y razonamiento multimodal (image-text-to-text) con torre de vision/video en BF16.
- Modo thinking con niveles alto y bajo (validado en los gates funcionales).
- Tool calling / function calling validado como gate de release.
- Soporte de rol de sistema y plantilla de chat embebida compatible con Radiance.
- Decodificacion especulativa mediante el asistente DFlash-2 (`IQ8R` + `u2`), con paridad exacta frente al modelo base.
- Contexto largo: needles de 25,8K validados; configuraciones de hasta 1M tokens (TP2, KV BF16) y >1,6M-1,8M tokens de KV `i8` (TP1).
- Capacidades multilingues: no disponible.
- Modelo "uncensored": ajuste orientado a reducir rechazos, sin documentacion del procedimiento.

## Casos de uso

- Analisis de documentos e imagenes en local: la torre de vision/video en BF16 permite procesar capturas, PDFs escaneados o fotogramas de video sin degradar la percepcion, mientras el backbone cuantizado reduce el peso a 23-31 GiB, viable en una GPU AMD de 32 GiB.
- Asistentes con contexto muy largo: con 1M tokens de contexto en TP2 (BF16 KV) o >1,6M en TP1 (KV `i8`), el modelo sirve para resumir repositorios completos, actas de reunion extensas o libros tecnicos en una sola pasada.
- Agentes con tool calling: el gate de tool call validado permite integrar el modelo en bucles de agente (busqueda, ejecucion de codigo, APIs) sobre Radiance, con thinking alto para planificacion multi-paso.
- Despliegue en estaciones AMD RDNA 4 (R9700, 32 GiB): es el caso de uso principal del repo; los tiers m500/m450 caben en 32 GiB con KV `i8` y torre de vision en RAM, permitiendo inferencia multimodal local sin CUDA.
- Servicio multi-GPU con TP2: en 2x 32 GiB (64 GiB totales) se usa el tier h650 (30,82 GiB, KLD +0,001024 en wikitext-2), con paridad casi total frente a BF16 y decodificacion especulativa DFlash-2 para latencia.
- Generacion aumentada por recuperacion (RAG) multimodal: combina contexto largo, vision y tool calling para responder sobre corpus mixtos texto-imagen con citas.
- Evaluacion de cuantizacion: el repo sirve como referencia metodologica para medir KLD y Top-1 frente a BF16 en distintos tiers antes de elegir un compromiso tamano/calidad en produccion.

## Benchmarks y rendimiento

La model card publica evaluaciones de fidelidad de cuantizacion (KLD y Top-1 frente a BF16) sobre dos conjuntos, no benchmarks de tareas (MMLU, HumanEval, GSM8K no estan disponibles).

`wikitext-2-raw-v1` (287.883 tokens, PPL BF16 de referencia 7,8566):

| Fichero / Baseline | GiB exactos | KLD medio | Delta vs BF16 | Top-1 | Delta Top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55,47 | 0,000000 | +0,000000 | 100,00% | 0,00 pp |
| IQ8R (baseline 8 bits) | 35,29 | 0,001009 | +0,001009 | 98,60% | -1,40 pp |
| ktq-v1-h650-tp2.rad | 30,82 | 0,001024 | +0,001024 | 98,76% | -1,24 pp |
| ktq-v1-m600-tp2.rad | 29,36 | 0,001736 | +0,001736 | 98,35% | -1,65 pp |
| ktq-v1-m550-tp2.rad | 27,89 | 0,003127 | +0,003127 | 97,80% | -2,20 pp |
| ktq-v1-m500-tp1.rad | 25,19 | 0,004914 | +0,004914 | 97,28% | -2,72 pp |
| ktq-v1-m450-tp1.rad | 23,73 | 0,009103 | +0,009103 | 96,33% | -3,67 pp |

`eval160_v2` 4K (263.514 tokens, PPL BF16 de referencia 6,7629):

| Fichero / Baseline | GiB exactos | KLD medio | Delta vs BF16 | Top-1 | Delta Top-1 |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 55,47 | 0,000000 | +0,000000 | 100,00% | 0,00 pp |
| IQ8R (baseline 8 bits) | 35,29 | 0,017485 | +0,017485 | 97,87% | -2,13 pp |
| ktq-v1-h650-tp2.rad | 30,82 | 0,014934 | +0,014934 | 98,14% | -1,86 pp |
| ktq-v1-m600-tp2.rad | 29,36 | 0,016849 | +0,016849 | 97,78% | -2,22 pp |
| ktq-v1-m550-tp2.rad | 27,89 | 0,020444 | +0,020444 | 97,30% | -2,70 pp |
| ktq-v1-m500-tp1.rad | 25,19 | 0,024960 | +0,024960 | 96,87% | -3,13 pp |
| ktq-v1-m450-tp1.rad | 23,73 | 0,033687 | +0,033687 | 96,11% | -3,89 pp |

Observacion: en ambos conjuntos el tier h650 iguala o supera al baseline IQ8R con 4,47 GiB menos, y el tier m450 reduce el peso a menos de la mitad de BF16 con una caida de Top-1 de 3,67-3,89 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: 23,73 GiB (m450) a 30,82 GiB (h650) de pesos, mas KV cache; BF16 de referencia ocupa 55,47 GiB.
- Configuracion TP1: 1x 32 GiB con KV `i8` (>1,6M-1,8M tokens de KV) y `vision-tower-placement: ram`; valida para tiers m500 y m450.
- Configuracion TP2: 2x 32 GiB (64 GiB totales) con KV BF16 y 1M de contexto; valida para tiers h650, m600 y m550.
- GPUs objetivo: AMD RDNA 4 (ROCm), evaluado en AMD R9700; no se documenta soporte CUDA ni GPUs NVIDIA.
- Cabe en GPU consumer: si, en GPUs AMD de 32 GiB (p. ej. R9700); en GPUs de 24 GiB los tiers disponibles no caben completos con vision.
- Opciones de despliegue: runtime Radiance con plugin `radiance-ktq` (`ktq-2.10.1-r0.6.16` en TP1 y TP2; `r0.7.0+` con Radiance `v2.11.0` para TP2 con `p2p: off`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (solo se declara paridad exacta de decodificacion especulativa DFlash-2 frente al modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muse-glimmer-1.5-30b-uncensored-ktq (h650) | 30B | 1M (TP2) | KLD +0,001024; Top-1 98,76% | Apache 2.0 | Radiance (AMD ROCm) |
| Muse-Glimmer-1.5-30B-Uncensored (BF16) | 30B | no disponible | Referencia (55,47 GiB) | Apache 2.0 | Hugging Face |
| Baseline IQ8R del mismo modelo | 30B | no disponible | KLD +0,001009; Top-1 98,60% | Apache 2.0 | Radiance (AMD ROCm) |

No se dispone de datos de otros modelos multimodales de 30B comparables (p. ej. familia Qwen-VL o Llama Vision) en la informacion proporcionada; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- El modelo base esta etiquetado como `uncensored`: puede producir contenido sensible o inapropiado sin rechazo; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion: no hay evaluaciones de tareas (MMLU, HumanEval, GSM8K) que permitan estimar fiabilidad; solo fidelidad de cuantizacion.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Dependencia fuerte del ecosistema Radiance y de plugins especificos (`museglimmer_ktq.so`, `libr4d_museglimmer.so`, `ktqi.so`); no hay conversiones a GGUF ni soporte CUDA documentado, lo que limita la portabilidad.
- En TP1 con KV `i8` la torre de vision se coloca en RAM (`vision-tower-placement: ram`), lo que puede penalizar la latencia multimodal.
- Los tiers m500 y m450 pierden entre 2,72 y 3,89 puntos de Top-1 frente a BF16; el tier m450 multiplica por 9 el KLD de h650 en wikitext-2.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un ajuste "uncensored" sin documentacion del metodo de entrenamiento; conviene revisar el modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria independiente.
- El repositorio tiene 33,1 GB y contiene multiples tiers `.rad`; hay que descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/keptn/muse-glimmer-1.5-30b-uncensored-ktq
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
- Configuracion TP2: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Configuracion TP1: https://codeberg.org/keptn42/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
