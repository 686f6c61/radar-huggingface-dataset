# johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt

## Resumen

`johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt` es un empaquetado cuantizado y autocontenido del modelo MoE Qwen4-35B-A3B en su variante "abliterated" (alineamiento de seguridad reducido), al que se ha fusionado la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.1 sobre la cabeza de salida (`lm_head.weight`). Lo publica el usuario `johnlockejrr` y está pensado para ejecutarse con Basalt, un motor de inferencia local para GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic.

El paquete integra en un único archivo de 34,4 GB (32,0 GiB) los pesos cuantizados, el tokenizador, el protocolo de chat `qwen4`, la torre de visión y dos drafters de decodificación especulativa (el MTP propio del modelo y DFlash 2 de RadixArk). La cuantización es heterogénea: expertos en NVFP4, tabla n-gram en IQ4_NL, proyecciones densas en int8, cabeza de salida en int8 y filas de hiperconexión en FP8. Declara una ventana de contexto de hasta 1.048.576 tokens y soporte de imagen y vídeo.

Su relevancia radica en que permite desplegar un MoE de 35B con visión y contexto de un millón de tokens en una sola tarjeta Blackwell de 32 GB, o incluso de 16 GB manteniendo en RAM del sistema los expertos que no caben, con hasta 64 peticiones concurrentes. La fusión multilingüe v3.1 corrige fugas de chino simplificado y mezclas de alfabetos en más de 60 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de visión y drafters de decodificación especulativa |
| Parametros totales | 35B (según nombre del modelo; desglose exacto no disponible) |
| Parametros activos | 3B (según nombre del modelo, sufijo A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos), IQ4_NL (tabla n-gram), int8 (proyecciones densas y cabeza de salida), FP8 (filas de hiperconexión), Q8_0 (proyecciones del drafter DFlash 2) |
| Idiomas soportados | en, zh, ko, ja, de, fr, es, pt, it, nl, pl, ru, uk, el, ar, he, th, vi (18 declarados; la LoRA multilingüe actúa sobre 60+) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (archivo único autocontenido de 34,4 GB / 32,0 GiB) |

## Arquitectura y entrenamiento

Se trata de un modelo de arquitectura MoE derivado de Qwen4-35B-A3B, con 35B parámetros totales y 3B activos por token. Incluye torre de visión para entrada de imagen y vídeo, y una cabeza de salida (`lm_head.weight`) que ha sido reescrita al fusionar la LoRA multilingüe. El paquete incorpora además dos mecanismos de decodificación especulativa: el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk (`RadixArk/Qwen4-35B-A3B-Dflash2`, Apache-2.0, 0,8 GB en BF16 originalmente, almacenado aquí con proyecciones Q8_0), que redacta bloques de 7 tokens por pasada a partir de las capas 19, 23, 27, 31 y 35 del modelo objetivo. Los tokens redactados se verifican, de modo que la salida codiciosa es idéntica bit a bit con o sin drafting.

El proceso de construcción parte del BF16 local `orcarouter/Qwen4-35B-A3B-abliterated`, al que se fusiona la LoRA `LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA` v3.1 (rango 37, alpha 37, escala 1,0, objetivo `lm_head` únicamente) mediante `merge_lora_lmhead.py`, reescribiendo solo el shard que contiene `lm_head.weight`. Después se convierte con la receta Basalt para Qwen4-35B-A3B: expertos NVFP4 sin `--expert-stats`, `--dense-i8 only`, `--head-i8 --hc-fp8` con el drafter DFlash 2 y `--one-copy`. Basalt no carga adaptadores PEFT en tiempo de ejecución, por lo que la corrección queda horneada en el paquete. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en el modelo base.

La LoRA multilingüe es un adaptador de rango 37 entrenado sin reentrenamiento completo ("training-free" en el sentido de no modificar el resto de pesos) que amortigua fugas de chino simplificado (Hanzi), mezclas entre alfabetos y apariciones injustificadas de palabras en inglés en más de 60 idiomas, preservando inglés, código, chino simplificado y préstamos intencionales. La versión 3.1 refuerza la supresión de inglés en ruso, ucraniano, búlgaro, kazajo y griego, elimina caracteres arcaicos de eslavo eclesiástico del detector cirílico y bloquea tokens de glifo roto `U+FFFD`.

## Capacidades

- Generación de texto multilingüe en 18 idiomas declarados, con corrección específica de fugas de escritura y mezclas de alfabetos en más de 60 idiomas.
- Razonamiento y matemáticas (capacidades esperables en la familia Qwen4; no hay benchmarks publicados en la información disponible).
- Generación de código y soporte de protocolo de chat `qwen4`.
- Visión y vídeo: pipeline `image-text-to-text`, con hasta 16.384 tokens fusionados por imagen y 12.288 tokens de vídeo por defecto (`--video-max-tokens` hasta 262.144).
- Decodificación especulativa integrada con dos drafters (MTP y DFlash 2), con verificación que garantiza salida idéntica a la decodificación sin drafting en modo codicioso.
- Contexto largo de hasta 1.048.576 tokens, con caché KV opcional en int8 (`--kv int8`).
- Servidor con API compatible con OpenAI y Anthropic y hasta 64 peticiones concurrentes.
- Modo "abliterated": el alineamiento de seguridad está sustancialmente reducido, por lo que el modelo acepta peticiones que el Qwen4-35B-A3B original rechazaría.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada.

