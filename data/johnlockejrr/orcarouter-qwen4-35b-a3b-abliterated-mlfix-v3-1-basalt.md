# johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt

## Resumen
El modelo `orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt` es un empaquetado cuantizado en formato Basalt del modelo abliterado Qwen4-35B-A3B, publicado por el usuario johnlockejrr. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con capacidades de visión y lenguaje (pipeline image-text-to-text), derivado de `orcarouter/Qwen4-35B-A3B-abliterated`, que a su vez parte de `Qwen/Qwen4-35B-A3B` con un subespacio de rechazo proyectado fuera. Este empaquetado concreto está pensado para ejecutarse en GPUs NVIDIA Blackwell (sm_120) mediante el motor de inferencia local Basalt.

La particularidad principal es que integra el adaptador `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.1 fusionado únicamente en la capa `lm_head.weight`, con el objetivo de reducir fugas de caracteres chinos simplificados, mezclas de alfabetos y aparición indebida de palabras en inglés en más de 60 idiomas. El archivo es autocontenido: incluye pesos, tokenizador, protocolo de chat, torre de visión, un drafter MTP propio y el drafter DFlash 2 de RadixArk.

El modelo soporta hasta 1.048.576 tokens de contexto y 18 idiomas declarados, y se distribuye bajo licencia Apache-2.0. Está orientado a investigación, red-team y estudio de mecanismos de rechazo, dado que su alineamiento de seguridad está sustancialmente reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) tipo transformer, con torre de visión y drafter especulativo integrado |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | Expertos NVFP4, proyecciones densas int8, cabeza de salida int8, filas de hiperconexión FP8, tabla n-gram IQ4_NL, drafter cuantizado Q8_0 |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo único `.basalt`, 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento
El modelo base es un transformer MoE con aproximadamente 35B parámetros totales y unos 3B activos por token. Incluye una torre de visión que permite entrada image-text-to-text, con un máximo de 16.384 tokens fusionados por imagen y 12.288 tokens de vídeo por defecto (ampliable a 262.144). El empaquetado Basalt incorpora además dos drafters especulativos: el drafter MTP propio del modelo y el DFlash 2 de RadixArk (0,8 GB en BF16 original, almacenado con proyecciones Q8_0), que genera bloques de 7 tokens por pasada a partir de las capas 19, 23, 27, 31 y 35. Los tokens redactados se verifican, de modo que la salida greedy es idéntica bit a bit con o sin drafting.

El proceso de construcción parte del BF16 local de `orcarouter/Qwen4-35B-A3B-abliterated`, fusiona el LoRA Multilingual Fix v3.1 (rango 37, alpha 37, escala 1.0, objetivo `lm_head` únicamente) mediante `merge_lora_lmhead.py`, reescribiendo solo el shard que contiene `lm_head.weight`. Después se convierte con la receta Qwen4 Basalt en cuatro pasos: expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` con el drafter DFlash 2, y finalmente `--one-copy`. Basalt no carga adaptadores PEFT en tiempo de ejecución; el ajuste queda horneado en el archivo. El modelo abliterado original proyecta fuera un subespacio de rechazo tridimensional, lo que reduce sustancialmente el alineamiento de seguridad.

## Capacidades
- Generación de texto y razonamiento multilingüe en 18 idiomas declarados.
- Procesamiento de imagen y texto (image-text-to-text) mediante torre de visión integrada.
- Procesamiento de vídeo con límite configurable de tokens.
- Decodificación especulativa con verificación (DFlash 2 y MTP), manteniendo salida greedy idéntica.
- Soporte de contexto largo de hasta 1.048.576 tokens.
- Modo de respuesta sin alineamiento de seguridad (abliterated), orientado a investigación de mecanismos de rechazo.
- Corrección multilingüe integrada (v3.1) que reduce fugas de hanzi, mezclas de alfabetos y palabras en inglés no deseadas en ruso, ucraniano, búlgaro, kazajo y griego, entre otros.
- Compatibilidad con API compatible con OpenAI y Anthropic a través del motor Basalt (hasta 64 peticiones concurrentes).
- No se especifica en la información disponible soporte explícito de tool calling o function calling.

## Casos de uso
- Investigación de mecanismos de rechazo: el modelo permite estudiar cómo responde un modelo abliterado frente a peticiones que el Qwen4 original rechazaría, útil para análisis de alineamiento y red-team.
- Evaluación de corrección multilingüe: el fix v3.1 permite medir la reducción de fugas de hanzi y mezclas de alfabetos en pruebas controladas en más de 60 idiomas, comparando con el modelo base.
- Procesamiento de documentos con imágenes: la torre de visión y el contexto largo permiten analizar páginas escaneadas, capturas o diagramas junto con texto extenso en una sola pasada.
- Análisis de vídeo con contexto largo: con hasta 262.144 tokens de vídeo configurables, se pueden procesar secuencias audiovisuales extensas para descripción o extracción de información.
- Despliegue local en estación de trabajo Blackwell: gracias al empaquetado Basalt y a la posibilidad de mantener expertos en RAM en tarjetas de 16 GB, se puede ejecutar en una sola GPU consumer Blackwell para experimentación.
- Generación de texto multilingüe en producción controlada: con contexto de hasta 1M tokens y API compatible con OpenAI, se puede integrar en pipelines internos de generación o resumen en los 18 idiomas soportados.
- Estudio comparativo de cuantizaciones: el archivo permite evaluar el impacto de NVFP4 en expertos e int8 en proyecciones densas frente al BF16 original en tareas de razonamiento y multilingüismo.

## Benchmarks y rendimiento
Los datos disponibles corresponden a las ejecuciones pareadas del autor del adaptador sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, no sobre el BF16 abliterado ni sobre este empaquetado Basalt. Se presentan como referencia del efecto del fix multilingüe:

| Medida | Stock UD-IQ3_S | + Multilingual Fix |
|---|---:|---:|
| Fugas de EN en alemán / 1.000 palabras (v3.0) | 1,79 | 0,64 |
| Otras fugas de EN en latín UE (v3.0) | 5/13 | 0/14 |
| Palabras sueltas en inglés en cirílico (v3.1) | 69 | 4 |
| Empalmes de alfabetos mixtos (v3.1 cirílico/griego) | 6 | 1 |
| Términos ingleses justificados en DE/FR difíciles | — | 38/38 |
| Fugas de hanzi en tailandés, tradicional TW, coreano, japonés, griego | alto | 0 en esos held-outs |
| Todos los 24 grupos asiáticos · hanzi | 48/271 | 0/269 |
| MMLU (300) | 79,0% | 78,7% |
| GSM8K (150) | 98,0% | 97,3% |
| MMLU-Pro (250) | 82,4% | 84,8% |
| Cambio de PPL en inglés/código (v3.1) | — | +0,75% |

No se han publicado en la información disponible resultados de benchmarks del empaquetado Basalt ni del modelo abliterado en BF16.

## Requisitos de hardware
- GPU NVIDIA Blackwell (sm_120) obligatoria; el motor Basalt está diseñado para esta arquitectura.
- Una tarjeta Blackwell de 32 GB permite alojar todos los expertos en VRAM.
- Una tarjeta Blackwell de 16 GB mantiene en RAM del sistema los expertos que no caben, con la penalización de latencia correspondiente.
- El archivo pesa 34,4 GB (32,0 GiB), por lo que se necesita espacio en disco equivalente más margen para el runtime.
- Motor de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic; hasta 64 peticiones concurrentes.
- Opción `--kv int8` para reducir el tamaño de la caché KV.
- Opción `--spec 0` para desactivar la decodificación especulativa; `--drafter mtp` para forzar el drafter MTP en una sola tarjeta.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI para este formato Basalt concreto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt | 35B totales, ~3B activos | 1.048.576 | Apache-2.0 | Basalt, GPU Blackwell | Incluye fix multilingüe v3.1 y drafters integrados |
| orcarouter/Qwen4-35B-A3B-abliterated | 35B totales, ~3B activos | no disponible | no disponible | BF16 safetensors | Modelo base abliterado sin fix multilingüe |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible | safetensors | Modelo original con alineamiento de seguridad intacto |
| Qwen4-35B-A3B-UD-IQ3_S (llama.cpp) | 35B totales, ~3B activos | no disponible | no disponible | GGUF IQ3_S | Referencia de las mediciones del adaptador |

## Limitaciones y advertencias
- El modelo abliterado tiene el alineamiento de seguridad sustancialmente reducido y cumplirá muchas peticiones que el Qwen4 original rechazaría; es apto para investigación, red-team y estudio de mecanismos de rechazo, no para despliegue sin capas de seguridad adicionales.
- Riesgo elevado de generar contenido dañino, sesgado o inapropiado; el usuario es responsable del uso y de las salidas.
- El fix multilingüe se aplicó únicamente sobre `lm_head.weight`; no corrige sesgos ni comportamientos aprendidos en el resto de capas.
- Los benchmarks disponibles provienen del adaptador sobre una cuantización IQ3_S en llama.cpp, no de este empaquetado Basalt ni del BF16 abliterado, por lo que no son directamente extrapolables.
- El formato Basalt requiere GPU Blackwell y el motor Basalt 0.7.0 o superior; no es portable a otros runtimes sin conversión.
- En tarjetas de 16 GB, los expertos que no caben en VRAM se alojan en RAM del sistema, lo que degrada la latencia.
- El contexto máximo de 1.048.576 tokens es teórico y depende de la VRAM disponible y del uso de `--kv int8`.
- La licencia Apache-2.0 permite uso comercial, pero las implicaciones legales y éticas del contenido generado por un modelo abliterado recaen sobre el desplegador.
- No se dispone de información sobre sesgos específicos medidos, tasas de alucinación ni evaluación de seguridad del empaquetado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt
- Modelo base abliterado: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador Multilingual Fix LoRA: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Discusión del adaptador (crédito a @AVTamara): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/discussions/4
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Artículo del adaptador: https://lost.plus/qwen4-lora?lang=en