## Casos de uso

- Investigación de mecanismos de rechazo y red-teaming: el modelo está diseñado explícitamente para estudiar por qué un LLM rechaza ciertas peticiones y cómo se comporta sin alineamiento, gracias a que la variante abliterated elimina buena parte de las capas de negativa.
- Atención al cliente multilingüe en producción: con 18 idiomas declarados y la corrección v3.1 de fugas de Hanzi y mezclas de alfabetos, puede gestionar conversaciones multi-turno en español, alemán, árabe, tailandés o vietnamita sin degradación por contaminación de escritura.
- Análisis de documentos largos: la ventana de hasta 1.048.576 tokens permite procesar contratos, expedientes o bases de código completas en una sola pasada, con caché KV en int8 para reducir memoria.
- Procesamiento de imagen y vídeo: el pipeline `image-text-to-text` con hasta 16.384 tokens fusionados por imagen y 12.288 por vídeo sirve para descripción de contenido, extracción de información de capturas o revisión de material audiovisual.
- Despliegue local en estación de trabajo: en una tarjeta Blackwell de 32 GB caben todos los expertos; en una de 16 GB los expertos que no caben permanecen en RAM del sistema, lo que permite servir el modelo en equipos de gama alta consumer.
- Servicio de inferencia compatible con OpenAI/Anthropic: al exponer una API compatible, puede sustituir a un endpoint en la nube en pipelines internos que ya usen esos SDK, con hasta 64 peticiones concurrentes.
- Generación de código asistida en entornos aislados: el modelo conserva el soporte de código del Qwen4 base y puede ejecutarse sin conexión en una máquina local con Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona "paired runs" del autor del adaptador sobre `Qwen4-35B-A3B-UD-IQ3_S` en llama.cpp, pero los números concretos no aparecen en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: 32 GB para cargar todos los expertos en una sola tarjeta Blackwell; en tarjetas de 16 GB los expertos que no caben se mantienen en RAM del sistema.
- GPU recomendadas: NVIDIA Blackwell (sm_120) de 32 GB (por ejemplo, RTX 5090) para carga completa; Blackwell de 16 GB con descarga parcial de expertos a RAM.
- Compatibilidad consumer: sí, en GPU Blackwell; no se indica soporte para generaciones anteriores (Ampere, Ada) ni para GPU no NVIDIA.
- Opciones de despliegue: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.basalt`.
- Latencia y throughput: no disponibles. Se conoce el mecanismo de aceleración (drafting con DFlash 2, bloques de 7 tokens por pasada, o MTP en modo multi-tarjeta) y el límite de concurrencia de 64 peticiones, pero no cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Este paquete (`orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt`) | 35B totales / 3B activos | Hasta 1.048.576 | Apache-2.0 | `.basalt`, Basalt 0.7.0+ en Blackwell | Abliterated + LoRA multilingüe v3.1 fusionada, visión y vídeo, dos drafters |
| `orcarouter/Qwen4-35B-A3B-abliterated` | 35B / 3B | No disponible | No disponible | BF16 safetensors (origen del paquete) | Modelo base sin la corrección multilingüe |
| `Qwen4-35B-A3B` (original) | 35B / 3B | No disponible | No disponible | No disponible | Con alineamiento de seguridad completo; rechaza peticiones que la variante abliterated acepta |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Drafter (0,8 GB BF16) | No aplica | Apache-2.0 | BF16 / Q8_0 en este paquete | No es un modelo completo, sino el drafter de decodificación especulativa incluido |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo base abliterated tiene el alineamiento de seguridad sustancialmente reducido: cumplirá muchas peticiones que el Qwen4-35B-A3B original rechazaría. Está declarado para investigación, red-team y estudio de mecanismos de rechazo; cualquier despliegue requiere capas de seguridad propias.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni benchmarks que permitan cuantificarlo.
- La corrección multilingüe se aplica solo sobre `lm_head.weight`; no corrige posibles problemas de representación interna en capas intermedias.
- El formato `.basalt` y el motor Basalt son específicos: no hay conversión documentada a GGUF, safetensors ni otros formatos en la información disponible, lo que limita la portabilidad fuera de GPU Blackwell.
- La licencia Apache-2.0 permite uso comercial, pero el autor declara explícitamente que el usuario es responsable del uso y de las salidas generadas, y recomienda añadir capas de seguridad antes de desplegar.
- Los parámetros de muestreo por defecto del checkpoint son temperatura 1,0, top-p 0,95 y top-k 20; usarlos sin ajuste en producción puede aumentar la variabilidad de las respuestas.
- No hay datos sobre sesgos conocidos, número de tokens de entrenamiento ni composición del dataset del modelo base.
- El tamaño del repositorio (34,4 GB) y la dependencia de Basalt 0.7.0 o superior implican requisitos de almacenamiento y de versión de software que deben verificarse antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/orcarouter-Qwen4-35B-A3B-abliterated-MLfix-v3.1-Basalt
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- LoRA multilingüe: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Artículo del adaptador multilingüe: https://lost.plus/qwen4-lora?lang=en
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Apoyo al autor (Ko-fi): https://ko-fi.com/johnlockejrr
